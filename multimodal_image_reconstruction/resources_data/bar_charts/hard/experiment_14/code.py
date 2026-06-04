
def GENERATE():
    import matplotlib.pyplot as plt
    import numpy as np

    countries = ["Finland", "Norway", "Sweden", "Denmark", "Iceland"]
    roasted = np.array([12.0, 9.9, 8.2, 8.7, 8.9])
    instant = np.array([0.8, 0.6, 0.5, 0.4, 0.7])

    x = np.arange(len(countries))
    width = 0.36

    fig, ax = plt.subplots(figsize=(10, 5.6))

    # Gridlines
    ax.set_axisbelow(True)
    ax.grid(axis="y", linestyle="-", color="#e6e6e6", linewidth=1.0)

    # Bars
    edge = "#1a1a1a"
    roasted_color = "#7a1f3d"
    instant_color = "#4c6a92"

    b1 = ax.bar(
        x - width / 2, roasted, width=width,
        color=roasted_color, alpha=0.8,
        edgecolor=edge, linewidth=0.6,
        hatch="//", label="Roasted coffee"
    )
    # Make hatch white (matplotlib uses edgecolor for hatch color)
    for p in b1:
        p.set_edgecolor("white")
        p.set_linewidth(0.6)
    # Re-apply black outline via an overlaid transparent bar
    ax.bar(
        x - width / 2, roasted, width=width,
        color="none", edgecolor=edge, linewidth=0.6
    )

    b2 = ax.bar(
        x + width / 2, instant, width=width,
        color=instant_color, alpha=1.0,
        edgecolor=edge, linewidth=0.6,
        label="Instant coffee"
    )

    # Value labels
    def add_labels(bars):
        for bar in bars:
            h = bar.get_height()
            ax.text(
                bar.get_x() + bar.get_width() / 2, h + 0.12,
                f"{h:.1f}", ha="center", va="bottom", fontsize=9, color="#1a1a1a"
            )

    add_labels(b1)
    add_labels(b2)

    # Mean lines and SD bands
    roasted_mean, roasted_sd = 9.54, 1.50
    instant_mean, instant_sd = 0.60, 0.14

    xmin, xmax = -0.6, len(countries) - 0.4
    ax.set_xlim(xmin, xmax)

    ax.axhline(roasted_mean, color=roasted_color, linestyle="-.", linewidth=1.4)
    ax.axhline(instant_mean, color=instant_color, linestyle=":", linewidth=1.4)

    ax.axhspan(roasted_mean - roasted_sd, roasted_mean + roasted_sd,
               color=roasted_color, alpha=0.08, zorder=0)
    ax.axhspan(instant_mean - instant_sd, instant_mean + instant_sd,
               color=instant_color, alpha=0.10, zorder=0)

    # Axes, ticks, labels
    ax.set_title("Coffee consumption per capita in Nordic countries (2023)", fontsize=12, pad=10)
    ax.set_ylabel("kg/person/year")
    ax.set_xticks(x)
    ax.set_xticklabels(countries)
    ax.set_ylim(0, 13.5)
    ax.set_yticks(np.arange(0, 13.5 + 1e-9, 1.5))

    # Legend
    ax.legend(loc="upper right", frameon=True, fontsize=9)

    return fig
