
def GENERATE():
    import matplotlib.pyplot as plt

    # Data (largest to smallest)
    labels = ["Agriculture", "Forest", "Shrub/grassland", "Urban & built-up", "Freshwater"]
    sizes = [50, 37, 11, 1, 1]

    # Muted, distinct palette (OWID-like)
    colors = ["#C9A227", "#2E7D32", "#A7B77A", "#6B7280", "#4C78A8"]

    fig, ax = plt.subplots(figsize=(7.5, 5.5), dpi=150)

    # Custom autopct to include label + percent on wedge
    def make_autopct(lbls):
        i = {"idx": 0}
        def _autopct(pct):
            label = lbls[i["idx"]]
            i["idx"] += 1
            return f"{label}\n{pct:.0f}%"
        return _autopct

    wedges, texts, autotexts = ax.pie(
        sizes,
        colors=colors,
        startangle=90,          # start at 12 o'clock
        counterclock=False,     # clockwise
        autopct=make_autopct(labels),
        pctdistance=0.72,
        wedgeprops=dict(edgecolor="white", linewidth=1.2),
        textprops=dict(color="#111827", fontsize=9)
    )

    ax.set_title("Global Land Use by Area (FAO/Our World in Data-style summary)", fontsize=12, pad=12)
    ax.axis("equal")

    ax.legend(
        wedges, labels,
        loc="center left",
        bbox_to_anchor=(1.02, 0.5),
        frameon=False,
        fontsize=9,
        handlelength=1.2,
        handletextpad=0.6
    )

    fig.tight_layout()
    return fig
