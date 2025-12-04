import tkinter as tk
import math

def calculate():
    text_output.delete('1.0', tk.END)

    try:
        n = int(entry_n.get())
        a = float(entry_a.get())
        b = float(entry_b.get())
    except ValueError:
        text_output.insert(tk.END, "Error: Please enter numbers only.\n")
        return

    if n < 2:
        text_output.insert(tk.END, "Error: N must be 2 or more.\n")
        return

    step = (b - a) / (n - 1)

    header = f"{'Value (X)':<15} | {'Square (X^2)':<15} | {'Root (Sqrt)':<15}\n"
    text_output.insert(tk.END, header)
    text_output.insert(tk.END, "-" * 55 + "\n")

    for i in range(n):
        val = a + (i * step)
        square_val = val * val

        if val >= 0:
            root_val = math.sqrt(val)
        else:
            root_val = 0.0

        row = f"{val:<15.2f} | {square_val:<15.2f} | {root_val:<15.2f}\n"
        text_output.insert(tk.END, row)

BG_COLOR = "#f0f8ff"
BTN_COLOR = "#e1f5fe"
TEXT_FONT = ("Arial", 11)
HEADER_FONT = ("Arial", 12, "bold")

root = tk.Tk()
root.title("Math Generator")
root.geometry("500x550")
root.configure(bg=BG_COLOR)

lbl_title = tk.Label(root, text="Number Generator", font=("Arial", 16, "bold"), bg=BG_COLOR, fg="#333")
lbl_title.pack(pady=15)

input_frame = tk.Frame(root, bg=BG_COLOR)
input_frame.pack(pady=5)

tk.Label(input_frame, text="Count (N):", font=TEXT_FONT, bg=BG_COLOR).grid(row=0, column=0, padx=10, pady=5, sticky="e")
entry_n = tk.Entry(input_frame, font=TEXT_FONT, width=10)
entry_n.grid(row=0, column=1, padx=10, pady=5)

tk.Label(input_frame, text="Start (A):", font=TEXT_FONT, bg=BG_COLOR).grid(row=1, column=0, padx=10, pady=5, sticky="e")
entry_a = tk.Entry(input_frame, font=TEXT_FONT, width=10)
entry_a.grid(row=1, column=1, padx=10, pady=5)

tk.Label(input_frame, text="End (B):", font=TEXT_FONT, bg=BG_COLOR).grid(row=2, column=0, padx=10, pady=5, sticky="e")
entry_b = tk.Entry(input_frame, font=TEXT_FONT, width=10)
entry_b.grid(row=2, column=1, padx=10, pady=5)

btn_calc = tk.Button(root, text="Calculate Result", font=HEADER_FONT, bg=BTN_COLOR, command=calculate, cursor="hand2")
btn_calc.pack(pady=15, ipadx=10, ipady=5)

text_output = tk.Text(root, width=55, height=15, font=("Consolas", 10))
text_output.pack(padx=20, pady=10)

root.mainloop()