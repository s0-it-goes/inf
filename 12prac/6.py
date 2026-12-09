import tkinter as tk

course = {
    "USD": 83.38,
    "EUR": 90.27,
    "GPB": 108.21,
    "JPY": 0.52
}

def convert(RUB):
    try:
        RUB = float(RUB)
        
        usd.config(text=f"USD: {RUB/course['USD']:.2f}$")
        eur.config(text=f"EUR: {RUB/course['EUR']:.2f}€")
        gpb.config(text=f"GPB: {RUB/course['GPB']:.2f}£")
        jpy.config(text=f"JPY: {RUB/course['JPY']:.2f}¥")
        
    except ValueError:
        usd.config(text="USD: 0.00$")
        eur.config(text="EUR: 0.00€")
        gpb.config(text="GPB: 0.00£")
        jpy.config(text="JPY: 0.00¥")

root = tk.Tk()

root.title("Конвертер валют")

entry = tk.Entry(
    root,
    bd=0,
    highlightthickness=2,
    highlightbackground="purple",
    highlightcolor="#aa3cff",
)

label = tk.Label(
    root, 
    text="Введите сумму",
    font=("Arial", 16, "bold"),
)

usd = tk.Label(root, text="USD: 0.00$", fg="green")
eur = tk.Label(root, text="EUR: 0.00€", fg="blue")
gpb = tk.Label(root, text="GPB: 0.00£", fg="darkblue")
jpy = tk.Label(root, text="JPY: 0.00¥", fg="red")

for cur in (usd, eur, gpb, jpy):
    cur.configure(font=("Arial", 14, "bold"))

entry.bind("<KeyRelease>", lambda event: convert(entry.get()))

label.grid(row=0, column=0, pady=(30, 10), padx=50)
entry.grid(row=1, column=0)

usd.grid(row=2, column=0, pady=(10, 0))
eur.grid(row=3, column=0)
gpb.grid(row=4, column=0)
jpy.grid(row=5, column=0, pady=(0, 20))

root.mainloop()