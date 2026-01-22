import frappe
from frappe.model.document import Document


class Wallet(Document):

    def validate(self):
        self.validate_single_wallet_per_member()

    def validate_single_wallet_per_member(self):
        if not self.library_member:
            return

        existing_wallet = frappe.db.exists(
            "Wallet",
            {
                "library_member": self.library_member,
                "name": ["!=", self.name]
            }
        )

        if existing_wallet:
            frappe.throw(
                f"Wallet already exists for member {self.library_member}. Multiple wallets are not allowed."
            )
