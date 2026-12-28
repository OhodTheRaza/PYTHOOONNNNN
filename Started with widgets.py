from tkinter import *
from datetime import date
root = Tk()
root.title("getting started with widgets")
root.geometry("500x400")
lbl = Label(text = "Hi Im Label", fg= "White", bg= "Black", height= 1, width= 25)
lbl.pack()
name_lbl = Label(text= "Full Name", fg= "White", bg= "Black", height= 1, width= 25)
name_lbl.pack()
name_input = Entry()
name_input.pack()
def display():
    name = name_input.get()
    global message 
    message = "Hello The Application \n" + "Todays Date is: "
    greet = "Hi" + name + "\n"
    text_box.insert(END, greet)
    text_box.insert(END, message)
    text_box.insert(END,date.today())
text_box=Text(height=3)
text_box.pack()
btn = Button(text = "begin", command = display, height = 1, width = 25, bg = "Black", fg= "White")
btn.pack()
root.mainloop()