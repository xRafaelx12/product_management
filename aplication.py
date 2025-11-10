import time
from pickle import FALSE
import tkinter as tk
from turtle import clear

from conection_DB import Conection_DB
from tkinter import messagebox
class aplication:

    def __init__(self):

        ## block of code of  label and windows for the input
        self.window = tk.Tk()
        self.window.title("Product administrator")
        self.window.geometry("450x250")
        
        ## block for label and windows of id 
        self.label_id=tk.Label(self.window, text="id:")
        self.label_id.place(x=10,y=20)
        self.entry_id=tk.Entry(self.window)
        self.entry_id.place(x=95,y=20)


        ## block for label and windows of name
        self.label_name=tk.Label(self.window, text="name:")
        self.label_name.place(x=10,y=50)
        self.entry_name=tk.Entry(self.window)
        self.entry_name.place(x=95,y=50)

        ## block for label and windows of description 
        self.label_description=tk.Label(self.window, text="description:")
        self.label_description.place(x=10,y=80)
        self.entry_description=tk.Entry(self.window)
        self.entry_description.place(x=95,y=80)



        ## block for label and windows of price 
        self.label_price=tk.Label(self.window, text="price:")
        self.label_price.place(x=10,y=110)
        self.entry_price=tk.Entry(self.window)
        self.entry_price.place(x=95,y=110)


        ## block for label and windows of stock 
        self.label_stock=tk.Label(self.window, text="stock:")
        self.label_stock.place(x=10,y=140)
        self.entry_stock=tk.Entry(self.window)
        self.entry_stock.place(x=95,y=140)


        ## block for label and windows of category
        self.label_category=tk.Label(self.window, text="category:")
        self.label_category.place(x=10,y=170)
        self.entry_category=tk.Entry(self.window)
        self.entry_category.place(x=95,y=170)
        

        self.label_status=tk.Label(self.window, text="status:")
        self.label_status.place(x=10,y=200)
        self.entry_status=tk.Entry(self.window)
        self.entry_status.place(x=95,y=200)
        ## block of code of  label and windows for the input




        ##block of code for manage data of the windows

        ##CLEAR ALL THE DATA OF THE INPUTS
        self.buttom_clear=tk.Button(self.window, text="clear inputs",command=self.clear)
        self.buttom_clear.place(x=275, y=20)
        

        ##search for an specific id in the data base 
        self.buttom_search=tk.Button(self.window, text="search for a product",command=self.search_buttom)
        self.buttom_search.place(x=275, y=65)


        ##add a product to the data base 
        self.buttom_add=tk.Button(self.window, text="add a product",command=self.add_product)
        self.buttom_add.place(x=275, y=105)


        ##delete a product in the data base 
        self.buttom_delete=tk.Button(self.window, text="delete a product",command=self.delete_product)
        self.buttom_delete.place(x=275, y=145)


        ##modify a product in the data base 
        self.buttom_modify=tk.Button(self.window, text="modify a product",command=self.modify_product)
        self.buttom_modify.place(x=275, y=185)
        

        





        self.window.mainloop()
    

    def clear(self):


        self.entry_id.delete(0,tk.END)
        self.entry_name.delete(0,tk.END)
        self.entry_description.delete(0,tk.END)
        self.entry_price.delete(0,tk.END)
        self.entry_stock.delete(0,tk.END)
        self.entry_category.delete(0,tk.END)
        self.entry_status.delete(0,tk.END)


    
    def search_buttom(self):  ## this function search for an id an them its return the data

        print("enter in the function to search for a product from our data base ")
        box_id = self.entry_id.get()  
        data_base_conection = Conection_DB() 

        result = data_base_conection.search_in_data_base(box_id)
        
        # Comprobamos si el resultado es False (no se encontró) o la tupla (se encontró)
        if result is not False: 
            # Si se encontró, 'result' es la tupla (datos_producto, True)
            datos_producto = result[0]
            
            messagebox.showinfo("product info", "The product has been found.")
            self.send_data_to_interface(datos_producto) # ¡Pasamos SOLO los datos!
        else:
            messagebox.showinfo("product info", "The product doesn't exist.")
            self.clear()


    def add_product(self):  ## this function add new data to our data base 

        print("enter in the function to add a product from our data base ")

        box_id = self.entry_id.get()  
        box_name = self.entry_name.get() 
        box_description = self.entry_description.get() 
        box_price = self.entry_price.get() 
        box_stock = self.entry_stock.get() 
        box_category = self.entry_category.get() 
        box_status = self.entry_status.get() 

        data_add=[]

       
            


        data_add.append((box_id, box_name, box_description, box_price, box_stock, box_category, box_status))

        if len(data_add) == 0:

            messagebox.showinfo("Alerta", "Ingrese los 7 valores del producto.")
            return
        data_base_conection = Conection_DB() 

        

        if data_base_conection.send_new_data_to_DB(data_add) is True:
            print("se envio la data")

        else:
            print("no se envio la data ")




    def delete_product(self): ## function to delete a product from our data base 
        print("enter in the function to delete a product from our data base ")

        box_id=self.entry_id.get()

        data_base_connection=Conection_DB()

        data_base_connection.delete_data_from_DB(box_id)

        




    def modify_product(self): ## function to modify our table product
        print("enter in the function to modify our table  from our data base ")







    def send_data_to_interface (self, row):  ## send the that to our interface 
    
        # 1. Limpiamos antes de insertar (esto es una buena práctica)
        self.clear() 

        if row:
           
            self.entry_id.insert(0, str(row[0])) 
            self.entry_name.insert(0, str(row[1]))
            self.entry_description.insert(0, str(row[2])) 
            self.entry_price.insert(0, str(row[3]))       
            self.entry_stock.insert(0, str(row[4]))
            self.entry_category.insert(0, str(row[5]))
            self.entry_status.insert(0, str(row[6]))
            
            if row[6]!='A':
                messagebox.showwarning(("product info", "the product isnt active"))

aplication()