
def GENERATE():
    import matplotlib.pyplot as plt
    import numpy as np

    # Data
    categories = ["USA (avg)", "UK", "Germany", "Japan", "India (Delhi)"]
    off_peak = np.array([0.16, 0.28, 0.36, 0.23, 0.09])
    peak = np.array([0.26, 0.40, 0.50, 0.33, 0.16])

    # Styling
    bg = "#FBFBF8"
    off_color = "#6B8E23"   # muted olive
    peak_color = "#B22222"  # brick red
    charcoal = "#333333"
    gridc = "#CFCFCF"

    # Layout parameters
    bar_w = 0.36
    group_gap = 0.10
    x = np.arange(len(categories)) * (2 * bar_w + group_gap)
    x_off = x - bar_w / 2
    x_peak = x + bar_w / 2

    fig, ax = plt.subplots(figsize=(11, 5.8), facecolor=bg)
    ax.set_facecolor(bg)

    # SD bands and mean lines
    off_mean, off_sd = 0.22, 0.10
    peak_mean, peak_sd = 0.33, 0.13

    ax.axhspan(off_mean - off_sd, off_mean + off_sd, color=off_color, alpha=0.12, zorder=0)
    ax.axhspan(peak_mean - peak_sd, peak_mean + peak_sd, color=peak_color, alpha=0.10, zorder=0)

    ax.axhline(off_mean, color=charcoal, linewidth=1.0, linestyle="-", zorder=1)
    ax.axhline(peak_mean, color=charcoal, linewidth=1.0, linestyle="--", zorder=1)

    # Bars
    b1 = ax.bar(x_off, off_peak, width=bar_w, color=off_color, alpha=0.85, label="Off-peak", zorder=3)
    b2 = ax.bar(x_peak, peak, width=bar_w, color=peak_color, alpha=0.85, label="Peak", zorder=3)

    # Value labels
    def add_labels(bars):
        for bar in bars:
            h = bar.get_height()
            ax.text(
                bar.get_x() + bar.get_width() / 2,
                h + 0.01,
                f"{h:.2f}",
                ha="center",
                va="bottom",
                fontsize=9,
                color=charcoal,
                zorder=4
            )

    add_labels(b1)
    add_labels(b2)

    # Axes, ticks, grid
    ax.set_title("Residential Electricity Price (typical 2023), selected markets", fontsize=13, pad=12, color=charcoal)
    ax.set_ylabel("Price (USD per kWh)", color=charcoal)

    ax.set_xticks(x)
    ax.set_xticklabels(categories, rotation=15, ha="right", color=charcoal)

    ax.set_ylim(0, 0.55)
    yticks = np.arange(0, 0.55 + 1e-9, 0.05)
    ax.set_yticks(yticks)
    ax.tick_params(axis="y", colors=charcoal)

    ax.grid(axis="y", which="major", linestyle=":", linewidth=1.0, color=gridc, zorder=0)
    ax.grid(axis="x", which="major", visible=False)

    # Spines
    for spine in ["top", "right"]:
        ax.spines[spine].set_visible(False)
    for spine in ["left", "bottom"]:
        ax.spines[spine].set_color("#B0B0B0")
        ax.spines[spine].set_linewidth(0.8)

    # Legend
    ax.legend(loc="upper right", frameon=False)

    fig.tight_layout()
    return fig
