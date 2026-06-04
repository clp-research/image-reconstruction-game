
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle, Arc

def GENERATE():
    # Colors
    navy = "#1d2b44"
    gray = "#8a8f99"
    magenta = "#b0126b"
    green = "#1f8a5b"
    bg = "#f6f1e6"          # light cream
    shade = "#d7f0f2"       # pale cyan

    # Points
    A = (0.0, 0.0)
    B = (7.0, 0.0)
    C = (5.0, 4.0)
    D = (0.0, 4.0)
    E = (6.0, 2.0)
    F = (0.0, 2.0)
    X = (2.5, 2.0)
    H = (2.5, 0.0)
    K = (2.5, 4.0)
    O = (1.25, 3.0)
    r = np.sqrt((O[0]-F[0])**2 + (O[1]-F[1])**2)

    fig = plt.figure(figsize=(8.2, 5.2), facecolor=bg)
    axp = fig.add_axes([0.06, 0.08, 0.90, 0.88])
    axp.set_facecolor(bg)

    # Optional shading: quadrilateral ABXF
    poly_abxf = Polygon([A, B, X, F], closed=True, facecolor=shade, edgecolor='none', alpha=0.20, zorder=0)
    axp.add_patch(poly_abxf)

    # Trapezoid ABCD
    axp.plot([A[0], B[0]], [A[1], B[1]], color=navy, lw=2.2, zorder=3)
    axp.plot([B[0], C[0]], [B[1], C[1]], color=navy, lw=2.2, zorder=3)
    axp.plot([C[0], D[0]], [C[1], D[1]], color=navy, lw=2.2, zorder=3)
    axp.plot([D[0], A[0]], [D[1], A[1]], color=navy, lw=2.2, zorder=3)

    # EF segment
    axp.plot([F[0], E[0]], [F[1], E[1]], color=navy, lw=2.0, zorder=3)

    # Diagonal AC
    axp.plot([A[0], C[0]], [A[1], C[1]], color=navy, lw=2.0, zorder=3)

    # Perpendiculars XH and XK (dashed)
    axp.plot([X[0], H[0]], [X[1], H[1]], color=gray, lw=1.6, ls=(0, (4, 4)), zorder=2)
    axp.plot([X[0], K[0]], [X[1], K[1]], color=gray, lw=1.6, ls=(0, (4, 4)), zorder=2)

    # Right-angle markers at H and K
    s = 0.28
    # At H: between AB (horizontal) and XH (vertical)
    axp.plot([H[0], H[0] + s, H[0] + s, H[0]],
             [H[1], H[1], H[1] + s, H[1] + s],
             color=gray, lw=1.4, zorder=4)
    # At K: between CD (horizontal) and XK (vertical)
    axp.plot([K[0], K[0] + s, K[0] + s, K[0]],
             [K[1], K[1], K[1] - s, K[1] - s],
             color=gray, lw=1.4, zorder=4)

    # Circle with diameter FK
    circ = Circle(O, r, fill=False, edgecolor=magenta, lw=2.0, zorder=1)
    axp.add_patch(circ)

    # Chords FX and XK (magenta, slightly thinner)
    axp.plot([F[0], X[0]], [F[1], X[1]], color=magenta, lw=1.7, zorder=4)
    axp.plot([X[0], K[0]], [X[1], K[1]], color=magenta, lw=1.7, zorder=4)

    # Segments BX and DX
    axp.plot([B[0], X[0]], [B[1], X[1]], color=navy, lw=2.0, zorder=3)
    axp.plot([D[0], X[0]], [D[1], X[1]], color=navy, lw=2.0, zorder=3)

    # Points and labels
    pts = {
        "A": A, "B": B, "C": C, "D": D,
        "E": E, "F": F, "X": X, "H": H, "K": K, "O": O
    }
    for name, (px, py) in pts.items():
        axp.add_patch(Circle((px, py), 0.07, facecolor="black", edgecolor="black", lw=0.0, zorder=5))

    # Label offsets
    off = {
        "A": (-0.18, -0.28),
        "B": (0.10, -0.28),
        "C": (0.10, 0.10),
        "D": (-0.22, 0.10),
        "E": (0.10, 0.10),
        "F": (-0.22, 0.10),
        "X": (0.10, -0.22),
        "H": (0.10, -0.28),
        "K": (0.10, 0.10),
        "O": (0.10, 0.10),
    }
    for name, (px, py) in pts.items():
        dx, dy = off.get(name, (0.08, 0.08))
        axp.text(px + dx, py + dy, name, fontsize=10, fontfamily="serif", color="black", zorder=6)

    # Optional tiny note (M=X)
    axp.text(X[0] + 0.18, X[1] + 0.18, "(M=X)", fontsize=7.5, fontfamily="serif", color=gray, zorder=6)

    # Angle arc for ∠BXD at X
    v1 = np.array([B[0] - X[0], B[1] - X[1]])
    v2 = np.array([D[0] - X[0], D[1] - X[1]])
    a1 = (np.degrees(np.arctan2(v1[1], v1[0])) + 360) % 360
    a2 = (np.degrees(np.arctan2(v2[1], v2[0])) + 360) % 360
    # choose smaller arc
    diff = (a2 - a1) % 360
    if diff > 180:
        start, end = a2, a1
        extent = (a1 - a2) % 360
    else:
        start, end = a1, a2
        extent = diff
    arc_r = 0.55
    arc = Arc(X, 2*arc_r, 2*arc_r, angle=0, theta1=start, theta2=start+extent,
              color=green, lw=2.0, zorder=6)
    axp.add_patch(arc)

    # Theta label just outside arc, at mid-angle
    mid = (start + extent/2.0) % 360
    tx = X[0] + (arc_r + 0.18) * np.cos(np.radians(mid))
    ty = X[1] + (arc_r + 0.18) * np.sin(np.radians(mid))
    axp.text(tx, ty, r"$\theta$", fontsize=12, fontfamily="serif", color=green, zorder=7)

    # Axes styling / limits
    axp.set_aspect('equal', adjustable='box')
    axp.set_xlim(-0.8, 7.8)
    axp.set_ylim(-0.8, 4.8)
    axp.set_xticks([])
    axp.set_yticks([])
    for spine in axp.spines.values():
        spine.set_visible(False)

    return fig
