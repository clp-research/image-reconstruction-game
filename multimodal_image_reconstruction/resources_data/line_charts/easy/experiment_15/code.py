
def GENERATE():
    import matplotlib.pyplot as plt
    import numpy as np

    months = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
    values = [83, 88, 96, 100, 102, 104, 101, 92, 103, 106, 104, 90]

    x = np.arange(len(months))

    fig, ax = plt.subplots(figsize=(10.5, 5.6), dpi=150)
    fig.patch.set_facecolor("white")
    ax.set_facecolor("white")

    line_color = "#0B7285"   # deep teal
    marker_color = "#66D9E8" # light teal
    grid_color = "#E9ECEF"   # light gray

    ax.plot(
        x, values,
        color=line_color, linewidth=2.5,
        marker="o", markersize=4,
        markerfacecolor=marker_color, markeredgecolor=marker_color
    )

    # Highlight Aug and Dec with larger markers
    highlight_months = {"Aug": 6, "Dec": 6}
    for m, ms in highlight_months.items():
        idx = months.index(m)
        ax.plot(
            x[idx], values[idx],
            marker="o", markersize=ms,
            markerfacecolor=marker_color, markeredgecolor=marker_color,
            linestyle="None", zorder=5
        )

    ax.set_title("Monthly ridership on London Underground (TfL) in 2023 (millions of journeys)", pad=12)
    ax.set_xlabel("Month")
    ax.set_ylabel("Journeys (millions)")

    ax.set_xticks(x)
    ax.set_xticklabels(months)

    ax.set_ylim(75, 115)
    ax.set_yticks(np.arange(75, 116, 5))

    ax.grid(True, which="major", axis="both", color=grid_color, linewidth=1)
    ax.set_axisbelow(True)

    for spine in ax.spines.values():
        spine.set_color("#DEE2E6")

    return fig
