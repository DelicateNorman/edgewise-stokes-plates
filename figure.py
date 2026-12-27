"""Illustration only: edgewise plate and excess support versus the best ellipse."""

from pathlib import Path
import numpy as np
import matplotlib as mpl

mpl.use("Agg")
import matplotlib.pyplot as plt

navy, pine, amber = "#162F4C", "#056457", "#ab4c17"
mpl.rcParams.update(
    {
        "font.size": 10,
        "text.color": navy,
        "axes.labelcolor": navy,
        "xtick.color": navy,
        "ytick.color": navy,
    }
)
fig, (left, right) = plt.subplots(
    1,
    2,
    figsize=(9.4, 3.55),
    layout="constrained",
    gridspec_kw={"width_ratios": [1.14, 1]},
)
t = np.linspace(0, 2 * np.pi, 1601)
h = np.ones_like(t)
p = np.zeros_like(t)
for j, a in [(2, 0.29), (4, -1 / 60), (6, 0.002)]:
    h += a * np.cos(j * t)
    p -= j * a * np.sin(j * t)
h /= np.sqrt(261509 / 300000)
p /= np.sqrt(261509 / 300000)
x = h * np.cos(t) - p * np.sin(t)
y = h * np.sin(t) + p * np.cos(t)
q = 0.2964592351471272
a = np.sqrt((1 + q) / (1 - q))
b = 1 / a
e = np.hypot(a * np.cos(t), b * np.sin(t))
left.set_aspect("equal")
left.fill(x, y, color="#e1f3ec")
left.plot(x, y, color=pine, lw=2.5, label="Trial plate")
left.plot(
    a * np.cos(t),
    b * np.sin(t),
    color=amber,
    lw=1.4,
    ls=(0, (4, 3)),
    label="Best ellipse",
)
left.annotate(
    "", (0.63, 0), (-0.63, 0), arrowprops=dict(arrowstyle="->", color=navy, lw=2)
)
left.text(0, 0.1, "Translation", ha="center", weight="bold")
left.axis("off")
left.legend(loc="upper center", bbox_to_anchor=(0.5, 0.02), ncol=2, frameon=False)
left.set_title("A    Equal area outlines", loc="left", weight="bold", color=navy)
right.set_title("B    Difference in support", loc="left", weight="bold", color=navy)
diff = 1000 * (h - e)
right.axhline(0, color=navy, lw=0.8)
right.plot(np.degrees(t), diff, color=pine, lw=2)
right.fill_between(np.degrees(t), diff, 0, where=diff >= 0, color=pine, alpha=0.12)
right.fill_between(np.degrees(t), diff, 0, where=diff < 0, color=amber, alpha=0.12)
right.set(
    xticks=[0, 15, 30, 45, 60, 75, 90],
    xlim=(0, 90),
    ylim=(-6, 10),
    xlabel="Outward normal angle (degrees)",
    ylabel="1000 × (trial − ellipse)",
)
right.grid(axis="y", color=navy, alpha=0.1)
right.spines[["top", "right"]].set_visible(False)
right.spines[["bottom", "left"]].set_color("#9bacb6")
fig.savefig(Path(__file__).with_name("outlines.png"), dpi=170)
