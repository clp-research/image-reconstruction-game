
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Arc, Circle, Polygon

def GENERATE():
    fig = plt.figure(figsize=(8, 6), dpi=150)
    plt.rcParams.update({"font.size": 12, "font.family": "sans-serif"})
    ax = plt.gca()
    ax.set_aspect('equal', adjustable='box')
    ax.grid(False)

    # Points
    A = np.array([0.0, 0.0])
    B = np.array([7.0, 1.0])
    D = np.array([2.0, 5.0])
    C = B + (D - A)  # (9,6)

    # Helpers
    def proj_point_to_line(P, X, Y):
        v = Y - X
        t = np.dot(P - X, v) / np.dot(v, v)
        return X + t * v

    def line_intersection(P1, P2, Q1, Q2):
        # intersection of infinite lines P1P2 and Q1Q2
        x1, y1 = P1; x2, y2 = P2
        x3, y3 = Q1; x4, y4 = Q2
        den = (x1-x2)*(y3-y4) - (y1-y2)*(x3-x4)
        if abs(den) < 1e-12:
            return None
        px = ((x1*y2 - y1*x2)*(x3-x4) - (x1-x2)*(x3*y4 - y3*x4)) / den
        py = ((x1*y2 - y1*x2)*(y3-y4) - (y1-y2)*(x3*y4 - y3*x4)) / den
        return np.array([px, py])

    def circle_line_intersections(center, r, P1, P2):
        # returns intersection points of circle with infinite line P1P2
        d = P2 - P1
        f = P1 - center
        a = np.dot(d, d)
        b = 2 * np.dot(f, d)
        c = np.dot(f, f) - r*r
        disc = b*b - 4*a*c
        if disc < -1e-10:
            return []
        disc = max(0.0, disc)
        s = np.sqrt(disc)
        t1 = (-b - s) / (2*a)
        t2 = (-b + s) / (2*a)
        I1 = P1 + t1 * d
        I2 = P1 + t2 * d
        if np.allclose(I1, I2):
            return [I1]
        return [I1, I2]

    def draw_right_angle_box(H, line_dir, perp_dir, size=0.25, color="#0aa6a6", lw=1.2):
        # line_dir and perp_dir should be unit vectors along the two perpendicular rays from H
        u = line_dir / (np.linalg.norm(line_dir) + 1e-12)
        v = perp_dir / (np.linalg.norm(perp_dir) + 1e-12)
        p1 = H + u * size
        p2 = p1 + v * size
        p3 = H + v * size
        poly = Polygon([H, p1, p2, p3], closed=True, fill=False, edgecolor=color, linewidth=lw)
        ax.add_patch(poly)

    def tick_mark_at_midpoint(P, Q, M, length=0.25, color="black", lw=1.2):
        # draw a small tick centered at M, perpendicular to segment PQ
        v = Q - P
        n = np.array([-v[1], v[0]])
        n = n / (np.linalg.norm(n) + 1e-12)
        t1 = M - n * (length/2)
        t2 = M + n * (length/2)
        plt.plot([t1[0], t2[0]], [t1[1], t2[1]], color=color, linewidth=lw)

    # Styles
    main_color = "#0b1f4b"   # dark navy
    diag_color = "#7a7a7a"   # gray
    teal = "#0aa6a6"
    maroon = "#7a1f2b"
    purple = "#6a2ca0"
    olive = "#6b7d1a"
    orange = "#d97a00"

    lw_main = 2.0
    lw_aux = 1.2

    # Parallelogram edges
    for P, Q in [(A, B), (B, C), (C, D), (D, A)]:
        plt.plot([P[0], Q[0]], [P[1], Q[1]], color=main_color, linewidth=lw_main)

    # Diagonals
    plt.plot([A[0], C[0]], [A[1], C[1]], color=diag_color, linewidth=lw_aux, linestyle=(0, (4, 4)))
    plt.plot([B[0], D[0]], [B[1], D[1]], color=diag_color, linewidth=lw_aux, linestyle=(0, (4, 4)))

    # Intersection O of diagonals
    O = line_intersection(A, C, B, D)
    plt.scatter([O[0]], [O[1]], s=18, color="black", zorder=5)

    # Feet of perpendiculars to AC
    H = proj_point_to_line(B, A, C)
    K = proj_point_to_line(D, A, C)

    # Perpendicular segments
    plt.plot([B[0], H[0]], [B[1], H[1]], color=teal, linewidth=lw_aux, linestyle=(0, (4, 4)))
    plt.plot([D[0], K[0]], [D[1], K[1]], color=teal, linewidth=lw_aux, linestyle=(0, (4, 4)))

    # Right-angle boxes at H and K
    ac_dir = (C - A)
    bh_dir = (B - H)
    dk_dir = (D - K)
    draw_right_angle_box(H, ac_dir, bh_dir, size=0.28, color=teal, lw=lw_aux)
    draw_right_angle_box(K, ac_dir, dk_dir, size=0.28, color=teal, lw=lw_aux)

    # Midpoints M and N
    M = (A + B) / 2
    N = (C + D) / 2

    # Segment MN
    plt.plot([M[0], N[0]], [M[1], N[1]], color=maroon, linewidth=lw_main)

    # Circle omega with diameter MN
    center = (M + N) / 2
    r = np.linalg.norm(N - M) / 2
    circ = Circle(center, r, fill=False, edgecolor=purple, linewidth=lw_aux)
    ax.add_patch(circ)

    # Intersections of omega with AC: P closer to A, Q farther
    inters = circle_line_intersections(center, r, A, C)
    if len(inters) == 2:
        dists = [np.linalg.norm(pt - A) for pt in inters]
        P, Q = (inters[0], inters[1]) if dists[0] <= dists[1] else (inters[1], inters[0])
    elif len(inters) == 1:
        P = Q = inters[0]
    else:
        P = A + 0.3*(C-A)
        Q = A + 0.7*(C-A)

    plt.scatter([P[0], Q[0]], [P[1], Q[1]], s=22, color="black", zorder=6)

    # Segments BP and DQ
    plt.plot([B[0], P[0]], [B[1], P[1]], color=olive, linewidth=lw_main)
    plt.plot([D[0], Q[0]], [D[1], Q[1]], color=olive, linewidth=lw_main)

    # Angle arc at O for angle BOD
    v1 = B - O
    v2 = D - O
    ang1 = np.degrees(np.arctan2(v1[1], v1[0]))
    ang2 = np.degrees(np.arctan2(v2[1], v2[0]))
    # choose smaller arc
    a1 = ang1 % 360
    a2 = ang2 % 360
    diff = (a2 - a1) % 360
    if diff > 180:
        start, end = a2, a1
    else:
        start, end = a1, a2
    arc_r = 0.7
    arc = Arc((O[0], O[1]), 2*arc_r, 2*arc_r, angle=0, theta1=start, theta2=end,
              color=orange, linewidth=lw_aux)
    ax.add_patch(arc)

    # theta label near arc midpoint
    mid = np.radians(((start + end) / 2) % 360)
    theta_pos = O + np.array([np.cos(mid), np.sin(mid)]) * (arc_r + 0.18)
    plt.text(theta_pos[0], theta_pos[1], r"$\theta$", color=orange, fontsize=12, ha="center", va="center")

    # Tick marks at midpoints M and N on AB and CD
    tick_mark_at_midpoint(A, B, M, length=0.28, color="black", lw=lw_aux)
    tick_mark_at_midpoint(C, D, N, length=0.28, color="black", lw=lw_aux)

    # Labels (slightly offset)
    def label(pt, s, dx=0.12, dy=0.12, ha="left", va="bottom"):
        plt.text(pt[0] + dx, pt[1] + dy, s, fontsize=12, ha=ha, va=va, color="black")

    label(A, "A", dx=-0.25, dy=-0.25, ha="right", va="top")
    label(B, "B", dx=0.18, dy=-0.18, ha="left", va="top")
    label(C, "C", dx=0.18, dy=0.12, ha="left", va="bottom")
    label(D, "D", dx=-0.18, dy=0.12, ha="right", va="bottom")
    label(O, "O", dx=0.12, dy=0.12, ha="left", va="bottom")
    label(H, "H", dx=0.12, dy=-0.18, ha="left", va="top")
    label(K, "K", dx=-0.12, dy=0.12, ha="right", va="bottom")
    label(M, "M", dx=-0.12, dy=-0.22, ha="right", va="top")
    label(N, "N", dx=0.12, dy=0.12, ha="left", va="bottom")
    label(P, "P", dx=-0.12, dy=0.12, ha="right", va="bottom")
    label(Q, "Q", dx=0.12, dy=-0.12, ha="left", va="top")

    # Limits with padding so everything fits
    pts = np.vstack([A, B, C, D, O, H, K, M, N, P, Q, center])
    xmin, ymin = pts.min(axis=0)
    xmax, ymax = pts.max(axis=0)
    pad_x = 1.2
    pad_y = 1.2
    plt.xlim(xmin - pad_x, xmax + pad_x)
    plt.ylim(ymin - pad_y, ymax + pad_y)

    # Clean axes
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)

    return fig
