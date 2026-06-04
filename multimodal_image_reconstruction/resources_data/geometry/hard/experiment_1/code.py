
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle, Arc, Rectangle

def GENERATE():
    # Canvas
    fig = plt.figure(figsize=(9, 6.5), dpi=100)
    axp = plt.axes([0, 0, 1, 1])
    axp.set_xlim(0, 900)
    axp.set_ylim(650, 0)  # invert y to match pixel coords
    axp.set_aspect('equal', adjustable='box')
    axp.axis('off')

    # Grid (25 px, light gray, ~12% opacity)
    grid_color = (0.7, 0.7, 0.7, 0.12)
    for x in range(0, 901, 25):
        axp.plot([x, x], [0, 650], color=grid_color, linewidth=1)
    for y in range(0, 651, 25):
        axp.plot([0, 900], [y, y], color=grid_color, linewidth=1)

    # Points
    A = np.array([170.0, 150.0])
    B = np.array([720.0, 170.0])
    C = np.array([760.0, 470.0])
    D = np.array([210.0, 500.0])

    # Outer quadrilateral ABCD
    outer = Polygon([A, B, C, D], closed=True, facecolor="#FFF3D6", edgecolor="#0B5D5D", linewidth=3, joinstyle='round')
    axp.add_patch(outer)

    # Helper: line intersection (infinite lines)
    def line_intersection(p1, p2, p3, p4):
        x1, y1 = p1; x2, y2 = p2; x3, y3 = p3; x4, y4 = p4
        den = (x1-x2)*(y3-y4) - (y1-y2)*(x3-x4)
        if abs(den) < 1e-12:
            return None
        px = ((x1*y2 - y1*x2)*(x3-x4) - (x1-x2)*(x3*y4 - y3*x4)) / den
        py = ((x1*y2 - y1*x2)*(y3-y4) - (y1-y2)*(x3*y4 - y3*x4)) / den
        return np.array([px, py], dtype=float)

    # Diagonals AC and BD (dashed)
    dash_diag = (0, (8, 6))
    axp.plot([A[0], C[0]], [A[1], C[1]], color="#7A7A7A", linewidth=2, linestyle=dash_diag)
    axp.plot([B[0], D[0]], [B[1], D[1]], color="#7A7A7A", linewidth=2, linestyle=dash_diag)

    # Intersection E
    E = line_intersection(A, C, B, D)
    axp.add_patch(Circle((E[0], E[1]), radius=5, facecolor="#7B1E2B", edgecolor="none"))

    # Midpoints
    M = (A + B) / 2
    N = (B + C) / 2
    P = (C + D) / 2
    Q = (D + A) / 2

    for pt in [M, N, P, Q]:
        axp.add_patch(Circle((pt[0], pt[1]), radius=4, facecolor="#1E3A8A", edgecolor="none"))

    # Midpoint quadrilateral MNPQ
    midpoly = Polygon([M, N, P, Q], closed=True, fill=False, edgecolor="#6D28D9", linewidth=3, joinstyle='round')
    axp.add_patch(midpoly)

    # Segments MN, PQ, NP, QM (already edges, but draw for clarity)
    axp.plot([M[0], N[0]], [M[1], N[1]], color="#6D28D9", linewidth=3)
    axp.plot([P[0], Q[0]], [P[1], Q[1]], color="#6D28D9", linewidth=3)
    axp.plot([N[0], P[0]], [N[1], P[1]], color="#6D28D9", linewidth=3)
    axp.plot([Q[0], M[0]], [Q[1], M[1]], color="#6D28D9", linewidth=3)

    # Parallel markers: small arrow-ticks
    def add_parallel_tick(p1, p2, t=0.5, size=10, double=False, color="#6D28D9", lw=2):
        v = p2 - p1
        L = np.hypot(v[0], v[1])
        if L < 1e-9:
            return
        u = v / L
        n = np.array([-u[1], u[0]])
        c = p1 + t * v
        # draw a small chevron-like tick (two short segments)
        def one_tick(center, offset_along=0.0):
            cc = center + offset_along * u * (size * 0.9)
            a1 = cc - u * (size * 0.6) + n * (size * 0.35)
            a2 = cc + u * (size * 0.6)
            a3 = cc - u * (size * 0.6) - n * (size * 0.35)
            axp.plot([a1[0], a2[0]], [a1[1], a2[1]], color=color, linewidth=lw)
            axp.plot([a3[0], a2[0]], [a3[1], a2[1]], color=color, linewidth=lw)
        if double:
            one_tick(c, offset_along=-0.6)
            one_tick(c, offset_along=0.6)
        else:
            one_tick(c, offset_along=0.0)

    add_parallel_tick(M, N, t=0.55, size=10, double=False)
    add_parallel_tick(P, Q, t=0.45, size=10, double=False)
    add_parallel_tick(N, P, t=0.55, size=10, double=True)
    add_parallel_tick(Q, M, t=0.45, size=10, double=True)

    # Foot of perpendicular from point to segment (infinite line)
    def foot_point(Pt, S1, S2):
        v = S2 - S1
        denom = np.dot(v, v)
        if denom < 1e-12:
            return S1.copy()
        t = np.dot(Pt - S1, v) / denom
        return S1 + t * v

    # Perpendiculars from E to AB and CD
    F = foot_point(E, A, B)
    G = foot_point(E, C, D)

    axp.plot([E[0], F[0]], [E[1], F[1]], color="#C1121F", linewidth=3)
    axp.plot([E[0], G[0]], [E[1], G[1]], color="#C1121F", linewidth=3)

    # Right angle marker (small square) at foot point
    def right_angle_square(foot, line_p1, line_p2, from_point, size=10, color="#C1121F", lw=2):
        v = line_p2 - line_p1
        L = np.hypot(v[0], v[1])
        if L < 1e-9:
            return
        u = v / L
        w = from_point - foot
        W = np.hypot(w[0], w[1])
        if W < 1e-9:
            w = np.array([-u[1], u[0]])
            W = 1.0
        n = w / W  # direction of perpendicular segment
        # square with corner at foot, edges along u and n
        p0 = foot
        p1 = foot + u * size
        p2 = foot + u * size + n * size
        p3 = foot + n * size
        axp.add_patch(Polygon([p0, p1, p2, p3], closed=True, fill=False, edgecolor=color, linewidth=lw))

    right_angle_square(F, A, B, E, size=10, color="#C1121F", lw=2)
    right_angle_square(G, C, D, E, size=10, color="#C1121F", lw=2)

    # Circle centered at E with radius EF
    r = float(np.hypot(*(E - F)))
    axp.add_patch(Circle((E[0], E[1]), radius=r, fill=False, edgecolor="#4D7C0F", linewidth=2))

    # Intersections of circle with line AC (use points on AC line)
    def circle_line_intersections(center, radius, p1, p2):
        d = p2 - p1
        f = p1 - center
        a = np.dot(d, d)
        b = 2 * np.dot(f, d)
        c = np.dot(f, f) - radius * radius
        disc = b*b - 4*a*c
        if disc < 0:
            return []
        sd = np.sqrt(max(0.0, disc))
        t1 = (-b - sd) / (2*a)
        t2 = (-b + sd) / (2*a)
        return [p1 + t1*d, p1 + t2*d]

    inters = circle_line_intersections(E, r, A, C)
    if len(inters) == 2:
        # Determine which is nearer to A and which nearer to C
        dA0 = np.hypot(*(inters[0] - A))
        dA1 = np.hypot(*(inters[1] - A))
        if dA0 <= dA1:
            H, I = inters[0], inters[1]
        else:
            H, I = inters[1], inters[0]
    else:
        H = A.copy()
        I = C.copy()

    # Mark H and I
    for pt in [H, I]:
        axp.add_patch(Circle((pt[0], pt[1]), radius=4, facecolor="#4D7C0F", edgecolor="none"))

    # Triangle EHI
    axp.plot([E[0], H[0]], [E[1], H[1]], color="#4D7C0F", linewidth=2.5)
    axp.plot([E[0], I[0]], [E[1], I[1]], color="#4D7C0F", linewidth=2.5)
    axp.plot([H[0], I[0]], [H[1], I[1]], color="#4D7C0F", linewidth=2, linestyle=(0, (6, 4)))

    # Angle arc at E between EH and EI
    def angle_of(v):
        return np.degrees(np.arctan2(v[1], v[0]))

    v1 = H - E
    v2 = I - E
    a1 = angle_of(v1)
    a2 = angle_of(v2)
    # choose smaller sweep
    def norm_angle(a):
        a = a % 360.0
        return a
    a1n, a2n = norm_angle(a1), norm_angle(a2)
    diff = (a2n - a1n) % 360.0
    if diff > 180:
        start, end = a2n, a1n
    else:
        start, end = a1n, a2n
    arc_r = 28
    axp.add_patch(Arc((E[0], E[1]), width=2*arc_r, height=2*arc_r, angle=0,
                      theta1=start, theta2=end, color="#4D7C0F", linewidth=2))

    # Labels
    def label(text, pt, dx, dy, color="black"):
        axp.text(pt[0] + dx, pt[1] + dy, text, fontsize=18, fontfamily="serif", color=color)

    label("A", A, -18, -12)
    label("B", B, 10, -10)
    label("C", C, 10, 18)
    label("D", D, -18, 22)
    label("E", E, 10, -12)

    label("M", M, -10, -14)
    label("N", N, 10, -6)
    label("P", P, 10, 18)
    label("Q", Q, -18, 18)

    label("F", F, -18, 18)
    label("G", G, 10, 18)

    label("H", H, -18, -10)
    label("I", I, 10, 18)

    # theta label near arc
    midang = (start + ((end - start) % 360.0) / 2.0) % 360.0
    theta_pos = E + (arc_r + 14) * np.array([np.cos(np.radians(midang)), np.sin(np.radians(midang))])
    axp.text(theta_pos[0], theta_pos[1], "θ", fontsize=18, fontfamily="serif", color="#4D7C0F")

    # Segment labels d1, d2, r, h
    def text_along(p1, p2, text, offset=0.0, color="#333333"):
        mid = (p1 + p2) / 2
        v = p2 - p1
        L = np.hypot(v[0], v[1])
        if L < 1e-9:
            return
        n = np.array([-v[1], v[0]]) / L
        pos = mid + n * offset
        axp.text(pos[0], pos[1], text, fontsize=18, fontfamily="serif", color=color)

    text_along(A, C, "d1", offset=-18, color="#333333")
    text_along(B, D, "d2", offset=18, color="#333333")

    # r near EF, h near EG
    mid_EF = (E + F) / 2
    mid_EG = (E + G) / 2
    axp.text(mid_EF[0] + 12, mid_EF[1] - 10, "r", fontsize=18, fontfamily="serif", color="#333333")
    axp.text(mid_EG[0] + 12, mid_EG[1] - 10, "h", fontsize=18, fontfamily="serif", color="#333333")

    return fig
