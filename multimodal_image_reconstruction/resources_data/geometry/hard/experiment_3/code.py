
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Arc, Polygon

def GENERATE():
    fig = plt.figure(figsize=(8, 8))
    plt.axis('equal')
    plt.axis('off')

    # Colors/styles
    navy = '#0b1f3a'
    gray = '#9aa0a6'
    teal = '#1aa6a6'
    magenta = '#c218c2'
    orange = '#d97706'
    purple = '#7c3aed'

    lw_main = 3.0
    lw_aux = 1.2
    lw_teal = 1.6
    lw_orange = 2.2

    # Points of regular hexagon (R=4)
    s3 = np.sqrt(3)
    A = np.array([4.0, 0.0])
    B = np.array([2.0, 2.0*s3])
    C = np.array([-2.0, 2.0*s3])
    D = np.array([-4.0, 0.0])
    E = np.array([-2.0, -2.0*s3])
    F = np.array([2.0, -2.0*s3])
    O = np.array([0.0, 0.0])

    # Helper functions
    def draw_seg(P1, P2, color, lw=1.5, ls='-'):
        plt.plot([P1[0], P2[0]], [P1[1], P2[1]], color=color, lw=lw, ls=ls, solid_capstyle='round')

    def proj_point_to_line(P, X1, X2):
        v = X2 - X1
        t = np.dot(P - X1, v) / np.dot(v, v)
        return X1 + t * v

    def unit(v):
        n = np.linalg.norm(v)
        return v / n if n != 0 else v

    def add_point(P, label, offset=(0.12, 0.12), ha='left', va='bottom'):
        plt.scatter([P[0]], [P[1]], s=22, color='black', zorder=5)
        plt.text(P[0] + offset[0], P[1] + offset[1], label,
                 fontsize=12, family='sans-serif', ha=ha, va=va, color='black')

    def right_angle_square(vertex, along1, along2, size=0.28, color=teal, lw=1.4):
        # along1 and along2 are points defining rays from vertex
        u = unit(along1 - vertex)
        v = unit(along2 - vertex)
        p1 = vertex + u * size
        p2 = p1 + v * size
        p3 = vertex + v * size
        poly = Polygon([vertex, p1, p2, p3], closed=True, fill=False, edgecolor=color, lw=lw)
        plt.gca().add_patch(poly)

    def angle_arc(center, p1, p2, radius=0.6, color=magenta, lw=1.8):
        a1 = np.degrees(np.arctan2(p1[1]-center[1], p1[0]-center[0]))
        a2 = np.degrees(np.arctan2(p2[1]-center[1], p2[0]-center[0]))
        # choose smaller sweep
        da = (a2 - a1) % 360
        if da > 180:
            a1, a2 = a2, a1
            da = (a2 - a1) % 360
        arc = Arc((center[0], center[1]), 2*radius, 2*radius, angle=0,
                  theta1=a1, theta2=a1+da, color=color, lw=lw)
        plt.gca().add_patch(arc)

    # Main hexagon edges
    hex_pts = [A, B, C, D, E, F, A]
    for i in range(6):
        draw_seg(hex_pts[i], hex_pts[i+1], navy, lw=lw_main)

    # Long diagonals (thin gray)
    draw_seg(A, D, gray, lw=lw_aux)
    draw_seg(B, E, gray, lw=lw_aux)
    draw_seg(C, F, gray, lw=lw_aux)

    # Chords AC and CE (thin gray)
    draw_seg(A, C, gray, lw=lw_aux)
    draw_seg(C, E, gray, lw=lw_aux)

    # Perpendicular from O to AB -> H
    H = proj_point_to_line(O, A, B)
    # line through O perpendicular to AB
    vAB = B - A
    nAB = np.array([-vAB[1], vAB[0]])
    nAB = unit(nAB)
    L = 7.0
    draw_seg(O - nAB*L, O + nAB*L, teal, lw=lw_teal, ls='--')
    # Right angle at H: between HO and HA
    right_angle_square(H, O, A, size=0.28, color=teal, lw=1.4)

    # Perpendicular from O to CD -> K
    K = proj_point_to_line(O, C, D)
    vCD = D - C
    nCD = np.array([-vCD[1], vCD[0]])
    nCD = unit(nCD)
    draw_seg(O - nCD*L, O + nCD*L, teal, lw=lw_teal, ls='--')
    right_angle_square(K, O, D, size=0.28, color=teal, lw=1.4)

    # Highlight quadrilateral connections: HK and BK in orange
    draw_seg(H, K, orange, lw=lw_orange)
    draw_seg(B, K, orange, lw=lw_orange)

    # Point P midpoint of BO
    P = 0.5 * (B + O)  # (1, sqrt(3))

    # Segment PC (thin gray)
    draw_seg(P, C, gray, lw=lw_aux)

    # Circle omega centered at P radius PH
    r = np.linalg.norm(P - H)
    circ = Circle((P[0], P[1]), r, fill=False, edgecolor=purple, lw=1.4)
    plt.gca().add_patch(circ)

    # Intersection of circle with segment PC (other than P), choose closer to C
    d = C - P
    dd = np.dot(d, d)
    if dd == 0:
        Q = P.copy()
    else:
        # Solve |t d| = r => t = r/|d|, take positive along toward C
        t = r / np.sqrt(dd)
        Q = P + t * d

    # Angle arcs: alpha = angle HPC at P, beta = angle COF at O
    angle_arc(P, H, C, radius=0.65, color=magenta, lw=1.8)
    plt.text(P[0] + 0.55, P[1] + 0.15, r'$\alpha$', fontsize=13, family='sans-serif', color=magenta)

    angle_arc(O, C, F, radius=0.45, color=magenta, lw=1.8)
    plt.text(O[0] + 0.25, O[1] - 0.55, r'$\beta$', fontsize=13, family='sans-serif', color=magenta)

    # Plot points and labels
    add_point(A, 'A', offset=(0.15, -0.15), ha='left', va='top')
    add_point(B, 'B', offset=(0.12, 0.12))
    add_point(C, 'C', offset=(-0.35, 0.12), ha='right', va='bottom')
    add_point(D, 'D', offset=(-0.15, -0.15), ha='right', va='top')
    add_point(E, 'E', offset=(-0.35, -0.15), ha='right', va='top')
    add_point(F, 'F', offset=(0.12, -0.15), ha='left', va='top')
    add_point(O, 'O', offset=(0.12, 0.12))
    add_point(H, 'H', offset=(0.12, -0.18), ha='left', va='top')
    add_point(K, 'K', offset=(-0.12, -0.18), ha='right', va='top')
    add_point(P, 'P', offset=(0.12, 0.12))
    add_point(Q, 'Q', offset=(-0.12, 0.12), ha='right', va='bottom')

    # Comfortable margins
    all_pts = np.vstack([A, B, C, D, E, F, O, H, K, P, Q])
    xmin, ymin = all_pts.min(axis=0)
    xmax, ymax = all_pts.max(axis=0)
    pad = 1.2
    plt.xlim(xmin - pad, xmax + pad)
    plt.ylim(ymin - pad, ymax + pad)

    return fig
