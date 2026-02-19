import tkinter as tk
from tkinter import messagebox
import csv
import os


def calculate_hash():
    password = entry.get()
    if not password:
        messagebox.showwarning("Предупреждение", "Введите пароль")
        return

    # Вычисляем хеш как сумму Unicode кодов символов
    hash_value = sum(ord(char) for char in password)

    # Обновляем метку с результатом
    result_label.config(text=f"Хеш: {hash_value}")

    return password, hash_value


def save_to_csv():
    password = entry.get()
    if not password:
        messagebox.showwarning("Предупреждение", "Введите пароль")
        return

    hash_value = sum(ord(char) for char in password)

    # Сохраняем в CSV файл
    file_exists = os.path.isfile('passwords.csv')

    with open('passwords.csv', 'a', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(['Пароль', 'Хеш-значение'])
        writer.writerow([password, hash_value])

    result_label.config(text=f"Хеш: {hash_value} (сохранено)")
    entry.delete(0, tk.END)
    messagebox.showinfo("Успех", "Данные сохранены в passwords.csv")


def clear_csv():
    if os.path.isfile('passwords.csv'):
        os.remove('passwords.csv')
        result_label.config(text="Файл очищен")
        messagebox.showinfo("Успех", "Все данные удалены")
    else:
        messagebox.showinfo("Информация", "Файл не существует")


def calculate_and_show():
    password, hash_value = calculate_hash()
    if password:
        result_label.config(text=f"Хеш: {hash_value}")


root = tk.Tk()
root.title("Хеширование паролей")
root.geometry("300x250")

# Заголовок
title_label = tk.Label(root, text="Хеширование паролей", font=("Arial", 14))
title_label.pack(pady=10)

# Поле для ввода пароля
frame_entry = tk.Frame(root)
frame_entry.pack(pady=10)

label_password = tk.Label(frame_entry, text="Пароль:", width=10)
label_password.pack(side=tk.LEFT)

entry = tk.Entry(frame_entry, width=15, show="*")
entry.pack(side=tk.LEFT)

# Кнопка Hash
btn_hash = tk.Button(root, text="Hash", command=calculate_and_show, width=15)
btn_hash.pack(pady=5)

# Метка для отображения результата
result_label = tk.Label(root, text="", font=("Arial", 10))
result_label.pack(pady=5)

# Кнопка Сохранить
btn_save = tk.Button(root, text="Сохранить в CSV", command=save_to_csv, width=15)
btn_save.pack(pady=5)

# Кнопка Очистить
btn_clear = tk.Button(root, text="Очистить", command=clear_csv, width=15)
btn_clear.pack(pady=5)

root.mainloop()