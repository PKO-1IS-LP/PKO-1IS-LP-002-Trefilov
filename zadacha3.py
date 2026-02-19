import tkinter as tk
from tkinter import messagebox
import re


def analyze_data():
    # Получаем данные из поля ввода
    data = entry.get().strip()

    if not data:
        messagebox.showwarning("Предупреждение", "Введите данные через запятую")
        return

    # Разбиваем строку по запятой и удаляем лишние пробелы
    items = [item.strip() for item in data.split(',') if item.strip()]

    # Подсчитываем элементы, содержащие цифры от 0 до 9
    count_with_digits = 0
    items_with_digits = []

    for item in items:
        # Проверяем, есть ли хотя бы одна цифра в элементе
        if re.search(r'\d', item):
            count_with_digits += 1
            items_with_digits.append(item)

    # Обновляем метки с результатами
    result_count.config(text=f"Количество элементов с цифрами: {count_with_digits}")

    if items_with_digits:
        result_list.config(text="Элементы с цифрами:\n" + "\n".join(items_with_digits))
    else:
        result_list.config(text="Элементы с цифрами не найдены")


def clear_data():
    entry.delete(0, tk.END)
    result_count.config(text="Количество элементов с цифрами: 0")
    result_list.config(text="")


root = tk.Tk()
root.title("Анализ данных")
root.geometry("450x400")
root.resizable(False, False)

# Устанавливаем цвет фона
root.configure(bg="#f0f0f0")

# Заголовок
title_label = tk.Label(
    root,
    text="Анализ введенных данных",
    font=("Arial", 16, "bold"),
    bg="#f0f0f0",
    fg="#333333"
)
title_label.pack(pady=20)

# Инструкция
instruction_label = tk.Label(
    root,
    text="Введите данные через запятую:",
    font=("Arial", 10),
    bg="#f0f0f0",
    fg="#666666"
)
instruction_label.pack(pady=5)

# Поле для ввода с рамкой
frame_input = tk.Frame(root, bg="#f0f0f0")
frame_input.pack(pady=10)

entry = tk.Entry(
    frame_input,
    width=40,
    font=("Arial", 11),
    bd=2,
    relief=tk.GROOVE,
    justify=tk.CENTER
)
entry.pack(side=tk.LEFT, padx=5)
entry.focus_set()

# Кнопка очистки рядом с полем ввода
btn_clear = tk.Button(
    frame_input,
    text="✕",
    command=clear_data,
    bg="#ff6b6b",
    fg="white",
    font=("Arial", 10, "bold"),
    bd=1,
    relief=tk.RAISED,
    cursor="hand2"
)
btn_clear.pack(side=tk.LEFT)

# Кнопка анализа
btn_analyze = tk.Button(
    root,
    text="Проанализировать",
    command=analyze_data,
    bg="#4CAF50",
    fg="white",
    font=("Arial", 11, "bold"),
    bd=2,
    relief=tk.RAISED,
    cursor="hand2",
    width=20
)
btn_analyze.pack(pady=15)

# Рамка для результатов
frame_results = tk.Frame(root, bg="white", bd=2, relief=tk.GROOVE)
frame_results.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)

# Заголовок результатов
results_title = tk.Label(
    frame_results,
    text="Результаты анализа:",
    font=("Arial", 11, "bold"),
    bg="white",
    fg="#333333"
)
results_title.pack(pady=5, anchor="w", padx=10)

# Метка для количества элементов с цифрами
result_count = tk.Label(
    frame_results,
    text="Количество элементов с цифрами: 0",
    font=("Arial", 10),
    bg="white",
    fg="#4CAF50",
    anchor="w"
)
result_count.pack(pady=2, anchor="w", padx=10)

# Метка для списка элементов с цифрами
result_list = tk.Label(
    frame_results,
    text="",
    font=("Arial", 9),
    bg="white",
    fg="#666666",
    justify=tk.LEFT,
    anchor="nw"
)
result_list.pack(pady=5, anchor="w", padx=10, fill=tk.BOTH, expand=True)

# Нижняя панель с информацией
info_label = tk.Label(
    root,
    text="Программа подсчитывает элементы, содержащие цифры от 0 до 9",
    font=("Arial", 8, "italic"),
    bg="#f0f0f0",
    fg="#999999"
)
info_label.pack(side=tk.BOTTOM, pady=5)

root.mainloop()