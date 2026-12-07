import tkinter as tk
import random

secret = random.randint(0, 3)
buttons = []

def check(i):
    if i == secret:
        buttons[i].config(text="Поздравляем!\nТы нашёл секрет")
    else:
        buttons[i].config(text="Попробуй еще")

root = tk.Tk()

root.geometry("800x600")

for i in range(4):
    btn = tk.Button(root, text=f"Кнопка {i}", command= lambda i=i: check(i))
    btn.grid(row= i // 2, column = i % 2, padx=50, pady=50)
    
    buttons.append(btn)

root.mainloop()