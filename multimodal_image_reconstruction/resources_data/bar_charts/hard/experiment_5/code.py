
def GENERATE():
    import numpy as np
    import matplotlib.pyplot as plt

    # Data
    seasons = ["Winter", "Spring", "Summer", "Autumn"]
    delhi = np.array([165, 115, 75, 130])
    beijing = np.array([85, 55, 35, 70])
    london = np.array([22, 16, 12, 18])

    means = {"Delhi": 121.3, "Beijing": 61.3, "London": 17.0}
    sds = {"Delhi": 33.2, "Beijing": 18.9, "London": 3.7}

    # Styling
    colors = {"Delhi": "#7B2CBF", "Beijing": "#2A9D8F", "London": "#E9C46A"}
    edgecolor = "#1F1F1F"

    # Figure (900x520 px)
    fig, ax = plt.subplots(figsize=(9, 5.2), dpi=100, facecolor="white")
    ax.set_facecolor("white")

    # Layout: bar width and group spacing
    bar_w = 0.22
    group_spacing = 0.35
    x = np.arange(len(seasons)) * (3 * bar_w + group_spacing)

    # Bar positions (order: Delhi, Beijing, London)
    pos_delhi = x - bar_w
    pos_beijing = x
    pos_london = x + bar_w

    # Bars
    b1 = ax.bar(pos_delhi, delhi, width=bar_w, color=colors["Delhi"],
                edgecolor=edgecolor, linewidth=0.8, label="Delhi", zorder=3)
    b2 = ax.bar(pos_beijing, beijing, width=bar_w, color=colors["Beijing"],
                edgecolor=edgecolor, linewidth=0.8, label="Beijing", zorder=3)
    b3 = ax.bar(pos_london, london, width=bar_w, color=colors["London"],
                edgecolor=edgecolor, linewidth=0.8, label="London", zorder=3)

    # Error bars (±SD) per city (same SD for each season)
    ax.errorbar(pos_delhi, delhi, yerr=np.full_like(delhi, sds["Delhi"], dtype=float),
                fmt="none", ecolor=colors["Delhi"], elinewidth=1.2, capsize=4,
                alpha=0.55, zorder=4)
    ax.errorbar(pos_beijing, beijing, yerr=np.full_like(beijing, sds["Beijing"], dtype=float),
                fmt="none", ecolor=colors["Beijing"], elinewidth=1.2, capsize=4,
                alpha=0.55, zorder=4)
    ax.errorbar(pos_london, london, yerr=np.full_like(london, sds["London"], dtype=float),
                fmt="none", ecolor=colors["London"], elinewidth=1.2, capsize=4,
                alpha=0.55, zorder=4)

    # Axes, ticks, labels
    ax.set_ylim(0, 180)
    ax.set_yticks(np.arange(0, 181, 20))
    ax.set_ylabel("PM2.5 (µg/m³)")
    ax.set_xlabel("Season")
    ax.set_xticks(x)
    ax.set_xticklabels(seasons)

    # Gridlines
    ax.grid(axis="y", color="#D0D0D0", linestyle="--", linewidth=0.7, alpha=0.7, zorder=0)

    # Title
    ax.set_title("Seasonal PM2.5 Levels (selected cities)", fontsize=12, fontweight="semibold")

    # Legend
    ax.legend(loc="upper left", frameon=False)

    # Value labels
    def add_labels(bars):
        for bar in bars:
            h = bar.get_height()
            ax.text(bar.get_x() + bar.get_width() / 2, h + 3,
                    f"{int(round(h))}", ha="center", va="bottom",
                    fontsize=8, color=edgecolor, zorder=5)

    add_labels(b1)
    add_labels(b2)
    add_labels(b3)

    # Mean reference lines across full plot width
    # Determine full width span
    left = (x[0] - 1.5 * bar_w) - 0.15
    right = (x[-1] + 1.5 * bar_w) + 0.35
    ax.set_xlim(left, right)

    for city in ["Delhi", "Beijing", "London"]:
        y = means[city]
        ax.hlines(y, xmin=left, xmax=right, colors=colors[city],
                  linestyles=":", linewidth=1.2, alpha=0.8, zorder=2)

    # Annotations at right margin
    x_annot = right - 0.02 * (right - left)
    ax.text(x_annot, means["Delhi"], "Delhi mean 121", color=colors["Delhi"],
            ha="right", va="center", fontsize=9)
    ax.text(x_annot, means["Beijing"], "Beijing mean 61", color=colors["Beijing"],
            ha="right", va="center", fontsize=9)
    ax.text(x_annot, means["London"], "London mean 17", color=colors["London"],
            ha="right", va="center", fontsize=9)

    return fig
