from tkinter import *

def show_color(color_name, color_code):
    entry.delete(0, END)
    entry.insert(0, color_code)
    label.config(text=color_name)

root = Tk()
root.title("Цвета радуги")

entry = Entry(width=15, justify=CENTER)
entry.pack(pady=5)

label = Label(width=15, font=("Arial", 10))
label.pack(pady=5)

# Словарь с цветами: название - код
colors = {
    "красный": "#ff0000",
    "оранжевый": "#ff7d00",
    "жёлтый": "#ffffff",
    "зеленый": "#00ff00",
    "голубой": "#007dff",
    "синий": "#0000ff",
    "фиолетовый": "#7d00ff"
}

# Создаем кнопки для каждого цвета
for color_name, color_code in colors.items():
    btn = Button(
        root,
        bg=color_code,
        width=10,
        command=lambda name=color_name, code=color_code: show_color(name, code)
    )
    btn.pack(pady=2)

root.mainloop()