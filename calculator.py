import tkinter as tk

# add number button
def press(num):
    display.insert(tk.END, num)

# show what you press on the screen
def press(value):
    display.insert(tk.END, value)

# clear screen
def clear():
    display.delete(0, tk.END)

# run the calculation
def calculate():
    try:
        expression = display.get()

        # convert calculator symbols to python symbols
        expression = (expression.replace("x", "*").replace("÷", "/"))

        result = eval(expression)
        clear()
        display.insert(tk.END, result)

    except:
        clear()
        display.insert(tk.END, "Error")

# create window for calculator
root = tk.Tk()
root.title("Calculator")
root.geometry("300x400")

# top screen of calculator
display = tk.Entry(root, font = ("Arial", 20), justify = "right")
display.pack(fill="x", padx=10, pady=10)

# add all the buttons
buttons = [
    "7", "8", "9", "÷",
    "4", "5", "6", "x",
    "1", "2", "3", "-",
    "0", ".", "=", "+"
]

frame = tk.Frame(root)
frame.pack()

for i, btn in enumerate(buttons):
    if btn == "=":
        action = calculate

    else:
        action = lambda x=btn: press(x)

    tk.Button(frame, text=btn, font=("Arial", 16), width=5, height=2, command=action).grid(row=i//4, column=i%4, padx=5, pady=5)

tk.Button(root, text="Clear", font=("Arial", 16), command=clear).pack(fill="x", padx=10, pady=10)
root.mainloop()