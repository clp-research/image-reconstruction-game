
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def GENERATE():
    labels = ["Agriculture", "Industry", "Municipal/household"]
    sizes = [70, 20, 10]

    fig, ax = plt.subplots(figsize=(7, 5))
    wedges, texts, autotexts = ax.pie(
        sizes,
        autopct="%1.0f%%",
        startangle=90,
        counterclock=False
    )

    ax.set_title("Global Water Use by Sector (typical share)")
    ax.legend(wedges, labels, loc="best", frameon=True)
    ax.axis("equal")

    return fig
