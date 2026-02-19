from tkinter import *

def add():
    try:
        result = float(entry1.get()) + float(entry2.get())
        label_result.config(text=str(result))
    except ValueError:
        label_result.config(text="ошибка")

def subtract():
    try:
        result = float(entry1.get()) - float(entry2.get())
        label_result.config(text=str(result))
    except ValueError:
        label_result.config(text="ошибка")

def multiply():
    try:
        result = float(entry1.get()) * float(entry2.get())
        label_result.config(text=str(result))
    except ValueError:
        label_result.config(text="ошибка")

def divide():
    try:
        result = float(entry1.get()) / float(entry2.get())
        label_result.config(text=str(result))
    except (ValueError, ZeroDivisionError):
        label_result.config(text="ошибка")

root = Tk()
root.title("Калькулятор")

entry1 = Entry(width=10)
entry1.grid(row=0, column=0, padx=5, pady=5)

entry2 = Entry(width=10)
entry2.grid(row=0, column=1, padx=5, pady=5)

button_add = Button(text="+", command=add, width=5)
button_add.grid(row=1, column=0, padx=2, pady=2)

button_subtract = Button(text="-", command=subtract, width=5)
button_subtract.grid(row=1, column=1, padx=2, pady=2)

button_multiply = Button(text="*", command=multiply, width=5)
button_multiply.grid(row=2, column=0, padx=2, pady=2)

button_divide = Button(text="/", command=divide, width=5)
button_divide.grid(row=2, column=1, padx=2, pady=2)

label_result = Label(text="", font=("Arial", 14))
label_result.grid(row=3, column=0, columnspan=2, pady=10)

root.mainloop()