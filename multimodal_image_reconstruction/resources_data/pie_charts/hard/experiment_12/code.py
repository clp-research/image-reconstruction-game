
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def GENERATE():
    labels = [
        "Electricity & heat production",
        "Transport",
        "Manufacturing & construction",
        "Buildings (direct fuel use)",
        "Other energy industries",
        "Other sectors",
    ]
    sizes = [36, 23, 19, 10, 6, 6]
    colors = ["#2E5AAC", "#F28E2B", "#59A14F", "#B07AA1", "#76B7B2", "#EDC948"]

    fig, ax = plt.subplots(figsize=(9.5, 5.8), dpi=120)

    def autopct_fmt(pct):
        return f"{pct:.0f}%" if pct >= 6 else ""

    wedges, texts, autotexts = ax.pie(
        sizes,
        colors=colors,
        startangle=110,
        counterclock=False,
        wedgeprops=dict(width=0.45, edgecolor="white", linewidth=1.2),
        autopct=autopct_fmt,
        pctdistance=0.72,
        textprops=dict(color="white", fontsize=10, fontweight="bold"),
    )

    # Improve contrast for lighter slices
    for w, t in zip(wedges, autotexts):
        if not t.get_text():
            continue
        r, g, b, a = w.get_facecolor()
        luminance = 0.2126 * r + 0.7152 * g + 0.0722 * b
        t.set_color("black" if luminance > 0.65 else "white")

    legend_labels = [f"{name} — {val}%" for name, val in zip(labels, sizes)]
    ax.legend(
        wedges,
        legend_labels,
        loc="center left",
        bbox_to_anchor=(1.02, 0.5),
        frameon=False,
        fontsize=10,
        handlelength=1.2,
        handletextpad=0.6,
    )

    ax.set_title("Global energy-related CO₂ emissions by sector", fontsize=14, pad=12)
    ax.set_aspect("equal")

    fig.tight_layout()
    return fig
