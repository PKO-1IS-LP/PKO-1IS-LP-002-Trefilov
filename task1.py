from tkinter import *

def show_position(position):
    label.config(text=f"Кнопка {position} - {positions[position]}")

root = Tk()
root.title("Task 1")
root.geometry("300x200")


positions = {
    "NW": "в верхнем левом углу",
    "N": "в верхней части по центру",
    "NE": "в верхнем правом углу",
    "W": "слева по центру",
    "CENTER": "в центре",
    "E": "справа по центру",
    "SW": "в нижнем левом углу",
    "S": "в нижней части по центру",
    "SE": "в нижнем правом углу"
}


btn_nw = Button(root, text="NW", command=lambda: show_position("NW"))
btn_nw.grid(row=0, column=0, padx=5, pady=5)

btn_center = Button(root, text="CENTER", command=lambda: show_position("CENTER"))
btn_center.grid(row=1, column=1, padx=5, pady=5)

btn_se = Button(root, text="SE", command=lambda: show_position("SE"))
btn_se.grid(row=2, column=2, padx=5, pady=5)


label = Label(root, text="", font=("Arial", 10))
label.grid(row=3, column=0, columnspan=3, pady=20)

root.mainloop()