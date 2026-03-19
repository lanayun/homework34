from tkinter import *

window = Tk()
inch = 2.54
entry = Entry(window,bg="#545454",fg= "#FFFFFF")
label = Label(window,width=25,height=1)
def clicked():
    num = int(entry.get())*inch
    label.config(text= f"in senti it will be {num}!")
button = Button(text='transform to sentimeter',width=30,height=2,command=clicked,bg="#B2B2B2")
entry.pack()
button.pack()
label.pack()

window.mainloop()