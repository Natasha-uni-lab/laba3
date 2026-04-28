import tkinter as tk
from tkinter import messagebox

def safe_eval(expr: str) -> float:
    """
    Безопасная проверка выражения: разрешаем только цифры, точку, скобки и + - * / и пробелы.
    """
    allowed = set("0123456789.+-*/() ")
    if any(ch not in allowed for ch in expr):
        raise ValueError("Недопустимые символы в выражении")

    # Доп. защита: запрет двойных звездочек и прочих "хитростей"
    if "**" in expr or "//" in expr:
        raise ValueError("Недопустимая операция")

    return eval(expr, {"__builtins__": None}, {})

def on_button_click(value: str):
    entry.insert(tk.END, value)

def clear():
    entry.delete(0, tk.END)

def backspace():
    current = entry.get()
    if current:
        entry.delete(len(current) - 1, tk.END)

def calculate():
    expr = entry.get().strip()
    if not expr:
        messagebox.showerror("Ошибка", "Введите выражение!")
        return

    try:
        result = safe_eval(expr)
        # Красивый вывод без .0 если целое
        if isinstance(result, (int, float)) and float(result).is_integer():
            result = int(result)
        entry.delete(0, tk.END)
        entry.insert(0, str(result))
    except ZeroDivisionError:
        messagebox.showerror("Ошибка", "Деление на 0 невозможно!")
    except Exception:
        messagebox.showerror("Ошибка", "Некорректное выражение!")

def to_binary_variant13():
    """
    Вариант 13: перевод натурального числа в двоичную систему.
    Берём текущее значение из поля. Оно должно быть натуральным числом (1,2,3...).
    """
    text = entry.get().strip()
    if not text:
        messagebox.showerror("Ошибка", "Введите натуральное число!")
        return

    # Разрешаем только цифры (без точек, знаков и т.п.)
    if not text.isdigit():
        messagebox.showerror("Ошибка", "Для BIN нужно натуральное число (только цифры)!")
        return

    n = int(text)
    if n <= 0:
        messagebox.showerror("Ошибка", "Натуральное число должно быть больше 0!")
        return

    binary = bin(n)[2:]  # убираем '0b'
    entry.delete(0, tk.END)
    entry.insert(0, binary)

# --- UI ---
root = tk.Tk()
root.title("Калькулятор (Часть 2) + Вариант 13 BIN")
root.geometry("420x560")
root.resizable(False, False)

entry = tk.Entry(root, font=("Arial", 18), justify="right")
entry.pack(fill="x", padx=10, pady=10, ipady=8)

# Ряды кнопок
buttons = [
    ["7", "8", "9", "/", "⌫"],
    ["4", "5", "6", "*", "("],
    ["1", "2", "3", "-", ")"],
    ["0", ".", "C", "+", "="],
]

frame = tk.Frame(root)
frame.pack(padx=10, pady=10)

for r, row in enumerate(buttons):
    for c, text in enumerate(row):
        if text == "C":
            cmd = clear
        elif text == "=":
            cmd = calculate
        elif text == "⌫":
            cmd = backspace
        else:
            cmd = lambda t=text: on_button_click(t)

        btn = tk.Button(frame, text=text, width=5, height=2, font=("Arial", 14), command=cmd)
        btn.grid(row=r, column=c, padx=5, pady=5)

# Кнопка варианта 13
bin_btn = tk.Button(root, text="BIN (вариант 13: в двоичную)", font=("Arial", 12),
                    height=2, command=to_binary_variant13)
bin_btn.pack(fill="x", padx=10, pady=(5, 10))

# Подсказка
hint = tk.Label(root,
                text="Вводи выражение кнопками.\nДля BIN введи натуральное число и нажми BIN.",
                font=("Arial", 10))
hint.pack(pady=(0, 10))

root.mainloop()