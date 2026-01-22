frappe.query_reports["Member-wise Transaction Report"] = {
    "filters": [
        {
            fieldname: "library_member",
            label: "Library Member",
            fieldtype: "Data",
            options: "Library Member"
        },
        {
            fieldname: "article",
            label: "Article",
            fieldtype: "Data",
            options: "Article"
        },
        {
            fieldname: "transaction_type",
            label: "Transaction Type",
            fieldtype: "Select",
            options: "\nIssue\nReturn"
        }
    ]
};
