
import matplotlib.pyplot as plt

def GENERATE():
    # Data (already ordered largest to smallest)
    labels = [
        "Space heating",
        "Water heating",
        "Appliances & cooking",
        "Lighting",
        "Cooling & ventilation",
        "Electronics/IT",
        "Other standby loads",
    ]
    sizes = [55, 18, 12, 5, 4, 3, 3]
    colors = ["#D1495B", "#EDAE49", "#00798C", "#30638E", "#003D5B", "#6A4C93", "#9AA0A6"]

    fig, ax = plt.subplots(figsize=(9, 5.5), dpi=120)

    wedges, texts, autotexts = ax.pie(
        sizes,
        colors=colors,
        startangle=110,
        counterclock=False,  # clockwise
        autopct=lambda p: f"{int(round(p))}%",
        pctdistance=0.78,
        wedgeprops=dict(width=0.55, edgecolor="white", linewidth=1.0),  # donut + thin white borders
        textprops=dict(color="white", fontsize=10, fontweight="bold"),
    )

    ax.set_title("UK Household Monthly Energy Use by End-Use (Typical Home)", fontsize=13, pad=12)
    ax.set_aspect("equal")

    ax.legend(
        wedges,
        labels,
        loc="center left",
        bbox_to_anchor=(1.02, 0.5),
        frameon=False,
        fontsize=10,
        handlelength=1.2,
        handletextpad=0.6,
    )

    fig.tight_layout()
    return fig
