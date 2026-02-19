import tkinter as tk
from tkinter import messagebox


def submit():
    username = entry_username.get()
    password = entry_password.get()

    if username and password:
        result_label.config(text="Выполнен вход")
    else:
        messagebox.showwarning("Предупреждение", "Заполните все поля")


def clear():
    entry_username.delete(0, tk.END)
    entry_password.delete(0, tk.END)
    result_label.config(text="")


def close():
    root.destroy()


root = tk.Tk()
root.title("Авторизация")
root.geometry("300x250")
root.resizable(False, False)

# Заголовок
title_label = tk.Label(root, text="Вход в систему", font=("Arial", 16, "bold"))
title_label.pack(pady=20)

# Рамка для полей ввода
frame_inputs = tk.Frame(root)
frame_inputs.pack(pady=10)

# Имя пользователя
label_username = tk.Label(frame_inputs, text="Username:", font=("Arial", 10))
label_username.grid(row=0, column=0, padx=5, pady=5, sticky="w")

entry_username = tk.Entry(frame_inputs, width=20, font=("Arial", 10))
entry_username.grid(row=0, column=1, padx=5, pady=5)

# Пароль
label_password = tk.Label(frame_inputs, text="Password:", font=("Arial", 10))
label_password.grid(row=1, column=0, padx=5, pady=5, sticky="w")

entry_password = tk.Entry(frame_inputs, width=20, font=("Arial", 10), show="*")
entry_password.grid(row=1, column=1, padx=5, pady=5)

# Рамка для кнопок
frame_buttons = tk.Frame(root)
frame_buttons.pack(pady=20)

btn_submit = tk.Button(frame_buttons, text="Submit", command=submit, width=8, bg="green", fg="white")
btn_submit.grid(row=0, column=0, padx=5)

btn_clear = tk.Button(frame_buttons, text="Clear", command=clear, width=8, bg="orange", fg="white")
btn_clear.grid(row=0, column=1, padx=5)

btn_close = tk.Button(frame_buttons, text="Close", command=close, width=8, bg="red", fg="white")
btn_close.grid(row=0, column=2, padx=5)

# Метка для результата
result_label = tk.Label(root, text="", font=("Arial", 12, "bold"), fg="green")
result_label.pack(pady=10)

root.mainloop()