
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Arc

def GENERATE():
    fig = plt.figure(figsize=(8.2, 4.8), dpi=150)
    plt.axis('off')
    plt.gca().set_aspect('equal', adjustable='box')

    # Colors/styles
    main_col = '#2F3B44'
    aux_col = '#8A8F95'
    teal = '#1AA6A6'
    magenta = '#C03A8B'
    navy = '#223A70'

    main_lw = 2.2
    aux_lw = 1.2
    teal_lw = 2.0

    # Points
    A = np.array([0.0, 0.0])
    B = np.array([6.0, 0.0])
    D = np.array([1.5, 3.5])
    C = np.array([7.5, 3.5])

    M = (A + B) / 2.0
    N = (C + D) / 2.0
    O = (M + N) / 2.0
    r = np.linalg.norm(N - M) / 2.0

    # Helpers
    def plot_seg(P, Q, color, lw, ls='-'):
        plt.plot([P[0], Q[0]], [P[1], Q[1]], color=color, lw=lw, ls=ls, solid_capstyle='round')

    def dot(P, color=main_col, ms=4.5):
        plt.plot(P[0], P[1], marker='o', ms=ms, color=color, mec=color)

    def unit(v):
        n = np.linalg.norm(v)
        return v / n if n != 0 else v

    def project_point_to_line(P, X0, X1):
        v = X1 - X0
        t = np.dot(P - X0, v) / np.dot(v, v)
        return X0 + t * v, t

    def circle_line_intersections(center, radius, X0, X1):
        # Line: X = X0 + t*(X1-X0)
        d = X1 - X0
        f = X0 - center
        a = np.dot(d, d)
        b = 2 * np.dot(f, d)
        c = np.dot(f, f) - radius * radius
        disc = b*b - 4*a*c
        if disc < 0:
            return []
        s = np.sqrt(max(disc, 0.0))
        t1 = (-b - s) / (2*a)
        t2 = (-b + s) / (2*a)
        P1 = X0 + t1 * d
        P2 = X0 + t2 * d
        return [(t1, P1), (t2, P2)]

    def right_angle_marker(vertex, dir1, dir2, size=0.22, color=navy, lw=1.4):
        u = unit(dir1)
        v = unit(dir2)
        p1 = vertex + u * size
        p2 = p1 + v * size
        p3 = vertex + v * size
        plt.plot([vertex[0], p1[0]], [vertex[1], p1[1]], color=color, lw=lw)
        plt.plot([p1[0], p2[0]], [p1[1], p2[1]], color=color, lw=lw)
        plt.plot([vertex[0], p3[0]], [vertex[1], p3[1]], color=color, lw=lw)

    def label(text, P, offset=(0.08, 0.08), ha='left', va='bottom'):
        plt.text(P[0] + offset[0], P[1] + offset[1], text,
                 fontsize=12, fontfamily='serif', color='black', ha=ha, va=va)

    # Parallelogram edges
    plot_seg(A, B, main_col, main_lw)
    plot_seg(B, C, main_col, main_lw)
    plot_seg(C, D, main_col, main_lw)
    plot_seg(D, A, main_col, main_lw)

    # Midpoints and MN
    dot(M, color=main_col, ms=4.2)
    dot(N, color=main_col, ms=4.2)
    plot_seg(M, N, aux_col, aux_lw, ls=(0, (4, 3)))

    # Circle with diameter MN
    circ = Circle((O[0], O[1]), r, fill=False, ec=teal, lw=teal_lw)
    plt.gca().add_patch(circ)

    # Diagonal AC
    plot_seg(A, C, main_col, main_lw)

    # Intersections P, Q of circle with AC
    inter = circle_line_intersections(O, r, A, C)
    inter_sorted = sorted(inter, key=lambda x: x[0])
    if len(inter_sorted) >= 2:
        tP, P = inter_sorted[0]
        tQ, Q = inter_sorted[1]
    else:
        # Fallback (should not happen)
        P = A + 0.35*(C-A)
        Q = A + 0.75*(C-A)

    dot(P, color=main_col, ms=4.2)
    dot(Q, color=main_col, ms=4.2)

    # Perpendiculars from B and D to AC
    H, tH = project_point_to_line(B, A, C)
    K, tK = project_point_to_line(D, A, C)
    plot_seg(B, H, aux_col, aux_lw)
    plot_seg(D, K, aux_col, aux_lw)

    # Right-angle markers at H and K
    dir_AC = C - A
    dir_perp = np.array([-dir_AC[1], dir_AC[0]])
    right_angle_marker(H, dir_AC, B - H, size=0.22, color=navy, lw=1.4)
    right_angle_marker(K, dir_AC, D - K, size=0.22, color=navy, lw=1.4)

    # Transversals BP and DQ
    plot_seg(B, P, main_col, main_lw)
    plot_seg(D, Q, main_col, main_lw)

    # Radii OP and OQ
    plot_seg(O, P, teal, 1.2)
    plot_seg(O, Q, teal, 1.2)

    # Central angle arc and label theta
    v1 = P - O
    v2 = Q - O
    ang1 = np.degrees(np.arctan2(v1[1], v1[0]))
    ang2 = np.degrees(np.arctan2(v2[1], v2[0]))
    # Choose the smaller arc
    a1 = ang1 % 360
    a2 = ang2 % 360
    d = (a2 - a1) % 360
    if d > 180:
        start, end = a2, a1
        sweep = (a1 - a2) % 360
    else:
        start, end = a1, a2
        sweep = d
    arc_r = 0.55 * r
    arc = Arc((O[0], O[1]), 2*arc_r, 2*arc_r, angle=0, theta1=start, theta2=start+sweep,
              color=magenta, lw=1.8)
    plt.gca().add_patch(arc)

    mid_ang = np.radians((start + sweep/2.0) % 360)
    theta_pos = O + (arc_r + 0.18) * np.array([np.cos(mid_ang), np.sin(mid_ang)])
    plt.text(theta_pos[0], theta_pos[1], r'$\theta$', fontsize=13, fontfamily='serif',
             color='black', ha='center', va='center')

    # Labels with offsets
    label('A', A, offset=(-0.18, -0.22), ha='right', va='top')
    label('B', B, offset=(0.12, -0.22), ha='left', va='top')
    label('C', C, offset=(0.12, 0.10), ha='left', va='bottom')
    label('D', D, offset=(-0.18, 0.10), ha='right', va='bottom')

    label('M', M, offset=(0.00, -0.28), ha='center', va='top')
    label('N', N, offset=(0.00, 0.18), ha='center', va='bottom')
    label('O', O, offset=(0.10, -0.05), ha='left', va='center')

    # Place P and Q labels slightly off the diagonal
    n_diag = unit(np.array([-(C-A)[1], (C-A)[0]]))
    label('P', P, offset=tuple(0.18*n_diag + np.array([-0.02, 0.02])), ha='left', va='bottom')
    label('Q', Q, offset=tuple(0.18*n_diag + np.array([0.02, 0.02])), ha='left', va='bottom')

    label('H', H, offset=(-0.12, -0.18), ha='right', va='top')
    label('K', K, offset=(0.12, 0.12), ha='left', va='bottom')

    # Limits with padding to fit all elements
    pts = np.vstack([A, B, C, D, M, N, O, P, Q, H, K])
    xmin, ymin = pts.min(axis=0)
    xmax, ymax = pts.max(axis=0)
    pad_x = 0.9
    pad_y = 0.9
    plt.xlim(xmin - pad_x, xmax + pad_x)
    plt.ylim(ymin - pad_y, ymax + pad_y)

    return plt.gcf()
