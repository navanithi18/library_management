// Copyright (c) 2026, Navanithi and contributors
// For license information, please see license.txt

// frappe.ui.form.on("Library Transaction", {
// 	refresh(frm) {

// 	},
// });
// Copyright (c) 2026, Faris and contributors
// For license information, please see license.txt

// frappe.ui.form.on("Library Transaction", {
//   refresh(frm) {

//   },
// });
frappe.ui.form.on('Library Transaction',{
    type: function(frm){
        toggle_issue_date(frm);
    },
    refresh: function(frm){
        toggle_issue_date(frm);
    }
});
function toggle_issue_date(frm){
    if(frm.doc.type == "Return"){
        frm.set_df_property("issue_date","read_only",1);
    }
    else{
        frm.set_df_property("issue_date","read_only",0);
    }
}
frappe.ui.form.on('Library Transaction',{
    refresh(frm){
        setFilter(frm);
    },
    // type(frm){
    //     setFilter(frm);
    // }
});

function setFilter(frm){
    frm.set_query("article",function(){
        if(frm.doc.type=="Issue"){
            return{
                filters:{
                    status:"Available"
                }
            };
        }
        return {};
    });
}