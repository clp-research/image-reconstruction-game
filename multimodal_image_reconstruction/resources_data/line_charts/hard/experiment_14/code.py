
def GENERATE():
    import matplotlib.pyplot as plt
    import matplotlib.dates as mdates
    import pandas as pd
    import numpy as np

    # Data
    data = [
        ("2021-01", 0.08), ("2021-02", 0.08), ("2021-03", 0.08), ("2021-04", 0.08),
        ("2021-05", 0.08), ("2021-06", 0.08), ("2021-07", 0.08), ("2021-08", 0.08),
        ("2021-09", 0.08), ("2021-10", 0.08), ("2021-11", 0.08), ("2021-12", 0.08),

        ("2022-01", 0.08), ("2022-02", 0.08), ("2022-03", 0.20), ("2022-04", 0.33),
        ("2022-05", 0.83), ("2022-06", 1.58), ("2022-07", 2.33), ("2022-08", 2.33),
        ("2022-09", 3.08), ("2022-10", 3.83), ("2022-11", 3.83), ("2022-12", 4.33),

        ("2023-01", 4.33), ("2023-02", 4.58), ("2023-03", 4.83), ("2023-04", 5.08),
        ("2023-05", 5.08), ("2023-06", 5.08), ("2023-07", 5.33), ("2023-08", 5.33),
        ("2023-09", 5.33), ("2023-10", 5.33), ("2023-11", 5.33), ("2023-12", 5.33),

        ("2024-01", 5.33), ("2024-02", 5.33), ("2024-03", 5.33), ("2024-04", 5.33),
        ("2024-05", 5.33), ("2024-06", 5.33), ("2024-07", 5.33), ("2024-08", 5.33),
        ("2024-09", 5.33), ("2024-10", 5.33), ("2024-11", 5.33), ("2024-12", 5.33),
    ]

    df = pd.DataFrame(data, columns=["date", "rate"])
    df["date"] = pd.to_datetime(df["date"], format="%Y-%m")

    # Given summary stats
    mean = 3.35
    sd = 2.29
    band_low, band_high = mean - sd, mean + sd  # 1.06 to 5.64

    # Figure
    fig, ax = plt.subplots(figsize=(11, 5.5), dpi=150)
    fig.patch.set_facecolor("white")
    ax.set_facecolor("white")

    # SD band and mean line
    ax.axhspan(band_low, band_high, color="#B0C4DE", alpha=0.25, zorder=0)
    ax.axhline(mean, color="#4D4D4D", linestyle="--", linewidth=1.6, zorder=1)

    # Series
    ax.plot(
        df["date"], df["rate"],
        color="#0F7C8C", linewidth=2.5,
        marker="o", markersize=3,
        markerfacecolor="#D9B44A", markeredgecolor="#0F7C8C", markeredgewidth=0.8,
        zorder=3
    )

    # Title and labels
    ax.set_title("US Effective Federal Funds Rate (Monthly Avg), 2021–2024", fontsize=13, pad=10)
    ax.set_ylabel("Percent", fontsize=11)

    # Axes formatting
    ax.set_ylim(0, 6)
    ax.set_yticks(np.arange(0, 6.1, 1))

    ax.xaxis.set_major_locator(mdates.MonthLocator(interval=3))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y-%m"))
    for lbl in ax.get_xticklabels():
        lbl.set_rotation(45)
        lbl.set_ha("right")

    # Gridlines only on y-axis
    ax.grid(axis="y", color="#D9D9D9", linewidth=0.8)
    ax.grid(axis="x", visible=False)

    # Clean spines
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#B3B3B3")
    ax.spines["bottom"].set_color("#B3B3B3")

    # Annotation near 2023-08
    ann_date = pd.to_datetime("2023-08", format="%Y-%m")
    ax.annotate(
        "5.33%",
        xy=(ann_date, 5.33),
        xytext=(ann_date + pd.DateOffset(months=2), 5.55),
        fontsize=10,
        color="#0F7C8C",
        arrowprops=dict(arrowstyle="-", color="#0F7C8C", linewidth=1.0),
        ha="left", va="bottom"
    )

    fig.tight_layout()
    return fig
