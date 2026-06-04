
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def GENERATE():
    labels = [
        "Cropland", "Grazing land", "Forests", "Shrub/grasslands",
        "Built-up land", "Inland water", "Barren land", "Wetlands"
    ]
    sizes = [12, 26, 31, 14, 1, 2, 6, 8]
    colors = ["#F4B183", "#C97C5D", "#2E7D32", "#9CCC65", "#546E7A", "#42A5F5", "#D4C1A0", "#26A69A"]

    fig, ax = plt.subplots(figsize=(9, 6), dpi=150)

    def autopct_fmt(pct):
        return f"{pct:.0f}%" if pct >= 6 else ""

    wedges, texts, autotexts = ax.pie(
        sizes,
        colors=colors,
        startangle=110,
        counterclock=False,
        wedgeprops=dict(width=0.55, edgecolor="white", linewidth=1.5),
        autopct=autopct_fmt,
        pctdistance=0.82,
        textprops=dict(color="black", fontsize=10)
    )

    ax.set_title("Global Land Use Share (Approx., Our World in Data synthesis)", fontsize=12, pad=12)
    ax.set_aspect("equal")

    # Center annotation (hole radius is 45% => inner radius 0.45)
    ax.text(
        0, 0,
        "Mean share = 12.5%, SD ≈ 9.8%\n(across categories)",
        ha="center", va="center",
        fontsize=9, color="#333333"
    )

    # Legend on the left in two columns
    ax.legend(
        wedges, labels,
        loc="center left",
        bbox_to_anchor=(-0.25, 0.5),
        ncol=2,
        frameon=False,
        fontsize=9,
        handlelength=1.2,
        columnspacing=1.2,
        handletextpad=0.6
    )

    fig.tight_layout()
    return fig
