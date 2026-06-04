
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Arc, Rectangle

def GENERATE():
    # Colors
    bg = "#F7F2D9"          # light ivory
    main = "#0B5D5A"        # dark teal
    aux = "#7A7A7A"         # medium gray
    circ = "#7B4B82"        # muted plum
    angc = "#D97A2B"        # orange

    fig = plt.figure(figsize=(8.6, 6.6), facecolor=bg)
    ax = fig.add_axes([0.06, 0.06, 0.90, 0.90])
    ax.set_facecolor(bg)

    # Points
    A = np.array([0.0, 0.0])
    B = np.array([10.0, 0.0])
    C = np.array([10.0, 6.0])
    D = np.array([0.0, 6.0])
    M = np.array([5.0, 6.0])
    E = np.array([5.0, 10.0])
    F = np.array([7.0, 0.0])

    # Helper functions
    def dot(u, v):
        return float(u[0]*v[0] + u[1]*v[1])

    def cross2(u, v):
        return float(u[0]*v[1] - u[1]*v[0])

    def proj_point_to_line(Pt, X0, X1):
        v = X1 - X0
        t = dot(Pt - X0, v) / dot(v, v)
        return X0 + t * v, t

    def line_intersection(P0, d0, P1, d1):
        # Solve P0 + t d0 = P1 + s d1
        denom = cross2(d0, d1)
        if abs(denom) < 1e-12:
            return None
        t = cross2(P1 - P0, d1) / denom
        return P0 + t * d0

    def circumcenter(P1, P2, P3):
        x1, y1 = P1
        x2, y2 = P2
        x3, y3 = P3
        d = 2*(x1*(y2-y3) + x2*(y3-y1) + x3*(y1-y2))
        if abs(d) < 1e-12:
            return None
        ux = ((x1**2+y1**2)*(y2-y3) + (x2**2+y2**2)*(y3-y1) + (x3**2+y3**2)*(y1-y2)) / d
        uy = ((x1**2+y1**2)*(x3-x2) + (x2**2+y2**2)*(x1-x3) + (x3**2+y3**2)*(x2-x1)) / d
        return np.array([ux, uy])

    def angle_deg(v):
        return np.degrees(np.arctan2(v[1], v[0]))

    def right_angle_marker(Pt, dir1, dir2, size=0.35, lw=2.0, color=main):
        # dir1 and dir2 are direction vectors along the two rays from Pt
        u = dir1 / np.linalg.norm(dir1)
        v = dir2 / np.linalg.norm(dir2)
        p1 = Pt + size * u
        p2 = p1 + size * v
        p3 = Pt + size * v
        ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color=color, lw=lw)
        ax.plot([p3[0], p2[0]], [p3[1], p2[1]], color=color, lw=lw)

    # 1) Rectangle A-B-C-D
    ax.plot([A[0], B[0]], [A[1], B[1]], color=main, lw=2.2)
    ax.plot([B[0], C[0]], [B[1], C[1]], color=main, lw=2.2)
    ax.plot([C[0], D[0]], [C[1], D[1]], color=main, lw=2.2)
    ax.plot([D[0], A[0]], [D[1], A[1]], color=main, lw=2.2)

    # 3) Roof CE and DE
    ax.plot([C[0], E[0]], [C[1], E[1]], color=main, lw=2.2)
    ax.plot([D[0], E[0]], [D[1], E[1]], color=main, lw=2.2)

    # 4) Diagonal AE
    ax.plot([A[0], E[0]], [A[1], E[1]], color=main, lw=2.2)

    # 2) Midpoint M dot
    ax.plot(M[0], M[1], marker='o', ms=5.5, color=main)

    # 5) Point F and segment MF
    ax.plot(F[0], F[1], marker='o', ms=5.5, color=main)
    ax.plot([M[0], F[0]], [M[1], F[1]], color=main, lw=2.0)

    # 6) Perpendicular from F to AE meets at P
    P, tP = proj_point_to_line(F, A, E)

    # 7) Perpendicular from M to AE meets at Q
    Q, tQ = proj_point_to_line(M, A, E)

    # 8) Auxiliary segments FP and MQ dashed
    ax.plot([F[0], P[0]], [F[1], P[1]], color=aux, lw=1.8, ls=(0, (5, 4)))
    ax.plot([M[0], Q[0]], [M[1], Q[1]], color=aux, lw=1.8, ls=(0, (5, 4)))

    # Right angle markers at P and Q (between perpendicular and AE)
    vAE = E - A
    vFP = F - P
    vMQ = M - Q
    right_angle_marker(P, vAE, vFP, size=0.32, lw=2.0, color=main)
    right_angle_marker(Q, vAE, vMQ, size=0.32, lw=2.0, color=main)

    # Mark P and Q
    ax.plot(P[0], P[1], marker='o', ms=5.0, color=main)
    ax.plot(Q[0], Q[1], marker='o', ms=5.0, color=main)

    # 9) Circumcircle of triangle FMP
    O = circumcenter(F, M, P)
    r = np.linalg.norm(F - O)
    circle_patch = Circle((O[0], O[1]), r, fill=False, ec=circ, lw=2.2)
    ax.add_patch(circle_patch)

    # Center O as small hollow circle
    ax.plot(O[0], O[1], marker='o', ms=6.0, mfc=bg, mec=circ, mew=2.0)

    # 10) Second intersection R of circle with segment AE (besides P)
    # Parametrize line AE: X = A + t vAE
    # Solve |A + t vAE - O|^2 = r^2
    a = dot(vAE, vAE)
    b = 2 * dot(A - O, vAE)
    c = dot(A - O, A - O) - r**2
    disc = b*b - 4*a*c
    disc = max(disc, 0.0)
    sqrt_disc = np.sqrt(disc)
    t1 = (-b + sqrt_disc) / (2*a)
    t2 = (-b - sqrt_disc) / (2*a)

    # Choose the root that is not tP and lies on segment [0,1]
    candidates = []
    for tt in [t1, t2]:
        if -1e-9 <= tt <= 1+1e-9:
            candidates.append(tt)
    if len(candidates) == 0:
        # fallback: pick the one farthest from tP
        candidates = [t1, t2]
    tR = max(candidates, key=lambda tt: abs(tt - tP))
    R = A + tR * vAE

    ax.plot(R[0], R[1], marker='o', ms=5.5, color=main)

    # 11) Chord MR and segment FR
    ax.plot([M[0], R[0]], [M[1], R[1]], color=main, lw=2.0)
    ax.plot([F[0], R[0]], [F[1], R[1]], color=main, lw=2.0)

    # 12) Angle arc for ∠RMF and label θ near M
    v1 = R - M
    v2 = F - M
    ang1 = angle_deg(v1)
    ang2 = angle_deg(v2)

    # Normalize to smallest positive sweep
    def norm360(a_):
        a_ = a_ % 360.0
        return a_

    a1 = norm360(ang1)
    a2 = norm360(ang2)
    # Determine sweep direction for smaller angle
    d12 = (a2 - a1) % 360.0
    d21 = (a1 - a2) % 360.0
    if d12 <= d21:
        start, end = a1, a1 + d12
    else:
        start, end = a2, a2 + d21

    arc_r = 0.9
    arc = Arc((M[0], M[1]), 2*arc_r, 2*arc_r, angle=0, theta1=start, theta2=end,
              color=angc, lw=2.2)
    ax.add_patch(arc)

    midang = np.radians((start + end) / 2.0)
    theta_pos = M + (arc_r + 0.35) * np.array([np.cos(midang), np.sin(midang)])
    ax.text(theta_pos[0], theta_pos[1], r"$\theta$", color=angc, fontsize=14,
            ha="center", va="center")

    # Labels (black)
    def label(pt, s, dx=0.15, dy=0.15, ha="left", va="bottom"):
        ax.text(pt[0] + dx, pt[1] + dy, s, color="black", fontsize=12, ha=ha, va=va)

    label(A, "A", dx=-0.35, dy=-0.35, ha="right", va="top")
    label(B, "B", dx=0.25, dy=-0.35, ha="left", va="top")
    label(C, "C", dx=0.25, dy=0.15, ha="left", va="bottom")
    label(D, "D", dx=-0.25, dy=0.15, ha="right", va="bottom")
    label(M, "M", dx=0.15, dy=0.15)
    label(E, "E", dx=0.15, dy=0.15)
    label(F, "F", dx=0.15, dy=-0.35, va="top")
    label(P, "P", dx=0.15, dy=0.15)
    label(Q, "Q", dx=0.15, dy=0.15)
    label(R, "R", dx=0.15, dy=0.15)
    label(O, "O", dx=0.15, dy=0.15)

    # Styling / limits
    ax.set_aspect("equal", adjustable="box")
    ax.set_xlim(-1.2, 11.2)
    ax.set_ylim(-1.2, 11.2)
    ax.axis("off")

    return fig
