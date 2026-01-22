import frappe

def execute(filters=None):
    columns = [
        {"label": "Article Name", "fieldname": "article_name", "width": 200},
        {"label": "Author", "fieldname": "author", "width": 150},
        {"label": "ISBN", "fieldname": "isbn", "width": 120},
        {"label": "Publisher", "fieldname": "publisher", "width": 150},
        {"label": "Status", "fieldname": "status", "width": 100},
        {
            "label": "Creation Date",
            "fieldname": "creation",
            "fieldtype": "Date",
            "width": 120
        }
    ]

    conditions = []
    values = {}

    if filters:
        if filters.get("status"):
            conditions.append("status = %(status)s")
            values["status"] = filters["status"]

        if filters.get("isbn"):
            conditions.append("isbn = %(isbn)s")
            values["isbn"] = filters["isbn"]

        if filters.get("from_date"):
            conditions.append("creation >= %(from_date)s")
            values["from_date"] = filters["from_date"]

        if filters.get("to_date"):
            conditions.append("creation <= %(to_date)s")
            values["to_date"] = filters["to_date"]

    where_clause = "WHERE " + " AND ".join(conditions) if conditions else ""

    data = frappe.db.sql(f"""
        SELECT
            article_name,
            author,
            isbn,
            publisher,
            status,
            creation
        FROM `tabArticle`
        {where_clause}
        ORDER BY creation DESC
    """, values, as_dict=True)

    return columns, data
