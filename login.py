from customtkinter import *
from PIL import Image
from tkinter import messagebox
import database

def login():
    if usernameEntry.get()=='' or passwordEntry.get()=='':
        messagebox.showerror('Error','All fields are required')
    elif database.authenticate(usernameEntry.get(),passwordEntry.get()):
        messagebox.showinfo('Success','Login is successful..')
        root.destroy()
        import ems
    else:
        messagebox.showinfo('Error','Wrong credentials')

root = CTk()
root.geometry('930x478')
root.resizable(False,False)
root.title('login page')
root.configure(fg_color="#FAFAFA")

image = CTkImage(Image.open('cover.png'),size=(930,478))
imageLabel = CTkLabel(root, image=image, text='')
imageLabel.place(x=50,y=0)

headingLabel = CTkLabel(root, text='Employee Management System',bg_color='#FAFAFA',font=('Goudy Old Style',25,'bold'),
                        text_color='#0F3D80')
headingLabel.place(x=20,y=100)

usernameEntry = CTkEntry(root,placeholder_text='Enter your username',font=('Arial',13,'bold'),width=180,fg_color='#FAFAFA',text_color='black')
usernameEntry.place(x=55,y=150)

passwordEntry = CTkEntry(root,placeholder_text='Enter your password',font=('Arial',13,'bold'),width=180,show='*',fg_color='#FAFAFA',text_color='black')
passwordEntry.place(x=55,y=185)

loginButton = CTkButton(root,text='Login',cursor='hand2',command=login)
loginButton.place(x=72,y=225)



root.mainloop()
