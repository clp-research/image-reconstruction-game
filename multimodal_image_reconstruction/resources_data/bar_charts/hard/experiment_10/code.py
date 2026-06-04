
def GENERATE():
    import matplotlib.pyplot as plt
    import numpy as np

    # Data
    categories = ["Crude oil", "Oil products", "LNG", "Coal", "Containers"]
    y2019 = np.array([104.0, 55.0, 46.0, 25.0, 15.3])
    y2023 = np.array([101.0, 53.0, 40.0, 9.0, 13.4])

    mean_2019, sd_2019 = 49.1, 32.4
    mean_2023, sd_2023 = 43.4, 34.8

    # Layout parameters
    bar_w = 0.36
    group_spacing = 0.22
    x = np.arange(len(categories)) * (2 * bar_w + group_spacing)

    # Colors/styles
    c2019 = "#3F51B5"
    c2023 = "#8D8B8A"
    edge = "#2B2B2B"
    txtc = "#1F1F1F"
    gridc = "#E6E6E6"

    fig, ax = plt.subplots(figsize=(10.5, 5.8), facecolor="white")
    ax.set_facecolor("white")

    # SD bands (full width)
    xmin = x[0] - (bar_w + group_spacing / 2) - 0.25
    xmax = x[-1] + (bar_w + group_spacing / 2) + 0.25
    ax.fill_between([xmin, xmax], mean_2019 - sd_2019, mean_2019 + sd_2019,
                    color=c2019, alpha=0.08, zorder=0)
    ax.fill_between([xmin, xmax], mean_2023 - sd_2023, mean_2023 + sd_2023,
                    color=c2023, alpha=0.08, zorder=0)

    # Bars
    b2019 = ax.bar(x - bar_w/2, y2019, width=bar_w, color=c2019,
                   edgecolor=edge, linewidth=0.6, hatch="//", label="2019", zorder=3)
    b2023 = ax.bar(x + bar_w/2, y2023, width=bar_w, color=c2023,
                   edgecolor=edge, linewidth=0.6, label="2023", zorder=3)

    # Mean reference lines
    ax.hlines(mean_2019, xmin, xmax, colors=c2019, linestyles="--", linewidth=1.2, zorder=2)
    ax.hlines(mean_2023, xmin, xmax, colors=c2023, linestyles="-.", linewidth=1.2, zorder=2)

    # Value labels
    def add_labels(bars):
        for r in bars:
            h = r.get_height()
            ax.text(r.get_x() + r.get_width()/2, h + 1.2, f"{h:.1f}",
                    ha="center", va="bottom", fontsize=9, color=txtc, zorder=4)

    add_labels(b2019)
    add_labels(b2023)

    # Axes, ticks, grid
    ax.set_title("Port of Rotterdam cargo throughput by type (2019 vs 2023)", pad=12)
    ax.set_ylabel("Million tonnes (Mt)")
    ax.set_xticks(x)
    ax.set_xticklabels(categories, rotation=15, ha="right")
    ax.set_ylim(0, 120)
    ax.set_yticks(np.arange(0, 121, 20))
    ax.grid(axis="y", color=gridc, linewidth=0.8)
    ax.set_axisbelow(True)

    # Legend
    ax.legend(loc="upper right", frameon=False)

    # Subtle spine styling
    for s in ax.spines.values():
        s.set_color("#333333")
        s.set_linewidth(0.8)

    fig.tight_layout()
    return ax
