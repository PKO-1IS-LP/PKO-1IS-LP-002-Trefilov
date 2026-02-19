from tkinter import *
from tkinter import messagebox


def login():
    username = entry_username.get()
    password = entry_password.get()

    if username == "admin" and password == "12345":
        messagebox.showinfo("Успех", "Авторизация пройдена успешно!")
    else:
        messagebox.showerror("Ошибка", "Неверное имя пользователя или пароль")


root = Tk()
root.title("Авторизация")
root.geometry("250x150")

# Заголовок
title_label = Label(root, text="Вход в систему", font=("Arial", 14))
title_label.pack(pady=10)

# Имя пользователя
frame_username = Frame(root)
frame_username.pack(pady=5)
label_username = Label(frame_username, text="Логин:", width=10)
label_username.pack(side=LEFT)
entry_username = Entry(frame_username, width=15)
entry_username.pack(side=LEFT)

# Пароль
frame_password = Frame(root)
frame_password.pack(pady=5)
label_password = Label(frame_password, text="Пароль:", width=10)
label_password.pack(side=LEFT)
entry_password = Entry(frame_password, width=15, show="*")
entry_password.pack(side=LEFT)

# Кнопка входа
btn_login = Button(root, text="Войти", command=login)
btn_login.pack(pady=10)

root.mainloop()