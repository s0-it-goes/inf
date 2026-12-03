import tkinter as tk
import random

r = random.randint(1, 100)

def guess(user_input: str):
    try:
        if int(user_input) == r:
            label.config(text="Ты угадал!")
        elif int(user_input) > r:
            label.config(text="Меньше!")
        elif int(user_input) < r:
            label.config(text="Больше!")
    except ValueError:
        label.config(text="Введено не число")

root = tk.Tk()
root.title("Угадай число")
root.geometry("480x360")

entry = tk.Entry(root)
label = tk.Label(root, text="Угадай число", font=("Arial", 16, "bold"))
button = tk.Button(root, text="Угадать", command=lambda: guess(entry.get()))

entry.bind("<Return>", lambda event: guess(entry.get()))

label.pack()
entry.pack()
button.pack()

root.mainloop()