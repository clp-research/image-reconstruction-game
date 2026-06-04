
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Arc

def GENERATE():
    # Colors
    dark_teal = '#0b5d5b'
    med_gray = '#7f7f7f'
    muted_orange = '#d08a3c'
    purple = '#6a3d9a'
    black = '#000000'

    fig = plt.figure(figsize=(8, 6), dpi=150)
    ax = plt.gca()
    ax.set_aspect('equal', adjustable='box')
    ax.axis('off')

    # Points
    A = np.array([0.0, 0.0])
    B = np.array([6.0, 0.0])
    C = np.array([7.0, 3.0])
    D = np.array([4.0, 2.0])
    E = np.array([5.0, 6.0])
    F = np.array([1.0, 4.0])

    pts = {'A': A, 'B': B, 'C': C, 'D': D, 'E': E, 'F': F}

    # Helper functions
    def line_intersection(p1, p2, p3, p4):
        x1, y1 = p1; x2, y2 = p2; x3, y3 = p3; x4, y4 = p4
        den = (x1-x2)*(y3-y4) - (y1-y2)*(x3-x4)
        if abs(den) < 1e-12:
            return None
        px = ((x1*y2 - y1*x2)*(x3-x4) - (x1-x2)*(x3*y4 - y3*x4)) / den
        py = ((x1*y2 - y1*x2)*(y3-y4) - (y1-y2)*(x3*y4 - y3*x4)) / den
        return np.array([px, py])

    def project_point_to_line(P, A0, B0):
        v = B0 - A0
        t = np.dot(P - A0, v) / np.dot(v, v)
        return A0 + t * v, t

    def right_angle_marker(vertex, along1, along2, size=0.25, lw=1.2, color=black):
        v1 = along1 - vertex
        v2 = along2 - vertex
        n1 = v1 / (np.linalg.norm(v1) + 1e-12)
        n2 = v2 / (np.linalg.norm(v2) + 1e-12)
        p1 = vertex + size * n1
        p2 = vertex + size * n2
        p3 = p1 + size * n2
        ax.plot([p1[0], p3[0]], [p1[1], p3[1]], color=color, lw=lw)
        ax.plot([p2[0], p3[0]], [p2[1], p3[1]], color=color, lw=lw)

    def circle_line_intersections(center, radius, P0, P1):
        d = P1 - P0
        f = P0 - center
        a = np.dot(d, d)
        b = 2 * np.dot(f, d)
        c = np.dot(f, f) - radius**2
        disc = b*b - 4*a*c
        if disc < -1e-10:
            return []
        disc = max(0.0, disc)
        s = np.sqrt(disc)
        t1 = (-b - s) / (2*a)
        t2 = (-b + s) / (2*a)
        return [P0 + t1*d, P0 + t2*d], [t1, t2]

    def angle_of(v):
        return np.degrees(np.arctan2(v[1], v[0]))

    # 1) Hexagon
    poly = np.vstack([A, B, C, D, E, F, A])
    ax.plot(poly[:, 0], poly[:, 1], color=dark_teal, lw=2.0)

    # 2) Diagonals AD and BE, intersection X
    ax.plot([A[0], D[0]], [A[1], D[1]], color=med_gray, lw=1.2)
    ax.plot([B[0], E[0]], [B[1], E[1]], color=med_gray, lw=1.2)
    X = line_intersection(A, D, B, E)
    pts['X'] = X

    # 3) Perpendiculars from X to AB and EF
    P, tP = project_point_to_line(X, A, B)
    Q, tQ = project_point_to_line(X, E, F)
    pts['P'] = P
    pts['Q'] = Q
    ax.plot([X[0], P[0]], [X[1], P[1]], color=med_gray, lw=1.2)
    ax.plot([X[0], Q[0]], [X[1], Q[1]], color=med_gray, lw=1.2)
    right_angle_marker(P, A, X, size=0.22, lw=1.2, color=black)
    right_angle_marker(Q, E, X, size=0.22, lw=1.2, color=black)

    # 4) Midpoints M of BC and N of DE
    M = 0.5 * (B + C)
    N = 0.5 * (D + E)
    pts['M'] = M
    pts['N'] = N
    ax.scatter([M[0], N[0]], [M[1], N[1]], s=18, color=black, zorder=5)

    # 5) Circle omega with diameter MN
    O = 0.5 * (M + N)
    r = 0.5 * np.linalg.norm(N - M)
    circ = Circle((O[0], O[1]), r, fill=False, lw=1.2, edgecolor=muted_orange)
    ax.add_patch(circ)

    # 6) Segments XM and XN; intersections U and V with omega (other than M,N)
    ax.plot([X[0], M[0]], [X[1], M[1]], color=med_gray, lw=1.2)
    ax.plot([X[0], N[0]], [X[1], N[1]], color=med_gray, lw=1.2)

    # Intersect circle with line through X and M
    (intsXM, tvalsXM) = circle_line_intersections(O, r, X, M)
    # choose intersection on ray from X through M that is not M
    U = None
    if len(intsXM) == 2:
        # parameterization X + t*(M-X), where t=1 at M
        d = M - X
        for pt, t in zip(intsXM, tvalsXM):
            # convert to ray parameter u where pt = X + u*(M-X)
            # since P0=X, P1=M, t is already u
            if t > 1.0001:
                U = pt
        if U is None:
            # fallback: pick the one farthest from M
            U = intsXM[int(np.argmax([np.linalg.norm(p - M) for p in intsXM]))]
    else:
        U = M.copy()
    pts['U'] = U

    (intsXN, tvalsXN) = circle_line_intersections(O, r, X, N)
    V = None
    if len(intsXN) == 2:
        for pt, t in zip(intsXN, tvalsXN):
            if t > 1.0001:
                V = pt
        if V is None:
            V = intsXN[int(np.argmax([np.linalg.norm(p - N) for p in intsXN]))]
    else:
        V = N.copy()
    pts['V'] = V

    ax.scatter([U[0], V[0]], [U[1], V[1]], s=18, color=black, zorder=6)

    # 7) Chord UV and connect P-U, Q-V
    ax.plot([U[0], V[0]], [U[1], V[1]], color=med_gray, lw=1.2)
    ax.plot([P[0], U[0]], [P[1], U[1]], color=med_gray, lw=1.2)
    ax.plot([Q[0], V[0]], [Q[1], V[1]], color=med_gray, lw=1.2)

    # 8) Angle arc at X for angle UXV, label theta
    v1 = U - X
    v2 = V - X
    a1 = angle_of(v1)
    a2 = angle_of(v2)
    # choose smaller sweep
    diff = (a2 - a1) % 360.0
    if diff > 180.0:
        # swap to get smaller
        a1, a2 = a2, a1
        diff = (a2 - a1) % 360.0
    arc_r = 0.65
    arc = Arc((X[0], X[1]), 2*arc_r, 2*arc_r, angle=0, theta1=a1, theta2=a1+diff,
              lw=1.4, color=purple)
    ax.add_patch(arc)

    # theta label near arc midpoint
    amid = np.radians(a1 + diff/2.0)
    tpos = X + (arc_r + 0.18) * np.array([np.cos(amid), np.sin(amid)])
    ax.text(tpos[0], tpos[1], r'$\theta$', fontsize=10, color=purple, family='sans-serif')

    # Point labels (offsets)
    offsets = {
        'A': (-0.25, -0.35),
        'B': (0.10, -0.35),
        'C': (0.15, 0.10),
        'D': (-0.35, -0.10),
        'E': (0.10, 0.15),
        'F': (-0.35, 0.10),
        'X': (0.10, -0.25),
        'P': (0.10, -0.30),
        'Q': (0.10, 0.10),
        'M': (0.10, 0.10),
        'N': (0.10, 0.10),
        'U': (0.10, 0.10),
        'V': (0.10, 0.10),
    }

    # Draw small dots for key points (except polygon vertices already implied)
    ax.scatter([X[0], P[0], Q[0]], [X[1], P[1], Q[1]], s=14, color=black, zorder=6)

    for name, p in pts.items():
        dx, dy = offsets.get(name, (0.1, 0.1))
        ax.text(p[0] + dx, p[1] + dy, name, fontsize=9, color=black, family='sans-serif')

    # Limits with padding
    all_xy = np.array(list(pts.values()) + [A, B, C, D, E, F])
    xmin, ymin = all_xy.min(axis=0)
    xmax, ymax = all_xy.max(axis=0)
    pad_x = 0.9
    pad_y = 0.9
    ax.set_xlim(xmin - pad_x, xmax + pad_x)
    ax.set_ylim(ymin - pad_y, ymax + pad_y)

    return fig
