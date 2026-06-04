
def GENERATE():
    import matplotlib.pyplot as plt
    import numpy as np

    # Data
    quarters = [
        "2019 Q1","2019 Q2","2019 Q3","2019 Q4",
        "2020 Q1","2020 Q2","2020 Q3","2020 Q4",
        "2021 Q1","2021 Q2","2021 Q3","2021 Q4",
        "2022 Q1","2022 Q2","2022 Q3","2022 Q4",
        "2023 Q1","2023 Q2","2023 Q3","2023 Q4",
        "2024 Q1","2024 Q2","2024 Q3","2024 Q4"
    ]
    men = np.array([3.8,3.7,3.8,3.7,4.0,4.8,5.1,5.2,5.1,4.9,4.6,4.4,4.1,3.8,3.7,3.7,3.8,4.0,4.1,4.1,4.2,4.3,4.2,4.1])
    women = np.array([3.4,3.5,3.5,3.4,3.6,4.5,4.8,4.9,4.8,4.6,4.4,4.2,3.9,3.7,3.6,3.6,3.7,3.8,3.9,3.9,4.0,4.1,4.0,3.9])

    # Derived stats (given)
    mean_all = 4.12
    sd_all = 0.49
    band_low, band_high = mean_all - sd_all, mean_all + sd_all

    x = np.arange(len(quarters))

    fig, ax = plt.subplots(figsize=(11.5, 5.8))

    # Mean ± 1 SD band
    ax.axhspan(band_low, band_high, color="#B0BEC5", alpha=0.25, zorder=0)

    # Mean line
    ax.axhline(mean_all, color="#444444", linestyle="--", linewidth=1.6, zorder=1, label="Overall mean")

    # Series
    ax.plot(
        x, men, color="#0B7285", linewidth=2.2, marker="o", markersize=4,
        label="Men", zorder=3
    )
    ax.plot(
        x, women, color="#7B2CBF", linewidth=2.2, marker="s", markersize=4,
        label="Women", zorder=3
    )

    # Axes formatting
    ax.set_title("UK Unemployment Rate by Sex (Quarterly, 2019–2024)", pad=10)
    ax.set_xlabel("Quarter")
    ax.set_ylabel("Unemployment rate (%)")

    ax.set_ylim(2.5, 5.5)
    ax.set_yticks(np.arange(2.5, 5.5 + 0.001, 0.5))

    ax.set_xticks(x)
    ax.set_xticklabels(quarters, rotation=45, ha="right")

    # Gridlines
    ax.grid(axis="y", color="#D0D0D0", linewidth=0.8, alpha=0.8)
    ax.grid(axis="x", visible=False)

    # Legend (top-left)
    ax.legend(loc="upper left", frameon=True)

    # Annotation near right edge
    ax.text(
        x[-1] - 0.2, mean_all + 0.03, "Mean 4.12% (±0.49)",
        ha="right", va="bottom", fontsize=9, color="#444444"
    )

    # Clean spines
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    fig.tight_layout()
    return fig
