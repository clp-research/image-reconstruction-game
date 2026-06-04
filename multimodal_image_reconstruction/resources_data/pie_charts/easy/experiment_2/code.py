
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def GENERATE():
    labels = [
        "Personal commuting",
        "Family/social errands",
        "Leisure/recreation trips",
        "Shopping/other local trips",
    ]
    sizes = [35, 25, 20, 20]

    # Distinct, muted colors
    colors = ["#6B8E9E", "#9AAE7A", "#C7A27C", "#B58AA5"]

    fig, ax = plt.subplots(figsize=(9, 5.5))
    ax.set_title(
        "Where U.S. Retail Gasoline Is Used by Light-Duty Vehicles (Typical Year)",
        pad=14
    )

    def autopct_with_label(lbls):
        i = {"idx": 0}
        def _fmt(pct):
            label = lbls[i["idx"]]
            i["idx"] += 1
            return f"{label}\n{pct:.0f}%"
        return _fmt

    wedges, texts, autotexts = ax.pie(
        sizes,
        colors=colors,
        startangle=90,
        counterclock=False,
        autopct=autopct_with_label(labels),
        pctdistance=0.7,
        wedgeprops=dict(edgecolor="white", linewidth=1),
        textprops=dict(color="#222222", fontsize=10),
    )

    ax.axis("equal")

    ax.legend(
        wedges,
        [f"{l} ({s}%)" for l, s in zip(labels, sizes)],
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
