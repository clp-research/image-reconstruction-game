
def GENERATE():
    import matplotlib.pyplot as plt
    import numpy as np
    from matplotlib.patches import Rectangle

    # Data
    categories = ["Oil", "Coal", "Natural gas", "Nuclear", "Renewables"]
    fy2010 = np.array([42.0, 22.0, 18.0, 11.0, 7.0])
    fy2022 = np.array([37.0, 25.0, 22.0, 4.0, 12.0])

    # Style
    c2010 = "#7A1E3A"   # deep maroon
    c2022 = "#2AA6B2"   # muted cyan
    edge = "#1E1E1E"
    bg = "#FBFBF7"
    label_c = "#333333"

    # Layout: bar width 0.36 with 0.10 inter-group gap
    bar_w = 0.36
    gap = 0.10
    group_w = 2 * bar_w + gap
    x = np.arange(len(categories)) * group_w

    fig, ax = plt.subplots(figsize=(9.2, 5.2), facecolor=bg)
    ax.set_facecolor(bg)

    # SD bands (full plot width)
    # FY2010: mean=20.0, SD=12.38 => [7.62, 32.38]
    # FY2022: mean=20.0, SD=11.73 => [8.27, 31.73]
    y0_2010, y1_2010 = 7.62, 32.38
    y0_2022, y1_2022 = 8.27, 31.73

    # Determine full width in data coords
    left_edge = x[0] - (bar_w + gap / 2) - 0.15
    right_edge = x[-1] + (bar_w + gap / 2) + 0.15
    full_w = right_edge - left_edge

    ax.add_patch(Rectangle((left_edge, y0_2010), full_w, y1_2010 - y0_2010,
                           facecolor=c2010, alpha=0.08, edgecolor="none", zorder=0))
    ax.add_patch(Rectangle((left_edge, y0_2022), full_w, y1_2022 - y0_2022,
                           facecolor=c2022, alpha=0.08, edgecolor="none", zorder=0))

    # Bars
    x2010 = x - (bar_w / 2)
    x2022 = x + (bar_w / 2)

    b1 = ax.bar(x2010, fy2010, width=bar_w, color=c2010, edgecolor=edge, linewidth=0.6, label="FY2010", zorder=3)
    b2 = ax.bar(x2022, fy2022, width=bar_w, color=c2022, edgecolor=edge, linewidth=0.6, label="FY2022", zorder=3)

    # Value labels
    for bars in (b1, b2):
        for r in bars:
            h = r.get_height()
            ax.text(r.get_x() + r.get_width() / 2, h + 0.8, f"{h:.1f}",
                    ha="center", va="bottom", fontsize=9, color=label_c, rotation=0, zorder=4)

    # Mean reference lines (both 20.0)
    ax.axhline(20.0, color=c2010, linestyle=":", linewidth=1.2, zorder=2)
    ax.axhline(20.0, color=c2022, linestyle=":", linewidth=1.2, zorder=2)

    # Axes, ticks, labels
    ax.set_title("Japan Energy Mix Shares (FY2010 vs FY2022)", pad=10)
    ax.set_ylabel("Share (%)")
    ax.set_ylim(0, 50)
    ax.set_yticks(np.arange(0, 51, 10))

    ax.set_xticks(x)
    ax.set_xticklabels(categories, rotation=15, ha="right")

    # Vertical gridlines only (x-grid)
    ax.grid(False)
    ax.xaxis.grid(True, color="#E6E6E6", linestyle=(0, (2, 2)), alpha=0.8, linewidth=1.0, zorder=1)

    # Legend top-right, frame off
    ax.legend(loc="upper right", frameon=False)

    # Clean spines slightly
    for spine in ax.spines.values():
        spine.set_color("#2B2B2B")
        spine.set_linewidth(0.8)

    fig.tight_layout()
    return ax
