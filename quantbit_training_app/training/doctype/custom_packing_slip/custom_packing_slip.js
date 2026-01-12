// Copyright (c) 2026, atharv  and contributors
// For license information, please see license.txt

// frappe.ui.form.on("Custom Packing Slip", {
// 	refresh(frm) {

// 	},
// });

// let optionsList = [];

// frappe.ui.form.on("Custom Packing Slip",{ 
//     refresh: function(frm){
//         frm.set_query('delivery_note',function(){
//             return {
//                 filters: {
//                     docstatus: 1
//                 }
//             };
//         });
        
//     },
// });




frappe.ui.form.on('Custom Packing Slip',{
     setup(frm) {
        frm.set_query('delivery_note', () => ({
            filters: { docstatus: 1 } 
        }));
         frm.set_query('item_code','items', function(){
            return {
                filters:{
                    is_stock_item: 1
                }
            };
         });
    },
    // delivery_note:function(frm) {
    //     if (!frm.doc.delivery_note) {
    //         frm.set_value("customer_name", "");
    //         return;
    //     }
    //     frappe.call({
    //             //method: "quantbit_training_app.training.doctype.custom_packing_slip.custom_packing_slip.CustomPackingSlip.get_delivery_note",
    //             method:"get_delivery_note",
    //             doc:frm.doc,
    //             args: {
    //                 delivery_note: frm.doc.delivery_note    
    //             },
    //             callback: function(r){
    //                 if(r.message){
    //                     frm.set_value("customer_name",r.message.customer);
    //                 }
    //             }
                
    //         });
    // }
});

//trigger after refreshing the page
// frappe.ui.form.on('Custom Packing Slip',{
//     refresh: function(frm){
//         frappe.msgprint("hello page refresh is done...")
//     }

// });

//trigger after opening a new doctype for filling up
// frappe.ui.form.on('Custom Packing Slip',{
//     onload: function(frm){
//         frappe.msgprint("hello world 'onload' event..")
//     }
// });

//throws error before saving the document
// frappe.ui.form.on('Custom Packing Slip',{
//      validate: function(frm){
//         frappe.throw("this is validate event..")
//      }
// });
//before_save,after_save,before_submit,after_submit,on_submit












