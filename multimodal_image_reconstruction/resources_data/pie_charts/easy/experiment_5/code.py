
def GENERATE():
    import matplotlib.pyplot as plt

    labels = [
        "Commuting to work",
        "Errands/shopping",
        "Social/recreation trips",
        "School/other travel",
    ]
    sizes = [36, 24, 28, 12]

    # Distinct, muted colors
    colors = ["#6B8E9E", "#B08B5A", "#7A8F6A", "#9A7B8F"]

    fig, ax = plt.subplots(figsize=(7.5, 5.5))
    wedges, texts, autotexts = ax.pie(
        sizes,
        labels=labels,
        colors=colors,
        autopct="%1.0f%%",
        startangle=90,
        counterclock=False,
        wedgeprops=dict(edgecolor="white", linewidth=1.2),
        textprops=dict(color="#222222", fontsize=10),
    )

    for t in autotexts:
        t.set_color("#111111")
        t.set_fontsize(10)
        t.set_weight("bold")

    ax.set_title("Average U.S. household annual vehicle miles (2 vehicles)", fontsize=12, pad=12)
    ax.axis("equal")

    return fig
