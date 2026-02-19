from tkinter import *

from tkinter import ttk
root = Tk()
root.title("my gui app")
root.geometry("250x150")
btn = ttk.Button()
btn.pack()

btn["text"]="Send"

btnText = btn["text"]
print(btnText)

btn.config(text="Send Email")
btnText = btn["text"]
print(btnText)
root.mainloop()