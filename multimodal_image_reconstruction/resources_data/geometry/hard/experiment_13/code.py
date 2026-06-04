
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Arc, Rectangle

def GENERATE():
    fig = plt.figure(figsize=(7.2, 7.2), facecolor="#f6f0df")
    axp = plt.gca()
    axp.set_facecolor("#f6f0df")
    axp.set_aspect("equal", adjustable="box")
    axp.axis("off")

    navy = "#1b2a4a"
    gray = "#666666"
    teal = "#0aa6a6"
    magenta = "#b0007a"
    slate = "#3f5a7a"

    def deg(d):
        return np.deg2rad(d)

    # Regular pentagon vertices (circumradius 4, centered at origin, A at top)
    R = 4.0
    A = np.array([0.0, R])
    B = np.array([R*np.sin(deg(72)),  R*np.cos(deg(72))])
    C = np.array([R*np.sin(deg(144)), R*np.cos(deg(144))])
    D = np.array([R*np.sin(deg(216)), R*np.cos(deg(216))])
    E = np.array([R*np.sin(deg(288)), R*np.cos(deg(288))])

    pts = {"A": A, "B": B, "C": C, "D": D, "E": E}

    def plot_seg(P, Q, **kw):
        axp.plot([P[0], Q[0]], [P[1], Q[1]], **kw)

    def line_intersection(P1, P2, P3, P4):
        x1, y1 = P1; x2, y2 = P2; x3, y3 = P3; x4, y4 = P4
        den = (x1-x2)*(y3-y4) - (y1-y2)*(x3-x4)
        if abs(den) < 1e-12:
            return None
        px = ((x1*y2 - y1*x2)*(x3-x4) - (x1-x2)*(x3*y4 - y3*x4)) / den
        py = ((x1*y2 - y1*x2)*(y3-y4) - (y1-y2)*(x3*y4 - y3*x4)) / den
        return np.array([px, py])

    def foot_point_to_segment(P, S1, S2):
        v = S2 - S1
        t = np.dot(P - S1, v) / np.dot(v, v)
        t_clamped = max(0.0, min(1.0, t))
        H = S1 + t_clamped * v
        return H, t_clamped

    def circle_line_intersections(center, radius, P1, P2):
        d = P2 - P1
        f = P1 - center
        a = np.dot(d, d)
        b = 2*np.dot(f, d)
        c = np.dot(f, f) - radius*radius
        disc = b*b - 4*a*c
        if disc < 0:
            return []
        sdisc = np.sqrt(max(0.0, disc))
        t1 = (-b - sdisc) / (2*a)
        t2 = (-b + sdisc) / (2*a)
        I1 = P1 + t1*d
        I2 = P1 + t2*d
        return [(t1, I1), (t2, I2)]

    # 1) Pentagon sides
    order = ["A", "B", "C", "D", "E", "A"]
    for i in range(len(order)-1):
        plot_seg(pts[order[i]], pts[order[i+1]], color=navy, lw=3.2, solid_capstyle="round")

    # 2) Diagonals AC, BD, BE
    alpha_diag = 0.65
    plot_seg(A, C, color=gray, lw=1.6, alpha=alpha_diag)
    plot_seg(B, D, color=gray, lw=1.6, alpha=alpha_diag)
    plot_seg(B, E, color=gray, lw=1.6, alpha=alpha_diag)

    # Intersection X of AC and BD
    X = line_intersection(A, C, B, D)

    # 3) Perpendicular from X to CD meeting at H
    H, _ = foot_point_to_segment(X, C, D)
    # draw the perpendicular line segment from X to H
    plot_seg(X, H, color=gray, lw=1.4)

    # Right-angle marker at H between CD and HX
    v1 = (D - C)
    v1 = v1 / np.linalg.norm(v1)
    v2 = (X - H)
    v2 = v2 / np.linalg.norm(v2)
    s = 0.35
    p0 = H
    p1 = p0 + s*v1
    p2 = p1 + s*v2
    p3 = p0 + s*v2
    axp.plot([p0[0], p1[0]], [p0[1], p1[1]], color=magenta, lw=2.0)
    axp.plot([p1[0], p2[0]], [p1[1], p2[1]], color=magenta, lw=2.0)
    axp.plot([p2[0], p3[0]], [p2[1], p3[1]], color=magenta, lw=2.0)

    # 4) Circle omega with diameter AX
    M = (A + X) / 2.0
    r = np.linalg.norm(A - M)
    circ = Circle((M[0], M[1]), r, fill=False, ec=teal, lw=2.2)
    axp.add_patch(circ)

    # 5) Intersections of omega with BE: P closer to B, Q other
    inters = circle_line_intersections(M, r, B, E)
    # sort by parameter t along B->E (smaller t closer to B)
    inters_sorted = sorted(inters, key=lambda z: z[0])
    P = inters_sorted[0][1]
    Q = inters_sorted[1][1]

    # 6) Chords AP, AQ; segments HP, HQ dashed
    plot_seg(A, P, color=gray, lw=1.4)
    plot_seg(A, Q, color=gray, lw=1.4)
    plot_seg(H, P, color=gray, lw=1.2, ls="--", dashes=(4, 3))
    plot_seg(H, Q, color=gray, lw=1.2, ls="--", dashes=(4, 3))

    # 7) Highlight quadrilateral APXQ
    quad = np.vstack([A, P, X, Q, A])
    axp.plot(quad[:, 0], quad[:, 1], color=slate, lw=2.4)

    # 8) Angle arc at X for ∠PXQ and label theta
    def angle_of(v):
        return np.degrees(np.arctan2(v[1], v[0]))

    vXP = P - X
    vXQ = Q - X
    a1 = angle_of(vXP)
    a2 = angle_of(vXQ)

    # choose smaller angle sweep
    def wrap180(d):
        d = (d + 180) % 360 - 180
        return d

    delta = wrap180(a2 - a1)
    if delta < 0:
        start = a2
        end = a1
        sweep = -delta
    else:
        start = a1
        end = a2
        sweep = delta

    arc_r = 0.75
    arc = Arc((X[0], X[1]), 2*arc_r, 2*arc_r, angle=0, theta1=start, theta2=start+sweep,
              color=magenta, lw=2.2)
    axp.add_patch(arc)

    midang = np.deg2rad(start + sweep/2.0)
    theta_pos = X + (arc_r + 0.25) * np.array([np.cos(midang), np.sin(midang)])
    axp.text(theta_pos[0], theta_pos[1], r"$\theta$", color=magenta, fontsize=14,
             ha="center", va="center")

    # Points: mark P, Q with filled dots; mark X and H lightly
    axp.plot(P[0], P[1], marker="o", ms=5.5, color=navy, mec=navy)
    axp.plot(Q[0], Q[1], marker="o", ms=5.5, color=navy, mec=navy)
    axp.plot(X[0], X[1], marker="o", ms=4.5, color=gray, mec=gray)
    axp.plot(H[0], H[1], marker="o", ms=4.0, color=gray, mec=gray)

    # Labels with offsets
    def label_point(name, P, offset):
        axp.text(P[0] + offset[0], P[1] + offset[1], name, color=navy, fontsize=12,
                 ha="center", va="center")

    label_point("A", A, (0.0, 0.35))
    label_point("B", B, (0.35, 0.05))
    label_point("C", C, (0.35, -0.15))
    label_point("D", D, (-0.35, -0.15))
    label_point("E", E, (-0.35, 0.05))

    axp.text(X[0] + 0.25, X[1] - 0.25, "X", color=gray, fontsize=11, ha="left", va="top")
    axp.text(H[0] - 0.25, H[1] - 0.25, "H", color=navy, fontsize=11, ha="right", va="top")
    axp.text(P[0] + 0.25, P[1] + 0.15, "P", color=navy, fontsize=11, ha="left", va="bottom")
    axp.text(Q[0] - 0.25, Q[1] + 0.15, "Q", color=navy, fontsize=11, ha="right", va="bottom")

    # Circle label omega near an empty arc
    omega_pos = M + np.array([r*0.65, r*0.55])
    axp.text(omega_pos[0], omega_pos[1], r"$\omega$", color=teal, fontsize=14,
             ha="center", va="center")

    # Optional: lightly label O
    axp.text(0.15, -0.15, "O", color=gray, fontsize=10, ha="left", va="top", alpha=0.7)

    # Limits with padding
    all_pts = np.vstack([A, B, C, D, E, X, H, P, Q, M])
    xmin, ymin = all_pts.min(axis=0)
    xmax, ymax = all_pts.max(axis=0)
    pad = 1.2
    axp.set_xlim(xmin - pad, xmax + pad)
    axp.set_ylim(ymin - pad, ymax + pad)

    return fig
