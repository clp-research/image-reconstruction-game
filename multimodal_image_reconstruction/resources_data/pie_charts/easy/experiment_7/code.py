
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def GENERATE():
    labels = ["Android", "iOS", "Other"]
    sizes = [71, 28, 1]
    colors = ["#2ca02c", "#6b7c93", "#d9d9d9"]  # green, gray-blue, light gray

    fig, ax = plt.subplots(figsize=(7, 5), dpi=150)

    wedges, texts, autotexts = ax.pie(
        sizes,
        colors=colors,
        startangle=90,
        counterclock=False,
        autopct="%1.0f%%",
        pctdistance=0.65,
        textprops={"color": "white", "fontsize": 10, "weight": "bold"},
        wedgeprops={"linewidth": 1, "edgecolor": "white"},
    )

    # Improve contrast for the light "Other" slice label
    for w, at in zip(wedges, autotexts):
        r, g, b, a = w.get_facecolor()
        luminance = 0.2126 * r + 0.7152 * g + 0.0722 * b
        if luminance > 0.7:
            at.set_color("#333333")

    ax.set_title("Global smartphone operating system market share (2024)", fontsize=12, pad=12)
    ax.axis("equal")

    ax.legend(
        wedges,
        labels,
        loc="upper center",
        bbox_to_anchor=(0.5, -0.05),
        ncol=3,
        frameon=False,
        fontsize=9,
        handlelength=1.2,
        handletextpad=0.5,
        columnspacing=1.5,
    )

    fig.tight_layout()
    return fig
