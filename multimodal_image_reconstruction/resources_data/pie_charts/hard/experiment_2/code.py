
def GENERATE():
    import matplotlib.pyplot as plt

    # Data
    labels = [
        "Coal", "Natural gas", "Hydropower", "Nuclear",
        "Wind", "Solar", "Oil", "Other renewables (biomass/geothermal)"
    ]
    sizes = [36.7, 23.5, 15.8, 10.3, 5.3, 2.7, 2.8, 2.9]

    colors = [
        "#4D4D4D",  # Coal
        "#1F77B4",  # Natural gas
        "#2CA02C",  # Hydropower
        "#9467BD",  # Nuclear
        "#17BECF",  # Wind
        "#F1C40F",  # Solar
        "#8C564B",  # Oil
        "#FF7F0E",  # Other renewables
    ]

    renewables = {"Hydropower", "Wind", "Solar", "Other renewables (biomass/geothermal)"}

    plt.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["DejaVu Sans", "Arial", "Liberation Sans"],
    })

    fig, ax = plt.subplots(figsize=(10, 6), dpi=120)

    wedges, texts, autotexts = ax.pie(
        sizes,
        labels=None,  # legend will carry labels
        colors=colors,
        startangle=120,
        counterclock=False,  # clockwise
        autopct=lambda p: f"{p:.1f}%",
        pctdistance=0.75,
        wedgeprops=dict(edgecolor="white", linewidth=1.0),
        textprops=dict(color="black", fontsize=10),
    )

    # Thicker edge for renewables wedges
    for w, lab in zip(wedges, labels):
        if lab in renewables:
            w.set_linewidth(1.5)
            w.set_edgecolor("white")

    ax.set_title("Global Electricity Generation by Source (2019, %)", fontsize=14, pad=12)
    ax.axis("equal")

    ax.legend(
        wedges, labels,
        loc="center left",
        bbox_to_anchor=(1.02, 0.5),
        frameon=False,
        fontsize=10,
        title=None
    )

    fig.tight_layout()
    return fig
