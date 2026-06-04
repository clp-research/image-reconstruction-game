
def GENERATE():
    import matplotlib.pyplot as plt
    import numpy as np
    from matplotlib.ticker import MultipleLocator

    # Data
    countries = ["Latvia", "France", "Germany", "United Kingdom", "United States", "Turkey"]
    y2010 = np.array([14.9, 12.3, 11.8, 9.6, 8.8, 1.6])
    y2020 = np.array([12.7, 10.4, 10.6, 9.8, 8.4, 1.4])

    mean2010, sd2010 = 9.83, 5.19
    mean2020, sd2020 = 8.88, 4.41

    # Layout
    x = np.arange(len(countries))
    bar_w = 0.36
    gap = 0.06
    offset = (bar_w + gap) / 2.0

    # Colors
    c2010_fill, c2010_edge = "#4C78A8", "#2F4B7C"
    c2020_fill, c2020_edge = "#F58518", "#A14A00"
    bg_fig = "#F7F7FA"
    grid_c = "#DADDE6"
    spine_c = "#B8BCC7"
    text_c = "#222222"

    fig, ax = plt.subplots(figsize=(8, 4.5), facecolor=bg_fig)
    ax.set_facecolor("white")

    # SD bands (full width)
    ax.axhspan(mean2010 - sd2010, mean2010 + sd2010, color=c2010_fill, alpha=0.10, zorder=0)
    ax.axhspan(mean2020 - sd2020, mean2020 + sd2020, color=c2020_fill, alpha=0.10, zorder=0)

    # Bars
    b2010 = ax.bar(x - offset, y2010, width=bar_w, color=c2010_fill, edgecolor=c2010_edge, linewidth=1.0, label="2010", zorder=3)
    b2020 = ax.bar(x + offset, y2020, width=bar_w, color=c2020_fill, edgecolor=c2020_edge, linewidth=1.0, label="2020", zorder=3)

    # Mean lines
    ax.axhline(mean2010, color=c2010_edge, linestyle="-.", linewidth=1.5, zorder=2)
    ax.axhline(mean2020, color=c2020_edge, linestyle="--", linewidth=1.5, zorder=2)

    # Value labels
    def add_labels(bars):
        for r in bars:
            h = r.get_height()
            ax.text(
                r.get_x() + r.get_width() / 2,
                h + 0.25,
                f"{h:.1f}",
                ha="center",
                va="bottom",
                fontsize=9,
                color=text_c,
                zorder=4,
            )

    add_labels(b2010)
    add_labels(b2020)

    # Axes, ticks, grid
    ax.set_xticks(x)
    ax.set_xticklabels(countries)
    ax.set_ylabel("Litres of pure alcohol per adult (15+), per year")
    ax.set_ylim(0, 16)
    ax.yaxis.set_major_locator(MultipleLocator(2))

    ax.grid(axis="y", color=grid_c, linewidth=0.8)
    ax.grid(axis="x", visible=False)

    # Spines
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color(spine_c)
    ax.spines["bottom"].set_color(spine_c)

    # Title & legend
    ax.set_title("Alcohol consumption per adult (OECD), 2010 vs 2020", fontsize=12)
    ax.legend(loc="upper right", frameon=False)

    fig.tight_layout()
    return fig
