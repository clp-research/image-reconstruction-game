
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def GENERATE():
    labels = [
        "Petrol",
        "Hybrid (HEV)",
        "Battery electric (BEV)",
        "Diesel",
        "Plug-in hybrid (PHEV)",
        "Other (LPG/CNG/fuel cell)",
    ]
    sizes = [38, 25, 18, 10, 6, 3]
    colors = ["#E45756", "#4C78A8", "#59A14F", "#9D7660", "#B279A2", "#F28E2B"]

    def autopct_fmt(pct):
        return f"{pct:.0f}%" if pct >= 6 else ""

    fig, ax = plt.subplots(figsize=(9, 5.5))
    wedges, texts, autotexts = ax.pie(
        sizes,
        colors=colors,
        startangle=110,
        counterclock=False,  # clockwise
        wedgeprops=dict(width=0.45, edgecolor="white", linewidth=2),  # donut + 2px borders
        autopct=autopct_fmt,
        pctdistance=0.78,
        textprops=dict(color="black", fontsize=10),
    )

    ax.set_title("Global passenger car sales by powertrain (2023)", fontsize=14, pad=12)
    ax.set_aspect("equal")

    ax.legend(
        wedges,
        labels,
        loc="center left",
        bbox_to_anchor=(1.02, 0.5),
        frameon=False,
        fontsize=10,
    )

    fig.tight_layout()
    return fig
