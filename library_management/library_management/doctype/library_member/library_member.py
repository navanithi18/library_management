# Copyright (c) 2026, Navanithi and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class LibraryMember(Document):
    #this method will run every time a document is saved
    def before_naming(self):
        self.full_name = f'{self.first_name} {self.last_name or ""}'

 

    def after_insert(self):
        if self.email_address:
            frappe.sendmail(
                recipients=[self.email_address],
                subject="Welcome to the Library ",
                message=f"""
                Hello {self.full_name},

                Your library your id has been successfully created.
                Your Member ID is {self.name}.

                Happy Reading 
                Library Team
                """
            )
  

@frappe.whitelist()
def get_issued_articles(member_name):
    """
    Get all issued articles for a given library member.
    Returns a list of dicts: [{'article': ..., 'date': ...}, ...]
    """
    issued_articles = frappe.db.get_all(
        "Library Transaction",
        filters={
            "library_member": member_name,
            "type": "Issue",
            "docstatus": 1
        },
        fields=["article", "date", "name"],
        order_by="date desc"
    )

    return issued_articles  # returns as list of dicts
