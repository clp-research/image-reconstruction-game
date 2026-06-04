
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Arc, Polygon

def GENERATE():
    # Colors
    teal = "#0F4C5C"
    gray = "#B0B0B0"
    orange = "#F18F01"

    # Figure
    fig = plt.figure(figsize=(8, 4.8), facecolor="white")
    plt.axis("equal")
    plt.axis("off")

    # Points (chosen to match description)
    A = np.array([1.0, 2.0])
    C = np.array([7.2, 2.0])
    B = np.array([5.6, 4.6])

    # Angle bisector direction at C between CA and CB
    u1 = (A - C)
    u1 = u1 / np.linalg.norm(u1)
    u2 = (B - C)
    u2 = u2 / np.linalg.norm(u2)
    bis_dir = u1 + u2
    bis_dir = bis_dir / np.linalg.norm(bis_dir)

    # Point E on bisector ray
    E = C + 3.2 * bis_dir

    # Foot D of perpendicular from A to line through C along bisector
    v = bis_dir
    t = np.dot(A - C, v)
    D = C + t * v

    # Points F on CA and G on CB with CF = CG
    CF_len = 2.0
    F = C + CF_len * u1
    G = C + CF_len * u2

    # Draw triangle edges
    plt.plot([A[0], C[0]], [A[1], C[1]], color=teal, lw=2.5)
    plt.plot([A[0], B[0]], [A[1], B[1]], color=teal, lw=2.5)
    plt.plot([B[0], C[0]], [B[1], C[1]], color=teal, lw=2.5)

    # Angle bisector ray CE (dashed)
    ray_end = C + 4.2 * bis_dir
    plt.plot([C[0], ray_end[0]], [C[1], ray_end[1]], color=gray, lw=2, ls="--")

    # Segment AD
    plt.plot([A[0], D[0]], [A[1], D[1]], color=teal, lw=2.5)

    # Segments DF and DG
    plt.plot([D[0], F[0]], [D[1], F[1]], color=teal, lw=2.2)
    plt.plot([D[0], G[0]], [D[1], G[1]], color=teal, lw=2.2)

    # Point markers
    pts = {"A": A, "B": B, "C": C, "D": D, "E": E, "F": F, "G": G}
    for p in pts.values():
        plt.scatter(p[0], p[1], s=35, c="black", zorder=5)

    # Angle arc at C between CA and CB
    def angle_of(vec):
        return np.degrees(np.arctan2(vec[1], vec[0]))

    ang1 = angle_of(A - C)
    ang2 = angle_of(B - C)
    # Ensure arc goes the smaller way
    a1, a2 = ang1, ang2
    diff = (a2 - a1) % 360
    if diff > 180:
        a1, a2 = a2, a1
        diff = (a2 - a1) % 360
    arc = Arc((C[0], C[1]), width=1.0, height=1.0, angle=0,
              theta1=a1, theta2=a1 + diff, color=orange, lw=2.5)
    plt.gca().add_patch(arc)

    # Label ∠ACB near arc
    mid_ang = np.radians(a1 + diff / 2.0)
    arc_label_pos = C + 0.85 * np.array([np.cos(mid_ang), np.sin(mid_ang)])
    plt.text(arc_label_pos[0] + 0.05, arc_label_pos[1] + 0.05, "∠ACB",
             fontsize=12, fontfamily="sans-serif", color=orange)

    # Right-angle square at D for AD ⟂ CE
    # Build small square using directions along CE and along AD
    v_ce = bis_dir
    v_ad = (A - D)
    v_ad = v_ad / np.linalg.norm(v_ad)
    s = 0.22
    p1 = D + s * v_ce
    p2 = p1 + s * v_ad
    p3 = D + s * v_ad
    square = Polygon([D, p1, p2, p3], closed=True, fill=False, edgecolor=orange, lw=2.2)
    plt.gca().add_patch(square)

    # Tick marks on CF and CG (single tick each)
    def draw_tick(P, Q, tick_len=0.18, color=teal, lw=2.0):
        mid = (P + Q) / 2.0
        d = Q - P
        d = d / np.linalg.norm(d)
        n = np.array([-d[1], d[0]])
        a = mid - (tick_len / 2.0) * n
        b = mid + (tick_len / 2.0) * n
        plt.plot([a[0], b[0]], [a[1], b[1]], color=color, lw=lw)

    draw_tick(C, F, color=teal, lw=2.0)
    draw_tick(C, G, color=teal, lw=2.0)

    # Labels with slight offsets
    def label(name, P, dx, dy):
        plt.text(P[0] + dx, P[1] + dy, name, fontsize=12,
                 fontfamily="sans-serif", color="black")

    label("A", A, -0.25, -0.25)
    label("B", B, 0.10, 0.10)
    label("C", C, 0.12, -0.25)
    label("D", D, -0.30, 0.10)
    label("E", E, 0.10, 0.10)
    label("F", F, -0.30, -0.10)
    label("G", G, 0.10, 0.05)

    # Limits with padding so everything fits
    all_pts = np.vstack(list(pts.values()) + [ray_end])
    xmin, ymin = all_pts.min(axis=0)
    xmax, ymax = all_pts.max(axis=0)
    pad_x = 0.8
    pad_y = 0.8
    plt.xlim(xmin - pad_x, xmax + pad_x)
    plt.ylim(ymin - pad_y, ymax + pad_y)

    return plt.gcf()
