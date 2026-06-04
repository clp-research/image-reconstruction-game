
def GENERATE():
    import matplotlib.pyplot as plt

    labels = [
        "Solar PV", "Wind", "Gas", "Hydropower",
        "Coal", "Nuclear", "Biomass & waste", "Oil & other"
    ]
    sizes = [26, 25, 17, 13, 7, 6, 4, 2]
    colors = [
        "#F2C94C", "#2D9CDB", "#EB5757", "#56CCF2",
        "#4F4F4F", "#9B51E0", "#27AE60", "#BDBDBD"
    ]

    fig, ax = plt.subplots(figsize=(8.5, 6.5), dpi=150)

    wedges, texts, autotexts = ax.pie(
        sizes,
        colors=colors,
        startangle=110,
        counterclock=False,
        wedgeprops=dict(width=0.40, edgecolor="white", linewidth=1.8),
        autopct=lambda p: f"{p:.0f}%",
        pctdistance=0.78,
        textprops=dict(color="black", fontsize=10)
    )

    for t in texts:
        t.set_text("")

    ax.set_title("EU installed power capacity by technology (share, %)", fontsize=13, pad=14)
    ax.set_aspect("equal")

    ax.legend(
        wedges, labels,
        loc="upper center",
        bbox_to_anchor=(0.5, -0.08),
        ncol=2,
        frameon=False,
        fontsize=10,
        handlelength=1.2,
        handletextpad=0.6,
        columnspacing=1.6
    )

    fig.tight_layout()
    return fig
