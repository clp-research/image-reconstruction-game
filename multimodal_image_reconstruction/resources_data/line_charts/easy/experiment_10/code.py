
def GENERATE():
    import matplotlib.pyplot as plt
    import numpy as np

    months = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
    extent = [13.7, 14.3, 14.5, 13.8, 12.5, 10.3, 8.2, 6.1, 4.4, 6.7, 9.2, 12.1]

    x = np.arange(len(months))

    fig, ax = plt.subplots(figsize=(10, 5.5), facecolor="white")
    ax.set_facecolor("white")

    ax.plot(
        x, extent,
        color="#00796B",
        linewidth=2.5,
        marker="o",
        markersize=6,
        markerfacecolor="#00796B",
        markeredgecolor="#00796B"
    )

    ax.set_title("Arctic Sea-Ice Extent, 2023", fontsize=14, pad=12)
    ax.set_xlabel("Month", fontsize=11)
    ax.set_ylabel("Sea-ice extent (million km²)", fontsize=11)

    ax.set_xticks(x)
    ax.set_xticklabels(months)

    ax.set_ylim(2, 15)
    ax.set_yticks(np.arange(2, 16, 2))

    ax.grid(True, which="major", axis="both", linestyle="--", linewidth=0.8, color="#D0D0D0")

    for spine in ax.spines.values():
        spine.set_color("black")
        spine.set_linewidth(0.8)

    # Label September minimum point
    sep_idx = months.index("Sep")
    sep_val = extent[sep_idx]
    ax.annotate(
        f"{sep_val:.1f}",
        xy=(sep_idx, sep_val),
        xytext=(sep_idx + 0.35, sep_val + 0.6),
        textcoords="data",
        fontsize=10,
        color="black",
        arrowprops=dict(arrowstyle="-", color="black", linewidth=0.8)
    )

    fig.tight_layout()
    return fig
