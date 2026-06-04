
def GENERATE():
    import matplotlib.pyplot as plt
    import matplotlib.dates as mdates
    import pandas as pd

    # Data
    data = {
        "Month": [
            "2023-01","2023-02","2023-03","2023-04","2023-05","2023-06",
            "2023-07","2023-08","2023-09","2023-10","2023-11","2023-12",
            "2024-01","2024-02","2024-03","2024-04","2024-05","2024-06",
            "2024-07","2024-08","2024-09","2024-10","2024-11","2024-12"
        ],
        "Price": [
            3.49, 3.55, 3.49, 3.67, 3.72, 3.60,
            3.76, 3.85, 3.88, 3.66, 3.34, 3.14,
            3.16, 3.30, 3.53, 3.69, 3.74, 3.60,
            3.58, 3.76, 3.70, 3.45, 3.31, 3.22
        ]
    }
    df = pd.DataFrame(data)
    df["Month"] = pd.to_datetime(df["Month"], format="%Y-%m")

    # Styling constants
    teal = "#0F8B8D"
    grid = "#E6E6E6"
    band_color = "#B39DDB"
    mean_color = "#2F3E46"

    mean = 3.58
    sd = 0.25
    band_low, band_high = mean - sd, mean + sd  # 3.33 to 3.83

    fig, ax = plt.subplots(figsize=(10.5, 5.8))

    # Gridlines
    ax.grid(True, which="major", axis="both", color=grid, linewidth=1)

    # Shaded mean ± 1 SD band
    ax.axhspan(band_low, band_high, color=band_color, alpha=0.20, zorder=0)

    # Mean line
    ax.axhline(mean, color=mean_color, linestyle="--", linewidth=1.8, zorder=1)

    # Line with markers
    ax.plot(
        df["Month"], df["Price"],
        color=teal, linewidth=2,
        marker="o", markersize=6,
        markerfacecolor="white",
        markeredgecolor=teal, markeredgewidth=1.6,
        zorder=2
    )

    # Axes formatting
    ax.set_ylim(3.00, 4.40)
    ax.set_ylabel("$/gal")
    ax.set_xlabel("Month")

    # Ticks every 2 months
    ax.xaxis.set_major_locator(mdates.MonthLocator(interval=2))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y-%m"))
    for label in ax.get_xticklabels():
        label.set_rotation(45)
        label.set_ha("right")

    # Annotation at 2023-09
    target_date = pd.to_datetime("2023-09", format="%Y-%m")
    target_price = float(df.loc[df["Month"] == target_date, "Price"].iloc[0])
    ax.annotate(
        "Late-summer peak",
        xy=(target_date, target_price),
        xytext=(pd.to_datetime("2023-06", format="%Y-%m"), 4.18),
        arrowprops=dict(arrowstyle="->", color=mean_color, linewidth=1.5),
        color=mean_color,
        fontsize=10,
        ha="left",
        va="center"
    )

    ax.set_title("US Retail Gasoline (All Grades) Price, Jan 2023–Dec 2024")

    fig.tight_layout()
    return fig
