
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Arc, Circle

def GENERATE():
    fig = plt.figure(figsize=(6.5, 6.5), dpi=150)
    fig.patch.set_facecolor("white")
    axp = plt.gca()
    axp.set_aspect("equal", adjustable="box")
    axp.set_facecolor("white")

    # Light-gray grid
    axp.grid(True, color="#e6e6e6", linewidth=0.8)

    # Geometry setup
    O = np.array([0.0, 0.0])
    R = 1.0

    # Choose A, B so chord slopes upward left-to-right
    angA = np.deg2rad(210)
    angB = np.deg2rad(330)
    A = O + R * np.array([np.cos(angA), np.sin(angA)])
    B = O + R * np.array([np.cos(angB), np.sin(angB)])

    # Choose T on the arc between A and B (minor arc, not endpoints)
    angT = np.deg2rad(285)
    T = O + R * np.array([np.cos(angT), np.sin(angT)])

    # Circle
    circle = Circle((O[0], O[1]), R, fill=False, edgecolor="#2aa6a6", linewidth=2.5)
    axp.add_patch(circle)

    # Chord AB
    axp.plot([A[0], B[0]], [A[1], B[1]], color="#0b1f3a", linewidth=3.0, solid_capstyle="round")

    # Radii OA and OB
    axp.plot([O[0], A[0]], [O[1], A[1]], color="#8a8a8a", linewidth=1.5)
    axp.plot([O[0], B[0]], [O[1], B[1]], color="#8a8a8a", linewidth=1.5)

    # Segments TA and TB
    axp.plot([T[0], A[0]], [T[1], A[1]], color="#0b6b3a", linewidth=2.0)
    axp.plot([T[0], B[0]], [T[1], B[1]], color="#0b6b3a", linewidth=2.0)

    # Points
    axp.scatter([A[0], B[0], T[0], O[0]], [A[1], B[1], T[1], O[1]], s=22, color="black", zorder=5)

    # Labels with slight offsets
    def offset_label(P, text, dx, dy):
        axp.text(P[0] + dx, P[1] + dy, text, fontsize=12, color="black",
                 family="sans-serif", ha="center", va="center")

    offset_label(A, "A", -0.08, -0.10)
    offset_label(B, "B", 0.08, -0.10)
    offset_label(T, "T", 0.00, 0.12)

    # Central angle arc at O between OA and OB
    theta1 = np.rad2deg(angA) % 360
    theta2 = np.rad2deg(angB) % 360
    # Ensure arc is the smaller one from A to B (via increasing angle)
    d = (theta2 - theta1) % 360
    if d > 180:
        theta1, theta2 = theta2, theta1
        d = (theta2 - theta1) % 360

    arc_r = 0.22
    arc_O = Arc((O[0], O[1]), 2*arc_r, 2*arc_r, angle=0, theta1=theta1, theta2=theta2,
                color="#f28c28", linewidth=2.0)
    axp.add_patch(arc_O)

    # Label θ near central arc
    mid_ang = np.deg2rad((theta1 + d/2) % 360)
    theta_pos = O + (arc_r + 0.08) * np.array([np.cos(mid_ang), np.sin(mid_ang)])
    axp.text(theta_pos[0], theta_pos[1], "θ", fontsize=12, color="black",
             family="sans-serif", ha="center", va="center")

    # Inscribed angle arc at T between TA and TB
    vA = A - T
    vB = B - T
    angTA = (np.rad2deg(np.arctan2(vA[1], vA[0])) + 360) % 360
    angTB = (np.rad2deg(np.arctan2(vB[1], vB[0])) + 360) % 360
    dT = (angTB - angTA) % 360
    if dT > 180:
        angTA, angTB = angTB, angTA
        dT = (angTB - angTA) % 360

    arcT_r = 0.18
    arc_T = Arc((T[0], T[1]), 2*arcT_r, 2*arcT_r, angle=0, theta1=angTA, theta2=angTB,
                color="#7a3db8", linewidth=2.0)
    axp.add_patch(arc_T)

    # Label ½θ near inscribed arc
    midT = np.deg2rad((angTA + dT/2) % 360)
    half_pos = T + (arcT_r + 0.08) * np.array([np.cos(midT), np.sin(midT)])
    axp.text(half_pos[0], half_pos[1], "½θ", fontsize=12, color="black",
             family="sans-serif", ha="center", va="center")

    # Limits and ticks
    pad = 0.35
    axp.set_xlim(-R - pad, R + pad)
    axp.set_ylim(-R - pad, R + pad)
    axp.set_xticks(np.linspace(-1.2, 1.2, 7))
    axp.set_yticks(np.linspace(-1.2, 1.2, 7))
    axp.tick_params(labelsize=9, colors="#666666")

    return plt.gcf()
