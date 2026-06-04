
def GENERATE():
    import matplotlib.pyplot as plt
    import matplotlib.dates as mdates
    import pandas as pd

    # Data
    dates = pd.date_range("2023-01-01", "2024-12-01", freq="MS")
    co2 = [
        419.0, 420.1, 421.2, 422.6, 423.9, 422.4, 421.1, 420.5, 419.9, 419.7, 420.0, 420.6,
        420.8, 421.8, 423.0, 424.4, 425.8, 424.2, 423.0, 422.4, 421.8, 421.6, 422.0, 422.6
    ]

    mean_val = 421.9
    sd = 1.9
    band_low, band_high = mean_val - sd, mean_val + sd  # 420.0–423.8

    # Figure
    fig, ax = plt.subplots(figsize=(10.5, 5.6), facecolor="white")
    ax.set_facecolor("white")

    # SD band
    ax.fill_between(
        dates, band_low, band_high,
        color=(86/255, 180/255, 233/255, 0.18),
        linewidth=0,
        zorder=1
    )

    # Mean line
    ax.axhline(mean_val, color="#444444", linestyle=":", linewidth=1.8, zorder=2)

    # Smooth-ish line (dense interpolation for visual smoothness)
    s = pd.Series(co2, index=dates)
    dense_idx = pd.date_range(dates.min(), dates.max(), freq="D")
    dense_vals = s.reindex(dense_idx).interpolate(method="time")

    ax.plot(
        dense_idx, dense_vals.values,
        color="#2B6CB0", linewidth=2.5,
        zorder=3
    )

    # Markers at monthly points
    ax.plot(
        dates, co2,
        linestyle="None",
        marker="o", markersize=5.2,
        markerfacecolor="#D6B656",
        markeredgecolor="#2B6CB0",
        markeredgewidth=0.8,
        zorder=4
    )

    # Axes formatting
    ax.set_ylim(418, 427)
    ax.set_ylabel("CO₂ (ppm)")
    ax.set_title("Mauna Loa CO₂ (Monthly Mean), 2023–2024", pad=10)

    ax.grid(True, which="major", axis="both", linestyle="--", linewidth=0.8, color="#D0D0D0")
    ax.set_axisbelow(True)

    # X ticks every 2 months, rotated 45°
    ax.xaxis.set_major_locator(mdates.MonthLocator(interval=2))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y-%m"))
    for lbl in ax.get_xticklabels():
        lbl.set_rotation(45)
        lbl.set_ha("right")

    # Slight margins
    ax.margins(x=0.01)

    return fig
