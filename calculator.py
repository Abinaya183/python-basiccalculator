"""Simple GUI Calculator in Python (Tkinter).

Run:  python calculator.py
"""
import ast
import operator as op
import tkinter as tk

# Safe evaluator: only numbers and basic math operators are allowed.
OPS = {
    ast.Add: op.add,
    ast.Sub: op.sub,
    ast.Mult: op.mul,
    ast.Div: op.truediv,
    ast.Mod: op.mod,
    ast.Pow: op.pow,
    ast.USub: op.neg,
    ast.UAdd: op.pos,
}

def safe_eval(expr: str):
    def _eval(node):
        if isinstance(node, ast.Expression):
            return _eval(node.body)
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in OPS:
            return OPS[type(node.op)](_eval(node.left), _eval(node.right))
        if isinstance(node, ast.UnaryOp) and type(node.op) in OPS:
            return OPS[type(node.op)](_eval(node.operand))
        raise ValueError("Invalid expression")

    return _eval(ast.parse(expr, mode="eval"))
class Calculator(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Calculator")
        self.resizable(False, False)
        self.configure(bg="#1e1e1e")

        self.expr = tk.StringVar()
        entry = tk.Entry(
            self, textvariable=self.expr, font=("Arial", 24), justify="right",
            bd=0, bg="#2d2d2d", fg="white", insertbackground="white",
        )
        entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10, ipady=12, sticky="we")
        entry.focus()

        buttons = [
            ["C", "(", ")", "/"],
            ["7", "8", "9", "*"],
            ["4", "5", "6", "-"],
            ["1", "2", "3", "+"],
            ["0", ".", "%", "="],
        ]
        for r, row in enumerate(buttons, start=1):
            for c, label in enumerate(row):
                color = "#ff9500" if label in "/*-+=" else "#3a3a3a"
                tk.Button(
                    self, text=label, font=("Arial", 18), width=4, height=2,
                    bg=color, fg="white", bd=0, activebackground="#555",
                    command=lambda t=label: self.on_press(t),
                ).grid(row=r, column=c, padx=4, pady=4)

        self.bind("<Return>", lambda e: self.on_press("="))
        self.bind("<Escape>", lambda e: self.on_press("C"))

    def on_press(self, key):
        if key == "C":
            self.expr.set("")
        elif key == "=":
            try:
                result = safe_eval(self.expr.get())
                if isinstance(result, float) and result.is_integer():
                    result = int(result)
                self.expr.set(str(result))
            except ZeroDivisionError:
                self.expr.set("Cannot divide by 0")
            except Exception:
                self.expr.set("Error")
        else:
            if self.expr.get() in ("Error", "Cannot divide by 0"):
                self.expr.set("")
            self.expr.set(self.expr.get() + key)
if __name__ == "__main__":
    Calculator().mainloop()