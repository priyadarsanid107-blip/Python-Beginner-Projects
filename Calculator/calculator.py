
import tkinter as tk

root = tk.Tk()
root.title("simple Calculator")
root.geometry("340x480")
root.resizable(False, False)
root.configure(bg="#FFF0F5")

# Calculator display
display = tk.Entry(
    root,
    font=("Arial", 22),
    bg="#FFE4EC",
    fg="#4A1030",
    justify="right",
    bd=0
)
display.grid(
    row=0, column=0, columnspan=3,
    padx=10, pady=12, ipady=10, sticky="nsew"
)

# Button functions
def button_click(value):
    display.insert(tk.END, value)

def clear():
    display.delete(0, tk.END)

def backspace():
    current = display.get()
    display.delete(0, tk.END)
    display.insert(0, current[:-1])

def calculate():
    expression = display.get()
    try:
        result = eval(expression)
        if isinstance(result, float):
            result = round(result, 10)
            if result.is_integer():
                result = int(result)

        display.delete(0, tk.END)
        display.insert(0, str(result))
    except Exception:
        display.delete(0, tk.END)
        display.insert(0, "Error")

# 18 buttons: 6 rows x 3 columns
buttons = [
    ("7", 1, 0), ("8", 1, 1), ("9", 1, 2),
    ("4", 2, 0), ("5", 2, 1), ("6", 2, 2),
    ("1", 3, 0), ("2", 3, 1), ("3", 3, 2),
    ("C", 4, 0), ("0", 4, 1), ("⌫", 4, 2),
    (".", 5, 0), ("+", 5, 1), ("-", 5, 2),
    ("*", 6, 0), ("/", 6, 1), ("=", 6, 2)
]

for text, row, col in buttons:
    if text == "C":
        command = clear
        color = "#D63384"
    elif text == "⌫":
        command = backspace
        color = "#D63384"
    elif text == "=":
        command = calculate
        color = "#AD1457"
    else:
        command = lambda value=text: button_click(value)
        color = "#F48FB1" if text.isdigit() or text == "." else "#EC407A"

    tk.Button(
        root,
        text=text,
        command=command,
        font=("Arial", 16, "bold"),
        bg=color,
        fg="white" if text in ["C", "⌫", "=", "+", "-", "*", "/"] else "#4A1030",
        activebackground="#F8BBD0",
        activeforeground="#4A1030",
        bd=0,
        cursor="hand2"
    ).grid(
        row=row,
        column=col,
        padx=4,
        pady=4,
        sticky="nsew"
    )

# Equal-sized columns and rows
for col in range(3):
    root.grid_columnconfigure(col, weight=1, uniform="buttons")

for row in range(1, 7):
    root.grid_rowconfigure(row, weight=1, uniform="rows")

root.mainloop()

