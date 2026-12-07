import tkinter as tk

def switch_color(color: str):
    root.configure(bg=color)

root = tk.Tk()
root.title("Светофор")
root.geometry("480x360")

green   = tk.Button(root, text="Зелёный", command=lambda: switch_color('green'))
yellow  = tk.Button(root, text="Желтый", command=lambda: switch_color('yellow'))
red     = tk.Button(root, text="Красный", command=lambda: switch_color('red'))

green.grid(row=1, column=0)
yellow.grid(row=2, column=0)
red.grid(row=3, column=0)

for btn in (green, yellow, red):
    btn.grid_configure(padx=200)
    btn.configure(bg='orange', fg="white")

root.mainloop()