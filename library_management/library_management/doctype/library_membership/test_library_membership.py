import frappe
from frappe.model.document import Document
from frappe.utils import add_months, add_days

class LibraryMembership(Document):

    def validate(self):
        self.set_amount_and_dates()

    def set_amount_and_dates(self):
        if not self.plan or not self.from_date:
            return

        if self.plan == "1 Month":
            months = 1
            amount = 100
        elif self.plan == "3 Months":
            months = 3
            amount = 300
        elif self.plan == "1 Year":
            months = 12
            amount = 1000
        else:
            frappe.throw("Invalid membership plan")

        self.amount = amount

        to_date = add_months(self.from_date, months)
        self.to_date = add_days(to_date, -1)
