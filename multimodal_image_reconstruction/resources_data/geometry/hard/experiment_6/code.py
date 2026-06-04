
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Arc, Polygon

def GENERATE():
    # Colors and styles
    navy = '#0b1f4b'
    dark_teal = '#0b5d5d'
    crimson = '#b00020'

    fig = plt.figure(figsize=(8.2, 6.2), dpi=150)
    plt.figure(fig.number)
    ax = plt.gca()
    ax.set_facecolor('white')
    ax.grid(False)

    # Points
    A = np.array([-2.0, 0.0])
    B = np.array([ 3.0, 0.0])
    C = np.array([ 4.0, 2.0])
    D = np.array([ 1.0, 4.0])
    E = np.array([-2.0, 2.0])

    pts = {'A': A, 'B': B, 'C': C, 'D': D, 'E': E}

    # Helper: line intersection (infinite lines)
    def line_intersection(p1, p2, p3, p4):
        x1, y1 = p1; x2, y2 = p2; x3, y3 = p3; x4, y4 = p4
        den = (x1-x2)*(y3-y4) - (y1-y2)*(x3-x4)
        if abs(den) < 1e-12:
            return None
        px = ((x1*y2 - y1*x2)*(x3-x4) - (x1-x2)*(x3*y4 - y3*x4)) / den
        py = ((x1*y2 - y1*x2)*(y3-y4) - (y1-y2)*(x3*y4 - y3*x4)) / den
        return np.array([px, py])

    # Polygon ABCDE
    poly = np.vstack([A, B, C, D, E])
    ax.add_patch(Polygon(poly, closed=True, fill=False, edgecolor=navy, linewidth=3.0, joinstyle='round'))

    # Diagonals AC and BD
    ax.plot([A[0], C[0]], [A[1], C[1]], color=dark_teal, linewidth=1.6)
    ax.plot([B[0], D[0]], [B[1], D[1]], color=dark_teal, linewidth=1.6)

    # Intersection X
    X = line_intersection(A, C, B, D)
    pts['X'] = X

    # Perpendicular from X to AB (x-axis), foot H
    H = np.array([X[0], 0.0])
    pts['H'] = H
    ax.plot([X[0], H[0]], [X[1], H[1]], color=dark_teal, linewidth=1.6)

    # Right angle marker at H between AB (horizontal) and XH (vertical)
    s = 0.22
    ax.plot([H[0], H[0] + s], [H[1], H[1]], color=crimson, linewidth=1.8)
    ax.plot([H[0] + s, H[0] + s], [H[1], H[1] + s], color=crimson, linewidth=1.8)
    ax.plot([H[0] + s, H[0]], [H[1] + s, H[1] + s], color=crimson, linewidth=1.8)

    # Midpoints M of CD and N of AE
    M = (C + D) / 2.0
    N = (A + E) / 2.0
    pts['M'] = M
    pts['N'] = N

    # Segment MN (crimson)
    ax.plot([M[0], N[0]], [M[1], N[1]], color=crimson, linewidth=2.2)

    # Circle omega with diameter MN
    O = (M + N) / 2.0
    r = np.linalg.norm(M - N) / 2.0
    ax.add_patch(Circle(O, r, fill=False, edgecolor=dark_teal, linewidth=1.4))

    # Intersections of circle with diagonal AC: solve for t on A + t(C-A)
    v = C - A
    w = A - O
    a = np.dot(v, v)
    b = 2.0 * np.dot(w, v)
    c = np.dot(w, w) - r*r
    disc = b*b - 4*a*c
    disc = max(disc, 0.0)
    sqrt_disc = np.sqrt(disc)
    t1 = (-b - sqrt_disc) / (2*a)
    t2 = (-b + sqrt_disc) / (2*a)
    P1 = A + t1 * v
    P2 = A + t2 * v

    # Label closer to A as P
    if np.linalg.norm(P1 - A) <= np.linalg.norm(P2 - A):
        P, Q = P1, P2
    else:
        P, Q = P2, P1
    pts['P'] = P
    pts['Q'] = Q

    # Segments HP and HQ
    ax.plot([H[0], P[0]], [H[1], P[1]], color=dark_teal, linewidth=1.4)
    ax.plot([H[0], Q[0]], [H[1], Q[1]], color=dark_teal, linewidth=1.4)

    # Highlight chord PQ
    ax.plot([P[0], Q[0]], [P[1], Q[1]], color=crimson, linewidth=2.2)

    # Angle arc at H for ∠PHQ
    def angle_of(vec):
        return np.degrees(np.arctan2(vec[1], vec[0]))

    vHP = P - H
    vHQ = Q - H
    ang1 = angle_of(vHP)
    ang2 = angle_of(vHQ)

    # Ensure small arc between angles
    def wrap(a):
        a = a % 360.0
        return a

    a1 = wrap(ang1)
    a2 = wrap(ang2)
    d = (a2 - a1) % 360.0
    if d > 180.0:
        # swap to take the smaller arc
        a1, a2 = a2, a1
        d = (a2 - a1) % 360.0

    arc_r = 0.45
    ax.add_patch(Arc((H[0], H[1]), 2*arc_r, 2*arc_r, angle=0, theta1=a1, theta2=a1 + d,
                     color=crimson, linewidth=1.6))

    # Label phi near H
    mid_ang = np.radians(a1 + d/2.0)
    phi_pos = H + (arc_r + 0.18) * np.array([np.cos(mid_ang), np.sin(mid_ang)])
    ax.text(phi_pos[0], phi_pos[1], 'φ', fontsize=13, fontstyle='italic', fontfamily='serif',
            color=crimson, ha='center', va='center')

    # Optional: lightly dash extensions of diagonals beyond polygon
    def extend_segment(p, q, factor=0.35):
        dvec = q - p
        p_ext = p - factor * dvec
        q_ext = q + factor * dvec
        return p_ext, q_ext

    Aext, Cext = extend_segment(A, C, factor=0.35)
    Bext, Dext = extend_segment(B, D, factor=0.35)
    ax.plot([Aext[0], A[0]], [Aext[1], A[1]], color=dark_teal, linewidth=1.0, linestyle=(0, (3, 3)), alpha=0.6)
    ax.plot([C[0], Cext[0]], [C[1], Cext[1]], color=dark_teal, linewidth=1.0, linestyle=(0, (3, 3)), alpha=0.6)
    ax.plot([Bext[0], B[0]], [Bext[1], B[1]], color=dark_teal, linewidth=1.0, linestyle=(0, (3, 3)), alpha=0.6)
    ax.plot([D[0], Dext[0]], [D[1], Dext[1]], color=dark_teal, linewidth=1.0, linestyle=(0, (3, 3)), alpha=0.6)

    # Plot points as small black dots and labels (italic serif)
    label_offsets = {
        'A': (-0.18, -0.28),
        'B': ( 0.12, -0.28),
        'C': ( 0.12,  0.12),
        'D': ( 0.12,  0.12),
        'E': (-0.22,  0.12),
        'X': ( 0.10,  0.12),
        'H': ( 0.10, -0.28),
        'M': ( 0.12,  0.12),
        'N': (-0.22,  0.12),
        'P': (-0.22, -0.05),
        'Q': ( 0.12,  0.10),
    }

    for name, p in pts.items():
        ax.plot(p[0], p[1], 'o', color='black', markersize=3.8)
        dx, dy = label_offsets.get(name, (0.1, 0.1))
        ax.text(p[0] + dx, p[1] + dy, name, fontsize=12, fontstyle='italic', fontfamily='serif',
                color='black', ha='left', va='bottom')

    # Limits and aspect
    all_xy = np.vstack([A, B, C, D, E, X, H, M, N, P, Q, Aext, Cext, Bext, Dext])
    xmin, ymin = all_xy.min(axis=0)
    xmax, ymax = all_xy.max(axis=0)
    pad = 0.8
    ax.set_xlim(xmin - pad, xmax + pad)
    ax.set_ylim(ymin - pad, ymax + pad)
    ax.set_aspect('equal', adjustable='box')

    # Clean axes
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)

    return fig
