import tkinter as tk
from tkinter import ttk, messagebox
import math
import numpy as np
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


# ======================= FUNCTION =========================
def f(x, expr):
    return eval(expr)


def bisection(expr, a, b, tol):
    steps = []
    if f(a, expr) * f(b, expr) >= 0:
        return None, None

    iteration = 0
    while abs(b - a) > tol:
        c = (a + b) / 2
        error = abs(b - a)

        steps.append((iteration, a, b, c, f(c, expr), error))

        if f(a, expr) * f(c, expr) < 0:
            b = c
        else:
            a = c

        iteration += 1

    return (a + b) / 2, steps


def false_position(expr, a, b, tol):
    steps = []
    if f(a, expr) * f(b, expr) >= 0:
        return None, None

    c_old = a
    iteration = 0
    while True:
        c = b - (f(b, expr) * (b - a)) / (f(b, expr) - f(a, expr))
        error = abs(c - c_old)

        steps.append((iteration, a, b, c, f(c, expr), error))

        if error < tol:
            return c, steps

        if f(a, expr) * f(c, expr) < 0:
            b = c
        else:
            a = c

        c_old = c
        iteration += 1


def secant(expr, x0, x1, tol):
    steps = []
    iteration = 0

    while True:
        if f(x1, expr) - f(x0, expr) == 0:
            return None, None

        x2 = x1 - (f(x1, expr) * (x1 - x0)) / (f(x1, expr) - f(x0, expr))
        error = abs(x2 - x1)

        steps.append((iteration, x0, x1, x2, f(x2, expr), error))

        if error < tol:
            return x2, steps

        x0, x1 = x1, x2
        iteration += 1


# ======================= GUI =========================
root = tk.Tk()
root.title("Root of Equation Calculator + Grafik + Iterasi")


def solve():
    for row in table.get_children():
        table.delete(row)

    try:
        expr = entry_func.get()
        a = float(entry_a.get())
        b = float(entry_b.get())
        tol = float(entry_tol.get())
        method = combo.get()

        if method == "Bisection":
            result, steps = bisection(expr, a, b, tol)

        elif method == "False Position":
            result, steps = false_position(expr, a, b, tol)

        elif method == "Secant":
            result, steps = secant(expr, a, b, tol)

        else:
            result = None

        if result is None:
            messagebox.showerror("Error", "Metode gagal. Cek interval atau tebakan awal!")
            return

        entry_result.config(state="normal")
        entry_result.delete(0, tk.END)
        entry_result.insert(0, str(result))
        entry_result.config(state="readonly")

        for s in steps:
            table.insert("", "end", values=(s[0], s[1], s[2], s[3], s[4], s[5]))

        plot_graph(expr, result)

    except Exception as e:
        messagebox.showerror("Error", str(e))


# ======================= GRAPH =========================
def plot_graph(expr, root_value):
    x = np.linspace(-10, 10, 400)
    y = [eval(expr.replace("x", str(val))) for val in x]

    fig.clear()
    ax = fig.add_subplot(111)
    ax.plot(x, y, label="f(x)")
    ax.axhline(0, color="black")
    ax.axvline(0, color="black")
    ax.scatter(root_value, f(root_value, expr), color="red", s=60, label="Root")
    ax.legend()
    ax.set_title("Grafik Fungsi")
    ax.grid()

    canvas.draw()


# ======================= UI =========================
tk.Label(root, text="f(x) = ").grid(row=0, column=0)
entry_func = tk.Entry(root, width=30)
entry_func.grid(row=0, column=1)
entry_func.insert(0, "x**3 - x - 1")

tk.Label(root, text="a / x0").grid(row=1, column=0)
entry_a = tk.Entry(root)
entry_a.grid(row=1, column=1)
entry_a.insert(0, "1")

tk.Label(root, text="b / x1").grid(row=2, column=0)
entry_b = tk.Entry(root)
entry_b.grid(row=2, column=1)
entry_b.insert(0, "2")

tk.Label(root, text="Tolerance").grid(row=3, column=0)
entry_tol = tk.Entry(root)
entry_tol.grid(row=3, column=1)
entry_tol.insert(0, "0.0001")

tk.Label(root, text="Metode").grid(row=4, column=0)
combo = ttk.Combobox(root, values=["Bisection", "False Position", "Secant"])
combo.grid(row=4, column=1)
combo.current(0)

tk.Button(root, text="Solve", command=solve).grid(row=5, column=1)

tk.Label(root, text="Hasil Root:").grid(row=6, column=0)
entry_result = tk.Entry(root, state="readonly")
entry_result.grid(row=6, column=1)


# ======================= TABEL ITERASI =========================
columns = ("Iter", "a/x0", "b/x1", "c/x2", "f(x)", "Error")
table = ttk.Treeview(root, columns=columns, show="headings", height=10)

for col in columns:
    table.heading(col, text=col)

table.grid(row=7, column=0, columnspan=3)

# ======================= GRAPH CANVAS =========================
fig = Figure(figsize=(5, 4), dpi=100)
canvas = FigureCanvasTkAgg(fig, master=root)
canvas.get_tk_widget().grid(row=0, column=3, rowspan=10)

root.mainloop()
