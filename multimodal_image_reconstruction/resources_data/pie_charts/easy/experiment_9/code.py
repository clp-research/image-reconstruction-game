
def GENERATE():
    import matplotlib.pyplot as plt

    labels = ["Fresh produce", "Meat & seafood", "Packaged pantry items", "Dairy & eggs"]
    sizes = [32, 26, 24, 18]

    # Muted colors: green, red, tan, blue
    colors = ["#7FAF7A", "#C77C7C", "#D2B48C", "#7A9CC6"]

    fig, ax = plt.subplots(figsize=(7.5, 5.5), dpi=120)

    def autopct_with_label(lbls):
        i = {"idx": 0}
        def _fmt(pct):
            label = lbls[i["idx"]]
            i["idx"] += 1
            return f"{label}\n{pct:.0f}%"
        return _fmt

    ax.pie(
        sizes,
        colors=colors,
        startangle=90,          # first slice at 12 o'clock
        counterclock=False,     # go clockwise
        labels=None,            # no external labels
        autopct=autopct_with_label(labels),
        pctdistance=0.62,       # place text inside wedges
        textprops={"color": "#1f1f1f", "fontsize": 10, "ha": "center", "va": "center"},
        wedgeprops={"linewidth": 1, "edgecolor": "white"},
    )

    ax.set_title("Typical Weekly Household Grocery Spending (Share)", fontsize=13, pad=12)
    ax.axis("equal")

    return fig
