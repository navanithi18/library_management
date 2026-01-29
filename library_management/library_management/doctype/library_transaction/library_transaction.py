import frappe
from frappe.model.document import Document


class LibraryTransaction(Document):

    def before_submit(self):
        if self.type == "Issue":
            self.validate_membership()
            self.validate_issue()
            self.validate_maximum_limit()
            self.mark_article_issued()

        elif self.type == "Return":
            self.validate_return()
            self.link_issue_transaction()
            self.mark_article_available()

    # ---------------- VALIDATIONS ---------------- #

    def validate_membership(self):
        valid_membership = frappe.db.exists(
            "Library Membership",
            {
                "library_member": self.library_member,
                "docstatus": 1,
                "from_date": ("<=", self.date),
                "to_date": (">=", self.date),
            },
        )
        if not valid_membership:
            frappe.throw("The member does not have a valid membership")

    def validate_issue(self):
        article = frappe.get_doc("Article", self.article)
        if article.status == "Issued":
            frappe.throw("Article is already issued")

    def validate_return(self):
        article = frappe.get_doc("Article", self.article)
        if article.status == "Available":
            frappe.throw("Article is not currently issued")

    def validate_maximum_limit(self):
        max_articles = frappe.db.get_single_value(
            "Library Setting",
            "maximum_number_of_issued__articles"
        ) or 0

        issued_count = frappe.db.sql("""
            SELECT COUNT(*)
            FROM `tabLibrary Transaction` i
            WHERE
                i.type = 'Issue'
                AND i.docstatus = 1
                AND i.library_member = %s
                AND i.name NOT IN (
                    SELECT return_against
                    FROM `tabLibrary Transaction`
                    WHERE type = 'Return'
                    AND docstatus = 1
                )
        """, self.library_member)[0][0]

        if issued_count >= max_articles:
            frappe.throw("Maximum issued articles limit reached")

    # ---------------- HELPERS ---------------- #

    def link_issue_transaction(self):
        """
        Find the active Issue transaction for this article
        and auto-assign library_member + return_against
        """

        issue_doc = frappe.db.sql("""
            SELECT name, library_member
            FROM `tabLibrary Transaction`
            WHERE
                type = 'Issue'
                AND docstatus = 1
                AND article = %s
                AND name NOT IN (
                    SELECT return_against
                    FROM `tabLibrary Transaction`
                    WHERE type = 'Return'
                    AND docstatus = 1
                )
            LIMIT 1
        """, self.article, as_dict=True)

        if not issue_doc:
            frappe.throw("No active issue found for this article")

        # Link issue & auto-fill member
        self.return_against = issue_doc[0].name
        self.library_member = issue_doc[0].library_member

    def mark_article_issued(self):
        frappe.db.set_value(
            "Article",
            self.article,
            "status",
            "Issued"
        )

    def mark_article_available(self):
        frappe.db.set_value(
            "Article",
            self.article,
            "status",
            "Available"
        )
