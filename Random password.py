import tkinter as tk
from tkinter import ttk, messagebox
import random
import string
import json
import os
from datetime import datetime

class PasswordGeneratorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Random Password Generator")
        self.root.geometry("600x500")
        
        # Загрузка истории
        self.history = self.load_history()
        
        self.setup_ui()
    
    def setup_ui(self):
        # Основная рамка
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Ползунок длины пароля
        ttk.Label(main_frame, text="Длина пароля:").grid(row=0, column=0, pady=5)
        self.length_var = tk.IntVar(value=12)
        length_scale = ttk.Scale(main_frame, from_=4, to=64,
                                   variable=self.length_var, orient=tk.HORIZONTAL)
        length_scale.grid(row=0, column=1, pady=5, sticky=(tk.W, tk.E))
        self.length_label = ttk.Label(main_frame, text="12")
        self.length_label.grid(row=0, column=2, pady=5)
        
        # Чекбоксы для выбора символов
        ttk.Label(main_frame, text="Типы символов:").grid(row=1, column=0, pady=5)
        
        self.use_letters = tk.BooleanVar(value=True)
        ttk.Checkbutton(main_frame, text="Буквы",
                        variable=self.use_letters).grid(row=1, column=1, pady=5)
        
        self.use_digits = tk.BooleanVar(value=True)
        ttk.Checkbutton(main_frame, text="Цифры",
                        variable=self.use_digits).grid(row=1, column=2, pady=5)
        
        self.use_special = tk.BooleanVar(value=False)
        ttk.Checkbutton(main_frame, text="Спецсимволы",
                        variable=self.use_special).grid(row=1, column=3, pady=5)
        
        # Кнопка генерации
        generate_btn = ttk.Button(main_frame, text="Сгенерировать пароль",
                               command=self.generate_password)
        generate_btn.grid(row=2, column=0, columnspan=4, pady=10)
        
        # Поле вывода пароля
        ttk.Label(main_frame, text="Сгенерированный пароль:").grid(row=3, column=0, pady=5)
        self.password_var = tk.StringVar()
        password_entry = ttk.Entry(main_frame, textvariable=self.password_var,
                           state="readonly", width=40)
        password_entry.grid(row=3, column=1, columnspan=3, pady=5, sticky=(tk.W, tk.E))
        
        # Таблица истории
        ttk.Label(main_frame, text="История паролей:").grid(row=4, column=0, pady=5)
        columns = ("Дата", "Длина", "Типы", "Пароль")
        self.history_tree = ttk.Treeview(main_frame, columns=columns, show="headings", height=8)
        for col in columns:
            self.history_tree.heading(col, text=col)
            self.history_tree.column(col, width=120)
        self.history_tree.grid(row=5, column=0, columnspan=4, pady=5, sticky=(tk.W, tk.E))
        
        # Обновление истории
        self.update_history_table()
        
        # Обработчик изменения ползунка
        length_scale.config(command=self.update_length_display)
    
    def update_length_display(self, value):
        self.length_label.config(text=str(int(float(value))))
    
    def generate_password(self):
        length = self.length_var.get()
        use_letters = self.use_letters.get()
        use_digits = self.use_digits.get()
        use_special = self.use_special.get()
        
        # Проверка корректности ввода
        if length < 4:
            messagebox.showerror("Ошибка", "Минимальная длина пароля — 4 символа")
            return
        if length > 64:
            messagebox.showerror("Ошибка", "Максимальная длина пароля — 64 символа")
            return
        if not (use_letters or use_digits or use_special):
            messagebox.showerror("Ошибка", "Выберите хотя бы один тип символов")
            return
        
        # Формирование набора символов
        chars = ""
        if use_letters:
            chars += string.ascii_letters
        if use_digits:
            chars += string.digits
        if use_special:
            chars += "!@#$%^&*"
        
        # Генерация пароля
        password = ''.join(random.choice(chars) for _ in range(length))
        self.password_var.set(password)
        
        # Сохранение в историю
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        types = []
        if use_letters: types.append("Буквы")
        if use_digits: types.append("Цифры")
        if use_special: types.append("Спец")
        history_entry = {
            "timestamp": timestamp,
            "length": length,
            "types": ", ".join(types),
            "password": password
        }
        self.history.append(history_entry)
        self.save_history()
        self.update_history_table()
    
    def update_history_table(self):
        # Очистка таблицы
        for item in self.history_tree.get_children():
            self.history_tree.delete(item)
        # Заполнение таблицы
        for entry in reversed(self.history[-10:]):  # Последние 10 записей
            self.history_tree.insert("", "end", values=(
                entry["timestamp"],
                entry["length"],
                entry["types"],
                entry["password"]
            ))
    
    def load_history(self):
        try:
            if os.path.exists("history.json"):
                with open("history.json", "r", encoding="utf-8") as f:
                    return json.load(f)
        except:
            pass
        return []
    
    def save_history(self):
        with open("history.json", "w", encoding="utf-8") as f:
            json.dump(self.history, f, ensure_ascii=False, indent=2)

if __name__ == "__main__":
    root = tk.Tk()
    app = PasswordGeneratorApp(root)
    root.mainloop()
