
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Arc

def GENERATE():
    # Colors/styles
    bg = "#F6F1E3"
    main_col = "#0F6D6E"
    aux_col = "#B8B8B8"
    circ_col = "#6A3FB8"
    ang_col = "#C218A8"

    main_lw = 2.0
    aux_lw = 1.2
    circ_lw = 1.8

    # Points
    A = np.array([-4.0, 0.0])
    B = np.array([-2.0, 3.0])
    C = np.array([ 1.0, 4.0])
    D = np.array([ 4.0, 2.0])
    E = np.array([ 3.0,-1.0])
    F = np.array([ 0.0,-3.0])
    G = np.array([-3.0,-2.0])

    pts = {"A":A,"B":B,"C":C,"D":D,"E":E,"F":F,"G":G}

    def line_intersection(p1, p2, p3, p4):
        # Intersection of lines p1p2 and p3p4
        x1,y1 = p1; x2,y2 = p2; x3,y3 = p3; x4,y4 = p4
        den = (x1-x2)*(y3-y4) - (y1-y2)*(x3-x4)
        if abs(den) < 1e-12:
            return None
        px = ((x1*y2 - y1*x2)*(x3-x4) - (x1-x2)*(x3*y4 - y3*x4)) / den
        py = ((x1*y2 - y1*x2)*(y3-y4) - (y1-y2)*(x3*y4 - y3*x4)) / den
        return np.array([px, py])

    def foot_of_perp(point, a, b):
        # Foot from 'point' to line through a-b
        v = b - a
        t = np.dot(point - a, v) / np.dot(v, v)
        return a + t * v

    def circle_line_intersections(center, r, p1, p2):
        # Intersections of circle with segment p1->p2 (infinite line, then filter by segment)
        d = p2 - p1
        f = p1 - center
        Aq = np.dot(d, d)
        Bq = 2*np.dot(f, d)
        Cq = np.dot(f, f) - r*r
        disc = Bq*Bq - 4*Aq*Cq
        if disc < -1e-10:
            return []
        disc = max(0.0, disc)
        s = np.sqrt(disc)
        t1 = (-Bq - s) / (2*Aq)
        t2 = (-Bq + s) / (2*Aq)
        res = []
        for t in [t1, t2]:
            if -1e-9 <= t <= 1+1e-9:
                res.append(p1 + t*d)
        return res

    def angle_of(v):
        return np.degrees(np.arctan2(v[1], v[0]))

    # Compute X = AD ∩ BE
    X = line_intersection(A, D, B, E)

    # Feet H on CD, K on FG
    H = foot_of_perp(X, C, D)
    K = foot_of_perp(X, F, G)

    # Midpoints M of BC, N of EF
    M = (B + C) / 2.0
    N = (E + F) / 2.0

    # Circle omega with diameter MN
    O = (M + N) / 2.0
    r = 0.5 * np.linalg.norm(N - M)

    # Intersections P on XH (closer to H), Q on XK (closer to K)
    inter_P = circle_line_intersections(O, r, X, H)
    if len(inter_P) == 0:
        P = (X + H) / 2.0
    else:
        P = min(inter_P, key=lambda p: np.linalg.norm(p - H))

    inter_Q = circle_line_intersections(O, r, X, K)
    if len(inter_Q) == 0:
        Q = (X + K) / 2.0
    else:
        Q = min(inter_Q, key=lambda p: np.linalg.norm(p - K))

    # Figure
    fig = plt.figure(figsize=(8.2, 6.2), facecolor=bg)
    axp = plt.gca()
    axp.set_facecolor(bg)
    axp.set_aspect('equal', adjustable='box')
    axp.axis('off')

    # Draw heptagon edges
    poly_order = ["A","B","C","D","E","F","G","A"]
    for i in range(len(poly_order)-1):
        p = pts[poly_order[i]]
        q = pts[poly_order[i+1]]
        plt.plot([p[0], q[0]], [p[1], q[1]], color=main_col, lw=main_lw)

    # Diagonals AD and BE (aux dashed)
    plt.plot([A[0], D[0]], [A[1], D[1]], color=aux_col, lw=aux_lw, ls=(0,(5,4)))
    plt.plot([B[0], E[0]], [B[1], E[1]], color=aux_col, lw=aux_lw, ls=(0,(5,4)))

    # Perpendiculars from X to CD and FG (aux dashed)
    plt.plot([X[0], H[0]], [X[1], H[1]], color=aux_col, lw=aux_lw, ls=(0,(5,4)))
    plt.plot([X[0], K[0]], [X[1], K[1]], color=aux_col, lw=aux_lw, ls=(0,(5,4)))

    # Circle omega
    axp.add_patch(Circle(O, r, fill=False, ec=circ_col, lw=circ_lw))

    # Chord PQ in purple
    plt.plot([P[0], Q[0]], [P[1], Q[1]], color=circ_col, lw=circ_lw)

    # MP and NQ (aux dashed)
    plt.plot([M[0], P[0]], [M[1], P[1]], color=aux_col, lw=aux_lw, ls=(0,(5,4)))
    plt.plot([N[0], Q[0]], [N[1], Q[1]], color=aux_col, lw=aux_lw, ls=(0,(5,4)))

    # Mark points: X,P,Q filled; M,N open; others implicit by vertices
    plt.scatter([X[0]], [X[1]], s=28, c="black", zorder=5)
    plt.scatter([P[0], Q[0]], [P[1], Q[1]], s=26, c="black", zorder=6)

    plt.scatter([M[0], N[0]], [M[1], N[1]], s=46, facecolors=bg, edgecolors="black", linewidths=1.2, zorder=6)

    # Right-angle markers at H and K
    def right_angle_marker(vertex, along1, along2, size=0.22, color="black", lw=1.2):
        # along1 and along2 are points defining rays from vertex
        v1 = along1 - vertex
        v2 = along2 - vertex
        n1 = v1 / (np.linalg.norm(v1) + 1e-12)
        n2 = v2 / (np.linalg.norm(v2) + 1e-12)
        p1 = vertex + n1 * size
        p2 = p1 + n2 * size
        p3 = vertex + n2 * size
        plt.plot([vertex[0], p1[0]], [vertex[1], p1[1]], color=color, lw=lw)
        plt.plot([p1[0], p2[0]], [p1[1], p2[1]], color=color, lw=lw)
        plt.plot([p3[0], p2[0]], [p3[1], p2[1]], color=color, lw=lw)

    # At H: between XH and CD
    right_angle_marker(H, X, D, size=0.22, color="black", lw=1.1)
    # At K: between XK and FG
    right_angle_marker(K, X, G, size=0.22, color="black", lw=1.1)

    # Angle arc at X for ∠PXQ
    vXP = P - X
    vXQ = Q - X
    a1 = angle_of(vXP)
    a2 = angle_of(vXQ)
    # choose smaller sweep
    da = (a2 - a1) % 360.0
    if da > 180.0:
        a1, a2 = a2, a1
        da = (a2 - a1) % 360.0
    arc = Arc((X[0], X[1]), 1.2, 1.2, angle=0, theta1=a1, theta2=a1+da, ec=ang_col, lw=1.8)
    axp.add_patch(arc)

    # Label theta near arc mid
    amid = np.radians(a1 + da/2.0)
    theta_pos = X + 0.72*np.array([np.cos(amid), np.sin(amid)])
    plt.text(theta_pos[0]+0.05, theta_pos[1]+0.02, r"$\theta$", fontsize=12, color="black")

    # Labels with offsets
    label_offsets = {
        "A":(-0.25, 0.10),
        "B":(-0.25, 0.20),
        "C":( 0.10, 0.25),
        "D":( 0.20, 0.10),
        "E":( 0.20,-0.20),
        "F":( 0.10,-0.30),
        "G":(-0.35,-0.15),
        "X":( 0.12, 0.12),
        "H":( 0.12, 0.10),
        "K":( 0.12,-0.18),
        "M":(-0.25, 0.10),
        "N":( 0.15,-0.20),
        "P":( 0.12, 0.10),
        "Q":( 0.12,-0.18),
    }

    extra_pts = {"X":X,"H":H,"K":K,"M":M,"N":N,"P":P,"Q":Q}
    for name, p in pts.items():
        dx, dy = label_offsets.get(name, (0.15, 0.15))
        plt.text(p[0]+dx, p[1]+dy, name, fontsize=12, color="black")
    for name, p in extra_pts.items():
        dx, dy = label_offsets.get(name, (0.15, 0.15))
        plt.text(p[0]+dx, p[1]+dy, name, fontsize=12, color="black")

    # Limits with padding
    all_points = np.vstack([A,B,C,D,E,F,G,X,H,K,M,N,P,Q,O])
    xmin, ymin = all_points.min(axis=0)
    xmax, ymax = all_points.max(axis=0)
    pad = 0.9
    plt.xlim(xmin - pad, xmax + pad)
    plt.ylim(ymin - pad, ymax + pad)

    return fig
