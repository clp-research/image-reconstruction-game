
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle

def GENERATE():
    # Figure setup
    fig = plt.figure(figsize=(6, 6), facecolor="#f6f1df")  # light ivory
    axp = plt.axes([0, 0, 1, 1])
    axp.set_facecolor("#f6f1df")
    axp.set_aspect("equal")
    axp.axis("off")

    # Colors
    circle_col = "#0f5f63"   # dark-teal
    chord_col = "#6f6f6f"    # medium-gray
    label_col = "#4a4a4a"    # dark gray
    perp_col = "#7a6aa6"     # muted purple

    # Geometry
    R = 4.0
    O = np.array([0.0, 0.0])

    # Choose chord endpoints on circle (slanted upward left->right, upper arc)
    thetaA = np.deg2rad(150)
    thetaB = np.deg2rad(35)
    A = R * np.array([np.cos(thetaA), np.sin(thetaA)])
    B = R * np.array([np.cos(thetaB), np.sin(thetaB)])

    # Foot of perpendicular from O to line AB
    AB = B - A
    t = -np.dot(A, AB) / np.dot(AB, AB)
    P = A + t * AB

    # Draw circle
    axp.add_patch(Circle((O[0], O[1]), R, fill=False, edgecolor=circle_col, linewidth=1.2))

    # Draw chord AB
    axp.plot([A[0], B[0]], [A[1], B[1]], color=chord_col, linewidth=2.0, solid_capstyle="round")

    # Draw perpendicular OP
    axp.plot([O[0], P[0]], [O[1], P[1]], color=perp_col, linewidth=2.0, solid_capstyle="round")

    # Center dot and label O
    axp.plot(O[0], O[1], marker="o", markersize=5, color=label_col)
    axp.text(O[0] + 0.18, O[1] - 0.28, "O", color=label_col, fontsize=12, ha="left", va="top")

    # Mark P with small open circle and label
    axp.plot(P[0], P[1], marker="o", markersize=6, markerfacecolor="#f6f1df",
             markeredgecolor=label_col, markeredgewidth=1.2)
    axp.text(P[0], P[1] + 0.28, "P", color=label_col, fontsize=12, ha="center", va="bottom")

    # Labels A and B (offset outward from chord endpoints)
    def unit(v):
        n = np.hypot(v[0], v[1])
        return v / n if n != 0 else v

    # Offset directions: slightly outward from circle center
    offA = unit(A - O) * 0.35 + np.array([-0.05, 0.05])
    offB = unit(B - O) * 0.35 + np.array([0.05, 0.05])
    axp.text(A[0] + offA[0], A[1] + offA[1], "A", color=label_col, fontsize=12, ha="right", va="bottom")
    axp.text(B[0] + offB[0], B[1] + offB[1], "B", color=label_col, fontsize=12, ha="left", va="bottom")

    # Midpoint tick marks on AP and PB
    u = unit(AB)                 # along chord
    n = np.array([-u[1], u[0]])  # perpendicular to chord
    tick_len = 0.28
    tick_half = tick_len / 2
    tick_offset = 0.0

    M1 = (A + P) / 2
    M2 = (P + B) / 2
    for M in (M1, M2):
        p1 = M - n * tick_half + u * tick_offset
        p2 = M + n * tick_half + u * tick_offset
        axp.plot([p1[0], p2[0]], [p1[1], p2[1]], color=chord_col, linewidth=2.0, solid_capstyle="round")

    # Right-angle marker at P between OP and AB
    u_op = unit(O - P)  # direction from P toward O
    u_ab = unit(AB)     # direction along chord
    s = 0.35            # size of marker
    corner = P + u_op * 0.02 + u_ab * 0.02
    v1 = corner + u_op * s
    v2 = v1 + u_ab * s
    v3 = corner + u_ab * s
    axp.plot([corner[0], v1[0]], [corner[1], v1[1]], color=perp_col, linewidth=2.0)
    axp.plot([v1[0], v2[0]], [v1[1], v2[1]], color=perp_col, linewidth=2.0)
    axp.plot([corner[0], v3[0]], [corner[1], v3[1]], color=perp_col, linewidth=2.0)

    # Limits with padding to fit all labels
    pad = 1.2
    axp.set_xlim(-R - pad, R + pad)
    axp.set_ylim(-R - pad, R + pad)

    return fig
