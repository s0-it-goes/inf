import random
import tkinter as tk


def on_yes():
    btn_yes.place_forget()
    btn_no.place_forget()
    label.config(text="Поздравляем, вы гей, ждём на гей параде!")


def on_no_hover(event):
    root.update_idletasks()
    win_w = root.winfo_width()
    win_h = root.winfo_height()
    btn_w = btn_no.winfo_width()
    btn_h = btn_no.winfo_height()

    max_x = max(10, win_w - btn_w - 10)
    max_y = max(60, win_h - btn_h - 10)

    cursor_x = root.winfo_pointerx() - root.winfo_rootx()
    cursor_y = root.winfo_pointery() - root.winfo_rooty()

    margin = 25

    for _ in range(50):
        new_x = random.randint(10, max_x)
        new_y = random.randint(60, max_y)

        overlaps_cursor = (
            new_x - margin <= cursor_x <= new_x + btn_w + margin
            and new_y - margin <= cursor_y <= new_y + btn_h + margin
        )
        if not overlaps_cursor:
            btn_no.place(x=new_x, y=new_y)
            return

    btn_no.place(x=new_x, y=new_y)


root = tk.Tk()
root.title("Вопрос")
root.geometry("460x260")
root.resizable(False, False)

label = tk.Label(root, text="Ты гей?", font=("Arial", 16), wraplength=420, justify="center")
label.pack(pady=35)

btn_yes = tk.Button(root, text="Да", font=("Arial", 12), width=10, command=on_yes)
btn_yes.place(x=110, y=140)

btn_no = tk.Button(root, text="Нет", font=("Arial", 12), width=10)
btn_no.place(x=250, y=140)
btn_no.bind("<Enter>", on_no_hover)

root.mainloop()