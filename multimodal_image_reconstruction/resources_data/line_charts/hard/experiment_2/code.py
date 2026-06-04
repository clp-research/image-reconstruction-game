
def GENERATE():
    import matplotlib.pyplot as plt
    import numpy as np
    import pandas as pd

    # Data
    cpi_2022 = [5.4, 6.2, 7.0, 9.0, 9.1, 9.4, 10.1, 9.9, 10.1, 11.1, 10.7, 10.5]
    cpi_2023 = [10.1, 10.4, 10.1, 8.7, 8.7, 7.9, 6.8, 6.7, 6.7, 4.6, 3.9, 4.0]
    cpi_2024 = [4.0, 3.4, 3.2, 2.3, 2.0, 2.0, 2.2, 2.5, 2.7, 3.0, 3.3, 3.4]
    values = np.array(cpi_2022 + cpi_2023 + cpi_2024, dtype=float)

    dates = pd.date_range("2022-01-01", "2024-12-01", freq="MS")

    # Stats
    mean = values.mean()
    sd = values.std(ddof=0)

    # Figure (900x480 px)
    dpi = 100
    fig, ax = plt.subplots(figsize=(9, 4.8), dpi=dpi)
    fig.patch.set_facecolor("white")
    ax.set_facecolor("white")

    # Gridlines (y only)
    ax.grid(True, axis="y", color="#E6E6E6", linewidth=0.8)
    ax.grid(False, axis="x")

    # Main line with markers
    ax.plot(
        dates, values,
        color="#00796B", linewidth=2.5,
        marker="o", markersize=6,
        markerfacecolor="#0B2545", markeredgecolor="#0B2545", markeredgewidth=0
    )

    # Reference lines: mean and mean ± 1 SD
    ax.axhline(mean, color="#7A7A7A", linewidth=1.6, linestyle="-", zorder=0)
    ax.axhline(mean + sd, color="#BDBDBD", linewidth=1.2, linestyle="--", zorder=0)
    ax.axhline(mean - sd, color="#BDBDBD", linewidth=1.2, linestyle="--", zorder=0)

    # Axes formatting
    ax.set_ylim(0, 12)
    ax.set_yticks(np.arange(0, 13, 2))
    ax.set_ylabel("Percent")
    ax.set_title("UK CPI Inflation Rate (YoY), Jan 2022–Dec 2024", pad=12)

    # X ticks: Jan of each year and every 6 months
    tick_dates = pd.to_datetime([
        "2022-01-01", "2022-07-01",
        "2023-01-01", "2023-07-01",
        "2024-01-01", "2024-07-01"
    ])
    ax.set_xticks(tick_dates)
    ax.set_xticklabels([d.strftime("%b %Y") for d in tick_dates])

    # Subtle spines
    for spine in ["top", "right"]:
        ax.spines[spine].set_visible(False)
    ax.spines["left"].set_color("#CFCFCF")
    ax.spines["bottom"].set_color("#CFCFCF")

    # Annotations
    # Peak at Oct 2022 (11.1%)
    peak_date = pd.Timestamp("2022-10-01")
    peak_val = 11.1
    ax.annotate(
        "Peak: Oct 2022\n11.1%",
        xy=(peak_date, peak_val),
        xytext=(pd.Timestamp("2022-12-01"), 11.6),
        ha="left", va="center",
        fontsize=10, color="#0B2545",
        arrowprops=dict(arrowstyle="->", color="#0B2545", lw=1.2),
        bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="#0B2545", lw=0.8)
    )

    # Low point at May 2024 (2.0%)
    low_date = pd.Timestamp("2024-05-01")
    low_val = 2.0
    ax.annotate(
        "Low: May 2024\n2.0%",
        xy=(low_date, low_val),
        xytext=(pd.Timestamp("2024-02-01"), 3.2),
        ha="left", va="center",
        fontsize=10, color="#0B2545",
        arrowprops=dict(arrowstyle="->", color="#0B2545", lw=1.2),
        bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="#0B2545", lw=0.8)
    )

    fig.tight_layout()
    return fig
