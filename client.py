import tkinter as tk
from tkinter import messagebox
import json
import os 
import text
import asyncio

# hardcoded data
EMAIL = "stulim7@gmail.com"
PASSWORD = "iuksucplmkctvrtl"


def add_contact(name, number, provider):
    # files
    filename = "contacts.json"
    if os.path.exists(filename):
        with open(filename, "r") as f:
            try:
                contacts = json.load(f)
            except json.JSONDecodeError:
                contacts = {}
    else:
        contacts = {} 

    contacts[name] = {
            "phone" : number,
            "provider" : provider
        }
    with open(filename, "r+") as f:        
        json.dump(contacts, f, indent=2)
    messagebox.showinfo("Alert", f"Successfully added contact\nName:{name} Number:{number} Provider:{provider}")

def send_message(msg, names):
    filename = "contacts.json"
    with open(filename, "r") as f:
        contacts = json.load(f)

    for name in names:
        contact = contacts[name]
        asyncio.run(
            text.send_txt(contact["phone"], contact["provider"], EMAIL, PASSWORD, msg, "")
        )
    messagebox.showinfo("Alert", "Successfully sent messages to selected contacts")


    

# create window
HEIGHT = 800
WIDTH = 1000

root = tk.Tk()
root.title("text app")
root.geometry(f"{WIDTH}x{HEIGHT}")

# buttons and fields
text_field = tk.Text(root, height=10, width=50)
contact_frame = tk.Frame(root)
scrollbar = tk.Scrollbar(contact_frame)
listbox = tk.Listbox(contact_frame, 
                    selectmode="multiple",
                    yscrollcommand=scrollbar.set, 
                    height=15,
                    width=40)

send_button = tk.Button(root, text="Send message", command=lambda: send_message(
    text_field.get("1.0", tk.END).strip(),
    (listbox.get(i) for i in listbox.curselection()) ))
send_button.pack(pady=20)
text_field.pack(pady=10)

# contact list
filename = "contacts.json"
if os.path.exists(filename):
    with open(filename, "r") as f:
        try:
            contacts = json.load(f)
        except json.JSONDecodeError:
            contacts = {}
else:
    contacts = {} 

options = []
for name in contacts:
    options.append(name)
options = [f"{name}" for name in options]

contact_frame.pack(pady=10)

scrollbar.pack(side="right", fill="y")

for option in options:
    listbox.insert(tk.END, option)
listbox.pack(side="left", fill="y")
scrollbar.config(command=listbox.yview)

# select buttons
select_frame = tk.Frame(root)
select_frame.pack(pady=10)
select_all_button = tk.Button(select_frame, text="Select All", command=lambda: listbox.selection_set(0,61))
unselect_all_button = tk.Button(select_frame, text="Unselect All", command=lambda: listbox.selection_clear(0,61))
select_all_button.pack(side="left", pady=10)
unselect_all_button.pack(side="right", pady=10)

# add contact
add_contact_frame = tk.Frame(root)
add_contact_frame.pack(pady=10)
add_contact_Lframe = tk.Frame(add_contact_frame)
add_contact_Lframe.pack(side="right", pady=10)

name_label = tk.Label(add_contact_Lframe, text="Enter full name")
name_label.pack()
add_contact_field1 = tk.Text(add_contact_Lframe, height=1, width=20)
add_contact_field1.pack(pady=10)
number_label = tk.Label(add_contact_Lframe, text="Enter phone number")
number_label.pack()
add_contact_field2 = tk.Text(add_contact_Lframe, height=1, width=20)
add_contact_field2.pack(pady=10)
provider_label = tk.Label(add_contact_Lframe, text="Enter cell phone provider")
provider_label.pack()
add_contact_field3 = tk.Text(add_contact_Lframe, height=1, width=20)
add_contact_field3.pack(pady=10)

add_contact_button = tk.Button(add_contact_frame, text="Add Contact", command=lambda: add_contact(
    add_contact_field1.get("1.0", tk.END).strip(),
    add_contact_field2.get("1.0", tk.END).strip(),
    add_contact_field3.get("1.0", tk.END).strip() ) )
add_contact_button.pack(side="right",pady=10)

root.mainloop()