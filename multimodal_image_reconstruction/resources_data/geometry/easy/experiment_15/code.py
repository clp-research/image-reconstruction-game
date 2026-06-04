
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Arc

def GENERATE():
    fig = plt.figure(figsize=(8, 5.5), facecolor="white")
    plt.axis("equal")
    plt.xlim(-1.2, 11.2)
    plt.ylim(-1.2, 10.2)
    plt.axis("off")

    # Faint grid (10% opacity)
    grid_color = (0.7, 0.7, 0.7, 0.10)
    for x in np.arange(-1, 12, 1):
        plt.plot([x, x], [-1.2, 10.2], color=grid_color, linewidth=1)
    for y in np.arange(-1, 11, 1):
        plt.plot([-1.2, 11.2], [y, y], color=grid_color, linewidth=1)

    # Colors/styles
    dark_slate = "#2F4F4F"
    coral = "#FF6F61"
    lavender = "#B39DDB"
    orange = "#F4A261"

    lw_main = 2.5
    lw_special = 2.5
    lw_constr = 2.0
    dash_constr = (0, (6, 4))

    # Points
    A = np.array([0.0, 0.0])
    B = np.array([10.0, 0.0])
    C = np.array([5.0, 8.66])
    D = np.array([5.0, 0.0])

    # Segment AB
    plt.plot([A[0], B[0]], [A[1], B[1]], color=dark_slate, linewidth=lw_main)

    # Construction arcs (radius AB = 10)
    r = np.linalg.norm(B - A)
    # Arc centered at A from 0 to 60 degrees
    plt.gca().add_patch(Arc((A[0], A[1]), 2*r, 2*r, angle=0, theta1=0, theta2=60,
                            color=lavender, linewidth=lw_constr, linestyle=dash_constr, alpha=0.7))
    # Arc centered at B from 120 to 180 degrees
    plt.gca().add_patch(Arc((B[0], B[1]), 2*r, 2*r, angle=0, theta1=120, theta2=180,
                            color=lavender, linewidth=lw_constr, linestyle=dash_constr, alpha=0.7))

    # Triangle edges AC, BC
    plt.plot([A[0], C[0]], [A[1], C[1]], color=dark_slate, linewidth=lw_main)
    plt.plot([B[0], C[0]], [B[1], C[1]], color=dark_slate, linewidth=lw_main)

    # Altitude CD in coral
    plt.plot([C[0], D[0]], [C[1], D[1]], color=coral, linewidth=lw_special)

    # Right-angle box at D (CD ⟂ AB)
    s = 0.55
    plt.plot([D[0], D[0] + s], [D[1], D[1]], color=dark_slate, linewidth=2.0)
    plt.plot([D[0] + s, D[0] + s], [D[1], D[1] + s], color=dark_slate, linewidth=2.0)
    plt.plot([D[0] + s, D[0]], [D[1] + s, D[1] + s], color=dark_slate, linewidth=2.0)

    # Tick marks on AD and DB (single identical ticks)
    def tick_at(x, y, angle_deg=90, length=0.45):
        ang = np.deg2rad(angle_deg)
        dx = (length/2) * np.cos(ang)
        dy = (length/2) * np.sin(ang)
        plt.plot([x - dx, x + dx], [y - dy, y + dy], color=dark_slate, linewidth=2.2)

    tick_at(2.5, 0.0, angle_deg=90, length=0.5)
    tick_at(7.5, 0.0, angle_deg=90, length=0.5)

    # Angle arcs at A and B (60°)
    arc_r = 1.25
    plt.gca().add_patch(Arc((A[0], A[1]), 2*arc_r, 2*arc_r, angle=0, theta1=0, theta2=60,
                            color=orange, linewidth=2.5))
    plt.gca().add_patch(Arc((B[0], B[1]), 2*arc_r, 2*arc_r, angle=0, theta1=120, theta2=180,
                            color=orange, linewidth=2.5))

    # Labels
    font = dict(fontsize=12, family="sans-serif", color="black")
    plt.text(A[0] - 0.35, A[1] - 0.55, "A", **font)
    plt.text(B[0] + 0.15, B[1] - 0.55, "B", **font)
    plt.text(C[0] - 0.15, C[1] + 0.25, "C", **font)
    plt.text(D[0] - 0.15, D[1] - 0.55, "D", **font)

    plt.text(A[0] + 1.05, A[1] + 0.55, "60°", fontsize=12, family="sans-serif", color="black")
    plt.text(B[0] - 1.75, B[1] + 0.55, "60°", fontsize=12, family="sans-serif", color="black")

    return fig
