import tkinter as tk

clicks = 0

def on_click():
    global clicks
    clicks += 1
    if clicks == 7:
        label.config(text="Ты настойчив! Вот тебе сюрприз: ты победил!", bg="red", fg="white")

    if clicks >= 7:
        button.config(text=f"Нажато: {clicks} раз")
        
root = tk.Tk()
root.geometry("800x600")

label = tk.Label(root);
button = tk.Button(root, text="Запустить", command=on_click);

label.pack()
button.pack()

root.mainloop()