
def GENERATE():
    import matplotlib.pyplot as plt

    # Data (sorted largest to smallest)
    labels = [
        "Lighting + electronics + other",
        "Water heating",
        "Space heating",
        "Air conditioning",
        "Refrigeration",
    ]
    sizes = [46, 19, 15, 12, 8]

    # Muted, distinct colors
    colors = ["#8DA0CB", "#FC8D62", "#66C2A5", "#E78AC3", "#A6D854"]

    fig, ax = plt.subplots(figsize=(10, 6), dpi=120)

    wedges, texts, autotexts = ax.pie(
        sizes,
        labels=None,  # we'll label via legend + autopct text
        colors=colors,
        startangle=90,
        counterclock=False,
        autopct="%1.0f%%",
        pctdistance=0.72,
        wedgeprops=dict(edgecolor="white", linewidth=1.2),
        textprops=dict(color="#222222", fontsize=10),
    )

    # Add combined label + percent near each slice
    for i, a in enumerate(autotexts):
        a.set_text(f"{labels[i]} {sizes[i]}%")
        a.set_fontsize(9)

    ax.set_title(
        "Household electricity use by appliance (typical U.S. home)",
        fontsize=13,
        pad=14,
    )
    ax.axis("equal")

    # Legend on the right
    ax.legend(
        wedges,
        [f"{labels[i]} ({sizes[i]}%)" for i in range(len(labels))],
        loc="center left",
        bbox_to_anchor=(1.02, 0.5),
        frameon=False,
        fontsize=10,
    )

    fig.tight_layout()
    return fig
