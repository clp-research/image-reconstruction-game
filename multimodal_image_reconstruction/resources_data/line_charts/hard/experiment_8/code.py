
def GENERATE():
    import matplotlib.pyplot as plt
    import numpy as np

    # Data
    quarters = [
        "2021 Q1","2021 Q2","2021 Q3","2021 Q4",
        "2022 Q1","2022 Q2","2022 Q3","2022 Q4",
        "2023 Q1","2023 Q2","2023 Q3","2023 Q4",
        "2024 Q1","2024 Q2","2024 Q3","2024 Q4"
    ]
    cpi = [1.1, 3.8, 3.0, 3.5, 5.1, 6.1, 7.3, 7.8, 7.0, 6.0, 5.4, 4.1, 3.6, 3.8, 4.0, 4.2]

    mean = 4.52
    sd = 2.29
    band_low, band_high = mean - sd, mean + sd  # 2.23 to 6.81

    x = np.arange(len(quarters))

    # Figure
    fig, ax = plt.subplots(figsize=(11.5, 5.8), dpi=120)
    fig.patch.set_facecolor("white")
    ax.set_facecolor("white")

    # Gridlines
    ax.grid(True, which="major", axis="both", color="#EAEAEA", linewidth=1.0)
    ax.set_axisbelow(True)

    # ±1 SD band
    band = ax.fill_between(
        x, band_low, band_high,
        color="#E6D8B8", alpha=0.35, label="±1 SD", zorder=1
    )

    # Mean line
    mean_line = ax.axhline(
        mean, color="#BDBDBD", linestyle="--", linewidth=1.6, label="Mean", zorder=2
    )

    # CPI line
    cpi_line, = ax.plot(
        x, cpi, color="#00796B", linewidth=2.2, label="CPI YoY", zorder=3
    )

    # Axes formatting
    ax.set_xlim(-0.3, len(quarters) - 0.7)
    ax.set_ylim(0, 9)
    ax.set_yticks(np.arange(0, 10, 1))
    ax.set_ylabel("CPI inflation, year-ended (%)")

    ax.set_xticks(x)
    ax.set_xticklabels(quarters, rotation=45, ha="right")
    ax.set_xlabel("Quarter")

    # Title
    ax.set_title("Australia CPI inflation (year-ended, quarterly)", pad=12)

    # Subtle spines
    for spine in ax.spines.values():
        spine.set_color("#D9D9D9")
        spine.set_linewidth(1.0)

    # Legend (order as requested)
    ax.legend(handles=[cpi_line, mean_line, band], loc="upper left", frameon=False)

    return fig
