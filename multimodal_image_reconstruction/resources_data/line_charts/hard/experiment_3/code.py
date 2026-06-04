
def GENERATE():
    import matplotlib.pyplot as plt
    import matplotlib.dates as mdates
    import pandas as pd

    # Data
    dates = pd.date_range("2021-01-01", "2024-12-01", freq="MS")
    prices = [
        # 2021
        119, 120, 125, 127, 129, 130, 131, 134, 136, 139, 141, 145,
        # 2022
        149, 154, 167, 173, 176, 191, 188, 175, 165, 165, 163, 156,
        # 2023
        155, 152, 147, 149, 146, 145, 150, 153, 156, 158, 155, 149,
        # 2024
        146, 145, 147, 149, 151, 152, 151, 149, 147, 146, 144, 142
    ]
    mean_val = 153.0

    # Figure / Axes
    fig, ax = plt.subplots(figsize=(12, 6.2), dpi=140)
    bg = "#0B1320"
    fig.patch.set_facecolor(bg)
    ax.set_facecolor(bg)

    # Gridlines (light, semi-transparent)
    ax.grid(True, which="major", axis="both", color="#2A3A52", alpha=0.30, linewidth=1.0)

    # Main line
    ax.plot(
        dates, prices,
        color="#FFB000", linewidth=2.5,
        marker="o", markersize=3,
        markerfacecolor="#FFB000", markeredgecolor="#FFB000",
        label="Price"
    )

    # Mean line
    ax.axhline(
        mean_val, color="white", linewidth=1.5, linestyle="--", alpha=0.50,
        label="Mean"
    )

    # Axes formatting
    ax.set_ylim(110, 200)
    ax.set_ylabel("pence per litre", color="white")
    ax.set_title("UK Petrol Price (p/l), Jan 2021–Dec 2024", color="white", pad=14, fontsize=14)

    # X-axis ticks: show every 3rd month
    ax.xaxis.set_major_locator(mdates.MonthLocator(interval=3))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
    for lbl in ax.get_xticklabels():
        lbl.set_rotation(0)
        lbl.set_ha("center")
        lbl.set_color("white")

    # Y ticks color
    ax.tick_params(axis="y", colors="white")
    ax.tick_params(axis="x", colors="white")

    # Spines
    for spine in ax.spines.values():
        spine.set_color("#2A3A52")
        spine.set_alpha(0.6)

    # Annotation (top-right)
    ax.text(
        0.985, 0.965, "Mean=153.0, SD=15.8",
        transform=ax.transAxes, ha="right", va="top",
        color="white", alpha=0.85, fontsize=10
    )

    # Legend
    leg = ax.legend(loc="upper left", frameon=True)
    leg.get_frame().set_facecolor(bg)
    leg.get_frame().set_edgecolor("#2A3A52")
    leg.get_frame().set_alpha(0.85)
    for t in leg.get_texts():
        t.set_color("white")

    fig.tight_layout()
    return fig
