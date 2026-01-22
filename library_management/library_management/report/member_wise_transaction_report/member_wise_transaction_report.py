import frappe


def execute(filters=None):
    columns = get_columns()
    data = get_data(filters)
    return columns, data


def get_columns():
    return [
        {
            "label": "Library Member",
            "fieldname": "library_member",
            "fieldtype": "Link",
            "options": "Library Member",
            "width": 150,
        },
        {
            "label": "Full Name",
            "fieldname": "full_name",
            "fieldtype": "Data",
            "width": 180,
        },
        {
            "label": "Article",
            "fieldname": "article",
            "fieldtype": "Link",
            "options": "Article",
            "width": 150,
        },
        {
            "label": "Transaction Type",
            "fieldname": "type",
            "fieldtype": "Data",
            "width": 130,
        },
        {
            "label": "Transaction Date",
            "fieldname": "creation",
            "fieldtype": "Datetime",
            "width": 180,
        },
    ]


def get_data(filters):
    conditions = []
    values = {}

    if filters.get("library_member"):
        conditions.append("lt.library_member = %(library_member)s")
        values["library_member"] = filters["library_member"]

    if filters.get("article"):
        conditions.append("lt.article = %(article)s")
        values["article"] = filters["article"]

    if filters.get("type"):
        conditions.append("type = %(type)s")
        values["type"] = filters["type"]


    where_clause = ""
    if conditions:
        where_clause = "WHERE " + " AND ".join(conditions)

    return frappe.db.sql(
        f"""
        SELECT
            lt.library_member,
            lm.full_name,
            lt.article,
            lt.type,
            lt.creation
        FROM `tabLibrary Transaction` lt
        LEFT JOIN `tabLibrary Membership` lm
            ON lm.library_member = lt.library_member
        {where_clause}
        ORDER BY lt.creation DESC
        """,
        values,
        as_dict=True,
    )
