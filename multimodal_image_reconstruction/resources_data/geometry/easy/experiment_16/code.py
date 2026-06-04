
import numpy as np
import matplotlib.pyplot as plt

def GENERATE():
    # Geometry setup
    O = np.array([0.0, 0.0])
    angA = np.deg2rad(20.0)
    angB = np.deg2rad(90.0)  # 70° between rays
    rA, rB = 6.0, 6.0
    A = rA * np.array([np.cos(angA), np.sin(angA)])
    B = rB * np.array([np.cos(angB), np.sin(angB)])

    # Foot of perpendicular from O to line AB
    AB = B - A
    t = -np.dot(A, AB) / np.dot(AB, AB)
    H = A + t * AB

    # Figure
    fig = plt.figure(figsize=(7.2, 5.4), facecolor="white")
    plt.rcParams["font.family"] = "Serif"

    # Axes limits with padding
    pts = np.vstack([O, A, B, H])
    xmin, ymin = pts.min(axis=0)
    xmax, ymax = pts.max(axis=0)
    padx = (xmax - xmin) * 0.25 + 1.0
    pady = (ymax - ymin) * 0.25 + 1.0
    plt.xlim(xmin - padx, xmax + padx)
    plt.ylim(ymin - pady, ymax + pady)
    plt.gca().set_aspect("equal", adjustable="box")

    # Grid (faint)
    plt.grid(True, color="#B0B0B0", alpha=0.10, linewidth=1.0)

    # Hide spines/ticks but keep grid
    ax = plt.gca()
    for s in ax.spines.values():
        s.set_visible(False)
    ax.tick_params(left=False, bottom=False, labelleft=False, labelbottom=False)

    # Line weights
    lw_main = 2.2
    lw_aux = 1.4

    # Rays OA and OB (extend beyond A and B)
    ray_len = 8.0
    OA_dir = np.array([np.cos(angA), np.sin(angA)])
    OB_dir = np.array([np.cos(angB), np.sin(angB)])
    OA_end = O + ray_len * OA_dir
    OB_end = O + ray_len * OB_dir
    plt.plot([O[0], OA_end[0]], [O[1], OA_end[1]], color="black", linewidth=lw_main)
    plt.plot([O[0], OB_end[0]], [O[1], OB_end[1]], color="black", linewidth=lw_main)

    # Triangle edges: AB solid, plus segments OA and OB already as rays
    plt.plot([A[0], B[0]], [A[1], B[1]], color="black", linewidth=lw_main)

    # Perpendicular line through O to AB (dashed slate-blue)
    n = np.array([-AB[1], AB[0]])
    n = n / np.linalg.norm(n)
    # Choose long segment spanning view
    span = max((xmax - xmin) + 2 * padx, (ymax - ymin) + 2 * pady) * 0.7
    P1 = O - span * n
    P2 = O + span * n
    plt.plot([P1[0], P2[0]], [P1[1], P2[1]],
             color="#5A6E8C", linewidth=lw_aux, linestyle=(0, (4, 4)))

    # Right-angle marker at H between AB and OH
    u = AB / np.linalg.norm(AB)
    v = (O - H)
    v = v / np.linalg.norm(v)
    s = 0.45
    p = H + s * u
    q = H + s * v
    r = H + s * u + s * v
    plt.plot([H[0], p[0]], [H[1], p[1]], color="black", linewidth=lw_aux)
    plt.plot([H[0], q[0]], [H[1], q[1]], color="black", linewidth=lw_aux)
    plt.plot([p[0], r[0]], [p[1], r[1]], color="black", linewidth=lw_aux)
    plt.plot([q[0], r[0]], [q[1], r[1]], color="black", linewidth=lw_aux)

    # Tick marks on AH and HB (single tick each)
    def tick_at(point, direction, length=0.28):
        # direction along segment; tick is perpendicular
        d = direction / np.linalg.norm(direction)
        perp = np.array([-d[1], d[0]])
        a = point - (length / 2) * perp
        b = point + (length / 2) * perp
        plt.plot([a[0], b[0]], [a[1], b[1]], color="black", linewidth=lw_aux)

    mid_AH = (A + H) / 2
    mid_HB = (H + B) / 2
    tick_at(mid_AH, H - A)
    tick_at(mid_HB, B - H)

    # Angle arc at O for 70°
    arc_r = 1.2
    th = np.linspace(angA, angB, 120)
    arc = O + arc_r * np.column_stack([np.cos(th), np.sin(th)])
    plt.plot(arc[:, 0], arc[:, 1], color="#C7642A", linewidth=lw_aux)

    # Angle label "70°"
    th_mid = (angA + angB) / 2
    label_pos = O + 1.55 * np.array([np.cos(th_mid), np.sin(th_mid)])
    plt.text(label_pos[0], label_pos[1], "70°", color="#333333",
             fontsize=14, ha="center", va="center")

    # Point markers (small)
    def draw_point(P):
        plt.plot(P[0], P[1], marker="o", markersize=4.5, color="black", zorder=5)

    for P in [O, A, B, H]:
        draw_point(P)

    # Labels
    def label(P, txt, offset):
        plt.text(P[0] + offset[0], P[1] + offset[1], txt,
                 color="#333333", fontsize=14, ha="center", va="center")

    label(O, "O", np.array([-0.35, -0.35]))
    label(A, "A", np.array([0.35, 0.15]))
    label(B, "B", np.array([0.25, 0.35]))
    label(H, "H", np.array([0.25, -0.35]))

    return fig
