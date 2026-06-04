
def GENERATE():
    import matplotlib.pyplot as plt

    # Data
    labels = [
        "Housing",
        "Transportation",
        "Food",
        "Personal insurance & pensions",
        "Healthcare",
        "Entertainment",
        "Cash contributions",
        "Apparel & services",
        "Education",
        "Other",
    ]
    sizes = [33, 16, 12, 12, 9, 5, 3, 3, 2, 5]

    # Colors (clockwise from 12 o’clock)
    colors = [
        "#2E86AB",  # Housing
        "#F6AE2D",  # Transportation
        "#F26419",  # Food
        "#86BBD8",  # Insurance/Pensions
        "#3B1F2B",  # Healthcare
        "#7FB800",  # Entertainment
        "#8D99AE",  # Cash contributions
        "#D4A5A5",  # Apparel
        "#6D597A",  # Education
        "#B8DE6F",  # Other
    ]

    explode = [0] * len(labels)
    explode[labels.index("Education")] = 0.06

    plt.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["DejaVu Sans", "Arial", "Liberation Sans", "sans-serif"],
    })

    fig, ax = plt.subplots(figsize=(10, 6), dpi=150)

    wedges, texts, autotexts = ax.pie(
        sizes,
        colors=colors,
        startangle=90,
        counterclock=False,
        explode=explode,
        autopct=lambda p: f"{p:.0f}%",
        pctdistance=0.7,
        wedgeprops=dict(edgecolor="white", linewidth=1),
        textprops=dict(color="white", fontsize=10),
    )

    # Improve contrast for light slices
    for w, t in zip(wedges, autotexts):
        r, g, b, _ = w.get_facecolor()
        luminance = 0.2126 * r + 0.7152 * g + 0.0722 * b
        t.set_color("black" if luminance > 0.6 else "white")

    ax.set_title("Average U.S. Household Annual Spending by Category (2022, %)", pad=14)

    ax.legend(
        wedges,
        labels,
        loc="center left",
        bbox_to_anchor=(1.02, 0.5),
        frameon=False,
    )

    ax.set_aspect("equal")
    fig.tight_layout()
    return fig
