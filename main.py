import tkinter as tk
from tkinter import ttk, messagebox
import math


class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.root.geometry("500x700")
        self.root.resizable(False, False)
        self.root.configure(bg="#1e1e1e")

        self.expression = ""

        # Display Frame
        display_frame = tk.Frame(root, bg="#1e1e1e")
        display_frame.pack(pady=20)

        self.display = tk.Entry(
            display_frame,
            font=("Arial", 24),
            bd=10,
            relief=tk.FLAT,
            justify="right",
            bg="#2d2d2d",
            fg="white",
            insertbackground="white",
        )
        self.display.pack(ipady=20, ipadx=8, fill="both")

        # Buttons Frame
        buttons_frame = tk.Frame(root, bg="#1e1e1e")
        buttons_frame.pack()

        buttons = [
            ["C", "⌫", "(", ")"],
            ["7", "8", "9", "/"],
            ["4", "5", "6", "*"],
            ["1", "2", "3", "-"],
            ["0", ".", "=", "+"],
        ]

        for row_index, row in enumerate(buttons):
            for col_index, button_text in enumerate(row):
                button = tk.Button(
                    buttons_frame,
                    text=button_text,
                    font=("Arial", 16, "bold"),
                    width=8,
                    height=3,
                    bd=0,
                    bg="#3a3a3a",
                    fg="white",
                    activebackground="#5a5a5a",
                    activeforeground="white",
                    command=lambda txt=button_text: self.on_button_click(txt),
                )

                button.grid(row=row_index, column=col_index, padx=5, pady=5)

    def on_button_click(self, char):
        try:
            if char == "C":
                self.expression = ""
                self.update_display()

            elif char == "⌫":
                self.expression = self.expression[:-1]
                self.update_display()

            elif char == "=":
                result = self.calculate_result()
                self.expression = str(result)
                self.update_display()

            else:
                self.expression += str(char)
                self.update_display()

        except Exception:
            messagebox.showerror("Error", "Invalid Input")

    def update_display(self):
        self.display.delete(0, tk.END)
        self.display.insert(tk.END, self.expression)

    def calculate_result(self):
        return eval(self.expression)


# Main App
if __name__ == "__main__":
    root = tk.Tk()
    app = Calculator(root)
    root.mainloop()
