frappe.ui.form.on('Article', {
    validate: function (frm) {
        if (frm.doc.isbn) {
            const value = frm.doc.isbn;

            const regex = /^[0-9]{3}$/;

            if (!regex.test(value)) {
                frappe.throw(__('Please enter exactly 3 digits (numbers only).'));
            }
        }
    }
});
