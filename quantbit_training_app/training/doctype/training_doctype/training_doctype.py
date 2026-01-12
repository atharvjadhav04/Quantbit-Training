# Copyright (c) 2026, atharv  and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document



class TrainingDoctype(Document):
     def before_save(self):
         if self.status == 'completed':
             frappe.msgprint("form is completed")
         else:
             frappe.msgprint("form is pending")
    
    
    #  def before_submit(self):
    #      frappe.msgprint(f"Hello {self.trainee_name}")
    
         
    #   def before_insert(self):
    #       frappe.msgprint(f"this is before insert method {self.name}")
    
        
        # def after_insert(self):
        #     frappe.msgprint("insertion is successfully completed")
        
         
    #  def before_naming(self):
    #       frappe.msgprint(f"called before naming document-{self.name}")
    
    
    #    def after_insert(self):
    #        frappe.msgprint(f"after insertion operation {self.name}")
    
    
        #  def validate(self):
        #      if self.age<=18:
        #          frappe.throw("age must be greater than 18...")
        
        
        
        #  def on_submit(self):
        #      frappe.msgprint("form submited sucessfully...")
        
        
        #  def on_change(self):
        #      frappe.msgprint("value is changed in document")
        
        
    #   def before_validate(self):
    #       if self.no == None:
    #           self.no = 1122334455
        
                 
       
  

        

