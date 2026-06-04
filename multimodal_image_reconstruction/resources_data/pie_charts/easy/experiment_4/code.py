
def GENERATE():
    import matplotlib.pyplot as plt

    labels = [
        "Groceries 18%",
        "Housing (rent/mortgage) 34%",
        "Transportation (gas/public transit) 15%",
        "Healthcare (insurance/out-of-pocket) 12%",
        "Savings & other purchases 21%",
    ]
    sizes = [18, 34, 15, 12, 21]

    # Distinct, muted colors
    colors = ["#8DA0CB", "#FC8D62", "#66C2A5", "#A6D854", "#B3B3B3"]

    fig, ax = plt.subplots(figsize=(8.5, 5.5))

    wedges, texts = ax.pie(
        sizes,
        labels=labels,
        colors=colors,
        startangle=90,
        counterclock=False,
        labeldistance=1.05,
        wedgeprops=dict(edgecolor="white", linewidth=1),
        textprops=dict(color="#222222", fontsize=10),
    )

    ax.set_title("Average Weekly Household Spending (U.S., simplified)", fontsize=13, pad=12)
    ax.axis("equal")

    ax.legend(
        wedges,
        labels,
        loc="center left",
        bbox_to_anchor=(1.02, 0.5),
        frameon=True,
        fontsize=9,
        borderaxespad=0.0,
        handlelength=1.2,
        handletextpad=0.6,
    )

    fig.tight_layout()
    return fig
