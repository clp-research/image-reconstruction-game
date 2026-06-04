
def GENERATE():
    import matplotlib.pyplot as plt

    labels = [
        "Meat/Seafood",
        "Dairy",
        "Grains",
        "Fruits",
        "Vegetables",
        "Snacks/Sweets",
        "Beverages",
    ]
    sizes = [23, 14, 16, 12, 15, 13, 7]
    colors = ["#B22222", "#8ECAE6", "#E9C46A", "#F4A261", "#2A9D8F", "#6D597A", "#6C757D"]

    fig, ax = plt.subplots(figsize=(10, 6), constrained_layout=True)

    wedges, texts, autotexts = ax.pie(
        sizes,
        colors=colors,
        startangle=90,
        counterclock=False,
        autopct="%.0f%%",
        pctdistance=0.7,
        textprops={"color": "white", "fontsize": 10, "fontweight": "bold"},
        wedgeprops={"linewidth": 1, "edgecolor": "white"},
    )

    ax.set_title(
        "Household Food Spending Share (USDA Food Plan-style basket, 2024)\n"
        "mean slice = 14.3%, SD ≈ 4.5%",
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
        title="Category",
    )

    return fig
