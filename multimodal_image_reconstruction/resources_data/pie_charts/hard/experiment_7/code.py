
def GENERATE():
    import matplotlib.pyplot as plt

    labels = [
        "Sleep",
        "Paid work",
        "Housework & childcare",
        "Eating & drinking",
        "Leisure & sports",
        "Travel/commuting",
        "Education/personal study",
        "Personal care (excluding sleep)",
        "Other/unspecified",
    ]
    sizes = [34, 19, 9, 6, 18, 5, 3, 4, 2]
    colors = [
        "#2E4A7D",  # Sleep
        "#F28E2B",  # Paid work
        "#59A14F",  # Housework & childcare
        "#E15759",  # Eating & drinking
        "#76B7B2",  # Leisure & sports
        "#EDC948",  # Travel/commuting
        "#B07AA1",  # Education/personal study
        "#9C755F",  # Personal care (excluding sleep)
        "#BAB0AC",  # Other/unspecified
    ]

    fig, ax = plt.subplots(figsize=(10, 6), constrained_layout=True)

    wedges, texts, autotexts = ax.pie(
        sizes,
        colors=colors,
        startangle=105,
        counterclock=False,
        autopct=lambda p: f"{p:.0f}%",
        pctdistance=0.72,
        wedgeprops=dict(width=0.42, edgecolor="white", linewidth=1.5),
        textprops=dict(color="white", fontsize=10),
    )

    ax.set_title(
        "Average Weekday Time Use (Adults, illustrative realistic breakdown)",
        fontsize=13,
        pad=12,
    )
    ax.set_aspect("equal")

    ax.legend(
        wedges,
        labels,
        loc="center left",
        bbox_to_anchor=(1.02, 0.5),
        frameon=False,
        fontsize=10,
    )

    return fig
