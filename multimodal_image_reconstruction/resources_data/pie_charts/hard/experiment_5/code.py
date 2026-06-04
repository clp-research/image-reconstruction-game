
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def GENERATE():
    labels = [
        "Coal", "Natural gas", "Hydropower", "Wind", "Nuclear",
        "Solar", "Oil", "Bioenergy", "Geothermal & other"
    ]
    sizes = [35, 23, 14, 8, 9, 6, 2, 2, 1]
    colors = [
        "#3B3B3B",  # Coal
        "#FF8C42",  # Natural gas
        "#2E86AB",  # Hydropower
        "#6BCB77",  # Wind
        "#8E44AD",  # Nuclear
        "#F4D35E",  # Solar
        "#C0392B",  # Oil
        "#A3B18A",  # Bioenergy
        "#7F8C8D",  # Geothermal & other
    ]

    bg = "#FAFAF7"
    fig, ax = plt.subplots(figsize=(10, 6), facecolor=bg)
    ax.set_facecolor(bg)

    def autopct_func(pct):
        return f"{pct:.0f}%" if pct >= 6 else ""

    wedges, texts, autotexts = ax.pie(
        sizes,
        colors=colors,
        startangle=110,
        counterclock=False,
        wedgeprops=dict(edgecolor="white", linewidth=1.5),
        autopct=autopct_func,
        pctdistance=0.7,
        textprops=dict(color="white", weight="bold", fontsize=11),
    )

    ax.set_title("Global Electricity Generation by Source (2023 estimate)", fontsize=14, pad=14)
    ax.axis("equal")

    ax.legend(
        wedges,
        labels,
        loc="center left",
        bbox_to_anchor=(1.02, 0.5),
        frameon=False,
        fontsize=10,
    )

    fig.tight_layout()
    return fig
