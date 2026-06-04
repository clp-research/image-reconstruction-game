
def GENERATE():
    import matplotlib.pyplot as plt

    labels = ["Housing", "Transportation", "Food", "Other expenses"]
    sizes = [33, 17, 13, 37]
    colors = ["tab:blue", "tab:orange", "tab:green", "tab:gray"]

    fig, ax = plt.subplots(figsize=(7, 5), dpi=120)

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
        startangle=90,
        counterclock=False,
        labels=None,
        autopct=autopct_with_label(labels),
        pctdistance=0.6,
        textprops={"color": "white", "fontsize": 10, "ha": "center", "va": "center"},
        wedgeprops={"linewidth": 1, "edgecolor": "white"},
    )

    ax.set_title("Average U.S. Household Annual Expenditures (BLS-style breakdown)", fontsize=12, pad=12)
    ax.axis("equal")

    return fig
