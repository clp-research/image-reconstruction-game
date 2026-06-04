
def GENERATE():
    import matplotlib.pyplot as plt

    labels = [
        "Oil", "Coal", "Natural gas", "Hydropower", "Nuclear",
        "Wind", "Solar", "Bioenergy", "Other (geothermal, etc.)"
    ]
    sizes = [30, 27, 24, 7, 4, 3, 2, 2, 1]
    colors = [
        "#4E79A7", "#2F2F2F", "#F28E2B", "#59A14F", "#B07AA1",
        "#76B7B2", "#EDC948", "#E15759", "#BAB0AC"
    ]

    fig, ax = plt.subplots(figsize=(10, 6), constrained_layout=True)

    wedges, texts, autotexts = ax.pie(
        sizes,
        colors=colors,
        startangle=90,
        counterclock=False,
        wedgeprops=dict(width=0.42, edgecolor="white", linewidth=1.0),
        autopct=lambda p: f"{int(round(p))}%",
        pctdistance=0.82,
        textprops=dict(color="white", fontsize=10, weight="bold")
    )

    ax.set_title("Global Primary Energy Consumption by Source (Approx. 2023)", fontsize=14, pad=12)

    ax.legend(
        wedges, labels,
        loc="center left",
        bbox_to_anchor=(1.02, 0.5),
        frameon=False,
        title="Source"
    )

    ax.text(0, 0, "Fossil fuels: 81%", ha="center", va="center", fontsize=12, weight="bold")

    fig.text(
        0.01, 0.01,
        "Caption: mean slice size = 11.1%, standard deviation ≈ 11.3%.",
        ha="left", va="bottom", fontsize=9, color="#444444"
    )

    ax.set_aspect("equal")
    return fig
