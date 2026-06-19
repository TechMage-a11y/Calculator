import os
import sys
import ctypes
import tkinter as tk
from tkinter import messagebox

dll_name = "core.dll"
current_dir = os.path.dirname(os.path.abspath(__file__))
dll_path = os.path.join(current_dir, dll_name)

if not os.path.exists(dll_path):
    dll_path = os.path.abspath(dll_name)

try:
    calc_core = ctypes.CDLL(dll_path)
    calc_core.calculate_string.argtypes = [ctypes.c_char_p]
    calc_core.calculate_string.restype = ctypes.c_double
except OSError as e:
    messagebox.showerror("Ошибка", f"Не удалось загрузить DLL: {dll_name}\n{e}")
    sys.exit()


class CalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Калькулятор")
        self.root.geometry("350x500")
        self.root.configure(bg="#202020")
        self.root.resizable(False, False)

        self.expression = ""
        self.display_var = tk.StringVar()
        self.create_widgets()

    def create_widgets(self):
        display = tk.Entry(
            self.root, textvariable=self.display_var, font=("Helvetica", 24),
            bg="#2d2d2d", fg="#ffffff", bd=0, justify="right"
        )
        display.pack(expand=True, fill="both", padx=10, pady=10)

        btn_frame = tk.Frame(self.root, bg="#202020")
        btn_frame.pack(expand=True, fill="both")

        buttons = [
            ('sin', 0, 0, '#3a3a3a', 'func'), ('cos', 0, 1, '#3a3a3a', 'func'), ('tan', 0, 2, '#3a3a3a', 'func'), ('^', 0, 3, '#ff9500', 'char'),
            ('√', 1, 0, '#3a3a3a', 'func'), ('C', 1, 1, '#ff3b30', 'clear'), ('', 1, 2, '#3a3a3a', ''), ('', 1, 3, '#3a3a3a', ''),
            ('7', 2, 0, '#4a4a4a', 'char'), ('8', 2, 1, '#4a4a4a', 'char'), ('9', 2, 2, '#4a4a4a', 'char'), ('/', 2, 3, '#ff9500', 'char'),
            ('4', 3, 0, '#4a4a4a', 'char'), ('5', 3, 1, '#4a4a4a', 'char'), ('6', 3, 2, '#4a4a4a', 'char'), ('*', 3, 3, '#ff9500', 'char'),
            ('1', 4, 0, '#4a4a4a', 'char'), ('2', 4, 1, '#4a4a4a', 'char'), ('3', 4, 2, '#4a4a4a', 'char'), ('-', 4, 3, '#ff9500', 'char'),
            ('0', 5, 0, '#4a4a4a', 'char'), ('.', 5, 1, '#4a4a4a', 'char'), ('=', 5, 2, '#28a745', 'equal'), ('+', 5, 3, '#ff9500', 'char')
        ]

        for text, row, col, color, btn_type in buttons:
            if not text: continue
            action = lambda t=text, b=btn_type: self.on_button_click(t, b)
            btn = tk.Button(
                btn_frame, text=text, font=("Helvetica", 14, "bold"), bg=color, fg="white", bd=0, command=action
            )
            btn.grid(row=row, column=col, sticky="nsew", padx=2, pady=2)

        for i in range(6): btn_frame.rowconfigure(i, weight=1)
        for j in range(4): btn_frame.columnconfigure(j, weight=1)

    def on_button_click(self, text, btn_type):
        if btn_type == 'clear':
            self.expression = ""
        elif btn_type == 'equal':
            self.send_to_cpp()
            return
        elif btn_type == 'func':
            self.expression = f"{text}({self.expression})"
        else:
            self.expression += str(text)
            
        self.display_var.set(self.expression)

    def send_to_cpp(self):
        if not self.expression: return
        try:
            result = calc_core.calculate_string(self.expression.encode('utf-8'))
            
            if result == int(result):
                self.expression = str(int(result))
            else:
                self.expression = f"{result:.6f}".rstrip('0').rstrip('.')
        except Exception as e:
            messagebox.showerror("Ошибка", "Ошибка вычислений в C++")
            self.expression = ""
            
        self.display_var.set(self.expression)


if __name__ == "__main__":
    root = tk.Tk()
    app = CalculatorApp(root)
    root.mainloop()
