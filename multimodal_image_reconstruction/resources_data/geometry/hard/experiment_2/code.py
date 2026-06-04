
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Arc

def GENERATE():
    # Colors
    col_grey = "#B0B0B0"
    col_navy = "#1D2B53"
    col_teal = "#1BA6A6"
    col_orange = "#E07A2D"
    col_purple = "#6A4C93"
    col_red = "#C62828"

    plt.rcParams["font.family"] = "serif"

    fig = plt.figure(figsize=(7.2, 7.2), dpi=160)
    ax = plt.gca()
    ax.set_facecolor("white")
    ax.set_aspect("equal", adjustable="box")
    ax.set_axis_off()

    def pt(theta_deg, r=5.0):
        th = np.deg2rad(theta_deg)
        return np.array([r*np.cos(th), r*np.sin(th)], dtype=float)

    # Vertices
    P = pt(90)
    Q = pt(18)
    R = pt(-54)
    S = pt(-126)
    T = pt(162)
    O = np.array([0.0, 0.0])

    verts = {"P": P, "Q": Q, "R": R, "S": S, "T": T}

    # Helpers
    def line_intersection(p1, p2, p3, p4):
        # intersection of infinite lines p1->p2 and p3->p4
        x1, y1 = p1; x2, y2 = p2; x3, y3 = p3; x4, y4 = p4
        den = (x1-x2)*(y3-y4) - (y1-y2)*(x3-x4)
        if abs(den) < 1e-12:
            return None
        px = ((x1*y2 - y1*x2)*(x3-x4) - (x1-x2)*(x3*y4 - y3*x4)) / den
        py = ((x1*y2 - y1*x2)*(y3-y4) - (y1-y2)*(x3*y4 - y3*x4)) / den
        return np.array([px, py], dtype=float)

    def proj_point_to_line(p, a, b):
        # projection of p onto infinite line through a-b
        ab = b - a
        t = np.dot(p - a, ab) / np.dot(ab, ab)
        return a + t * ab, t

    def segment_circle_intersections(a, b, c, r):
        # intersections of segment a-b with circle center c radius r
        d = b - a
        f = a - c
        A = np.dot(d, d)
        B = 2*np.dot(f, d)
        C = np.dot(f, f) - r*r
        disc = B*B - 4*A*C
        if disc < -1e-10:
            return []
        disc = max(0.0, disc)
        sdisc = np.sqrt(disc)
        t1 = (-B - sdisc) / (2*A)
        t2 = (-B + sdisc) / (2*A)
        pts = []
        for t in [t1, t2]:
            if -1e-9 <= t <= 1+1e-9:
                pts.append(a + t*d)
        # de-duplicate if tangent
        if len(pts) == 2 and np.linalg.norm(pts[0]-pts[1]) < 1e-7:
            pts = [pts[0]]
        return pts

    def line_circle_intersections(a, b, c, r):
        # intersections of infinite line a-b with circle center c radius r
        d = b - a
        f = a - c
        A = np.dot(d, d)
        B = 2*np.dot(f, d)
        C = np.dot(f, f) - r*r
        disc = B*B - 4*A*C
        if disc < -1e-10:
            return []
        disc = max(0.0, disc)
        sdisc = np.sqrt(disc)
        t1 = (-B - sdisc) / (2*A)
        t2 = (-B + sdisc) / (2*A)
        pts = [a + t1*d, a + t2*d]
        if np.linalg.norm(pts[0]-pts[1]) < 1e-7:
            pts = [pts[0]]
        return pts

    def draw_segment(a, b, color, lw=2.0, z=3, ls='-'):
        ax.plot([a[0], b[0]], [a[1], b[1]], color=color, lw=lw, ls=ls, zorder=z)

    def draw_point(p, kind="solid", color="black", ms=5, mew=1.2, z=6):
        if kind == "solid":
            ax.plot(p[0], p[1], marker="o", ms=ms, color=color, mec=color, mfc=color, zorder=z)
        else:
            ax.plot(p[0], p[1], marker="o", ms=ms, color=color, mec=color, mfc="white", mew=mew, zorder=z)

    def label_point(name, p, offset):
        ax.text(p[0] + offset[0], p[1] + offset[1], name, fontsize=12, color="black",
                ha="center", va="center", zorder=10)

    # Construction lines: light crosshair and a few diagonals (thin grey)
    lim = 7.8
    for y in np.linspace(-7, 7, 5):
        ax.plot([-lim, lim], [y, y], color=col_grey, lw=0.6, zorder=0)
    for x in np.linspace(-7, 7, 5):
        ax.plot([x, x], [-lim, lim], color=col_grey, lw=0.6, zorder=0)

    # Pentagon edges
    order = ["P", "Q", "R", "S", "T", "P"]
    for i in range(len(order)-1):
        a = verts[order[i]]
        b = verts[order[i+1]]
        draw_segment(a, b, col_navy, lw=2.2, z=3)

    # Diagonals PR and QS
    draw_segment(P, R, col_navy, lw=2.0, z=2.8)
    draw_segment(Q, S, col_navy, lw=2.0, z=2.8)

    # Intersection X
    X = line_intersection(P, R, Q, S)
    draw_point(X, "solid", color="black", ms=4.5)
    label_point("X", X, offset=np.array([0.25, 0.25]))

    # Perpendicular from X to ST meeting at U
    # Foot of perpendicular to segment ST
    U, tU = proj_point_to_line(X, S, T)
    # Ensure U lies on segment ST; for regular pentagon it should
    draw_segment(X, U, col_teal, lw=2.2, z=4)

    draw_point(U, "open", color="black", ms=5.5, mew=1.2)
    label_point("U", U, offset=np.array([0.25, -0.25]))

    # Right-angle marker at U between ST and UX
    def right_angle_marker(U, A, B, size=0.35):
        # rays U->A and U->B
        v1 = A - U
        v2 = B - U
        if np.linalg.norm(v1) < 1e-9 or np.linalg.norm(v2) < 1e-9:
            return
        e1 = v1 / np.linalg.norm(v1)
        e2 = v2 / np.linalg.norm(v2)
        p1 = U + size * e1
        p2 = p1 + size * e2
        p3 = U + size * e2
        ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color=col_orange, lw=2.0, zorder=7)
        ax.plot([p3[0], p2[0]], [p3[1], p2[1]], color=col_orange, lw=2.0, zorder=7)

    right_angle_marker(U, T, X, size=0.35)

    # Midpoint V of QR
    V = 0.5*(Q + R)
    draw_point(V, "solid", color="black", ms=4.5)
    label_point("V", V, offset=np.array([0.25, 0.15]))
    draw_segment(X, V, col_teal, lw=2.2, z=4)

    # Circle omega with diameter XV
    Cw = 0.5*(X + V)
    rw = 0.5*np.linalg.norm(X - V)
    circ = Circle((Cw[0], Cw[1]), rw, fill=False, ec=col_purple, lw=2.4, zorder=2.2)
    ax.add_patch(circ)
    # label omega near circle
    ax.text(Cw[0] + 0.2, Cw[1] + rw + 0.35, "ω", fontsize=13, color=col_purple,
            ha="left", va="center", zorder=10)

    # Intersections with side QR -> choose closer to Q as A
    pts_QR = segment_circle_intersections(Q, R, Cw, rw)
    if len(pts_QR) == 0:
        A = V.copy()
    elif len(pts_QR) == 1:
        A = pts_QR[0]
    else:
        d0 = np.linalg.norm(pts_QR[0] - Q)
        d1 = np.linalg.norm(pts_QR[1] - Q)
        A = pts_QR[0] if d0 <= d1 else pts_QR[1]

    draw_point(A, "solid", color="black", ms=4.5)
    label_point("A", A, offset=np.array([0.25, 0.25]))
    if np.linalg.norm(A - X) > 1e-6:
        draw_segment(X, A, col_teal, lw=2.2, z=4)

    # Extend PR beyond R by ~2.5 cm (thin grey)
    dirPR = (R - P)
    dirPR = dirPR / np.linalg.norm(dirPR)
    Rext = R + 2.6 * dirPR
    draw_segment(R, Rext, col_grey, lw=1.0, z=1.5)

    # Circle intersection with extended ray PR: choose point outside segment PR
    pts_linePR = line_circle_intersections(P, R, Cw, rw)
    # Determine which intersection lies beyond R along direction from P to R
    B = None
    if len(pts_linePR) >= 1:
        # parameterize along P + t*(R-P)
        d = (R - P)
        dd = np.dot(d, d)
        best = None
        for pt_ in pts_linePR:
            t = np.dot(pt_ - P, d) / dd
            # beyond R means t > 1
            if t > 1.0001:
                best = pt_
                break
        if best is None:
            # fallback: choose farthest from segment midpoint
            best = max(pts_linePR, key=lambda z: np.linalg.norm(z - R))
        B = best
    else:
        B = Rext.copy()

    draw_point(B, "solid", color="black", ms=4.5)
    label_point("B", B, offset=np.array([0.25, -0.25]))
    draw_segment(X, B, col_teal, lw=2.2, z=4)

    # Angle arc at X for ∠AXB and label φ
    vXA = A - X
    vXB = B - X
    if np.linalg.norm(vXA) > 1e-9 and np.linalg.norm(vXB) > 1e-9:
        angA = np.degrees(np.arctan2(vXA[1], vXA[0]))
        angB = np.degrees(np.arctan2(vXB[1], vXB[0]))
        # choose smaller sweep
        def normang(a):
            a = a % 360.0
            return a
        a1 = normang(angA)
        a2 = normang(angB)
        d = (a2 - a1) % 360.0
        if d > 180:
            start, end = a2, a1
            sweep = (a1 - a2) % 360.0
        else:
            start, end = a1, a2
            sweep = d
        r_arc = 0.75
        arc = Arc((X[0], X[1]), 2*r_arc, 2*r_arc, angle=0, theta1=start, theta2=start+sweep,
                  color=col_red, lw=2.0, zorder=8)
        ax.add_patch(arc)
        # place phi near middle of arc
        midang = np.deg2rad(start + 0.5*sweep)
        phi_pos = X + (r_arc + 0.25) * np.array([np.cos(midang), np.sin(midang)])
        ax.text(phi_pos[0], phi_pos[1], "φ", fontsize=13, color=col_red,
                ha="center", va="center", zorder=9)

    # Label vertices
    label_offsets = {
        "P": np.array([0.0, 0.45]),
        "Q": np.array([0.45, 0.15]),
        "R": np.array([0.45, -0.25]),
        "S": np.array([-0.35, -0.35]),
        "T": np.array([-0.45, 0.15]),
    }
    for name, p in verts.items():
        label_point(name, p, label_offsets.get(name, np.array([0.25, 0.25])))

    # Limits to fit all
    all_pts = [P, Q, R, S, T, X, U, V, A, B, Cw, Rext]
    xs = [p[0] for p in all_pts]
    ys = [p[1] for p in all_pts]
    pad = 1.2
    ax.set_xlim(min(xs)-pad, max(xs)+pad)
    ax.set_ylim(min(ys)-pad, max(ys)+pad)

    return fig
