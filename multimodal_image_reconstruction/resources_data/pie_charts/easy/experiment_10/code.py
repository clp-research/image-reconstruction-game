
def GENERATE():
    import matplotlib.pyplot as plt

    labels = [
        "PET bottles (water/soda)",
        "HDPE bottles (milk/detergent)",
        "PP tubs & caps",
        "LDPE film/bags",
        "Polystyrene (foam trays/cups)",
        "Other plastics",
    ]
    sizes = [28, 18, 22, 20, 7, 5]

    # Distinct solid colors
    colors = ["#1f77b4", "#ff7f0e", "#2ca02c", "#d62728", "#9467bd", "#8c564b"]

    fig, ax = plt.subplots(figsize=(8, 6))
    wedges, texts, autotexts = ax.pie(
        sizes,
        labels=labels,
        colors=colors,
        startangle=90,          # orient so first slice starts at top
        counterclock=False,     # clockwise order from PET
        autopct="%1.0f%%",
        pctdistance=0.75,
        labeldistance=1.05,
        wedgeprops=dict(edgecolor="white", linewidth=1),
        textprops=dict(color="black", fontsize=10),
    )

    ax.set_title("Household Plastic Waste by Material (typical weekly mix)", fontsize=13, pad=12)
    ax.axis("equal")

    return fig
