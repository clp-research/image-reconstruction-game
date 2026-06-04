
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Arc, Rectangle

def GENERATE():
    # Points
    A = np.array([1.2, 1.5])
    B = np.array([7.8, 1.1])
    C = np.array([6.6, 5.9])

    # Colors
    teal = "#0F4C5C"
    orange = "#F4A261"
    violet = "#6D28D9"
    grid_col = (0.0, 0.0, 0.0, 0.10)

    # Figure
    fig = plt.figure(figsize=(7.2, 5.4), dpi=150)
    plt.gca().set_facecolor("white")

    # Limits with padding
    pts = np.vstack([A, B, C])
    xmin, ymin = pts.min(axis=0) - np.array([1.2, 1.2])
    xmax, ymax = pts.max(axis=0) + np.array([1.2, 1.2])
    plt.xlim(xmin, xmax)
    plt.ylim(ymin, ymax)
    plt.gca().set_aspect('equal', adjustable='box')

    # Grid (light gray, 10% opacity)
    plt.grid(True, color=grid_col, linewidth=1.0)

    # Triangle edges
    lw_main = 3.0
    plt.plot([A[0], B[0]], [A[1], B[1]], color=teal, linewidth=lw_main)
    plt.plot([B[0], C[0]], [B[1], C[1]], color=teal, linewidth=lw_main)
    plt.plot([C[0], A[0]], [C[1], A[1]], color=teal, linewidth=lw_main)

    # Foot of perpendicular from C to AB
    AB = B - A
    t = np.dot(C - A, AB) / np.dot(AB, AB)
    D = A + t * AB

    # Perpendicular direction
    perp = np.array([-AB[1], AB[0]])
    perp = perp / np.linalg.norm(perp)

    # Dashed construction line through C perpendicular to AB, with short extensions beyond D
    ext = 1.2
    P1 = D - ext * perp
    P2 = D + ext * perp
    plt.plot([P1[0], P2[0]], [P1[1], P2[1]],
             color=orange, linewidth=2.2, linestyle=(0, (6, 6)))

    # Segment CD (solid teal)
    plt.plot([C[0], D[0]], [C[1], D[1]], color=teal, linewidth=lw_main)

    # Right angle marker at D between CD and AB (small violet square)
    u = AB / np.linalg.norm(AB)          # along AB
    v = (C - D) / np.linalg.norm(C - D)  # along CD
    s = 0.35
    corner = D
    p1 = corner + s * u
    p2 = corner + s * u + s * v
    p3 = corner + s * v
    plt.plot([corner[0], p1[0]], [corner[1], p1[1]], color=violet, linewidth=2.2)
    plt.plot([p1[0], p2[0]], [p1[1], p2[1]], color=violet, linewidth=2.2)
    plt.plot([p2[0], p3[0]], [p2[1], p3[1]], color=violet, linewidth=2.2)

    # Tick marks on AD and DB (one each)
    def tick_on_segment(P, Q, length=0.22, offset=0.0, color=teal, lw=2.4):
        mid = (P + Q) / 2.0
        d = Q - P
        d = d / np.linalg.norm(d)
        n = np.array([-d[1], d[0]])
        mid = mid + offset * n
        a = mid - (length / 2) * n
        b = mid + (length / 2) * n
        plt.plot([a[0], b[0]], [a[1], b[1]], color=color, linewidth=lw)

    tick_on_segment(A, D, color=teal)
    tick_on_segment(D, B, color=teal)

    # Points and labels
    def draw_point(P, label, dx=0.12, dy=0.12):
        plt.scatter([P[0]], [P[1]], s=45, color=teal, zorder=5)
        plt.text(P[0] + dx, P[1] + dy, label, fontsize=12, color="black")

    draw_point(A, "A", dx=-0.25, dy=0.15)
    draw_point(B, "B", dx=0.12, dy=-0.25)
    draw_point(C, "C", dx=0.12, dy=0.12)
    draw_point(D, "D", dx=0.12, dy=-0.25)

    # Angle arc at C between CA and CB, labeled ∠C
    v1 = A - C
    v2 = B - C
    ang1 = np.degrees(np.arctan2(v1[1], v1[0]))
    ang2 = np.degrees(np.arctan2(v2[1], v2[0]))
    # Ensure arc is the smaller one
    a1, a2 = ang1, ang2
    diff = (a2 - a1) % 360
    if diff > 180:
        a1, a2 = a2, a1
        diff = (a2 - a1) % 360
    r = 0.85
    arc = Arc((C[0], C[1]), 2*r, 2*r, angle=0, theta1=a1, theta2=a1+diff,
              color=violet, linewidth=2.4)
    plt.gca().add_patch(arc)

    # Label ∠C near the arc
    midang = np.radians(a1 + diff/2)
    label_pos = C + (r + 0.25) * np.array([np.cos(midang), np.sin(midang)])
    plt.text(label_pos[0], label_pos[1], "∠C", fontsize=12, color=violet)

    # Clean axes
    plt.gca().set_xticks(np.arange(np.floor(xmin), np.ceil(xmax)+1, 1))
    plt.gca().set_yticks(np.arange(np.floor(ymin), np.ceil(ymax)+1, 1))
    plt.gca().tick_params(labelsize=9)
    for spine in plt.gca().spines.values():
        spine.set_visible(False)

    return plt.gcf()
