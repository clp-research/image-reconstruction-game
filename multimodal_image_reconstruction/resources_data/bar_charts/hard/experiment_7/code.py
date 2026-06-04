
import matplotlib.pyplot as plt
import numpy as np

def GENERATE():
    vendors = ["Samsung", "Apple", "Xiaomi", "OPPO", "Transsion"]
    y2023 = np.array([227, 235, 146, 104, 95], dtype=float)
    y2024 = np.array([223, 231, 156, 101, 107], dtype=float)

    mean_2023, sd_2023 = 161.4, 59.9
    mean_2024, sd_2024 = 163.6, 56.2

    c2023 = "#4C78A8"
    c2024 = "#F58518"

    x = np.arange(len(vendors))
    width = 0.36

    fig, ax = plt.subplots(figsize=(10, 5.6))

    b1 = ax.bar(
        x - width/2, y2023, width=width, color=c2023,
        edgecolor="black", linewidth=0.6, label="2023"
    )
    b2 = ax.bar(
        x + width/2, y2024, width=width, color=c2024,
        edgecolor="black", linewidth=0.6, label="2024"
    )

    # Mean lines
    ax.axhline(mean_2023, color=c2023, linestyle="--", linewidth=1.2, alpha=0.8)
    ax.axhline(mean_2024, color=c2024, linestyle="--", linewidth=1.2, alpha=0.8)

    # Mean ± SD whiskers (thin errorbars)
    ax.errorbar(
        -0.55, mean_2023, yerr=sd_2023, fmt="none",
        ecolor=c2023, elinewidth=1.0, capsize=4, alpha=0.9
    )
    ax.errorbar(
        -0.35, mean_2024, yerr=sd_2024, fmt="none",
        ecolor=c2024, elinewidth=1.0, capsize=4, alpha=0.9
    )

    # Value labels
    def add_labels(bars):
        for bar in bars:
            h = bar.get_height()
            ax.text(
                bar.get_x() + bar.get_width()/2, h + 4,
                f"{int(round(h))}", ha="center", va="bottom", fontsize=9
            )

    add_labels(b1)
    add_labels(b2)

    ax.set_title("Global Smartphone Shipments by Vendor (2023 vs 2024)")
    ax.set_ylabel("Shipments (million units)")
    ax.set_xticks(x)
    ax.set_xticklabels(vendors, rotation=15)
    ax.set_ylim(0, 260)
    ax.set_yticks(np.arange(0, 261, 50))

    ax.grid(axis="y", color="#D9D9D9", linestyle="--", linewidth=0.6)
    ax.set_axisbelow(True)

    ax.legend(loc="upper right", frameon=False)

    return fig
