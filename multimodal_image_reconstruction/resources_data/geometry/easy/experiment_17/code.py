
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Arc, Rectangle

def GENERATE():
    fig = plt.figure(figsize=(7.2, 5.2), dpi=150)
    fig.patch.set_facecolor("white")
    plt.axis("equal")
    plt.axis("off")

    # Colors and styles
    charcoal = "#2B2B2B"
    gridc = "#E6E6E6"
    magenta = "#B0005A"
    slate_blue = "#4A6FA5"

    lw_main = 1.6
    lw_aux = 1.2

    # Points
    A = np.array([1.0, 1.0])
    B = np.array([9.0, 1.0])
    C = np.array([7.0, 6.0])
    D = np.array([3.0, 6.0])

    # Limits with padding
    xs = [A[0], B[0], C[0], D[0]]
    ys = [A[1], B[1], C[1], D[1]]
    pad = 1.0
    xmin, xmax = min(xs) - pad, max(xs) + pad
    ymin, ymax = min(ys) - pad, max(ys) + pad
    plt.xlim(xmin, xmax)
    plt.ylim(ymin, ymax)

    # Grid (faint light-gray square grid)
    step = 1.0
    for x in np.arange(np.floor(xmin), np.ceil(xmax) + 1e-9, step):
        plt.plot([x, x], [ymin, ymax], color=gridc, lw=0.8, zorder=0)
    for y in np.arange(np.floor(ymin), np.ceil(ymax) + 1e-9, step):
        plt.plot([xmin, xmax], [y, y], color=gridc, lw=0.8, zorder=0)

    # Trapezoid edges
    def seg(P, Q, **kw):
        plt.plot([P[0], Q[0]], [P[1], Q[1]], **kw)

    seg(A, B, color=charcoal, lw=lw_main, zorder=3)
    seg(B, C, color=charcoal, lw=lw_main, zorder=3)
    seg(C, D, color=charcoal, lw=lw_main, zorder=3)
    seg(D, A, color=charcoal, lw=lw_main, zorder=3)

    # Diagonals (thin dashed slate-blue)
    seg(A, C, color=slate_blue, lw=1.1, ls=(0, (4, 3)), zorder=2)
    seg(B, D, color=slate_blue, lw=1.1, ls=(0, (4, 3)), zorder=2)

    # Intersection E of diagonals AC and BD
    def line_intersection(P1, P2, P3, P4):
        x1, y1 = P1; x2, y2 = P2; x3, y3 = P3; x4, y4 = P4
        den = (x1-x2)*(y3-y4) - (y1-y2)*(x3-x4)
        if abs(den) < 1e-12:
            return None
        px = ((x1*y2 - y1*x2)*(x3-x4) - (x1-x2)*(x3*y4 - y3*x4)) / den
        py = ((x1*y2 - y1*x2)*(y3-y4) - (y1-y2)*(x3*y4 - y3*x4)) / den
        return np.array([px, py])

    E = line_intersection(A, C, B, D)

    # Perpendicular drops from C and D to AB (AB is horizontal y=1)
    H = np.array([C[0], A[1]])
    K = np.array([D[0], A[1]])
    seg(C, H, color=charcoal, lw=lw_aux, ls=(0, (4, 3)), zorder=1)
    seg(D, K, color=charcoal, lw=lw_aux, ls=(0, (4, 3)), zorder=1)

    # Right angle markers at H and K (small squares)
    def right_angle_marker(P, size=0.28, color=charcoal, lw=1.2):
        # For vertical drop to horizontal base: square in upper-right of point
        rect = Rectangle((P[0], P[1]), size, size, fill=False, edgecolor=color, lw=lw, zorder=4)
        plt.gca().add_patch(rect)

    right_angle_marker(H, size=0.28, color=charcoal, lw=1.2)
    right_angle_marker(K, size=0.28, color=charcoal, lw=1.2)

    # Tick marks on legs AD and BC (single tick each)
    def tick_on_segment(P, Q, t=0.5, length=0.28, color=charcoal, lw=1.6):
        v = Q - P
        M = P + t * v
        n = np.array([-v[1], v[0]])
        n_norm = np.linalg.norm(n)
        if n_norm < 1e-12:
            return
        n = n / n_norm
        p1 = M - (length/2) * n
        p2 = M + (length/2) * n
        plt.plot([p1[0], p2[0]], [p1[1], p2[1]], color=color, lw=lw, zorder=4)

    tick_on_segment(A, D, t=0.55, length=0.32, color=charcoal, lw=1.6)
    tick_on_segment(B, C, t=0.55, length=0.32, color=charcoal, lw=1.6)

    # Parallelism arrow marks on AB and CD (one arrow on each)
    def arrow_mark_on_segment(P, Q, t=0.55, size=0.22, color=charcoal, lw=1.4):
        v = Q - P
        vnorm = np.linalg.norm(v)
        if vnorm < 1e-12:
            return
        u = v / vnorm
        M = P + t * v
        # small chevron centered at M, pointing along u
        n = np.array([-u[1], u[0]])
        p_left = M - 0.55*size*u + 0.35*size*n
        p_tip  = M + 0.55*size*u
        p_right= M - 0.55*size*u - 0.35*size*n
        plt.plot([p_left[0], p_tip[0]], [p_left[1], p_tip[1]], color=color, lw=lw, zorder=4)
        plt.plot([p_right[0], p_tip[0]], [p_right[1], p_tip[1]], color=color, lw=lw, zorder=4)

    arrow_mark_on_segment(A, B, t=0.62, size=0.28, color=charcoal, lw=1.4)
    arrow_mark_on_segment(D, C, t=0.50, size=0.28, color=charcoal, lw=1.4)

    # Angle arcs at E for a pair of vertical angles (two small crossing arcs)
    if E is not None:
        # Determine directions of the two lines at E
        u1 = (A - E); u1 = u1 / np.linalg.norm(u1)
        u2 = (B - E); u2 = u2 / np.linalg.norm(u2)

        def angle_deg(vec):
            return np.degrees(np.arctan2(vec[1], vec[0]))

        a1 = angle_deg(u1)
        a2 = angle_deg(u2)

        # Ensure arc spans the smaller angle between a1 and a2
        def small_arc(a_start, a_end):
            d = (a_end - a_start) % 360
            if d > 180:
                a_start, a_end = a_end, a_start
                d = (a_end - a_start) % 360
            return a_start, a_start + d

        s1, e1 = small_arc(a1, a2)
        r = 0.55
        arc1 = Arc((E[0], E[1]), 2*r, 2*r, angle=0, theta1=s1, theta2=e1,
                   color=magenta, lw=1.6, zorder=5)
        plt.gca().add_patch(arc1)

        # Opposite (vertical) angle arc: add 180 degrees
        s2, e2 = s1 + 180, e1 + 180
        arc2 = Arc((E[0], E[1]), 2*r, 2*r, angle=0, theta1=s2, theta2=e2,
                   color=magenta, lw=1.6, zorder=5)
        plt.gca().add_patch(arc2)

    # Point labels (small black text slightly offset outward)
    def label_point(P, text, offset):
        plt.text(P[0] + offset[0], P[1] + offset[1], text, fontsize=9, color="black",
                 ha="center", va="center", zorder=6)

    label_point(A, "A", (-0.25, -0.25))
    label_point(B, "B", (0.25, -0.25))
    label_point(C, "C", (0.25, 0.25))
    label_point(D, "D", (-0.25, 0.25))

    if E is not None:
        plt.plot(E[0], E[1], marker="o", ms=2.8, color=charcoal, zorder=5)
        label_point(E, "E", (0.25, 0.15))

    label_point(H, "H", (0.0, -0.35))
    label_point(K, "K", (0.0, -0.35))

    return plt.gcf()
