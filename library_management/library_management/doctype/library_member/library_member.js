frappe.ui.form.on('Library Member', {
 refresh: function(frm) {
 frm.add_custom_button('Create Membership', () => {
 frappe.new_doc('Library Membership', {
 library_member: frm.doc.name
 })
 })
 frm.add_custom_button('Create Transaction', () => {
 frappe.new_doc('Library Transaction', {
 library_member: frm.doc.name
 })
 })
 }
});
frappe.ui.form.on('Library Member', {
    refresh: function(frm) {
        frm.add_custom_button('View Issued Articles', function() {

            // Call the server-side Python function
            frappe.call({
                method: "library_management.library_management.doctype.library_member.library_member.get_issued_articles",
                args: {
                    member_name: frm.doc.name
                },
                callback: function(r) {
                    let issued = r.message;

                    if (!issued || issued.length === 0) {
                        frappe.msgprint("No articles have been issued to this member.");
                        return;
                    }

                    // Create HTML table for issued articles
                    let html = '<table class="table table-bordered"><tr><th>Article</th><th>Issued On</th></tr>';
                    issued.forEach(function(row) {
                        html += `<tr><td>${row.article}</td><td>${row.date}</td></tr>`;
                    });
                    html += '</table>';

                    // Show in Frappe Dialog
                    let d = new frappe.ui.Dialog({
                        title: 'Issued Articles',
                        fields: [
                            {fieldtype: 'HTML', fieldname: 'issued_articles_html'}
                        ]
                    });

                    d.fields_dict.issued_articles_html.$wrapper.html(html);
                    d.show();
                }
            });

        });
    }
});
