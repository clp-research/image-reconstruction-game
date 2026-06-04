
def GENERATE():
    import matplotlib.pyplot as plt
    import numpy as np

    # Data
    months = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
    rainfall = np.array([55, 40, 42, 45, 49, 46, 45, 49, 51, 68, 59, 55], dtype=float)
    mean_val = 50.3
    sd_val = 7.9

    # Figure / Axes
    fig, ax = plt.subplots(figsize=(10, 4), facecolor="#111827")
    ax.set_facecolor("#0B1220")

    x = np.arange(len(months))
    width = 0.38
    offset = 0.20

    # Bars
    bars_clim = ax.bar(
        x - offset, rainfall, width=width,
        color="#60A5FA", edgecolor="none", label="Climatology", zorder=3
    )
    bars_sd = ax.bar(
        x + offset, np.full_like(rainfall, sd_val), width=width,
        facecolor="none", edgecolor="#F59E0B", linewidth=2,
        label="±1 SD band", zorder=4
    )

    # Mean line + label
    ax.axhline(mean_val, color="#A78BFA", linewidth=1.5, zorder=2)
    ax.text(
        0.99, mean_val, "Mean 50.3 mm",
        transform=ax.get_yaxis_transform(),
        ha="right", va="bottom", color="#A78BFA", fontsize=9
    )

    # Value labels on climatology bars
    for b, v in zip(bars_clim, rainfall):
        ax.text(
            b.get_x() + b.get_width()/2, b.get_height() + 1.2,
            f"{int(v)}", ha="center", va="bottom",
            color="#E5E7EB", fontsize=9, zorder=5
        )

    # Axes formatting
    ax.set_xticks(x)
    ax.set_xticklabels(months, color="#E5E7EB", rotation=0)
    ax.set_ylim(0, 80)
    ax.set_yticks(np.arange(0, 81, 10))
    ax.tick_params(axis="y", colors="#E5E7EB")
    ax.tick_params(axis="x", colors="#E5E7EB")
    ax.set_xlabel("Month", color="#E5E7EB")
    ax.set_ylabel("Rainfall (mm)", color="#E5E7EB")

    # Grid
    ax.grid(axis="y", linestyle="--", color="#334155", alpha=0.6, zorder=1)

    # Spines
    for spine in ax.spines.values():
        spine.set_color("#334155")
        spine.set_alpha(0.8)

    # Title
    ax.set_title(
        "London Average Monthly Rainfall (1991–2020 normal)",
        color="#E5E7EB", pad=10
    )

    # Legend
    leg = ax.legend(loc="upper left", frameon=False)
    for t in leg.get_texts():
        t.set_color("#E5E7EB")

    # Stats textbox (top-right)
    stats_text = "Mean = 50.3 mm\nSD = 7.9 mm"
    ax.text(
        0.98, 0.95, stats_text,
        transform=ax.transAxes, ha="right", va="top",
        color="#E5E7EB", fontsize=10,
        bbox=dict(boxstyle="round,pad=0.35", facecolor="#0B1220", edgecolor="#334155", alpha=0.9)
    )

    return fig
