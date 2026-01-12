# Copyright (c) 2026, atharv  and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class CustomPackingSlip(Document):
    

    # @frappe.whitelist()
    # def get_delivery_note(self,delivery_note):
    #     self.get_item_details()
    #     return frappe.db.get_value(
    #     "Delivery Note",
    #     delivery_note,
    #     "customer",
    #     as_dict=True
    #     )
    
    def get_item_details(self):
        delivery_note_items = frappe.get_all(
            "Delivery Note Item",
            {"parent":self.delivery_note},
            ["item_code","item_name","qty"]
        )
        
        frappe.msgprint(str(delivery_note_items))
        for item in delivery_note_items:
            self.append(
                "items",{
                    "item_code": item.item_code,
                    "item_name": item.item_name,
                    "qty": item.qty
                }
                
                
            )
            
    
    # def before_save(self):
        # delivery_note = frappe.get_doc("Delivery Note",self.delivery_note)
        # frappe.msgprint(str(delivery_note))
        
        # frappe.db.set_value("Delivery Note",self.delivery_note,"customer_name",self.customer_name)
        # value = frappe.db.get_value(
        #     "Delivery Note",self.delivery_note,"customer_name"
        # )
        # frappe.msgprint(value)
        
        
    def on_submit(self):
        dox = frappe.new_doc("Duplicate Packing Slip")
        dox.delivery_note = self.delivery_note
        dox.customer_name = self.customer_name
        dox.from_case_no = self.from_case_no
        for item in self.items:
            dox.append('items',{
                "item_code": item.item_code,
	        	"item_name": item.item_name,
	 		    "qty": item.qty
            })
        dox.insert()
        dox.custom_packing_slip = self.name
        dox.submit()
        frappe.msgprint("Duplicate Packing Slip Created Successfully")
            
    # def after_save(self):
    #     task = frappe.get_last_doc('Custom Packing Slip')
    #     frappe.msgprint(f"saved document {self.name}")


    
        

        
        
     	
    

     
