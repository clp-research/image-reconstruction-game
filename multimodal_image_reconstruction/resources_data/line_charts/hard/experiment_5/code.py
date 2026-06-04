
def GENERATE():
    import matplotlib.pyplot as plt
    import matplotlib.dates as mdates
    import pandas as pd
    from matplotlib.ticker import FuncFormatter

    # Data
    data = {
        "2020": [2.63, 2.56, 2.34, 1.77, 1.96, 2.18, 2.19, 2.25, 2.18, 2.15, 2.11, 2.19],
        "2021": [2.33, 2.44, 2.83, 2.88, 3.02, 3.14, 3.26, 3.17, 3.18, 3.35, 3.44, 3.35],
        "2022": [3.32, 3.55, 4.24, 4.11, 4.60, 4.92, 4.67, 4.01, 3.83, 3.80, 3.68, 3.26],
        "2023": [3.41, 3.39, 3.51, 3.67, 3.57, 3.58, 3.74, 3.93, 3.86, 3.69, 3.42, 3.11],
        "2024": [3.08, 3.12, 3.43, 3.67, 3.58, 3.62, 3.66, 3.71, 3.52, 3.38, 3.24, 3.13],
    }

    dates = pd.date_range("2020-01-01", "2024-12-01", freq="MS")
    values = []
    for y in ["2020", "2021", "2022", "2023", "2024"]:
        values.extend(data[y])

    s = pd.Series(values, index=dates)

    # Given summary stats (use as specified)
    mean_val = 3.33
    std_val = 0.74

    # Figure (900x450 px)
    fig, ax = plt.subplots(figsize=(9, 4.5), dpi=100)
    fig.patch.set_facecolor("white")
    ax.set_facecolor("white")

    # Std band
    ax.axhspan(mean_val - std_val, mean_val + std_val, color="#E6E6FA", alpha=0.40, zorder=0)

    # Mean line
    ax.axhline(mean_val, color="#7F7F7F", linestyle="--", linewidth=1.6, label="Mean", zorder=1)

    # Main line + markers
    ax.plot(
        s.index,
        s.values,
        color="#1B9E77",
        linewidth=2.5,
        marker="o",
        markersize=3,
        markerfacecolor="#08306B",
        markeredgecolor="#08306B",
        zorder=2,
    )

    # X ticks: quarterly labels like "2020 Q1"
    quarter_starts = pd.date_range("2020-01-01", "2024-10-01", freq="QS-JAN")
    ax.set_xticks(quarter_starts)
    ax.set_xticklabels([f"{d.year} Q{((d.month - 1)//3) + 1}" for d in quarter_starts], rotation=0)

    # Y axis formatting
    ax.set_ylim(1.5, 5.2)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, pos: f"${v:0.2f}"))

    # Labels / title
    ax.set_title("Monthly U.S. Retail Gasoline Price (Regular Grade), Jan 2020–Dec 2024", pad=10)
    ax.set_ylabel("USD per gallon")
    ax.set_xlabel("")

    # Grid
    ax.grid(True, axis="y", color="#D9D9D9", linewidth=0.8)
    ax.grid(False, axis="x")

    # Annotation (top-left inside plot)
    ax.text(
        0.015,
        0.97,
        "Mean = $3.33/gal\nStandard deviation = $0.74/gal",
        transform=ax.transAxes,
        ha="left",
        va="top",
        fontsize=10,
        color="#333333",
        bbox=dict(boxstyle="round,pad=0.3", facecolor="white", edgecolor="#CCCCCC", alpha=0.9),
    )

    # Legend
    ax.legend(loc="upper right", frameon=True, framealpha=0.95, edgecolor="#CCCCCC")

    # Tight layout
    fig.tight_layout()

    return fig
