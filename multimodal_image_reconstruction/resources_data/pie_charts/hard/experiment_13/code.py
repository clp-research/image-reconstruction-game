
def GENERATE():
    import matplotlib.pyplot as plt

    labels = [
        "United States", "France", "Italy", "Germany", "United Kingdom",
        "Spain", "China", "Argentina", "Russia", "Australia", "Other countries"
    ]
    sizes = [15, 11, 10, 8, 6, 5, 4, 3, 3, 2, 33]
    colors = [
        "#4C78A8", "#F58518", "#54A24B", "#E45756", "#72B7B2",
        "#EECA3B", "#B279A2", "#FF9DA6", "#9D755D", "#BAB0AC", "#2F2F2F"
    ]

    def autopct_fmt(pct):
        return f"{pct:.1f}%" if pct >= 5 else ""

    fig, ax = plt.subplots(figsize=(10, 6))
    wedges, texts, autotexts = ax.pie(
        sizes,
        colors=colors,
        startangle=120,
        counterclock=False,
        wedgeprops=dict(width=0.45, edgecolor="white", linewidth=1.5),
        autopct=autopct_fmt,
        pctdistance=0.78
    )

    ax.set_title("Global Wine Consumption Share by Country (OIV, 2022)", pad=14)
    ax.set_aspect("equal")

    ax.legend(
        wedges, labels,
        loc="center left",
        bbox_to_anchor=(1.02, 0.5),
        frameon=False
    )

    return fig
