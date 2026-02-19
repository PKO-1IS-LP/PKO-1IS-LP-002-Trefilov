from tkinter import *

root = Tk()
root.title("My First GUI app!")
root.iconbitmap(default="C:/Users/Student14/Desktop/1ИСд/trefilov/icon.ico")
root.geometry("300x250")

label = Label(text="Hello world")
label.pack()
root.mainloop()