import tkinter as tk
import random

def show_message():
    msg = ["Ты сегодня сделаешь что-то крутое!", "Сегодня — хороший день для чая.", "Твоя следующая оценка — 5!"]
    label.config(text=random.choice(msg))

root = tk.Tk()
root.title("Справочный центр")
root.geometry("640x480")

label = tk.Label(
    root,
    text="",
    fg="green",
    font=("Arial", 12)
)

button = tk.Button(root, text="Скажи мне что-нибудь", command=show_message)

label.pack()
button.place(relx=0.5, rely=0.5, anchor="center")

root.mainloop()