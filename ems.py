from customtkinter import *
from PIL import Image
from tkinter import ttk, messagebox
import database

# Functions
def delete_all():
    result = messagebox.askyesno("Confirm","Do you really want to delete all records?")
    if result:
        database.deleteall_records()

def show_all():
    treeview_data()
    searchEntry.delete(0,END)
    searchBox.set('Search by')


def search_employee():
    if searchEntry.get() == '':
        messagebox.showerror("Error","Enter value to search")
    elif searchBox.get() == 'Search by':
        messagebox.showerror("Error","Please select an option")
    else:
        search_data = database.search(searchBox.get(),searchEntry.get())
        tree.delete(*tree.get_children())
        for employee in search_data:
            tree.insert('', END, values=(employee))


def delete_employee():
    selected_item = tree.selection()
    if not selected_item:
        messagebox.showerror("Error","Please select data to delete")
    else:
        database.delete(idEntry.get())
        treeview_data()
        clear()
        messagebox.showinfo("Deleted","Data is deleted")

def update_employee():
    selected_item = tree.selection()
    if not selected_item:
        messagebox.showerror("Error","Please select data")
    else:
        database.update(idEntry.get(),nameEntry.get(),phoneEntry.get(),roleBox.get(),genderBox.get(),salaryEntry.get())
        treeview_data()
        clear()
        messagebox.showinfo("Success","Data is updated")

def selection(event):
    selected_item = tree.selection()
    if selected_item:
        row = tree.item(selected_item)['values']
        clear()
        idEntry.insert(0,row[0])
        nameEntry.insert(0,row[1])
        phoneEntry.insert(0,row[2])
        roleBox.set(row[3])
        genderBox.set(row[4])
        salaryEntry.insert(0,row[5])


def clear(value=False):
    if value:
        tree.selection_remove(tree.focus())
    idEntry.delete(0,END)
    nameEntry.delete(0,END)
    phoneEntry.delete(0,END)
    roleBox.set("Web developer")
    genderBox.set("Male")
    salaryEntry.delete(0,END)


def treeview_data():
    employees = database.fetch_employees()
    tree.delete(*tree.get_children())
    for employee in employees:
        tree.insert('',END,values=(employee))


def add_employee():
    if idEntry.get() == "" or phoneEntry.get() == "" or nameEntry.get() == "" or salaryEntry.get() == "":
        messagebox.showerror("Error","Please fill all required fields")
    elif database.id_exists(idEntry.get()):
        messagebox.showerror("Error","Id already exists")
    elif not idEntry.get().startswith('emp'):
        messagebox.showerror("Error","Invalid id format, Use emp followed by number (e.g:'emp1')")
    else:
        database.insert(idEntry.get(),nameEntry.get(),phoneEntry.get(),roleBox.get(),genderBox.get(),salaryEntry.get())
        treeview_data()
        clear()
        messagebox.showinfo("Success","Data is added.")



# GUI Interface
window = CTk()
window.geometry('935x580+100+100')
window.resizable(False,False)
window.title('Employee Management System')
window.configure(fg_color="#161C30")

logo = CTkImage(Image.open('bg.jpg'),size=(935,158))
logoLabel = CTkLabel(window, image=logo, text='')
logoLabel.grid(row=0,columnspan=2)

leftFrame = CTkFrame(window)
leftFrame.configure(fg_color="#161C30")
leftFrame.grid(row=1,column=0)

idLabel = CTkLabel(leftFrame,text='Id',font=('Arial',18,'bold'),text_color='white')
idLabel.grid(row=0,column=0,padx=10,pady=15,sticky='w')
idEntry = CTkEntry(leftFrame,font=('Arial',15,'bold'),width=180,fg_color="#FAFAFA",text_color='black')
idEntry.grid(row=0,column=1)

nameLabel = CTkLabel(leftFrame,text='Name',font=('Arial',18,'bold'),text_color='white')
nameLabel.grid(row=1,column=0,padx=10,pady=15,sticky='w')
nameEntry = CTkEntry(leftFrame,font=('Arial',15,'bold'),width=180,fg_color="#FAFAFA",text_color='black')
nameEntry.grid(row=1,column=1)

phoneLabel = CTkLabel(leftFrame,text='Phone',font=('Arial',18,'bold'),text_color='white')
phoneLabel.grid(row=2,column=0,padx=10,pady=15,sticky='w')
phoneEntry = CTkEntry(leftFrame,font=('Arial',15,'bold'),width=180,fg_color="#FAFAFA",text_color='black')
phoneEntry.grid(row=2,column=1)

roleLabel = CTkLabel(leftFrame,text='Role',font=('Arial',18,'bold'),text_color='white')
roleLabel.grid(row=3,column=0,padx=10,pady=15,sticky='w')
role_options = ['Web developer','Data scientist','Cloud architect','Network engineer','Technical writer','Devops engineer',
                'IT consultant','UI/UX designer']
roleBox = CTkComboBox(leftFrame,values=role_options,font=('Arial',15,'bold'),fg_color="#FAFAFA",width=180,state='readonly',text_color='black')
roleBox.set(role_options[0])
roleBox.grid(row=3,column=1,padx=0,pady=15,sticky='w')

genderLabel = CTkLabel(leftFrame,text='Gender',font=('Arial',18,'bold'),text_color='white')
genderLabel.grid(row=4,column=0,padx=10,pady=15,sticky='w')
gender_options = ['Male','Female']
genderBox = CTkComboBox(leftFrame,values=gender_options,font=('Arial',15,'bold'),fg_color="#FAFAFA",width=180,state='readonly',text_color='black')
genderBox.grid(row=4,column=1,padx=0,pady=15,sticky='w')
genderBox.set(gender_options[0])

salaryLabel = CTkLabel(leftFrame,text='Salary ',font=('Arial',18,'bold'),text_color='white')
salaryLabel.grid(row=5,column=0,padx=10,pady=15,sticky='w')
salaryEntry = CTkEntry(leftFrame,font=('Arial',15,'bold'),width=180,fg_color="#FAFAFA",text_color='black')
salaryEntry.grid(row=5,column=1,padx=0)

rightFrame = CTkFrame(window)
rightFrame.configure(fg_color="#849fdb")
rightFrame.grid(row=1,column=1)

search_options = ['Id','Name','Phone','Role','Gender','Salary']
searchBox = CTkComboBox(rightFrame,values=search_options,fg_color="#FAFAFA",state='readonly',text_color='black',width=160)
searchBox.set('Search by')
searchBox.grid(row=0,column=0,padx=0)
searchEntry = CTkEntry(rightFrame,fg_color="#FAFAFA",text_color='black',width=160)
searchEntry.grid(row=0,column=1,padx=0)
searchButton = CTkButton(rightFrame,text='Search',cursor='hand2',width=140,command=search_employee)
searchButton.grid(row=0,column=2,padx=0)
showallButton = CTkButton(rightFrame,text='Show All',cursor='hand2',width=140,command=show_all)
showallButton.grid(row=0,column=3,pady=5,padx=0)

tree = ttk.Treeview(rightFrame,height=11)
tree.grid(row=1,column=0,columnspan=4)
tree['columns'] = ('Id','Name','Phone','Role','Gender','Salary')

tree.heading('Id',text='Id')
tree.heading('Name',text='Name')
tree.heading('Phone',text='Phone')
tree.heading('Role',text='Role')
tree.heading('Gender',text='Gender')
tree.heading('Salary',text='Salary')
tree.config(show='headings')

tree.column('Id',width=95)
tree.column('Name',width=150)
tree.column('Phone',width=145)
tree.column('Role',width=190)
tree.column('Gender',width=90)
tree.column('Salary',width=135)

style = ttk.Style()
style.configure('Treeview.Heading',font=('Arial',15,'bold'))
style.configure('Treeview',font=('Arial',15,'bold'),rowheight=30,background='#161C30',foreground='white')

scrollbar = ttk.Scrollbar(rightFrame,orient='vertical',command=tree.yview)
scrollbar.grid(row=1,column=4,sticky='ns')

tree.config(yscrollcommand=scrollbar.set)

buttonFrame = CTkFrame(window,fg_color='#161C30')
buttonFrame.grid(row=2,column=0,columnspan=2)

newButton = CTkButton(buttonFrame,text='New Employee',cursor='hand2',font=('Arial',15,'bold'),width=160,corner_radius=15,command=lambda : clear(True))
newButton.grid(row=0,column=0,pady=5,padx=5)
addButton = CTkButton(buttonFrame,text='Add Employee',cursor='hand2',font=('Arial',15,'bold'),width=160,corner_radius=15,command=add_employee)
addButton.grid(row=0,column=1,pady=5,padx=5)
updateButton = CTkButton(buttonFrame,text='Update',cursor='hand2',font=('Arial',15,'bold'),width=160,corner_radius=15,command=update_employee)
updateButton.grid(row=0,column=2,pady=5,padx=5)
deleteButton = CTkButton(buttonFrame,text='Delete',cursor='hand2',font=('Arial',15,'bold'),width=160,corner_radius=15,command=delete_employee)
deleteButton.grid(row=0,column=3,pady=5,padx=5)
deleteallButton = CTkButton(buttonFrame,text='Delete All',cursor='hand2',font=('Arial',15,'bold'),width=160,corner_radius=15,command=delete_all)
deleteallButton.grid(row=0,column=4,pady=5,padx=5)


treeview_data()

window.bind('<ButtonRelease>',selection)
window.mainloop()