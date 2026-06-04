
import numpy as np
import matplotlib.pyplot as plt

def GENERATE():
    # Data
    categories = ["Heavy rail\n(subway/metro)", "Light rail", "Commuter rail", "Bus"]
    y2019 = np.array([4.75, 0.44, 0.50, 4.90])
    y2023 = np.array([3.05, 0.28, 0.33, 3.60])

    # Summary stats (population SD)
    mean_2019 = float(np.mean(y2019))
    sd_2019 = float(np.std(y2019, ddof=0))
    mean_2023 = float(np.mean(y2023))
    sd_2023 = float(np.std(y2023, ddof=0))

    # Plot settings
    fig, ax = plt.subplots(figsize=(8.2, 4.6), facecolor="white")
    ax.set_facecolor("white")

    x = np.arange(len(categories))
    bar_w = 0.36
    gap = 0.04
    offset = (bar_w + gap) / 2.0

    c2019 = "#6A5ACD"
    c2023 = "#FF7F50"
    edge = "#222222"

    # Bars
    b2019 = ax.bar(
        x - offset, y2019, width=bar_w,
        color=c2019, alpha=0.85, hatch="//",
        edgecolor=edge, linewidth=0.6, label="2019"
    )
    b2023 = ax.bar(
        x + offset, y2023, width=bar_w,
        color=c2023, alpha=1.0,
        edgecolor=edge, linewidth=0.6, label="2023"
    )

    # Mean lines
    ax.axhline(mean_2019, color=c2019, linestyle="--", linewidth=1.2, label=f"2019 mean ({mean_2019:.2f})")
    ax.axhline(mean_2023, color=c2023, linestyle="-.", linewidth=1.2, label=f"2023 mean ({mean_2023:.2f})")

    # Axes, ticks, grid
    ax.set_ylabel("Average weekday trips (millions)")
    ax.set_ylim(0, 6.0)
    ax.set_yticks(np.arange(0, 6.1, 1.0))
    ax.set_xticks(x)
    ax.set_xticklabels(categories)
    ax.grid(axis="y", linestyle=":", linewidth=0.9, color="#D9D9D9")
    ax.grid(axis="x", visible=False)

    # Title
    ax.set_title("US Public Transit Average Weekday Ridership by Mode: 2019 vs 2023")

    # Value labels
    def add_labels(bars):
        for bar in bars:
            h = bar.get_height()
            ax.text(
                bar.get_x() + bar.get_width() / 2.0, h + 0.08,
                f"{h:.2f}", ha="center", va="bottom",
                fontsize=9, color=edge
            )

    add_labels(b2019)
    add_labels(b2023)

    # Legend bottom-center, 2 columns, no frame
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.14), ncol=2, frameon=False)

    # Subtle spines
    for spine in ax.spines.values():
        spine.set_color(edge)
        spine.set_linewidth(0.6)

    fig.tight_layout()
    return fig
