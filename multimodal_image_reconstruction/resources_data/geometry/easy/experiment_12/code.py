
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Arc, Rectangle

def GENERATE():
    # Colors and styles
    charcoal = "#2B2B2B"
    sky = "#2D9CDB"
    magenta = "#C2185B"

    lw_main = 2.2
    lw_aux = 1.6

    fig = plt.figure(figsize=(8.2, 5.2), dpi=150, facecolor="white")
    ax = plt.gca()
    ax.set_aspect("equal", adjustable="box")
    ax.set_facecolor("white")

    # Faint grid
    ax.grid(True, color="#D9D9D9", linewidth=0.6, alpha=0.18)

    # Geometry setup
    P = np.array([1.2, 2.0])
    theta_low = -25 * np.pi / 180.0
    theta_high = theta_low + 50 * np.pi / 180.0
    theta_bis = (theta_low + theta_high) / 2.0

    uQ = np.array([np.cos(theta_low), np.sin(theta_low)])
    uR = np.array([np.cos(theta_high), np.sin(theta_high)])
    uS = np.array([np.cos(theta_bis), np.sin(theta_bis)])

    # Points on rays
    d = 4.2
    Q = P + d * uQ
    R = P + d * uR

    # Point S on bisector
    tS = 2.35
    S = P + tS * uS

    # Perpendicular line through S to PS
    n = np.array([-uS[1], uS[0]])  # perpendicular direction
    # Intersections with rays PR and PQ
    # Solve S + a*n = P + t*u  => a*n - t*u = P - S
    def intersect_with_ray(u):
        M = np.column_stack((n, -u))
        rhs = (P - S)
        a, t = np.linalg.solve(M, rhs)
        return S + a * n, a, t

    A, aA, tA = intersect_with_ray(uR)
    B, aB, tB = intersect_with_ray(uQ)

    # Extend rays for drawing
    ray_len = 6.2
    endR = P + ray_len * uR
    endQ = P + ray_len * uQ

    # Draw rays PR and PQ
    ax.plot([P[0], endR[0]], [P[1], endR[1]], color=charcoal, lw=lw_main, solid_capstyle="round")
    ax.plot([P[0], endQ[0]], [P[1], endQ[1]], color=charcoal, lw=lw_main, solid_capstyle="round")

    # Draw bisector PS (dashed)
    endS = P + 5.6 * uS
    ax.plot([P[0], endS[0]], [P[1], endS[1]], color=sky, lw=lw_aux, ls=(0, (6, 5)), solid_capstyle="round")

    # Draw perpendicular line l through S across diagram
    # Choose endpoints based on intersections A and B with some margin
    a_min = min(aA, aB) - 1.6
    a_max = max(aA, aB) + 1.6
    L1 = S + a_min * n
    L2 = S + a_max * n
    ax.plot([L1[0], L2[0]], [L1[1], L2[1]], color=charcoal, lw=lw_main, solid_capstyle="round")

    # Draw segments SA and SB
    ax.plot([S[0], A[0]], [S[1], A[1]], color=charcoal, lw=lw_main, solid_capstyle="round")
    ax.plot([S[0], B[0]], [S[1], B[1]], color=charcoal, lw=lw_main, solid_capstyle="round")

    # Tick marks on SA and SB (identical)
    def draw_tick_on_segment(X, Y, frac=0.55, tick_len=0.18):
        v = Y - X
        p = X + frac * v
        vnorm = np.linalg.norm(v)
        if vnorm == 0:
            return
        vhat = v / vnorm
        perp = np.array([-vhat[1], vhat[0]])
        t1 = p - (tick_len / 2) * perp
        t2 = p + (tick_len / 2) * perp
        ax.plot([t1[0], t2[0]], [t1[1], t2[1]], color=charcoal, lw=lw_main, solid_capstyle="round")

    draw_tick_on_segment(S, A)
    draw_tick_on_segment(S, B)

    # Right-angle box at intersection of l and PS (at S)
    # Build small square with sides along uS and n
    box_size = 0.22
    corner = S + 0.02 * uS + 0.02 * n
    p1 = corner
    p2 = corner + box_size * uS
    p3 = p2 + box_size * n
    p4 = corner + box_size * n
    ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color=charcoal, lw=lw_main)
    ax.plot([p2[0], p3[0]], [p2[1], p3[1]], color=charcoal, lw=lw_main)
    ax.plot([p3[0], p4[0]], [p3[1], p4[1]], color=charcoal, lw=lw_main)
    ax.plot([p4[0], p1[0]], [p4[1], p1[1]], color=charcoal, lw=lw_main)

    # Angle arcs at P for equal angles
    # Use two arcs with same radius, spanning each half-angle
    r_arc = 0.85
    ang_low_deg = np.degrees(theta_low)
    ang_bis_deg = np.degrees(theta_bis)
    ang_high_deg = np.degrees(theta_high)

    arc1 = Arc((P[0], P[1]), 2*r_arc, 2*r_arc, angle=0,
               theta1=ang_bis_deg, theta2=ang_high_deg, color=magenta, lw=2.0)
    arc2 = Arc((P[0], P[1]), 2*r_arc, 2*r_arc, angle=0,
               theta1=ang_low_deg, theta2=ang_bis_deg, color=magenta, lw=2.0)
    ax.add_patch(arc1)
    ax.add_patch(arc2)

    # Labels
    def label(pt, text, offset):
        ax.text(pt[0] + offset[0], pt[1] + offset[1], text,
                fontsize=12, color=charcoal, ha="center", va="center")

    label(P, "P", (-0.18, -0.18))
    label(R, "R", (0.18, 0.18))
    label(Q, "Q", (0.18, -0.18))
    label(S, "S", (0.18, 0.12))
    label(A, "A", (0.18, 0.12))
    label(B, "B", (0.18, -0.12))

    # Label line l (italic)
    midL = (L1 + L2) / 2
    ax.text(midL[0] + 0.15, midL[1] + 0.18, "ℓ", fontsize=13, color=charcoal, fontstyle="italic")

    # Limits to fit everything
    pts = np.vstack([P, Q, R, S, A, B, L1, L2])
    xmin, ymin = pts.min(axis=0) - np.array([0.8, 0.8])
    xmax, ymax = pts.max(axis=0) + np.array([0.8, 0.8])
    ax.set_xlim(xmin, xmax)
    ax.set_ylim(ymin, ymax)

    # Clean axes
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)

    return fig
