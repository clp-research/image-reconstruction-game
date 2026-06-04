
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Arc, Polygon, Rectangle

def GENERATE():
    fig = plt.figure(figsize=(7.2, 7.2), dpi=140)
    ax = plt.gca()
    ax.set_aspect('equal', adjustable='box')
    ax.set_facecolor('white')

    # Colors
    navy = '#0b1f3a'
    charcoal = '#333333'
    magenta = '#b000b5'
    teal = '#0aa6a6'
    orange = '#d97706'
    gray = '#7a7a7a'
    gridc = '#e6e6e6'

    # Octagon vertices (circumradius 4)
    r = 4.0
    angles = np.deg2rad(np.arange(0, 360, 45))
    pts = np.c_[r*np.cos(angles), r*np.sin(angles)]
    labels = list("ABCDEFGH")
    A, B, C, D, E, F, G, H = pts
    O = np.array([0.0, 0.0])

    # Grid (light)
    ax.grid(True, color=gridc, linewidth=0.8)
    ax.set_axisbelow(True)

    # Octagon boundary
    poly = Polygon(pts, closed=True, fill=False, edgecolor=navy, linewidth=2.6, joinstyle='round')
    ax.add_patch(poly)

    # Center point O
    ax.plot([0], [0], marker='o', markersize=4.5, color=navy, zorder=5)

    # Diagonals AC and EG (dashed)
    ax.plot([A[0], C[0]], [A[1], C[1]], linestyle=(0, (4, 4)), color=charcoal, linewidth=1.2, alpha=0.75)
    ax.plot([E[0], G[0]], [E[1], G[1]], linestyle=(0, (4, 4)), color=charcoal, linewidth=1.2, alpha=0.75)

    # Chord BH (magenta)
    ax.plot([B[0], H[0]], [B[1], H[1]], color=magenta, linewidth=2.2)

    # Line l through O perpendicular to BH (magenta dashed)
    v = H - B
    n = np.array([-v[1], v[0]])
    n = n / np.linalg.norm(n)
    L = 6.2
    p1, p2 = O - L*n, O + L*n
    ax.plot([p1[0], p2[0]], [p1[1], p2[1]], linestyle=(0, (4, 4)), color=magenta, linewidth=1.2, alpha=0.85)

    # Right angle marker at O between BH and l
    u = v / np.linalg.norm(v)
    w = n
    s = 0.45
    corner = O + 0.05*u + 0.05*w
    rect = Polygon([corner, corner + s*u, corner + s*u + s*w, corner + s*w],
                   closed=True, fill=False, edgecolor=magenta, linewidth=1.2)
    ax.add_patch(rect)

    # Midpoint M of BH
    M = (B + H) / 2.0
    ax.plot([M[0]], [M[1]], marker='o', markersize=6.5, color=teal, zorder=6)

    # Circle omega centered at M with radius MB (BH is diameter)
    R = np.linalg.norm(B - M)
    circ = Circle((M[0], M[1]), R, fill=False, edgecolor=teal, linewidth=1.8)
    ax.add_patch(circ)

    # Intersections of circle with diagonal AC (line x+y=4)
    # Parametrize line: (t, 4-t)
    # Solve (t-2sqrt2)^2 + (4-t)^2 = 16
    s2 = np.sqrt(2)
    a = 2.0
    b = -8.0
    c = 16.0 - 8.0*s2
    disc = b*b - 4*a*c
    disc = max(disc, 0.0)
    t1 = (-b - np.sqrt(disc)) / (2*a)
    t2 = (-b + np.sqrt(disc)) / (2*a)
    P = np.array([t1, 4.0 - t1])
    Q = np.array([t2, 4.0 - t2])

    # Ensure P nearer A, Q nearer C
    if np.linalg.norm(P - A) > np.linalg.norm(Q - A):
        P, Q = Q, P

    # Draw segments BP and HQ (orange)
    ax.plot([B[0], P[0]], [B[1], P[1]], color=orange, linewidth=2.0)
    ax.plot([H[0], Q[0]], [H[1], Q[1]], color=orange, linewidth=2.0)

    # Chords PQ (thin teal) and BQ (thin gray)
    ax.plot([P[0], Q[0]], [P[1], Q[1]], color=teal, linewidth=1.2, alpha=0.95)
    ax.plot([B[0], Q[0]], [B[1], Q[1]], color=gray, linewidth=1.1, alpha=0.9)

    # Mark points P and Q
    ax.plot([P[0]], [P[1]], marker='o', markersize=4.8, color=teal, zorder=6)
    ax.plot([Q[0]], [Q[1]], marker='o', markersize=4.8, color=teal, zorder=6)

    # Angle theta = angle PBH at B (arc from BP to BH)
    v1 = P - B
    v2 = H - B
    ang1 = np.degrees(np.arctan2(v1[1], v1[0]))
    ang2 = np.degrees(np.arctan2(v2[1], v2[0]))

    def wrap(a):
        a = a % 360.0
        return a

    a1, a2 = wrap(ang1), wrap(ang2)
    # choose the smaller sweep
    d = (a2 - a1) % 360.0
    if d > 180:
        start, end = a2, a1
        sweep = (a1 - a2) % 360.0
    else:
        start, end = a1, a2
        sweep = d

    arc_r = 0.85
    arc = Arc((B[0], B[1]), 2*arc_r, 2*arc_r, angle=0, theta1=start, theta2=start+sweep,
              color=orange, linewidth=1.8)
    ax.add_patch(arc)

    # Label theta near arc midpoint
    midang = np.deg2rad(start + sweep/2.0)
    tpos = B + (arc_r + 0.25) * np.array([np.cos(midang), np.sin(midang)])
    ax.text(tpos[0], tpos[1], r'$\theta$', color=orange, fontsize=12, ha='center', va='center')

    # Labels for vertices and special points
    offsets = {
        'A': (0.25, -0.25),
        'B': (0.25, 0.20),
        'C': (-0.15, 0.30),
        'D': (-0.45, 0.20),
        'E': (-0.45, -0.25),
        'F': (-0.45, -0.35),
        'G': (-0.10, -0.45),
        'H': (0.25, -0.35),
    }
    for lab, p in zip(labels, pts):
        dx, dy = offsets.get(lab, (0.2, 0.2))
        ax.text(p[0] + dx, p[1] + dy, lab, fontsize=11, color=navy)

    ax.text(O[0] + 0.18, O[1] - 0.35, 'O', fontsize=11, color=navy)
    ax.text(M[0] + 0.18, M[1] + 0.18, 'M', fontsize=11, color=teal)
    ax.text(P[0] + 0.18, P[1] + 0.18, 'P', fontsize=11, color=teal)
    ax.text(Q[0] + 0.18, Q[1] + 0.18, 'Q', fontsize=11, color=teal)

    # Limits and clean axes
    pad = 1.2
    ax.set_xlim(-r - pad, r + pad)
    ax.set_ylim(-r - pad, r + pad)
    ax.set_xticks(np.arange(-5, 6, 1))
    ax.set_yticks(np.arange(-5, 6, 1))
    for spine in ax.spines.values():
        spine.set_visible(False)
    ax.tick_params(labelsize=9, color='#999999')

    return fig
