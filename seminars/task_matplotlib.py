import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "font.size": 8,
    "axes.linewidth": 0.75,
    "axes.labelsize": 8,
    "xtick.labelsize": 7,
    "ytick.labelsize": 7,
    "xtick.direction": "out",
    "ytick.direction": "out",
    "xtick.major.size": 3,
    "ytick.major.size": 3,
    "xtick.major.width": 0.75,
    "ytick.major.width": 0.75,
    "legend.frameon": False,
    "figure.dpi": 300,
    "savefig.dpi": 300,
})

time = [0, 2, 4, 6, 8, 10]
expression = [5, 8, 12, 11, 17, 23]

# ширина колонки Nature = 89 мм ≈ 3.5 дюйма
fig, ax = plt.subplots(figsize=(3.5, 2.6))

ax.plot(
    time, expression,
    color="#E64B35", # характерный «Nature red»
    linewidth=1,
    marker="o",
    markersize=4,
    markerfacecolor="#E64B35",
    markeredgecolor="white",
    markeredgewidth=0.6,
    clip_on=False, # чтобы маркер на x=0 был виден полностью
)

ax.set_xlim(0, 10)
ax.set_ylim(0, 25)

# нижняя и левая оси
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.spines["left"].set_linewidth(0.75)
ax.spines["bottom"].set_linewidth(0.75)

ax.set_xlabel("Time (h)")
ax.set_ylabel("Gene expression (a.u.)")

ax.tick_params(which="both", direction="out", width=0.75)

# отступ слева, чтобы точка на x=0 не сливалась с осью
ax.set_xlim(0, 10)
ax.margins(x=0.03)

fig.tight_layout()
#fig.savefig("expression_plot.pdf", bbox_inches="tight")  # вектор для статьи
fig.savefig("expression_plot.png", dpi=600, bbox_inches="tight")  # растровый превью
plt.show()
