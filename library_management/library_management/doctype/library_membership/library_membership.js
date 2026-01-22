frappe.ui.form.on('Library Membership', {
    plan: function (frm) {
        set_amount_and_date(frm);
    },
    from_date: function (frm) {
        set_amount_and_date(frm);
    }
});

function set_amount_and_date(frm) {
    if (!frm.doc.plan || !frm.doc.from_date) return;

    let months = 0;
    let amount = 0;

    if (frm.doc.plan === "1 Month") {
        months = 1;
        amount = 100;
    } else if (frm.doc.plan === "3 Months") {
        months = 3;
        amount = 300;
    } else if (frm.doc.plan === "1 Year") {
        months = 12;
        amount = 1000;
    }

    // Set amount
    frm.set_value("amount", amount);

    // Calculate to_date (inclusive)
    let to_date = frappe.datetime.add_months(frm.doc.from_date, months);
    to_date = frappe.datetime.add_days(to_date, -1);

    frm.set_value("to_date", to_date);
}
