
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Arc, Polygon

def GENERATE():
    # Colors
    col_main = "#0B7285"   # deep teal
    col_aux  = "#495057"   # medium gray
    col_circ = "#9C36B5"   # plum
    col_ra   = "#F08C00"   # orange
    col_arc  = "#C92A2A"   # red

    lw_main = 2.2
    lw_aux  = 1.4
    lw_circ = 1.2

    fig = plt.figure(figsize=(7.2, 7.2), dpi=160)
    ax = plt.gca()
    ax.set_aspect('equal', adjustable='box')
    ax.axis('off')

    def rot90(v):
        return np.array([-v[1], v[0]], dtype=float)

    def line_intersection(p1, p2, p3, p4):
        # Intersection of infinite lines p1->p2 and p3->p4
        x1, y1 = p1; x2, y2 = p2
        x3, y3 = p3; x4, y4 = p4
        den = (x1-x2)*(y3-y4) - (y1-y2)*(x3-x4)
        if abs(den) < 1e-12:
            return None
        px = ((x1*y2 - y1*x2)*(x3-x4) - (x1-x2)*(x3*y4 - y3*x4)) / den
        py = ((x1*y2 - y1*x2)*(y3-y4) - (y1-y2)*(x3*y4 - y3*x4)) / den
        return np.array([px, py], dtype=float)

    def foot_point_to_line(x, a, b):
        # Foot from x to infinite line through a-b
        ab = b - a
        t = np.dot(x - a, ab) / np.dot(ab, ab)
        h = a + t * ab
        return h, t

    def segment_intersection(p1, p2, p3, p4):
        # Intersection of segments (including endpoints) if exists
        ip = line_intersection(p1, p2, p3, p4)
        if ip is None:
            return None
        def within(p, a, b):
            mn = np.minimum(a, b) - 1e-9
            mx = np.maximum(a, b) + 1e-9
            return np.all(p >= mn) and np.all(p <= mx)
        if within(ip, p1, p2) and within(ip, p3, p4):
            return ip
        return None

    def draw_segment(p, q, color, lw):
        ax.plot([p[0], q[0]], [p[1], q[1]], color=color, lw=lw, solid_capstyle='round')

    def draw_point(p, label=None, offset=(0.0, 0.0), fontsize=10, ha='center', va='center'):
        ax.scatter([p[0]], [p[1]], s=28, c='black', zorder=6)
        if label is not None:
            ax.text(p[0] + offset[0], p[1] + offset[1], label,
                    color='white', fontsize=fontsize, ha=ha, va=va,
                    zorder=7,
                    bbox=dict(boxstyle="round,pad=0.18", fc="black", ec="black", lw=0.0))

    def right_angle_marker(h, a, x, size=0.35):
        # Marker at h for angle between segments h-a and h-x (assumed perpendicular)
        u = a - h
        v = x - h
        nu = np.linalg.norm(u); nv = np.linalg.norm(v)
        if nu < 1e-9 or nv < 1e-9:
            return
        u = u / nu
        v = v / nv
        p1 = h + u * size
        p2 = p1 + v * size
        p3 = h + v * size
        ax.plot([h[0], p1[0]], [h[1], p1[1]], color=col_ra, lw=1.6, zorder=5)
        ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color=col_ra, lw=1.6, zorder=5)
        ax.plot([p2[0], p3[0]], [p2[1], p3[1]], color=col_ra, lw=1.6, zorder=5)

    # Base circle Γ
    O = np.array([0.0, 0.0])
    R = 5.0
    ax.add_patch(Circle(O, R, fill=False, ec=col_circ, lw=lw_circ, zorder=1))

    # Points A,B,C,D,E on Γ at given angles (degrees, CCW)
    angles_deg = {"A": 90, "B": 18, "C": 306, "D": 234, "E": 162}
    pts = {}
    for k, ang in angles_deg.items():
        t = np.deg2rad(ang)
        pts[k] = np.array([R*np.cos(t), R*np.sin(t)], dtype=float)

    A, B, C, D, E = pts["A"], pts["B"], pts["C"], pts["D"], pts["E"]

    # Star edges: AC, CE, EB, BD, DA
    edges = {
        "AC": (A, C),
        "CE": (C, E),
        "EB": (E, B),
        "BD": (B, D),
        "DA": (D, A),
    }
    for name, (p, q) in edges.items():
        draw_segment(p, q, col_main, lw_main)

    # Compute inner pentagon vertices as intersections of non-adjacent star edges
    # P = AC ∩ BD, Q = BD ∩ CE
    P = line_intersection(*edges["AC"], *edges["BD"])
    Q = line_intersection(*edges["BD"], *edges["CE"])
    Rv = line_intersection(*edges["CE"], *edges["DA"])
    Sv = line_intersection(*edges["DA"], *edges["EB"])
    Tv = line_intersection(*edges["EB"], *edges["AC"])

    inner = {"P": P, "Q": Q, "R": Rv, "S": Sv, "T": Tv}

    # Order inner vertices around centroid to label consecutively P,Q,R,S,T going around
    cen = sum(inner.values()) / 5.0
    order = sorted(inner.items(), key=lambda kv: np.arctan2(kv[1][1]-cen[1], kv[1][0]-cen[0]))
    names_in_order = [kv[0] for kv in order]
    pts_in_order = [kv[1] for kv in order]

    # Rotate order so it starts at P and proceeds CCW
    if "P" in names_in_order:
        i0 = names_in_order.index("P")
        names_in_order = names_in_order[i0:] + names_in_order[:i0]
        pts_in_order = pts_in_order[i0:] + pts_in_order[:i0]

    # Ensure Q is next; if not, reverse direction
    if len(names_in_order) >= 2 and names_in_order[1] != "Q":
        names_in_order = [names_in_order[0]] + list(reversed(names_in_order[1:]))
        pts_in_order = [pts_in_order[0]] + list(reversed(pts_in_order[1:]))

    # Map to consecutive labels P,Q,R,S,T
    target_labels = ["P", "Q", "R", "S", "T"]
    inner_pts = {}
    for lab, p in zip(target_labels, pts_in_order):
        inner_pts[lab] = p

    P = inner_pts["P"]; Q = inner_pts["Q"]; Rpt = inner_pts["R"]; Spt = inner_pts["S"]; Tpt = inner_pts["T"]

    # Draw diagonals of inner pentagon: PR, QS, RT
    draw_segment(P, Rpt, col_aux, lw_aux)
    draw_segment(Q, Spt, col_aux, lw_aux)
    draw_segment(Rpt, Tpt, col_aux, lw_aux)

    # X = intersection of PR and QS
    X = line_intersection(P, Rpt, Q, Spt)

    # Perpendicular feet H on AC and K on BD
    H, tH = foot_point_to_line(X, *edges["AC"])
    K, tK = foot_point_to_line(X, *edges["BD"])

    # Draw XH and XK
    draw_segment(X, H, col_aux, lw_aux)
    draw_segment(X, K, col_aux, lw_aux)

    # Right-angle markers at H and K
    right_angle_marker(H, edges["AC"][0], X, size=0.33)
    right_angle_marker(K, edges["BD"][0], X, size=0.33)

    # Circle ω with diameter HK
    M = (H + K) / 2.0
    r_w = np.linalg.norm(H - M)
    ax.add_patch(Circle(M, r_w, fill=False, ec=col_circ, lw=lw_circ*0.95, zorder=1))

    # Intersections of ω with segment XH again at U (U != H) and with XK again at V (V != K)
    def other_intersection_on_ray(Xp, Hp, center, rad):
        d = Hp - Xp
        a = np.dot(d, d)
        b = 2*np.dot(d, Xp - center)
        c = np.dot(Xp - center, Xp - center) - rad*rad
        disc = b*b - 4*a*c
        if disc < 0:
            return None
        sdisc = np.sqrt(max(0.0, disc))
        t1 = (-b - sdisc) / (2*a)
        t2 = (-b + sdisc) / (2*a)
        # choose t that is not the one giving H (and is on segment between X and H if possible)
        tH_seg = np.dot(Hp - Xp, d) / a  # should be 1
        candidates = [t1, t2]
        # prefer within [0,1] and far from tH_seg
        best = None
        best_key = None
        for t in candidates:
            if t < -1e-9:
                continue
            p = Xp + t*d
            key = (0 if (t <= 1+1e-9) else 1, abs(t - tH_seg))
            if best is None or key < best_key:
                best = p
                best_key = key
        return best

    U = other_intersection_on_ray(X, H, M, r_w)
    V = other_intersection_on_ray(X, K, M, r_w)

    # Draw chords HU and KV
    if U is not None:
        draw_segment(H, U, col_aux, lw_aux)
    if V is not None:
        draw_segment(K, V, col_aux, lw_aux)

    # Angle arc at X between rays XU and XV
    def angle_of(v):
        return np.degrees(np.arctan2(v[1], v[0]))

    if U is not None and V is not None:
        a1 = angle_of(U - X)
        a2 = angle_of(V - X)
        # choose smaller sweep
        def norm(a):
            a = a % 360.0
            return a
        a1n, a2n = norm(a1), norm(a2)
        d = (a2n - a1n) % 360.0
        if d > 180:
            # swap to get smaller arc
            a1n, a2n = a2n, a1n
            d = (a2n - a1n) % 360.0
        arc_r = 0.75
        ax.add_patch(Arc((X[0], X[1]), 2*arc_r, 2*arc_r, angle=0,
                         theta1=a1n, theta2=a1n + d, ec=col_arc, lw=1.6, zorder=4))
        midang = np.deg2rad(a1n + d/2.0)
        theta_pos = X + (arc_r + 0.35) * np.array([np.cos(midang), np.sin(midang)])
        ax.text(theta_pos[0], theta_pos[1], r"$\theta$", color=col_arc, fontsize=12,
                ha='center', va='center', zorder=7)

    # Labels for A-E just outside Γ
    for name in ["A", "B", "C", "D", "E"]:
        p = pts[name]
        v = p - O
        v = v / (np.linalg.norm(v) + 1e-12)
        off = 0.55 * v
        draw_point(p, name, offset=(off[0], off[1]), fontsize=10)

    # Inner labels (inside small pentagon)
    inner_offsets = {
        "P": np.array([0.0, 0.0]),
        "Q": np.array([0.0, 0.0]),
        "R": np.array([0.0, 0.0]),
        "S": np.array([0.0, 0.0]),
        "T": np.array([0.0, 0.0]),
    }
    for name, p in [("P", P), ("Q", Q), ("R", Rpt), ("S", Spt), ("T", Tpt)]:
        draw_point(p, name, offset=(inner_offsets[name][0], inner_offsets[name][1]), fontsize=9)

    # Other key points
    draw_point(O, "O", offset=(0.0, -0.55), fontsize=10)
    draw_point(X, "X", offset=(0.0, 0.55), fontsize=10)
    draw_point(H, "H", offset=(0.45, -0.35), fontsize=9)
    draw_point(K, "K", offset=(-0.45, -0.35), fontsize=9)
    if U is not None:
        draw_point(U, "U", offset=(0.45, 0.35), fontsize=9)
    if V is not None:
        draw_point(V, "V", offset=(-0.45, 0.35), fontsize=9)
    draw_point(M, "M", offset=(0.0, -0.55), fontsize=9)

    # Limits with padding to fit all labels
    all_pts = [O, A, B, C, D, E, P, Q, Rpt, Spt, Tpt, X, H, K, M]
    if U is not None: all_pts.append(U)
    if V is not None: all_pts.append(V)
    arr = np.vstack(all_pts)
    xmin, ymin = arr.min(axis=0)
    xmax, ymax = arr.max(axis=0)
    pad = 1.4
    ax.set_xlim(xmin - pad, xmax + pad)
    ax.set_ylim(ymin - pad, ymax + pad)

    return fig
