# Copyright (c) 2026, Navanithi and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class Article(Document):

    def validate(self):
        if self.isbn:
            value = self.isbn

            if not value.isdigit() or len(value) != 3:
                frappe.throw("ISBN must contain exactly 3 digits only")
