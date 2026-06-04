
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Arc, Polygon, Rectangle

def GENERATE():
    # Colors
    bg = "#FFF9E8"
    dark = "#2F3A45"
    teal = "#0B6B6F"
    purple = "#6B4EA1"
    orange = "#D47A1F"
    crimson = "#B61E3B"
    gray = "#6E7781"

    # Geometry helpers
    def line_intersection(p1, p2, p3, p4):
        x1, y1 = p1; x2, y2 = p2; x3, y3 = p3; x4, y4 = p4
        den = (x1-x2)*(y3-y4) - (y1-y2)*(x3-x4)
        if abs(den) < 1e-12:
            return None
        px = ((x1*y2 - y1*x2)*(x3-x4) - (x1-x2)*(x3*y4 - y3*x4)) / den
        py = ((x1*y2 - y1*x2)*(y3-y4) - (y1-y2)*(x3*y4 - y3*x4)) / den
        return np.array([px, py], dtype=float)

    def foot_point_to_line(p, a, b):
        p = np.array(p, float); a = np.array(a, float); b = np.array(b, float)
        ab = b - a
        t = np.dot(p - a, ab) / np.dot(ab, ab)
        return a + t * ab

    def circle_line_intersections(center, r, a, b):
        c = np.array(center, float)
        a = np.array(a, float); b = np.array(b, float)
        d = b - a
        f = a - c
        A = np.dot(d, d)
        B = 2 * np.dot(f, d)
        C = np.dot(f, f) - r*r
        disc = B*B - 4*A*C
        if disc < -1e-10:
            return []
        disc = max(0.0, disc)
        s = np.sqrt(disc)
        t1 = (-B - s) / (2*A)
        t2 = (-B + s) / (2*A)
        p1 = a + t1 * d
        p2 = a + t2 * d
        return [(t1, p1), (t2, p2)]

    def angle_of(v):
        return np.degrees(np.arctan2(v[1], v[0]))

    # Points
    A = np.array([-5.0, 0.0])
    B = np.array([ 5.0, 0.0])
    C = np.array([ 3.2, 3.0])
    D = np.array([-3.2, 3.0])

    # Intersection E of diagonals AC and BD
    E = line_intersection(A, C, B, D)

    # Feet of perpendiculars from E to AB and CD
    H = foot_point_to_line(E, A, B)  # AB is horizontal
    K = foot_point_to_line(E, D, C)  # CD is horizontal

    # Midpoints of legs AD and BC
    M = (A + D) / 2.0
    N = (B + C) / 2.0

    # Circle centered at E with radius EH
    r = float(np.linalg.norm(E - H))

    # Intersections with diagonal AC: P closer to A, Q closer to C
    inter = circle_line_intersections(E, r, A, C)
    pts = [p for (t, p) in inter]
    if len(pts) == 2:
        dA = [np.linalg.norm(p - A) for p in pts]
        P = pts[int(np.argmin(dA))]
        Q = pts[int(np.argmax(dA))]
    elif len(pts) == 1:
        P = pts[0]
        Q = pts[0]
    else:
        # Fallback (should not happen)
        P = (A + E) / 2.0
        Q = (C + E) / 2.0

    # Figure
    fig = plt.figure(figsize=(9, 6), dpi=120, facecolor=bg)
    axp = fig.add_axes([0.06, 0.08, 0.88, 0.86])
    axp.set_facecolor(bg)

    # Limits with padding
    all_pts = np.vstack([A, B, C, D, E, H, K, M, N, P, Q])
    xmin, ymin = all_pts.min(axis=0)
    xmax, ymax = all_pts.max(axis=0)
    padx = 1.2
    pady = 1.0
    axp.set_xlim(xmin - padx, xmax + padx)
    axp.set_ylim(ymin - pady, ymax + pady)
    axp.set_aspect('equal', adjustable='box')

    # Axes styling (2D coordinate plane)
    for spine in axp.spines.values():
        spine.set_color(dark)
        spine.set_linewidth(1.0)
    axp.tick_params(colors=dark, labelsize=12, width=1.0)
    axp.grid(False)

    # Optional faint trapezoid fill
    trap = Polygon([A, B, C, D], closed=True, facecolor=teal, edgecolor='none', alpha=0.08, zorder=0)
    axp.add_patch(trap)

    # Trapezoid outline
    axp.plot([A[0], B[0]], [A[1], B[1]], color=teal, lw=2)
    axp.plot([B[0], C[0]], [B[1], C[1]], color=teal, lw=2)
    axp.plot([C[0], D[0]], [C[1], D[1]], color=teal, lw=2)
    axp.plot([D[0], A[0]], [D[1], A[1]], color=teal, lw=2)

    # Diagonals
    axp.plot([A[0], C[0]], [A[1], C[1]], color=purple, lw=2)
    axp.plot([B[0], D[0]], [B[1], D[1]], color=purple, lw=2)

    # Perpendiculars EH and EK (dashed orange)
    axp.plot([E[0], H[0]], [E[1], H[1]], color=orange, lw=2, dashes=(6, 4))
    axp.plot([E[0], K[0]], [E[1], K[1]], color=orange, lw=2, dashes=(6, 4))

    # Segment HK (dotted gray)
    axp.plot([H[0], K[0]], [H[1], K[1]], color=gray, lw=2, dashes=(2, 4))

    # Mid-segment MN (dark-slate)
    axp.plot([M[0], N[0]], [M[1], N[1]], color=dark, lw=2)

    # Circle omega
    circ = Circle((E[0], E[1]), r, fill=False, edgecolor=crimson, lw=2)
    axp.add_patch(circ)

    # Radii EP and EQ
    axp.plot([E[0], P[0]], [E[1], P[1]], color=crimson, lw=2)
    axp.plot([E[0], Q[0]], [E[1], Q[1]], color=crimson, lw=2)

    # Right-angle boxes at H and K (0.25 unit squares)
    s = 0.25
    # At H: AB horizontal, EH vertical -> box in +x,+y from H
    axp.add_patch(Rectangle((H[0], H[1]), s, s, fill=False, edgecolor=dark, lw=1.5))
    # At K: CD horizontal, EK vertical -> box in +x,-y from K
    axp.add_patch(Rectangle((K[0], K[1]-s), s, s, fill=False, edgecolor=dark, lw=1.5))

    # Angle arc for ∠PEQ at E
    v1 = P - E
    v2 = Q - E
    a1 = angle_of(v1)
    a2 = angle_of(v2)
    # Ensure smallest positive sweep
    sweep = (a2 - a1) % 360.0
    if sweep > 180.0:
        a1, a2 = a2, a1
        sweep = (a2 - a1) % 360.0
    arc = Arc((E[0], E[1]), 1.2, 1.2, angle=0, theta1=a1, theta2=a1 + sweep, color=crimson, lw=2)
    axp.add_patch(arc)

    # Points (small filled circles, r=4px -> convert to points^2 via scatter)
    def draw_point(Pt, color=dark, z=5):
        axp.scatter([Pt[0]], [Pt[1]], s=36, c=color, edgecolors=dark, linewidths=0.8, zorder=z)

    for pt in [A, B, C, D]:
        draw_point(pt, color=dark, z=6)
    for pt in [E, H, K, M, N, P, Q]:
        draw_point(pt, color=dark, z=7)

    # Labels
    def label(text, pt, dx, dy):
        axp.text(pt[0] + dx, pt[1] + dy, text, fontsize=14, color=dark, family="sans-serif")

    label("A", A, -0.35, -0.45)
    label("B", B,  0.15, -0.45)
    label("C", C,  0.15,  0.15)
    label("D", D, -0.45,  0.15)
    label("E", E,  0.15,  0.10)
    label("H", H,  0.15, -0.45)
    label("K", K,  0.15,  0.15)
    label("M", M, -0.55,  0.05)
    label("N", N,  0.15,  0.05)
    label("P", P, -0.55, -0.10)
    label("Q", Q,  0.15,  0.10)

    # omega label near upper-right arc
    omega_pos = E + np.array([0.9*r, 0.6*r])
    label("ω", omega_pos, 0.0, 0.0)

    # theta label near arc
    midang = np.radians(a1 + sweep/2.0)
    theta_pos = E + 0.85 * np.array([np.cos(midang), np.sin(midang)])
    axp.text(theta_pos[0] + 0.05, theta_pos[1] + 0.05, "θ", fontsize=14, color=crimson, family="sans-serif")

    return fig
