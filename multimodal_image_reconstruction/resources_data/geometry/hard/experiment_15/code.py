
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Arc, Rectangle

def GENERATE():
    fig = plt.figure(figsize=(9, 6))
    plt.axis('equal')
    plt.axis('off')

    # Points
    A = np.array([0.0, 0.0])
    B = np.array([8.0, 0.0])
    C = np.array([8.0, 5.0])
    D = np.array([0.0, 5.0])
    E = np.array([3.0, 0.0])
    F = np.array([5.0, 5.0])

    # Rectangle boundary
    rect_x = [A[0], B[0], C[0], D[0], A[0]]
    rect_y = [A[1], B[1], C[1], D[1], A[1]]
    plt.plot(rect_x, rect_y, color="#2F4F4F", linewidth=2.2)

    # Segment EF
    plt.plot([E[0], F[0]], [E[1], F[1]], color="#0AA6A6", linewidth=2.0)

    # Perpendicular through E to EF meets AD (x=0) at P
    v = F - E
    n = np.array([-v[1], v[0]])  # perpendicular direction
    tP = (0.0 - E[0]) / n[0]
    P = E + tP * n

    # Perpendicular through F to EF meets BC (x=8) at Q
    tQ = (8.0 - F[0]) / n[0]
    Q = F + tQ * n

    # Dashed segments EP and FQ
    plt.plot([E[0], P[0]], [E[1], P[1]], color="#6A5ACD", linewidth=1.2, linestyle="--")
    plt.plot([F[0], Q[0]], [F[1], Q[1]], color="#6A5ACD", linewidth=1.2, linestyle="--")

    # Diagonal AC
    plt.plot([A[0], C[0]], [A[1], C[1]], color="#808080", linewidth=1.2)

    # Intersection X = EF ∩ AC
    # Parametric: E + s(F-E) intersects A + t(C-A)
    d1 = F - E
    d2 = C - A
    Mmat = np.array([[d1[0], -d2[0]], [d1[1], -d2[1]]], dtype=float)
    rhs = A - E
    s, t = np.linalg.solve(Mmat, rhs)
    X = E + s * d1

    # Kite quadrilateral P-E-F-Q and segment PQ
    plt.plot([P[0], E[0]], [P[1], E[1]], color="#6A5ACD", linewidth=1.2, linestyle="--")  # already dashed
    plt.plot([F[0], Q[0]], [F[1], Q[1]], color="#6A5ACD", linewidth=1.2, linestyle="--")  # already dashed
    plt.plot([P[0], Q[0]], [P[1], Q[1]], color="#E67E22", linewidth=2.2)

    # Circle with diameter PQ
    O = (P + Q) / 2.0
    r = np.linalg.norm(P - O)
    circ = Circle((O[0], O[1]), r, fill=False, edgecolor="#D100D1", linewidth=1.2)
    plt.gca().add_patch(circ)

    # Circle intersects EF at M and N
    # Solve |E + u d1 - O|^2 = r^2
    a = np.dot(d1, d1)
    b = 2.0 * np.dot(E - O, d1)
    c = np.dot(E - O, E - O) - r * r
    disc = b * b - 4 * a * c
    disc = max(disc, 0.0)
    sqrt_disc = np.sqrt(disc)
    u1 = (-b - sqrt_disc) / (2 * a)
    u2 = (-b + sqrt_disc) / (2 * a)
    Mpt = E + u1 * d1
    Npt = E + u2 * d1
    # Ensure M closer to E, N closer to F
    if np.linalg.norm(Mpt - E) > np.linalg.norm(Npt - E):
        Mpt, Npt = Npt, Mpt

    # Chords PM and QN, and segment MN
    plt.plot([P[0], Mpt[0]], [P[1], Mpt[1]], color="#1E5AA8", linewidth=2.0)
    plt.plot([Q[0], Npt[0]], [Q[1], Npt[1]], color="#1E5AA8", linewidth=2.0)
    plt.plot([Mpt[0], Npt[0]], [Mpt[1], Npt[1]], color="#1E5AA8", linewidth=1.2)

    # Mark X as filled dot
    plt.scatter([X[0]], [X[1]], s=22, color="black", zorder=5)

    # Center O as open dot
    plt.scatter([O[0]], [O[1]], s=40, facecolors="white", edgecolors="black", linewidths=1.2, zorder=6)

    # Small ticks on EF at M and N
    def draw_tick(point, direction, length=0.18, color="black", lw=1.2):
        d = direction / (np.linalg.norm(direction) + 1e-12)
        perp = np.array([-d[1], d[0]])
        p1 = point - perp * (length / 2)
        p2 = point + perp * (length / 2)
        plt.plot([p1[0], p2[0]], [p1[1], p2[1]], color=color, linewidth=lw)

    draw_tick(Mpt, d1, length=0.22, color="black", lw=1.1)
    draw_tick(Npt, d1, length=0.22, color="black", lw=1.1)

    # Right-angle markers at E between EP and EF, and at F between FQ and FE
    def right_angle_marker(vertex, dir1, dir2, size=0.35, color="black", lw=1.2):
        u1 = dir1 / (np.linalg.norm(dir1) + 1e-12)
        u2 = dir2 / (np.linalg.norm(dir2) + 1e-12)
        pA = vertex + u1 * size
        pB = pA + u2 * size
        pC = vertex + u2 * size
        plt.plot([pA[0], pB[0]], [pA[1], pB[1]], color=color, linewidth=lw)
        plt.plot([pB[0], pC[0]], [pB[1], pC[1]], color=color, linewidth=lw)

    right_angle_marker(E, P - E, F - E, size=0.35)
    right_angle_marker(F, Q - F, E - F, size=0.35)

    # Angle theta at X for angle PXQ
    # Draw thin rays XP and XQ (short segments)
    def draw_ray(origin, target, length=2.0, color="black", lw=1.0):
        v = target - origin
        v = v / (np.linalg.norm(v) + 1e-12)
        end = origin + v * length
        plt.plot([origin[0], end[0]], [origin[1], end[1]], color=color, linewidth=lw)

    draw_ray(X, P, length=2.0, color="black", lw=1.0)
    draw_ray(X, Q, length=2.0, color="black", lw=1.0)

    # Arc for angle at X between XP and XQ
    vXP = P - X
    vXQ = Q - X
    ang1 = np.degrees(np.arctan2(vXP[1], vXP[0]))
    ang2 = np.degrees(np.arctan2(vXQ[1], vXQ[0]))

    # Choose the smaller arc
    def norm_angle(a):
        a = a % 360.0
        return a

    a1 = norm_angle(ang1)
    a2 = norm_angle(ang2)
    diff = (a2 - a1) % 360.0
    if diff > 180.0:
        start, end = a2, a1
    else:
        start, end = a1, a2

    arc = Arc((X[0], X[1]), 1.0, 1.0, angle=0, theta1=start, theta2=end,
              color="#C00000", linewidth=1.6)
    plt.gca().add_patch(arc)

    # Label theta near arc mid-angle
    mid = (start + ((end - start) % 360.0) / 2.0) % 360.0
    theta_pos = X + 0.75 * np.array([np.cos(np.radians(mid)), np.sin(np.radians(mid))])
    plt.text(theta_pos[0] + 0.05, theta_pos[1] + 0.05, "θ", fontsize=12, color="black")

    # Optional subtle corner square markers at A,B,C,D
    def corner_square(pt, size=0.18, color="black", lw=1.0):
        sq = Rectangle((pt[0] - size/2, pt[1] - size/2), size, size,
                       fill=False, edgecolor=color, linewidth=lw)
        plt.gca().add_patch(sq)

    corner_square(A, size=0.16, color="black", lw=0.9)
    corner_square(B, size=0.16, color="black", lw=0.9)
    corner_square(C, size=0.16, color="black", lw=0.9)
    corner_square(D, size=0.16, color="black", lw=0.9)

    # Labels (offsets tuned)
    def label(pt, text, dx=0.08, dy=0.08):
        plt.text(pt[0] + dx, pt[1] + dy, text, fontsize=11, color="black")

    label(A, "A", dx=-0.35, dy=-0.35)
    label(B, "B", dx=0.10, dy=-0.35)
    label(C, "C", dx=0.10, dy=0.10)
    label(D, "D", dx=-0.35, dy=0.10)
    label(E, "E", dx=-0.10, dy=-0.45)
    label(F, "F", dx=0.10, dy=0.10)
    label(P, "P", dx=-0.45, dy=0.05)
    label(Q, "Q", dx=0.15, dy=0.05)
    label(X, "X", dx=0.12, dy=-0.25)
    label(O, "O", dx=0.12, dy=0.12)
    label(Mpt, "M", dx=-0.25, dy=-0.35)
    label(Npt, "N", dx=0.10, dy=0.20)

    # Keep everything in frame
    all_pts = np.vstack([A, B, C, D, E, F, P, Q, X, O, Mpt, Npt])
    xmin, ymin = all_pts.min(axis=0)
    xmax, ymax = all_pts.max(axis=0)
    pad_x = 0.8
    pad_y = 0.8
    plt.xlim(xmin - pad_x, xmax + pad_x)
    plt.ylim(ymin - pad_y, ymax + pad_y)

    return plt.gcf()
