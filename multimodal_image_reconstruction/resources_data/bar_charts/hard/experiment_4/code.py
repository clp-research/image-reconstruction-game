
def GENERATE():
    import matplotlib.pyplot as plt
    import numpy as np
    from matplotlib.ticker import MultipleLocator

    # Data
    countries = ["USA", "India", "Japan", "Brazil", "UK"]
    android = np.array([45.0, 95.0, 31.0, 86.0, 49.0])
    ios = np.array([55.0, 3.0, 68.0, 13.0, 50.0])

    x = np.arange(len(countries))
    width = 0.36

    fig, ax = plt.subplots(figsize=(10, 5))

    # Bars
    bars_android = ax.bar(
        x - width / 2, android, width=width,
        color="#3B82F6", edgecolor="none", label="Android"
    )
    bars_ios = ax.bar(
        x + width / 2, ios, width=width,
        color="#F97316", edgecolor="black", linewidth=0.8, label="iOS"
    )

    # Title and axes
    ax.set_title("Mobile OS market share by country (Jan 2024)")
    ax.set_xticks(x)
    ax.set_xticklabels(countries, rotation=15)
    ax.set_ylim(0, 100)
    ax.yaxis.set_major_locator(MultipleLocator(10))

    # Gridlines (y only)
    ax.grid(axis="y", color="#E5E7EB", alpha=0.7, linewidth=1.0)
    ax.set_axisbelow(True)

    # Mean reference lines
    mean_android = 61.2
    mean_ios = 37.8
    ax.axhline(mean_android, color="#111827", linestyle="--", linewidth=1.2)
    ax.axhline(mean_ios, color="#6B7280", linestyle=":", linewidth=1.2)

    # Data labels
    def add_labels(bars):
        for b in bars:
            h = b.get_height()
            ax.text(
                b.get_x() + b.get_width() / 2, h + 1.2,
                f"{h:.1f}", ha="center", va="bottom", fontsize=9
            )

    add_labels(bars_android)
    add_labels(bars_ios)

    # Annotation (top-right)
    ax.text(
        0.98, 0.98, "Std dev: Android 25.1, iOS 27.3",
        transform=ax.transAxes, ha="right", va="top", fontsize=10
    )

    ax.legend(frameon=False, loc="upper left")

    return fig
