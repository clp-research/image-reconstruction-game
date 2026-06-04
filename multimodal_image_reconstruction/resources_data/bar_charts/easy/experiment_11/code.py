
def GENERATE():
    import matplotlib.pyplot as plt
    import numpy as np

    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
    values = [422.80, 423.51, 425.32, 426.80, 426.90, 425.83]

    fig, ax = plt.subplots(figsize=(8, 4.6), dpi=120)
    fig.patch.set_facecolor("#111827")
    ax.set_facecolor("#0B1220")

    x = np.arange(len(months))
    bars = ax.bar(
        x, values,
        width=0.65,
        color="#2E8B57",
        edgecolor="#1B3B2F",
        linewidth=1.2
    )

    ax.set_ylim(420, 428)
    ax.set_yticks(np.arange(420, 429, 2))

    ax.grid(axis="y", color="#334155", linestyle="-", linewidth=0.8, alpha=0.6)
    ax.set_axisbelow(True)

    ax.set_title("Mauna Loa CO₂ (ppm), 2024: Jan–Jun", color="#E5E7EB", fontsize=12, pad=10)
    ax.set_xlabel("Month", color="#CBD5E1", fontsize=10, labelpad=8)
    ax.set_ylabel("CO2 (ppm)", color="#CBD5E1", fontsize=10, labelpad=8)

    ax.set_xticks(x)
    ax.set_xticklabels(months, color="#CBD5E1", fontsize=10)
    ax.tick_params(axis="y", colors="#CBD5E1", labelsize=10)

    for spine in ax.spines.values():
        spine.set_color("#334155")
        spine.set_alpha(0.7)

    for rect, v in zip(bars, values):
        ax.text(
            rect.get_x() + rect.get_width() / 2,
            rect.get_height() + 0.12,
            f"{v:.1f}",
            ha="center", va="bottom",
            color="#FDE68A",
            fontsize=9
        )

    fig.tight_layout()
    return fig
