
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Arc

def GENERATE():
    # Colors/styles
    dark = "#1f2937"   # main lines
    aux = "#94a3b8"    # dashed auxiliary
    violet = "#7c3aed" # circle
    cyan = "#0ea5e9"   # angle/right-angle markers

    lw_main = 2.0
    lw_aux = 1.5
    lw_circ = 2.0

    fig = plt.figure(figsize=(7.2, 7.2), dpi=140)
    plt.axis('off')
    plt.gca().set_aspect('equal', adjustable='box')

    # Points
    A = np.array([4.0, 0.0])
    B = np.array([2.828, 2.828])
    C = np.array([0.0, 4.0])
    D = np.array([-2.828, 2.828])
    E = np.array([-4.0, 0.0])
    F = np.array([-2.828, -2.828])
    G = np.array([0.0, -4.0])
    H = np.array([2.828, -2.828])
    O = np.array([0.0, 0.0])

    pts = {"A": A, "B": B, "C": C, "D": D, "E": E, "F": F, "G": G, "H": H, "O": O}

    # Octagon edges
    poly = [A, B, C, D, E, F, G, H, A]
    xs = [p[0] for p in poly]
    ys = [p[1] for p in poly]
    plt.plot(xs, ys, color=dark, lw=lw_main)

    # Diagonals / inner square (A-C-E-G-A)
    for P1, P2 in [(A, C), (C, E), (E, G), (G, A)]:
        plt.plot([P1[0], P2[0]], [P1[1], P2[1]], color=dark, lw=lw_main+0.2)

    # Auxiliary dashed symmetry lines BD and FH
    for P1, P2 in [(B, D), (F, H)]:
        plt.plot([P1[0], P2[0]], [P1[1], P2[1]], color=aux, lw=lw_aux, ls=(0, (6, 5)))

    # Midpoints M of AB and N of BC
    M = (A + B) / 2.0
    N = (B + C) / 2.0
    pts["M"] = M
    pts["N"] = N

    # Circle omega with diameter MN
    W = (M + N) / 2.0
    r = np.linalg.norm(M - N) / 2.0
    circ = Circle((W[0], W[1]), r, fill=False, ec=violet, lw=lw_circ)
    plt.gca().add_patch(circ)

    # Segments OM and ON
    plt.plot([O[0], M[0]], [O[1], M[1]], color=dark, lw=lw_main)
    plt.plot([O[0], N[0]], [O[1], N[1]], color=dark, lw=lw_main)

    # Drop perpendicular from O to line AB: foot P
    AB = B - A
    t = -np.dot(A, AB) / np.dot(AB, AB)  # projection of O onto line through A in direction AB
    P = A + t * AB
    pts["P"] = P

    # Draw OP
    plt.plot([O[0], P[0]], [O[1], P[1]], color=dark, lw=lw_main)

    # Right-angle marker at P between OP and AB
    # Build small square using unit vectors along AB and OP
    u = AB / np.linalg.norm(AB)
    v = (O - P)
    if np.linalg.norm(v) < 1e-9:
        v = np.array([-u[1], u[0]])
    v = v / np.linalg.norm(v)
    s = 0.35
    p1 = P + s * u
    p2 = p1 + s * v
    p3 = P + s * v
    plt.plot([P[0], p1[0]], [P[1], p1[1]], color=cyan, lw=2.0)
    plt.plot([p1[0], p2[0]], [p1[1], p2[1]], color=cyan, lw=2.0)
    plt.plot([P[0], p3[0]], [P[1], p3[1]], color=cyan, lw=2.0)
    plt.plot([p3[0], p2[0]], [p3[1], p2[1]], color=cyan, lw=2.0)

    # Intersection of omega with segment OC; choose point closer to C
    # Parametrize OC: X = t*C, t in [0,1]
    # Solve |tC - W|^2 = r^2
    Cvec = C
    a = np.dot(Cvec, Cvec)
    b = -2.0 * np.dot(Cvec, W)
    c = np.dot(W, W) - r**2
    disc = b*b - 4*a*c
    disc = max(disc, 0.0)
    sqrt_disc = np.sqrt(disc)
    t1 = (-b - sqrt_disc) / (2*a)
    t2 = (-b + sqrt_disc) / (2*a)
    candidates = []
    for tt in [t1, t2]:
        if 0.0 <= tt <= 1.0:
            candidates.append(tt)
    if not candidates:
        # fallback: clamp to segment
        candidates = [min(max(t1, 0.0), 1.0), min(max(t2, 0.0), 1.0)]
    # choose closer to C => larger t
    tX = max(candidates)
    X = tX * Cvec
    pts["X"] = X

    # Draw chord MX and NX
    plt.plot([M[0], X[0]], [M[1], X[1]], color=dark, lw=lw_main)
    plt.plot([N[0], X[0]], [N[1], X[1]], color=dark, lw=lw_main)

    # Angle arc at X for angle MXN
    v1 = M - X
    v2 = N - X
    ang1 = np.degrees(np.arctan2(v1[1], v1[0]))
    ang2 = np.degrees(np.arctan2(v2[1], v2[0]))

    # Ensure smallest sweep
    def norm_angle(a):
        a = a % 360.0
        return a

    a1 = norm_angle(ang1)
    a2 = norm_angle(ang2)
    d = (a2 - a1) % 360.0
    if d > 180.0:
        # swap to take the other direction
        a1, a2 = a2, a1
        d = (a2 - a1) % 360.0

    arc_r = 0.55
    arc = Arc((X[0], X[1]), 2*arc_r, 2*arc_r, angle=0, theta1=a1, theta2=a1 + d, ec=cyan, lw=2.2)
    plt.gca().add_patch(arc)

    # Label theta near arc midpoint
    amid = np.radians(a1 + d/2.0)
    theta_pos = X + (arc_r + 0.18) * np.array([np.cos(amid), np.sin(amid)])
    plt.text(theta_pos[0], theta_pos[1], r"$\theta$", fontsize=13, color="black", ha="center", va="center")

    # Mark M and N with small filled dots
    plt.scatter([M[0], N[0]], [M[1], N[1]], s=22, c="black", zorder=5)

    # Labels
    label_fs = 13
    offsets = {
        "A": (0.25, -0.25),
        "B": (0.25, 0.15),
        "C": (-0.15, 0.30),
        "D": (-0.55, 0.15),
        "E": (-0.55, -0.25),
        "F": (-0.55, -0.35),
        "G": (-0.15, -0.55),
        "H": (0.25, -0.35),
        "O": (-0.25, -0.25),
        "M": (0.25, -0.05),
        "N": (-0.05, 0.25),
        "P": (0.20, 0.10),
        "X": (-0.25, 0.10),
    }
    for name, p in pts.items():
        dx, dy = offsets.get(name, (0.15, 0.15))
        plt.text(p[0] + dx, p[1] + dy, name, fontsize=label_fs, color="black", ha="center", va="center")

    # Limits with padding so everything fits
    all_xy = np.array(list(pts.values()) + [W])
    xmin, ymin = all_xy.min(axis=0)
    xmax, ymax = all_xy.max(axis=0)
    pad = 1.2
    plt.xlim(xmin - pad, xmax + pad)
    plt.ylim(ymin - pad, ymax + pad)

    return plt.gcf()
