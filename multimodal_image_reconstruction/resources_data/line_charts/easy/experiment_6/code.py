
def GENERATE():
    import matplotlib.pyplot as plt
    import numpy as np

    months = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
    temps = np.array([6.1, 7.2, 10.8, 15.8, 20.1, 23.1, 26.6, 27.9, 24.6, 18.9, 13.5, 8.4], dtype=float)
    x = np.arange(len(months))

    fig, ax = plt.subplots(figsize=(10, 5.5), dpi=120)
    fig.patch.set_facecolor("#FAFAFA")
    ax.set_facecolor("#FAFAFA")

    ax.plot(x, temps, color="#00796B", linewidth=2.5)

    ax.set_title("Tokyo: Average Monthly Temperature (2023)", fontsize=14, pad=12)
    ax.set_xlabel("Month")
    ax.set_ylabel("Temperature (°C)")

    ax.set_xticks(x)
    ax.set_xticklabels(months)

    ax.set_ylim(0, 30)
    ax.set_yticks(np.arange(0, 31, 5))
    ax.grid(True, which="major", axis="both", color="#D0D0D0", linewidth=0.8)

    for spine in ax.spines.values():
        spine.set_color("#BDBDBD")

    ax.tick_params(colors="#424242")
    ax.xaxis.label.set_color("#424242")
    ax.yaxis.label.set_color("#424242")
    ax.title.set_color("#212121")

    fig.tight_layout()
    return fig
