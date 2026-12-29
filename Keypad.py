from tkinter import *
root = Tk()
root.geometry("500x400")
root.title("Number KeyPad")
num = [[1, 2, 3], [4, 5, 6], [7, 8, 9], ["#", 0, "*"]]
for i in range(4):
    root.columnconfigure(i, weight = 1, minsize = 75)
    root.rowconfigure(i, weight = 1, minsize = 30)
    for j in range(0, 3):
        frame = Frame(
            master = root,
            relief = SUNKEN,
            borderwidth = 2
        )
        frame.grid(row = i, column = j)
        lbl = Label(master = frame, text = num[i][j], bg = "#d0efff")
        lbl.pack(padx = 3, pady = 3)
root.mainloop()