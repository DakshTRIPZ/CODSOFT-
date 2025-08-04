#CONTACT BOOK project based upon GUI
#created by: Daksh Kumar Tripathi using Tkinter for Codsoft internship Task #5
import tkinter as tk
from tkinter import messagebox
contacts = []  
def add_contact():
    name=name_entry.get().strip()
    phone=phone_entry.get().strip()
    email=email_entry.get().strip()
    address=address_entry.get().strip()
    if not name or not phone:
        messagebox.showwarning("Input Error","Name and phone number are required.")
        return
    contacts.append([name,phone,email,address])
    show_contacts()
    clear_fields()
def show_contacts():
    contact_listbox.delete(0,tk.END)
    for idx, contact in enumerate(contacts):
        display_text = f"{idx+1}. {contact[0]} - {contact[1]}"
        contact_listbox.insert(tk.END,display_text)
def search_contact():
    query = search_entry.get().lower().strip()
    contact_listbox.delete(0, tk.END)
    for idx, contact in enumerate(contacts):
        if query in contact[0].lower() or query in contact[1]:
            contact_listbox.insert(tk.END,f"{idx + 1}. {contact[0]} - {contact[1]}")
def update_contact():
    try:
        idx = int(index_entry.get()) - 1
        if idx < 0 or idx >= len(contacts):
            raise ValueError
        name=name_entry.get().strip()
        phone=phone_entry.get().strip()
        email=email_entry.get().strip()
        address=address_entry.get().strip()
        contacts[idx]=[name, phone, email, address]
        show_contacts()
        clear_fields()
    except:
        messagebox.showerror("Invalid Index","Please enter a valid contact index to update.")
def delete_contact():
    try:
        idx=int(index_entry.get()) - 1
        if idx < 0 or idx >= len(contacts):
            raise ValueError
        contacts.pop(idx)
        show_contacts()
        clear_fields()
    except:
        messagebox.showerror("Invalid Index","Please enter a valid contact index to delete.")
def clear_fields():
    name_entry.delete(0,tk.END)
    phone_entry.delete(0,tk.END)
    email_entry.delete(0,tk.END)
    address_entry.delete(0,tk.END)
    index_entry.delete(0,tk.END)
root = tk.Tk()
root.title("Contact Book")
root.geometry("450x600")
tk.Label(root,text="Contact Book",font=("Helvetica",16,"bold")).pack(pady=10)
tk.Label(root,text="Name:").pack()
name_entry=tk.Entry(root,width=40)
name_entry.pack()
tk.Label(root,text="Phone:").pack()
phone_entry=tk.Entry(root,width=40)
phone_entry.pack()
tk.Label(root,text="Email:").pack()
email_entry=tk.Entry(root,width=40)
email_entry.pack()
tk.Label(root,text="Address:").pack()
address_entry=tk.Entry(root,width=40)
address_entry.pack()
tk.Button(root,text="Add Contact",command=add_contact).pack(pady=5)
tk.Label(root,text="Search by Name or Phone:").pack()
search_entry=tk.Entry(root,width=30)
search_entry.pack()
tk.Button(root,text="Search",command=search_contact).pack(pady=5)
tk.Label(root,text="Saved Contacts:").pack()
contact_listbox=tk.Listbox(root,width=50,height=10)
contact_listbox.pack(pady=10)
tk.Label(root,text="Enter Index to Update/Delete:").pack()
index_entry=tk.Entry(root,width=10)
index_entry.pack()
tk.Button(root,text="Update Contact",command=update_contact).pack(pady=2)
tk.Button(root,text="Delete Contact",command=delete_contact).pack(pady=2)
tk.Button(root,text="Show All Contacts",command=show_contacts).pack(pady=10)
root.mainloop()
