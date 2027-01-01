from tkinter import *
from tkinter import messagebox
root = Tk()
root.title("Virus Scanner Simulation")
root.geometry("500x500")
def Scanner():
    messagebox.showwarning("Alert", "Stop Virus Found")
    messagebox.showwarning("Alert","Want to Delete the Virus?")
    messagebox.showwarning("Alert", "Press DeleteVirus")
btn = Button(text = "Scan for Virus", bg = "red", fg = "white", command = Scanner )
btn.pack()
def DeleteVirus():
    messagebox.showwarning("Alert","Virus Deleted Safely . . .")
btn1 = Button(text = "Delete Virus", bg = "red", fg = "white", command = DeleteVirus)
btn1.pack()
root.mainloop()
