
def GENERATE():
    import matplotlib.pyplot as plt
    import numpy as np

    months = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
    x = np.arange(len(months))
    y = np.array([13.8, 14.5, 14.8, 14.2, 12.7, 10.4, 7.5, 5.6, 4.2, 6.6, 9.8, 12.6])

    fig, ax = plt.subplots(figsize=(10, 5.5), dpi=120)
    fig.patch.set_facecolor("white")
    ax.set_facecolor("white")

    ax.plot(
        x, y,
        color="#1B9E77",
        linewidth=3,
        marker="o",
        markersize=4,
        markerfacecolor="#444444",
        markeredgecolor="#444444"
    )

    ax.set_title("Arctic Sea Ice Extent (Monthly Average)", fontsize=14, pad=12)
    ax.set_xlabel("Months")
    ax.set_ylabel("Sea ice extent (million km²)")

    ax.set_xticks(x)
    ax.set_xticklabels(months)

    ax.set_ylim(3, 15)
    ax.set_yticks(np.arange(3, 16, 1))

    ax.grid(True, which="major", axis="both", color="#E6E6E6", linewidth=1)
    for spine in ax.spines.values():
        spine.set_color("#DDDDDD")

    fig.tight_layout()
    return fig
