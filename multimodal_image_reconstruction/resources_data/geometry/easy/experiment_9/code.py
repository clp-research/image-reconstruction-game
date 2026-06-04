
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Arc

def GENERATE():
    # Colors and styles
    main_col = "#2F3B45"
    arc_col = "#B23A48"
    dash_col = "#8A8F98"
    lw_main = 2.5
    lw_arc = 2.0
    lw_dash = 2.0

    # Geometry (units)
    A = np.array([0.0, 0.0])
    B = np.array([10.0, 0.0])
    D = np.array([2.0, 4.0])
    C = np.array([8.0, 4.0])

    # Intersection E of diagonals AC and BD
    def line_intersection(P1, P2, Q1, Q2):
        x1, y1 = P1
        x2, y2 = P2
        x3, y3 = Q1
        x4, y4 = Q2
        den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
        if abs(den) < 1e-12:
            return None
        px = ((x1*y2 - y1*x2) * (x3 - x4) - (x1 - x2) * (x3*y4 - y3*x4)) / den
        py = ((x1*y2 - y1*x2) * (y3 - y4) - (y1 - y2) * (x3*y4 - y3*x4)) / den
        return np.array([px, py])

    E = line_intersection(A, C, B, D)

    fig = plt.figure(figsize=(10, 6), facecolor="white")
    plt.axis("equal")
    plt.axis("off")

    # Limits with generous margins
    pts = np.vstack([A, B, C, D, E])
    xmin, ymin = pts.min(axis=0)
    xmax, ymax = pts.max(axis=0)
    mx = (xmax - xmin) * 0.18 + 0.8
    my = (ymax - ymin) * 0.22 + 0.8
    plt.xlim(xmin - mx, xmax + mx)
    plt.ylim(ymin - my, ymax + my)

    # Optional faint grid (10% opacity)
    x0, x1 = plt.xlim()
    y0, y1 = plt.ylim()
    gx = np.arange(np.floor(x0), np.ceil(x1) + 1, 1.0)
    gy = np.arange(np.floor(y0), np.ceil(y1) + 1, 1.0)
    for x in gx:
        plt.plot([x, x], [y0, y1], color="#C9CDD3", lw=1.0, alpha=0.10, zorder=0)
    for y in gy:
        plt.plot([x0, x1], [y, y], color="#C9CDD3", lw=1.0, alpha=0.10, zorder=0)

    # Trapezoid edges
    def seg(P, Q, **kw):
        plt.plot([P[0], Q[0]], [P[1], Q[1]], **kw)

    seg(A, B, color=main_col, lw=lw_main, solid_capstyle="round", zorder=2)
    seg(B, C, color=main_col, lw=lw_main, solid_capstyle="round", zorder=2)
    seg(C, D, color=main_col, lw=lw_main, solid_capstyle="round", zorder=2)
    seg(D, A, color=main_col, lw=lw_main, solid_capstyle="round", zorder=2)

    # Diagonals
    seg(A, C, color=main_col, lw=lw_main, solid_capstyle="round", zorder=2)
    seg(B, D, color=main_col, lw=lw_main, solid_capstyle="round", zorder=2)

    # Vertex markers and labels
    def point(P, label, offset):
        plt.scatter([P[0]], [P[1]], s=36, color="black", zorder=5)
        plt.text(P[0] + offset[0], P[1] + offset[1], label,
                 fontsize=11, fontfamily="sans-serif", color="black",
                 ha="center", va="center", zorder=6)

    point(A, "A", (-0.35, -0.35))
    point(B, "B", (0.35, -0.35))
    point(C, "C", (0.35, 0.35))
    point(D, "D", (-0.35, 0.35))
    point(E, "E", (0.35, 0.10))

    # Tick marks (6 px) perpendicular to segment direction
    def tick_on_segment(P, Q, t=0.5, n=1, length_px=6, color=main_col, lw=2.0):
        P = np.array(P, dtype=float)
        Q = np.array(Q, dtype=float)
        v = Q - P
        if np.linalg.norm(v) < 1e-12:
            return
        u = v / np.linalg.norm(v)
        perp = np.array([-u[1], u[0]])

        # Convert pixel length to data length at current scale
        ax = plt.gca()
        fig = plt.gcf()
        fig.canvas.draw()
        bbox = ax.get_window_extent().transformed(fig.dpi_scale_trans.inverted())
        width_in, height_in = bbox.width, bbox.height
        xlim = ax.get_xlim()
        ylim = ax.get_ylim()
        dx_per_px = (xlim[1] - xlim[0]) / (width_in * fig.dpi)
        dy_per_px = (ylim[1] - ylim[0]) / (height_in * fig.dpi)
        data_len = length_px * np.sqrt((perp[0]*dx_per_px)**2 + (perp[1]*dy_per_px)**2)
        half = 0.5 * data_len

        center = P + t * v
        # multiple ticks: spread slightly along the segment direction
        spread = 0.18  # in data units along segment direction (small)
        for k in range(n):
            shift = (k - (n - 1) / 2.0) * spread
            c = center + shift * u
            p1 = c - half * perp
            p2 = c + half * perp
            plt.plot([p1[0], p2[0]], [p1[1], p2[1]],
                     color=color, lw=lw, solid_capstyle="round", zorder=4)

    # One tick on AE and CE
    tick_on_segment(A, E, t=0.55, n=1, color=main_col, lw=2.0)
    tick_on_segment(C, E, t=0.55, n=1, color=main_col, lw=2.0)

    # Two ticks on BE and DE
    tick_on_segment(B, E, t=0.55, n=2, color=main_col, lw=2.0)
    tick_on_segment(D, E, t=0.55, n=2, color=main_col, lw=2.0)

    # Angle arcs at E between rays EA-EB and EC-ED
    def angle_of(vec):
        return np.degrees(np.arctan2(vec[1], vec[0]))

    def arc_between(center, v1, v2, radius, color=arc_col, lw=lw_arc):
        a1 = angle_of(v1)
        a2 = angle_of(v2)
        # choose the smaller sweep
        d = (a2 - a1) % 360.0
        if d > 180.0:
            a1, a2 = a2, a1
            d = (a2 - a1) % 360.0
        arc = Arc((center[0], center[1]), 2*radius, 2*radius,
                  angle=0, theta1=a1, theta2=a1 + d,
                  color=color, lw=lw, zorder=3)
        plt.gca().add_patch(arc)
        mid = np.radians(a1 + d/2.0)
        pos = center + (radius + 0.25) * np.array([np.cos(mid), np.sin(mid)])
        return pos

    r = 0.85
    pos1 = arc_between(E, A - E, B - E, r)
    pos2 = arc_between(E, C - E, D - E, r)

    plt.text(pos1[0], pos1[1], "x", color=arc_col, fontsize=12,
             fontfamily="sans-serif", ha="center", va="center", zorder=6)
    plt.text(pos2[0], pos2[1], "x", color=arc_col, fontsize=12,
             fontfamily="sans-serif", ha="center", va="center", zorder=6)

    return plt.gcf()
