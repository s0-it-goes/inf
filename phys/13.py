
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator

# ---------- Дано ----------
M = 0.1              # масса груза, кг
A0 = 5.0             # начальная амплитуда, см
BETA = 0.01          # коэффициент затухания, 1/с
T = 1.0              # период колебаний, с
N_RELAX = 2           # количество времен релаксации

# ---------- Расчёт ----------
w0 = 2 * np.pi / T            # циклическая частота, рад/с
tau = 1 / BETA                # время релаксации, с

t_max = N_RELAX * tau         # время построения графика

t = np.linspace(0, t_max, 10000)

# Уравнение затухающих колебаний
x = A0 * np.exp(-BETA * t) * np.cos(w0 * t + np.pi / 6)

# Огибающие амплитуды
A = A0 * np.exp(-BETA * t)

# ---------- Построение графика ----------
fig, ax = plt.subplots(figsize=(13, 6))

# Основной график
ax.plot(
    t, x,
    color="#1565C0",
    linewidth=0.9,
    label=r"$x(t)=5e^{-0.01t}\cos(2\pi t+\pi/6)$"
)

# Огибающие амплитуды
ax.plot(
    t, A,
    color="#E67E22",
    linestyle="--",
    linewidth=1.3,
    label=r"$A(t)=5e^{-0.01t}$"
)

ax.plot(
    t, -A,
    color="#2E8B57",
    linestyle="--",
    linewidth=1.3,
    label=r"$-A(t)=-5e^{-0.01t}$"
)

# Нулевая линия
ax.axhline(0, color="black", linewidth=0.8)

# Границы времен релаксации
ax.axvline(
    tau, color="gray", linestyle=":",
    linewidth=1.2, label=r"$\tau=100$ с"
)

ax.axvline(
    2 * tau, color="black", linestyle=":",
    linewidth=1.2, label=r"$2\tau=200$ с"
)

# ---------- Оформление осей ----------
ax.set_xlim(0, t_max)
ax.set_ylim(-A0 * 1.15, A0 * 1.15)

# Подписи осей с единицами измерения
ax.set_xlabel("Время t, с", fontsize=12)
ax.set_ylabel("Смещение x, см", fontsize=12)

ax.set_title(
    "Задача 13. Затухающие колебания пружинного маятника\n"
    r"$m=0.1$ кг, $\beta=0.01$ с$^{-1}$, "
    r"$T=1$ с, $\tau=100$ с",
    fontsize=13
)

# Деления координатной сетки
ax.xaxis.set_major_locator(MultipleLocator(25))
ax.yaxis.set_major_locator(MultipleLocator(1))

ax.grid(True, which="major", alpha=0.3)
ax.minorticks_on()
ax.grid(True, which="minor", alpha=0.12)

ax.legend(loc="upper right", fontsize=9)

# ---------- Информация о колебаниях ----------
info = (
    f"Время релаксации: τ = {tau:.0f} с\n"
    f"Период: T = {T:.1f} с\n"
    f"Количество периодов: {int(t_max / T)}\n"
    f"Амплитуда через 2τ: {A0 * np.exp(-2):.3f} см"
)

ax.text(
    0.98, 0.04, info,
    transform=ax.transAxes,
    ha="right",
    va="bottom",
    fontsize=10,
    verticalalignment="top",
    bbox=dict(
        boxstyle="round",
        facecolor="white",
        edgecolor="gray",
        alpha=0.9
    )
)

# ---------- Интерактивная подсказка ----------
dot, = ax.plot(
    [], [], "o",
    markersize=7,
    markerfacecolor="white",
    markeredgecolor="#1565C0",
    markeredgewidth=2,
    zorder=5
)

ann = ax.annotate(
    "",
    xy=(0, 0),
    xytext=(12, 12),
    textcoords="offset points",
    fontsize=9,
    bbox=dict(
        boxstyle="round,pad=0.4",
        fc="white",
        ec="#1565C0",
        alpha=0.95
    )
)

dot.set_visible(False)
ann.set_visible(False)


def on_move(event):
    if event.inaxes == ax and event.xdata is not None:

        # Находим ближайшую точку графика
        k = np.searchsorted(t, event.xdata)
        k = np.clip(k, 0, len(t) - 1)

        t0 = t[k]
        x0 = x[k]
        amplitude = A[k]

        dot.set_data([t0], [x0])
        ann.xy = (t0, x0)

        text = (
            f"t = {t0:.3f} с\n"
            f"x = {x0:.3f} см\n"
            f"A = {amplitude:.3f} см\n"
            f"Период № {int(t0 // T) + 1}"
        )

        ann.set_text(text.replace(".", ","))

        # Перемещаем подсказку, чтобы она не выходила за границы
        dx = -110 if t0 > 0.75 * t_max else 12
        dy = -65 if x0 > 0.5 * A0 else 12

        ann.set_position((dx, dy))

        dot.set_visible(True)
        ann.set_visible(True)

    else:
        dot.set_visible(False)
        ann.set_visible(False)

    fig.canvas.draw_idle()


fig.canvas.mpl_connect("motion_notify_event", on_move)

# ---------- Сохранение и отображение ----------
plt.tight_layout()
plt.savefig("task13_damped_oscillations.png", dpi=180)
plt.show()
