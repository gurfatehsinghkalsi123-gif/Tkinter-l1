from tkinter import *
from datetime import date

root = Tk()

root.title("welcome to Tk")

root.geometry('500x400')

l1 = Label(text = 'Hey There !!!', fg= 'black', bg= 'white', height=1, width= 400)
l2 = Label(text= 'enter your name')

name = Entry()

msg = Text(height= 3, width= 400)

def display():
    name_value = name.get()
    global Message
    Message = "welcome to my app \ntoday's date is "
    msg1 = 'hello ' + name_value +'\n'
    msg.insert (END, msg1)
    msg.insert(END, Message)
    msg.insert(END, date.today())

b1 = Button(text="clickhere",fg = 'white',bg = 'black', command= display)

l1.pack()
l2.pack()
name.pack()
b1.pack()
msg.pack()

root.mainloop()