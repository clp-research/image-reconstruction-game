
import matplotlib.pyplot as plt
import numpy as np

def GENERATE():
    # Canvas
    fig = plt.figure(figsize=(10, 6), facecolor="#F3F1ED")
    ax = plt.gca()
    ax.set_facecolor("#F3F1ED")
    ax.set_aspect('equal', adjustable='box')
    ax.axis('off')

    stroke = "#2B2B2B"
    aux = "#8B3A3A"
    diag_label = "#444444"

    # Points (chosen to match described layout)
    A = np.array([1.2, 1.2])
    B = np.array([8.6, 1.2])
    C = np.array([9.4, 5.2])
    D = np.array([2.0, 5.8])

    def line_intersection(p1, p2, p3, p4):
        x1, y1 = p1; x2, y2 = p2; x3, y3 = p3; x4, y4 = p4
        den = (x1-x2)*(y3-y4) - (y1-y2)*(x3-x4)
        if abs(den) < 1e-12:
            return None
        px = ((x1*y2 - y1*x2)*(x3-x4) - (x1-x2)*(x3*y4 - y3*x4)) / den
        py = ((x1*y2 - y1*x2)*(y3-y4) - (y1-y2)*(x3*y4 - y3*x4)) / den
        return np.array([px, py])

    E = line_intersection(A, C, B, D)

    # Helper: draw segment
    def seg(P, Q, color=stroke, lw=2.2, ls='-'):
        ax.plot([P[0], Q[0]], [P[1], Q[1]], color=color, lw=lw, ls=ls, solid_capstyle='round')

    # Quadrilateral
    seg(A, B)
    seg(B, C)
    seg(C, D)
    seg(D, A)

    # Diagonals
    seg(A, C, lw=2.2)
    seg(B, D, lw=2.2)

    # Point E
    ax.scatter([E[0]], [E[1]], s=28, color=stroke, zorder=5)

    # Labels (serif)
    font = dict(fontfamily='serif', fontsize=14, color=stroke)
    def label(P, txt, dx=0.0, dy=0.0, ha='center', va='center', fs=14, col=stroke):
        ax.text(P[0]+dx, P[1]+dy, txt, ha=ha, va=va,
                fontfamily='serif', fontsize=fs, color=col)

    label(A, "A", dx=-0.25, dy=-0.25, ha='right', va='top')
    label(B, "B", dx=0.25, dy=-0.25, ha='left', va='top')
    label(C, "C", dx=0.25, dy=0.25, ha='left', va='bottom')
    label(D, "D", dx=-0.25, dy=0.25, ha='right', va='bottom')
    label(E, "E", dx=0.18, dy=0.18, ha='left', va='bottom', fs=13)

    # Optional diagonal labels
    mid_AC = (A + C) / 2
    mid_BD = (B + D) / 2
    label(mid_AC, "AC", dx=0.0, dy=0.25, fs=11, col=diag_label)
    label(mid_BD, "BD", dx=0.0, dy=-0.25, fs=11, col=diag_label)

    # Tick marks on a segment at a given point
    def tick_at(P, Q, at_point, n=1, size=0.18, gap=0.10, lw=2.0, color=stroke):
        v = Q - P
        v = v / np.linalg.norm(v)
        perp = np.array([-v[1], v[0]])
        # place n ticks centered at at_point, offset along segment direction
        offsets = []
        if n == 1:
            offsets = [0.0]
        else:
            # symmetric offsets
            start = -(n-1)/2.0
            offsets = [(start + i) * gap for i in range(n)]
        for t in offsets:
            c = at_point + v * t
            p1 = c - perp * size
            p2 = c + perp * size
            ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color=color, lw=lw, solid_capstyle='round')

    # Ticks indicating AE = EC (one tick each)
    tick_at(A, C, (A + E) / 2, n=1, size=0.16, lw=2.0, color=stroke)
    tick_at(A, C, (E + C) / 2, n=1, size=0.16, lw=2.0, color=stroke)

    # Double ticks indicating BE = ED (two ticks each)
    tick_at(B, D, (B + E) / 2, n=2, size=0.16, gap=0.12, lw=2.0, color=stroke)
    tick_at(B, D, (E + D) / 2, n=2, size=0.16, gap=0.12, lw=2.0, color=stroke)

    # Angle arc at E between rays to P and Q
    def angle_arc(Ept, P, Q, r=0.55, lw=2.0, color=stroke, n_arcs=1, arc_gap=0.10):
        v1 = P - Ept
        v2 = Q - Ept
        a1 = np.arctan2(v1[1], v1[0])
        a2 = np.arctan2(v2[1], v2[0])

        # normalize to smallest positive sweep
        def wrap(a):
            return (a + 2*np.pi) % (2*np.pi)
        a1w, a2w = wrap(a1), wrap(a2)
        d = (a2w - a1w) % (2*np.pi)
        if d > np.pi:
            # go the other way
            a1w, a2w = a2w, a1w
            d = (a2w - a1w) % (2*np.pi)

        thetas = np.linspace(a1w, a1w + d, 80)
        for k in range(n_arcs):
            rr = r + k * arc_gap
            xs = Ept[0] + rr * np.cos(thetas)
            ys = Ept[1] + rr * np.sin(thetas)
            ax.plot(xs, ys, color=color, lw=lw, solid_capstyle='round')

    # Single-arc pair: ∠AEB and ∠CED
    angle_arc(E, A, B, r=0.55, lw=2.0, color=stroke, n_arcs=1)
    angle_arc(E, C, D, r=0.55, lw=2.0, color=stroke, n_arcs=1)

    # Double-arc pair: ∠BEC and ∠DEA
    angle_arc(E, B, C, r=0.70, lw=2.0, color=stroke, n_arcs=2, arc_gap=0.10)
    angle_arc(E, D, A, r=0.70, lw=2.0, color=stroke, n_arcs=2, arc_gap=0.10)

    # Limits with padding
    pts = np.vstack([A, B, C, D, E])
    xmin, ymin = pts.min(axis=0)
    xmax, ymax = pts.max(axis=0)
    pad_x = 0.9
    pad_y = 0.9
    ax.set_xlim(xmin - pad_x, xmax + pad_x)
    ax.set_ylim(ymin - pad_y, ymax + pad_y)

    return plt.gcf()
