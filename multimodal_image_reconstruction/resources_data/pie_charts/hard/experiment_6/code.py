
def GENERATE():
    import matplotlib.pyplot as plt

    labels = [
        "Electricity",
        "Natural gas",
        "Gasoline (vehicles)",
        "Propane",
        "Fuel oil/kerosene",
        "Wood",
        "Solar (rooftop)",
        "Other",
    ]
    sizes = [44, 36, 11, 3, 2, 2, 1, 1]
    colors = [
        "#2E86AB",  # Electricity
        "#F29F05",  # Natural gas
        "#D1495B",  # Gasoline
        "#7FB069",  # Propane
        "#5D576B",  # Fuel oil/kerosene
        "#8D5A44",  # Wood
        "#F6D743",  # Solar
        "#BFC0C0",  # Other
    ]
    explode = [0, 0, 0, 0, 0, 0, 0.06, 0]

    fig, ax = plt.subplots(figsize=(10, 6), constrained_layout=True)

    wedges, texts, autotexts = ax.pie(
        sizes,
        colors=colors,
        startangle=110,
        counterclock=False,
        explode=explode,
        autopct=lambda p: f"{p:.0f}%",
        pctdistance=0.72,
        wedgeprops=dict(edgecolor="white", linewidth=1.5),
        textprops=dict(color="black", fontsize=10),
    )

    ax.set_title(
        "Average U.S. Household Annual Energy Use by Source (Approx., 2022)",
        fontsize=13,
        pad=12,
    )
    ax.axis("equal")

    ax.legend(
        wedges,
        labels,
        loc="center left",
        bbox_to_anchor=(1.02, 0.5),
        frameon=False,
        title="Source",
        title_fontsize=10,
        fontsize=10,
    )

    # Optional note under chart
    fig.text(
        0.5,
        0.02,
        "Note: mean share = 12.5%, standard deviation ≈ 16.0%.",
        ha="center",
        va="bottom",
        fontsize=9,
        color="#444444",
    )

    return fig
