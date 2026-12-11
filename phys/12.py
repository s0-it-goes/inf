
"""
Задача 12. Идеальный колебательный контур (R = 0).
Строит графики напряжения на конденсаторе u(t) и силы тока i(t)
в пределах трёх периодов.

Время релаксации не определено (tau -> бесконечность).
"""

from fractions import Fraction

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import FuncFormatter

# ---------- Дано ----------
W_MAX = 2.3e-3   # максимальная энергия, Дж
I_M = 0.8        # амплитуда силы тока, А
U_M = 120.0      # амплитуда напряжения, В
T = 0.3e-3       # период, с (0,3 мс)
N_PERIODS = 3    # количество периодов

# ---------- Расчёт ----------
L = 2 * W_MAX / I_M**2
C = 2 * W_MAX / U_M**2

nu = 1 / T                  # частота, Гц
w0 = 2 * np.pi / T          # циклическая частота, рад/с

t = np.linspace(0, N_PERIODS * T, 500)
u = U_M * np.cos(w0 * t)
i = I_M * np.cos(w0 * t + np.pi / 2)

t_ms = t * 1e3
T_ms = T * 1e3


def comma(x, _pos=None):
    return f"{x:g}".replace(".", ",")


def period_label(k):
    f = Fraction(k, 4)
    if f == 0:
        frac = "0"
    elif f.denominator == 1:
        frac = "T" if f.numerator == 1 else f"{f.numerator}T"
    else:
        num = "" if f.numerator == 1 else str(f.numerator)
        frac = f"{num}T/{f.denominator}"

    ms = f"{k * T_ms / 4:.2f}".replace(".", ",")
    return f"{frac}\n{ms}"


tick_pos = [k * T_ms / 4 for k in range(4 * N_PERIODS + 1)]
tick_lab = [period_label(k) for k in range(4 * N_PERIODS + 1)]

fig, (ax_u, ax_i) = plt.subplots(2, 1, figsize=(11, 8.5))

plots = [
    (ax_u, u, U_M, "U", "В", 1, "#1f77b4",
     r"Напряжение на конденсаторе: $u(t) = U_m\cos\omega_0 t$"),
    (ax_i, i, I_M, "I", "А", 3, "#d62728",
     r"Сила тока в контуре: $I(t) = I_m\cos(\omega_0 t + \pi/2)$"),
]

hover = []

for ax, y, amp, name, unit, prec, color, title in plots:
    ax.plot(t_ms, y, color=color, linewidth=2)
    ax.axhline(0, color="black", linewidth=0.8)
    ax.axhline(amp, color="gray", linestyle="--", linewidth=0.8)
    ax.axhline(-amp, color="gray", linestyle="--", linewidth=0.8)

    t_pts = np.array(tick_pos)
    ax.plot(t_pts, np.interp(t_pts, t_ms, y),
            "o", color=color, markersize=4)

    ax.set_xlim(0, N_PERIODS * T_ms * 1.02)
    ax.set_ylim(-1.2 * amp, 1.2 * amp)
    ax.set_xticks(tick_pos)
    ax.set_xticklabels(tick_lab, fontsize=8)
    ax.yaxis.set_major_formatter(FuncFormatter(comma))
    ax.set_xlabel("t, мс")
    ax.set_ylabel(f"{name}, {unit}")
    ax.set_title(title)
    ax.grid(True, alpha=0.3)

    dot, = ax.plot([], [], "o", markersize=8,
                   markerfacecolor="white",
                   markeredgecolor=color,
                   markeredgewidth=2, zorder=5)

    ann = ax.annotate(
        "", xy=(0, 0), xytext=(12, 12),
        textcoords="offset points",
        fontsize=9, zorder=6,
        bbox=dict(boxstyle="round,pad=0.4",
                  fc="white", ec=color, alpha=0.95),
    )

    dot.set_visible(False)
    ann.set_visible(False)
    hover.append((ax, y, amp, name, unit, prec, dot, ann))

info = (
    f"L = {L * 1e3:.2f} мГн,  C = {C * 1e6:.3f} мкФ,  "
    f"ω₀ = {w0 / 1e4:.2f}·10⁴ рад/с,  "
    f"ν = {nu / 1e3:.2f} кГц,  T = {T_ms:.3f} мс"
).replace(".", ",")

fig.suptitle(
    "Задача 12. Свободные колебания в идеальном контуре\n" + info,
    fontsize=11
)

fig.tight_layout()
fig.savefig("task12_lc_graphs.png", dpi=150)


def on_move(event):
    changed = False

    for ax, y, amp, name, unit, prec, dot, ann in hover:
        if event.inaxes is ax and event.xdata is not None:
            k = int(np.clip(
                np.searchsorted(t_ms, event.xdata),
                0, len(t_ms) - 1
            ))

            x0, y0 = t_ms[k], y[k]

            dot.set_data([x0], [y0])
            ann.xy = (x0, y0)

            text = (
                f"t = {x0:.4f} мс  ({x0 / T_ms:.2f} T)\n"
                f"{name} = {y0:.{prec}f} {unit}"
            )

            ann.set_text(text.replace(".", ","))

            dx = -150 if x0 > 0.75 * N_PERIODS * T_ms else 12
            dy = -45 if y0 > 0.5 * amp else 12
            ann.set_position((dx, dy))

            dot.set_visible(True)
            ann.set_visible(True)
            changed = True

        elif ann.get_visible():
            dot.set_visible(False)
            ann.set_visible(False)
            changed = True

    if changed:
        fig.canvas.draw_idle()


fig.canvas.mpl_connect("motion_notify_event", on_move)
plt.show()
