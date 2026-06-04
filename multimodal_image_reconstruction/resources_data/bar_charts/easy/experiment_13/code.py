
def GENERATE():
    import matplotlib.pyplot as plt
    import numpy as np

    years = [2019, 2020, 2021, 2022, 2023]
    values = [1.9, 0.7, 3.4, 6.8, 3.9]

    fig, ax = plt.subplots(figsize=(9, 5.2), dpi=120)
    fig.patch.set_facecolor("#111827")
    ax.set_facecolor("#0B1220")

    x = np.arange(len(years))
    bars = ax.bar(
        x, values, width=0.65,
        color="#D97706", edgecolor="#111111", linewidth=1.0
    )

    ax.set_ylim(0, 8)
    ax.set_yticks(np.arange(0, 9, 1))

    ax.grid(axis="y", color="#374151", linewidth=0.8, linestyle="-")
    ax.grid(axis="x", visible=False)
    ax.set_axisbelow(True)

    ax.set_title("Canada CPI Inflation Rate (2019–2023)", color="#E5E7EB", pad=12, fontsize=14)
    ax.set_xlabel("Year", color="#E5E7EB", labelpad=10)
    ax.set_ylabel("Inflation rate (%)", color="#E5E7EB", labelpad=10)

    ax.set_xticks(x)
    ax.set_xticklabels([str(y) for y in years], color="#E5E7EB")
    ax.tick_params(axis="y", colors="#E5E7EB")

    for spine in ("top", "right"):
        ax.spines[spine].set_visible(False)
    for spine in ("left", "bottom"):
        ax.spines[spine].set_color("#6B7280")
        ax.spines[spine].set_linewidth(1.0)

    for rect, v in zip(bars, values):
        ax.text(
            rect.get_x() + rect.get_width() / 2,
            rect.get_height() + 0.15,
            f"{v:.1f}",
            ha="center", va="bottom",
            color="#93C5FD", fontsize=10
        )

    return fig
