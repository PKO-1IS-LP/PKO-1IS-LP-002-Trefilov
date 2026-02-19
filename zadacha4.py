import tkinter as tk
from tkinter import messagebox
from datetime import datetime
import os
import random
import hashlib


class EpicStudentRegistration:
    def __init__(self, root):
        self.root = root
        self.root.title("✨ Студенческая регистрация ✨")
        self.root.geometry("600x700")

        # Цвета
        self.bg_color = "#2c3e50"
        self.accent_color = "#3498db"
        self.success_color = "#2ecc71"
        self.error_color = "#e74c3c"

        # Настройка окна
        self.root.configure(bg=self.bg_color)
        self.root.overrideredirect(True)

        # Создание интерфейса
        self.create_title_bar()
        self.create_widgets()
        self.center_window()
        self.animate_stars()

    def create_title_bar(self):
        # Верхняя панель
        title_bar = tk.Frame(self.root, bg="#1a2632", height=40)
        title_bar.pack(fill=tk.X, side=tk.TOP)
        title_bar.pack_propagate(False)

        # Логотип
        tk.Label(title_bar, text="🎓", bg="#1a2632", fg="white",
                 font=("Segoe UI Emoji", 16)).pack(side=tk.LEFT, padx=10)

        # Заголовок
        tk.Label(title_bar, text="✨ EPIC STUDENT REGISTRATION ✨",
                 bg="#1a2632", fg="#3498db", font=("Arial", 11, "bold")
                 ).pack(side=tk.LEFT, padx=5)

        # Кнопка закрытия
        tk.Button(title_bar, text="✕", bg="#1a2632", fg="white", bd=0,
                  font=("Arial", 14), activebackground="#e74c3c",
                  command=self.close_app).pack(side=tk.RIGHT, padx=10)

        # Перетаскивание окна
        title_bar.bind("<Button-1>", self.start_move)
        title_bar.bind("<B1-Motion>", self.on_move)

    def create_widgets(self):
        main = tk.Frame(self.root, bg=self.bg_color)
        main.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        # Заголовок со звездами
        header = tk.Frame(main, bg=self.bg_color)
        header.pack(pady=20)

        self.stars = []
        for i in range(3):
            star = tk.Label(header, text="✨", bg=self.bg_color, fg="#f1c40f",
                            font=("Segoe UI Emoji", 24))
            star.pack(side=tk.LEFT, padx=5)
            self.stars.append(star)

        tk.Label(header, text="PREMIUM", bg=self.bg_color, fg="white",
                 font=("Arial", 22, "bold")).pack(side=tk.LEFT, padx=10)

        # Поля ввода
        self.entries = {}
        fields = [("👤 Имя", "name"), ("👥 Фамилия", "surname"),
                  ("📚 Класс", "class"), ("👥 Группа", "group")]

        for label, key in fields:
            frame = tk.Frame(main, bg=self.bg_color)
            frame.pack(pady=10, fill=tk.X)

            tk.Label(frame, text=label, bg=self.bg_color, fg="#bdc3c7",
                     font=("Arial", 10)).pack()

            entry = tk.Entry(frame, bg="#34495e", fg="white", font=("Arial", 11),
                             bd=2, relief=tk.SUNKEN)
            entry.pack(fill=tk.X, pady=5, ipady=5)
            entry.insert(0, f"Введите {label}")

            entry.bind("<FocusIn>", lambda e, e1=entry: e1.delete(0, tk.END))
            entry.bind("<KeyRelease>", self.update_progress)

            self.entries[key] = entry

        # Прогресс бар
        prog_frame = tk.Frame(main, bg=self.bg_color)
        prog_frame.pack(fill=tk.X, pady=20)

        self.prog_text = tk.Label(prog_frame, text="Прогресс: 0%",
                                  bg=self.bg_color, fg="#bdc3c7")
        self.prog_text.pack()

        self.prog_bg = tk.Frame(prog_frame, bg="#34495e", height=5)
        self.prog_bg.pack(fill=tk.X, pady=5)

        self.prog_bar = tk.Frame(self.prog_bg, bg=self.accent_color, height=5)
        self.prog_bar.place(x=0, y=0, width=0, height=5)

        # Кнопки
        btn_frame = tk.Frame(main, bg=self.bg_color)
        btn_frame.pack(pady=20)

        tk.Button(btn_frame, text="💾 Сохранить", bg=self.accent_color,
                  fg="white", font=("Arial", 10, "bold"), bd=0,
                  padx=20, pady=8, command=self.save_data).pack(side=tk.LEFT, padx=5)

        tk.Button(btn_frame, text="🔄 Очистить", bg="#f39c12",
                  fg="white", font=("Arial", 10, "bold"), bd=0,
                  padx=20, pady=8, command=self.clear_all).pack(side=tk.LEFT, padx=5)

        tk.Button(btn_frame, text="🎉 Конфетти", bg="#e74c3c",
                  fg="white", font=("Arial", 10, "bold"), bd=0,
                  padx=20, pady=8, command=self.toggle_confetti).pack(side=tk.LEFT, padx=5)

        # Статус
        self.status = tk.Label(main, text="✨ Система готова ✨",
                               bg=self.bg_color, fg="#bdc3c7",
                               font=("Arial", 9, "italic"))
        self.status.pack(pady=10)

    def animate_stars(self):
        colors = ["#f1c40f", "#e67e22", "#e74c3c", "#9b59b6", "#3498db"]

        def change():
            for star in self.stars:
                star.config(fg=random.choice(colors))
            self.root.after(500, change)

        change()

    def update_progress(self, event=None):
        filled = 0
        for entry in self.entries.values():
            if entry.get() and not entry.get().startswith("Введите"):
                filled += 1

        total = len(self.entries)
        percent = (filled / total) * 100

        width = self.prog_bg.winfo_width()
        self.prog_bar.place(width=int((percent / 100) * width))

        if filled == total:
            self.prog_bar.config(bg=self.success_color)
            self.prog_text.config(text="Прогресс: 100% 🎉")
        else:
            self.prog_bar.config(bg=self.accent_color)
            self.prog_text.config(text=f"Прогресс: {int(percent)}%")

    def save_data(self):
        data = {}
        for key, entry in self.entries.items():
            val = entry.get().strip()
            if not val or val.startswith("Введите"):
                self.notify("❌ Ошибка", f"Заполните {key}", self.error_color)
                return
            data[key] = val

        # Сохраняем в файл
        os.makedirs("students", exist_ok=True)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"students/student_{timestamp}.txt"

        with open(filename, "w", encoding="utf-8") as f:
            f.write("=" * 50 + "\n")
            f.write("СТУДЕНЧЕСКАЯ РЕГИСТРАЦИЯ\n")
            f.write("=" * 50 + "\n")
            f.write(f"Дата: {datetime.now().strftime('%d.%m.%Y %H:%M')}\n")
            f.write("-" * 50 + "\n")
            for k, v in data.items():
                f.write(f"{k.capitalize()}: {v}\n")
            f.write("-" * 50 + "\n")
            f.write("СПАСИБО ЗА РЕГИСТРАЦИЮ!\n")
            f.write("=" * 50)

        self.toggle_confetti()
        self.notify("✅ Успех!", "Данные сохранены!", self.success_color)
        self.status.config(text="🎉 СОХРАНЕНО! 🎉")
        self.clear_all()

    def clear_all(self):
        for key, entry in self.entries.items():
            entry.delete(0, tk.END)
            entry.insert(0, f"Введите {key}")
        self.update_progress()
        self.status.config(text="✨ Поля очищены ✨")

    def toggle_confetti(self):
        self.confetti = []
        for i in range(30):
            x = random.randint(0, 550)
            y = random.randint(0, 600)
            conf = tk.Label(self.root, text=random.choice(["●", "▪", "♦"]),
                            bg=self.bg_color, fg=random.choice(
                    ["#f1c40f", "#e74c3c", "#3498db"]),
                            font=("Arial", random.randint(10, 20)))
            conf.place(x=x, y=y)
            self.confetti.append(conf)
        self.root.after(2000, self.clear_confetti)

    def clear_confetti(self):
        for conf in getattr(self, 'confetti', []):
            try:
                conf.destroy()
            except:
                pass

    def notify(self, title, msg, color):
        notif = tk.Toplevel(self.root)
        notif.overrideredirect(True)
        notif.geometry(f"250x80+{self.root.winfo_x() + 175}+{self.root.winfo_y() + 300}")
        notif.configure(bg=color)

        tk.Label(notif, text=title, bg=color, fg="white",
                 font=("Arial", 11, "bold")).pack(pady=5)
        tk.Label(notif, text=msg, bg=color, fg="white",
                 font=("Arial", 9)).pack()
        notif.after(1500, notif.destroy)

    def start_move(self, event):
        self.x, self.y = event.x, event.y

    def on_move(self, event):
        self.root.geometry(f"+{self.root.winfo_x() + event.x - self.x}+{self.root.winfo_y() + event.y - self.y}")

    def close_app(self):
        if messagebox.askyesno("Выход", "Точно выйти?"):
            self.root.destroy()

    def center_window(self):
        self.root.update_idletasks()
        x = (self.root.winfo_screenwidth() - 600) // 2
        y = (self.root.winfo_screenheight() - 700) // 2
        self.root.geometry(f"600x700+{x}+{y}")


if __name__ == "__main__":
    root = tk.Tk()
    app = EpicStudentRegistration(root)
    root.mainloop()