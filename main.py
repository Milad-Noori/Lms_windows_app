
from tkinter import Tk,Button,Label,messagebox
from tkinter import *
from tkinter import messagebox as msg
from tkinter import ttk


app = Tk()
app.title("LMS")
app.iconbitmap("images/house_home.ico")
app.resizable(FALSE,FALSE)
app.geometry("400x200")

x =int(app.winfo_screenwidth() / 2 - 200 / 2)
y =int( app.winfo_screenheight() / 2 - 160 / 2)
app.geometry("+{}+{}".format(x,y))

def login_event(*args):
    username = entry_user.get()
    password = entry_password.get()

    if username  == "admin" and password == "admin":
        msg.showinfo('ورود',"خوش آمدید")
        app.destroy()
    else:
        msg.showinfo("Error",'شناسه کاربری یا رمز عبور اشتباه است')




lbl_user = ttk.Label(app,text="شناسه کاربری ", )
lbl_user.grid(row=0 ,column=0,padx=10,pady=0,sticky = "e")

entry_user =ttk.Entry(app,width=60)
entry_user.grid(row=1,column=0,padx=10,pady=10,sticky="w")

lbl_password = Label(app,text="رمز عبور ", )
lbl_password.grid(row=2 ,column=0,padx=10,pady=0,sticky = "e")

entry_password =ttk.Entry(app,width=60,show="*")
entry_password.grid(row=3,column=0,padx=10,pady=10,sticky="w")

btn_submit = ttk.Button(app, width=40,text="ورود به سیستم",command=login_event)
btn_submit.grid(row=4, column= 0 , padx=10,pady=10, sticky="ew")






app.bind("<Return>",login_event)
app.mainloop()