from tkinter import *
import math
# ---------------- WINDOW ----------------
root = Tk()
root.title("Scientific Calculator")
root.geometry("650x700")
root.configure(bg="black")
root.resizable(True, True)
# ---------------- DISPLAY ----------------
display = Entry(
    root,
    font=("Arial", 28),
    bd=10,
    relief=RIDGE,
    justify="right",
    bg="white"
)
display.grid(row=0, column=0, columnspan=6,
             padx=10, pady=10, sticky="nsew")
# ---------------- FUNCTIONS ----------------
def click(value):
    display.insert(END, str(value))

def clear():
    display.delete(0, END)

def backspace():
    current = display.get()
    display.delete(0, END)
    display.insert(0, current[:-1])

def calculate():
    try:
        result = eval(display.get())
        display.delete(0, END)
        display.insert(0, result)
    except:
        display.delete(0, END)
        display.insert(0, "Error")

def get_number():
    return float(display.get())
# ---------- POWER FUNCTIONS ----------
def square():
    try:
        num = get_number()
        display.delete(0, END)
        display.insert(0, num ** 2)
    except:
        display.delete(0, END)
        display.insert(0, "Error")
def cube():
    try:
        num = get_number()
        display.delete(0, END)
        display.insert(0, num ** 3)
    except:
        display.delete(0, END)
        display.insert(0, "Error")
# ---------- ROOT ----------
def square_root():
    try:
        num = get_number()
        if num < 0:
            raise ValueError

        display.delete(0, END)
        display.insert(0, math.sqrt(num))

    except:
        display.delete(0, END)
        display.insert(0, "Error")
# ---------- LOG ------------------------------
def logarithm():
    try:
        num = get_number()
        if num <= 0:
            raise ValueError
        display.delete(0, END)
        display.insert(0, math.log10(num))
    except:
        display.delete(0, END)
        display.insert(0, "Error")
def natural_log():
    try:
        num = get_number()
        if num <= 0:
            raise ValueError
        display.delete(0, END)
        display.insert(0, math.log(num))
    except:
        display.delete(0, END)
        display.insert(0, "Error")
# ---------- FACTORIAL ----------
def factorial():
    try:
        num = display.get().strip()
        if "." in num:
            value = float(num)

            if not value.is_integer():
                raise ValueError

            value = int(value)
        else:
            value = int(num)

        if value < 0:
            raise ValueError

        result = math.factorial(value)

        display.delete(0, END)
        display.insert(0, result)

    except:
        display.delete(0, END)
        display.insert(0, "Error")
# ---------- TRIGONOMETRY -----------------------
def sine():
    try:
        num = get_number()
        result = math.sin(math.radians(num))

        display.delete(0, END)
        display.insert(0, result)
    except:
        display.delete(0, END)
        display.insert(0, "Error")
def cosine():
    try:
        num = get_number()
        result = math.cos(math.radians(num))

        display.delete(0, END)
        display.insert(0, result)
    except:
        display.delete(0, END)
        display.insert(0, "Error")
def tangent():
    try:
        num = get_number()
        result = math.tan(math.radians(num))

        display.delete(0, END)
        display.insert(0, result)
    except:
        display.delete(0, END)
        display.insert(0, "Error")
# ---------- SEC -----------------------
def sec():
    try:
        num = get_number()
        cos_val = math.cos(math.radians(num))
        if abs(cos_val) < 1e-10:
            raise ValueError
        result = 1 / cos_val
        display.delete(0, END)
        display.insert(0, result)
    except:
        display.delete(0, END)
        display.insert(0, "Error")
# ---------- COSEC --------------------
def cosec():
    try:
        num = get_number()
        sin_val = math.sin(math.radians(num))
        if abs(sin_val) < 1e-10:
            raise ValueError
        result = 1 / sin_val
        display.delete(0, END)
        display.insert(0, result)
    except:
        display.delete(0, END)
        display.insert(0, "Error")
# ---------- COT ----------
def cot():
    try:
        num = get_number()
        tan_val = math.tan(math.radians(num))
        if abs(tan_val) < 1e-10:
            raise ValueError
        result = 1 / tan_val
        display.delete(0, END)
        display.insert(0, result)
    except:
        display.delete(0, END)
        display.insert(0, "Error")
# ---------------- BUTTON STYLES ----------------
num_style = {
    "bg": "skyblue",
    "fg": "black",
    "font": ("Arial", 13, "bold")
}
op_style = {
    "bg": "orange",
    "fg": "white",
    "font": ("Arial", 13, "bold")
}
fun_style = {
    "bg": "purple",
    "fg": "white",
    "font": ("Arial", 12, "bold")
}
# ---------------- ROW 1 -------------------------------------------------------------------------------
Button(root, text="sin", command=sine, **fun_style).grid(row=1, column=0, sticky="nsew")
Button(root, text="cos", command=cosine, **fun_style).grid(row=1, column=1, sticky="nsew")
Button(root, text="tan", command=tangent, **fun_style).grid(row=1, column=2, sticky="nsew")
Button(root, text="sec", command=sec, **fun_style).grid(row=1, column=3, sticky="nsew")
Button(root, text="cosec", command=cosec, **fun_style).grid(row=1, column=4, sticky="nsew")
Button(root, text="cot", command=cot, **fun_style).grid(row=1, column=5, sticky="nsew")
# ---------------- ROW 2 -------------------------------------------------------------------------------
Button(root, text="x²", command=square, **fun_style).grid(row=2, column=0, sticky="nsew")
Button(root, text="x³", command=cube, **fun_style).grid(row=2, column=1, sticky="nsew")
Button(root, text="√", command=square_root, **fun_style).grid(row=2, column=2, sticky="nsew")
Button(root, text="log", command=logarithm, **fun_style).grid(row=2, column=3, sticky="nsew")
Button(root, text="ln", command=natural_log, **fun_style).grid(row=2, column=4, sticky="nsew")
Button(root, text="n!", command=factorial, **fun_style).grid(row=2, column=5, sticky="nsew")
# ---------------- ROW 3 -------------------------------------------------------------------------------
Button(root, text="7", command=lambda: click("7"), **num_style).grid(row=3, column=0, sticky="nsew")
Button(root, text="8", command=lambda: click("8"), **num_style).grid(row=3, column=1, sticky="nsew")
Button(root, text="9", command=lambda: click("9"), **num_style).grid(row=3, column=2, sticky="nsew")
Button(root, text="/", command=lambda: click("/"), **op_style).grid(row=3, column=3, sticky="nsew")
Button(root, text="π", command=lambda: click(math.pi), **fun_style).grid(row=3, column=4, sticky="nsew")
Button(root, text="C", command=clear, bg="red", fg="white").grid(row=3, column=5, sticky="nsew")
# ---------------- ROW 4 --------------------------------------------------------------------------------
Button(root, text="4", command=lambda: click("4"), **num_style).grid(row=4, column=0, sticky="nsew")
Button(root, text="5", command=lambda: click("5"), **num_style).grid(row=4, column=1, sticky="nsew")
Button(root, text="6", command=lambda: click("6"), **num_style).grid(row=4, column=2, sticky="nsew")
Button(root, text="*", command=lambda: click("*"), **op_style).grid(row=4, column=3, sticky="nsew")
Button(root, text="(", command=lambda: click("("), **op_style).grid(row=4, column=4, sticky="nsew")
Button(root, text=")", command=lambda: click(")"), **op_style).grid(row=4, column=5, sticky="nsew")
# ---------------- ROW 5 ------------------------------------------------------------------------------
Button(root, text="1", command=lambda: click("1"), **num_style).grid(row=5, column=0, sticky="nsew")
Button(root, text="2", command=lambda: click("2"), **num_style).grid(row=5, column=1, sticky="nsew")
Button(root, text="3", command=lambda: click("3"), **num_style).grid(row=5, column=2, sticky="nsew")
Button(root, text="-", command=lambda: click("-"), **op_style).grid(row=5, column=3, sticky="nsew")
Button(root, text="%", command=lambda: click("%"), **op_style).grid(row=5, column=4, sticky="nsew")
Button(root, text="⌫", command=backspace, bg="gray", fg="white").grid(row=5, column=5, sticky="nsew")
# ---------------- ROW 6 -------------------------------------------------------------------------------
Button(root, text="0", command=lambda: click("0"), **num_style).grid(row=6, column=0, sticky="nsew")
Button(root, text=".", command=lambda: click("."), **num_style).grid(row=6, column=1, sticky="nsew")
Button(root, text="+", command=lambda: click("+"), **op_style).grid(row=6, column=2, sticky="nsew")
Button(
    root,
    text="=",
    command=calculate,
    bg="green",
    fg="white",
    font=("Arial", 16, "bold")
).grid(row=6, column=3, columnspan=3, sticky="nsew")
# ---------------- GRID CONFIG -------------------------------------------------------------------------
for i in range(7):
    root.grid_rowconfigure(i, weight=1)

for j in range(6):
    root.grid_columnconfigure(j, weight=1)

root.mainloop()