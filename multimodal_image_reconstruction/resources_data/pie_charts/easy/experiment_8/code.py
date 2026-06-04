
def GENERATE():
    import matplotlib.pyplot as plt

    labels = ["Fossil fuels", "Renewables", "Nuclear", "Other"]
    sizes = [60, 30, 9, 1]
    colors = ["#4C78A8", "#54A24B", "#F58518", "#B0B0B0"]

    fig, ax = plt.subplots(figsize=(8, 5), dpi=120)

    def autopct_with_label(lbls):
        i = {"idx": 0}
        def _fmt(pct):
            label = lbls[i["idx"]]
            i["idx"] += 1
            return f"{label} {pct:.0f}%"
        return _fmt

    wedges, texts, autotexts = ax.pie(
        sizes,
        startangle=90,
        counterclock=False,
        colors=colors,
        autopct=autopct_with_label(labels),
        pctdistance=0.75,
        wedgeprops=dict(edgecolor="white", linewidth=1),
        textprops=dict(color="black", fontsize=10),
    )

    ax.set_title("Global electricity generation by source (approx. 2023)", fontsize=12, pad=12)
    ax.axis("equal")

    ax.legend(
        wedges,
        labels,
        loc="center left",
        bbox_to_anchor=(1.02, 0.5),
        frameon=True,
        fontsize=9,
        title=None,
    )

    fig.tight_layout()
    return fig
