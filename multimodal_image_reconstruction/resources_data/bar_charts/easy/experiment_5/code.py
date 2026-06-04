
def GENERATE():
    import matplotlib.pyplot as plt
    import numpy as np

    years = [2019, 2020, 2021, 2022, 2023]
    shipments = [1.37, 1.29, 1.35, 1.21, 1.17]

    fig, ax = plt.subplots(figsize=(7.2, 4.2), facecolor="#FFFFFF")
    ax.set_facecolor("#FFFFFF")

    bar_color = "#E28A3B"
    edge_color = "#4A2C12"

    x = np.arange(len(years))
    bars = ax.bar(
        x, shipments,
        width=0.65,
        color=bar_color,
        edgecolor=edge_color,
        linewidth=1
    )

    ax.set_title("Global Smartphone Shipments (IDC), 2019–2023", fontsize=12, color="black")
    ax.set_xlabel("Year")
    ax.set_ylabel("Shipments (billion units)")

    ax.set_xticks(x)
    ax.set_xticklabels([str(y) for y in years])

    ax.set_ylim(1.10, 1.45)
    yticks = np.round(np.arange(1.10, 1.45 + 0.001, 0.05), 2)
    ax.set_yticks(yticks)

    ax.grid(False)

    for rect, val in zip(bars, shipments):
        ax.text(
            rect.get_x() + rect.get_width() / 2,
            rect.get_height() + 0.01,
            f"{val:.2f}",
            ha="center",
            va="bottom",
            fontsize=9,
            color=edge_color
        )

    return fig
