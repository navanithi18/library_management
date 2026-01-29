import frappe
from frappe.model.document import Document


class LibraryMembership(Document):

    def before_save(self):
        self.set_member_amount()
        self.set_date()

    def before_submit(self):
        self.check_existing_membership()
        self.check_wallet_balance()

    def on_submit(self):
        self.deduct_wallet_amount()

    # ---------------- LOGIC METHODS ---------------- #

    def set_member_amount(self):
        if self.custom_duration == "1 month":
            self.custom_amount = 50
            self.custom_duration_days = 30
        elif self.custom_duration == "3 month":
            self.custom_amount = 150
            self.custom_duration_days = 90
        elif self.custom_duration == "1 year":
            self.custom_amount = 350
            self.custom_duration_days = 365

    def set_date(self):
        self.to_date = frappe.utils.add_days(
            self.from_date, self.custom_duration_days
        )

    def check_wallet_balance(self):
        wallet = frappe.db.get_value(
            "Wallet",
            {"library_member": self.library_member},
            ["name", "amount", "status"],
            as_dict=True
        )

        if not wallet:
            frappe.throw("Wallet not found for this member")

        if wallet.status != "Active":
            frappe.throw("Wallet is not active")

        if wallet.amount < self.custom_amount:
            frappe.throw(
                f"Insufficient wallet balance.\n"
                f"Available: {wallet.amount}\n"
                f"Required: {self.custom_amount}"
            )

    def deduct_wallet_amount(self):
        wallet = frappe.get_doc(
            "Wallet",
            {"library_member": self.library_member}
        )
        wallet.amount -= self.custom_amount
        wallet.save(ignore_permissions=True)

    def check_existing_membership(self):
        exists = frappe.db.exists(
            "Library Membership",
            {
                "library_member": self.library_member,
                "docstatus": 1,
                "to_date": (">", self.from_date),
            },
        )

        if exists:
            frappe.throw("There is already an active membership for this member")
