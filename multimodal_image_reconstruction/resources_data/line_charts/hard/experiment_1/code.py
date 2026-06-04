
def GENERATE():
    import matplotlib.pyplot as plt
    import numpy as np

    # Data
    quarters = ["Apr 2019", "Oct 2019", "Apr 2020", "Oct 2020", "Apr 2021",
                "Oct 2021", "Apr 2022", "Oct 2022", "Apr 2023", "Jul 2023"]
    values = np.array([1179, 1042, 1126, 1042, 1138, 1277, 1971, 2500, 3280, 2074], dtype=float)

    mean_val = 1663
    sd_val = 812

    x = np.arange(len(quarters))

    # Figure
    fig, ax = plt.subplots(figsize=(10.5, 5.8))

    # ±1 SD band
    ax.fill_between(
        x,
        mean_val - sd_val,
        mean_val + sd_val,
        color="#D1D5DB",
        alpha=0.25,
        label="±1 SD band"
    )

    # Mean reference line
    ax.axhline(
        mean_val,
        color="#6B7280",
        linestyle="--",
        linewidth=1.8,
        label="Mean £1663"
    )

    # Main line with markers
    ax.plot(
        x, values,
        color="#0F766E",
        linewidth=2.5,
        marker="o",
        markersize=6.5,
        markerfacecolor="white",
        markeredgecolor="#0F766E",
        markeredgewidth=1.8,
        label="Price cap"
    )

    # Annotations
    idx_oct_2022 = quarters.index("Oct 2022")
    ax.annotate(
        "Peak £2500",
        xy=(idx_oct_2022, values[idx_oct_2022]),
        xytext=(8, 10),
        textcoords="offset points",
        fontsize=9,
        color="black",
        ha="left",
        va="bottom"
    )

    idx_apr_2023 = quarters.index("Apr 2023")
    ax.annotate(
        "High £3280",
        xy=(idx_apr_2023, values[idx_apr_2023]),
        xytext=(8, 10),
        textcoords="offset points",
        fontsize=9,
        color="black",
        ha="left",
        va="bottom"
    )

    # Titles and labels
    ax.set_title("UK Household Energy Price Cap (Typical Dual Fuel, Ofgem)", fontsize=13, pad=12)
    ax.set_xlabel("Quarter")
    ax.set_ylabel("Price cap (£ per year, typical usage)")

    # Ticks
    ax.set_xticks(x)
    ax.set_xticklabels(quarters, rotation=35, ha="right")

    # Gridlines (y only)
    ax.yaxis.grid(True, color="#E5E7EB", linewidth=1.0)
    ax.xaxis.grid(False)

    # Legend (top-left)
    ax.legend(loc="upper left", frameon=False)

    # Clean spines
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    fig.tight_layout()
    return fig
