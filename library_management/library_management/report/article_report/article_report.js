frappe.query_reports["Article Report"] = {
    filters: [
        {
            fieldname: "status",
            label: "Status",
            fieldtype: "Select",
            options: "\nAvailable\nIssued"
        },
        {
            fieldname: "isbn",
            label: "ISBN",
            fieldtype: "Data"
        },
        {
            fieldname: "from_date",
            label: "From Date",
            fieldtype: "Date"
        },
        {
            fieldname: "to_date",
            label: "To Date",
            fieldtype: "Date"
        }
    ]
};
