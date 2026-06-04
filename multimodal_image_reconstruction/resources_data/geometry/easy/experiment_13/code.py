
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Arc

def GENERATE():
    # Points
    A = np.array([120.0, 120.0])
    B = np.array([420.0, 120.0])
    C = np.array([460.0, 300.0])
    D = np.array([80.0, 300.0])

    # Intersection of diagonals AC and BD
    # Solve A + t(C-A) = B + u(D-B)
    v1 = C - A
    v2 = D - B
    M = np.column_stack((v1, -v2))
    rhs = B - A
    t, u = np.linalg.solve(M, rhs)
    E = A + t * v1

    # Styling
    maroon = "#6E1E2A"
    steel = "#2F5D8A"
    label_col = "#333333"
    main_lw = 2.2
    aux_lw = 1.2

    fig = plt.figure(figsize=(6.2, 4.6), dpi=120, facecolor="white")
    plt.axis("equal")
    plt.xlim(40, 500)
    plt.ylim(70, 350)

    # Grid (faint)
    plt.grid(True, color="#BFBFBF", alpha=0.10, linewidth=1.0)

    # Parallelogram edges
    xs = [A[0], B[0], C[0], D[0], A[0]]
    ys = [A[1], B[1], C[1], D[1], A[1]]
    plt.plot(xs, ys, color=maroon, linewidth=main_lw)

    # Diagonals
    plt.plot([A[0], C[0]], [A[1], C[1]], color=steel, linewidth=aux_lw)
    plt.plot([B[0], D[0]], [B[1], D[1]], color=steel, linewidth=aux_lw)

    # Point markers
    pts = {"A": A, "B": B, "C": C, "D": D, "E": E}
    for p in pts.values():
        plt.scatter([p[0]], [p[1]], s=28, c="black", zorder=5)

    # Tick mark helper
    def draw_ticks(P, Q, n=1, at=0.5, tick_len=10, gap=4, color="black", lw=1.2):
        P = np.array(P, dtype=float)
        Q = np.array(Q, dtype=float)
        v = Q - P
        L = np.hypot(v[0], v[1])
        if L == 0:
            return
        u = v / L
        perp = np.array([-u[1], u[0]])
        center = P + at * v

        # Multiple ticks: place them along the segment direction, centered at 'center'
        offsets = []
        if n == 1:
            offsets = [0.0]
        else:
            total = (n - 1) * gap
            start = -total / 2.0
            offsets = [start + i * gap for i in range(n)]

        for off in offsets:
            c = center + off * u
            a = c - (tick_len / 2.0) * perp
            b = c + (tick_len / 2.0) * perp
            plt.plot([a[0], b[0]], [a[1], b[1]], color=color, linewidth=lw, solid_capstyle="round", zorder=6)

    # Ticks on AC: one on AE and one on EC
    draw_ticks(A, E, n=1, at=0.55, tick_len=10, color="black", lw=1.2)
    draw_ticks(E, C, n=1, at=0.45, tick_len=10, color="black", lw=1.2)

    # Double ticks on BD: two on BE and two on ED
    draw_ticks(B, E, n=2, at=0.55, tick_len=10, gap=5, color="black", lw=1.2)
    draw_ticks(E, D, n=2, at=0.45, tick_len=10, gap=5, color="black", lw=1.2)

    # Angle arcs at B: between BA and BD, and between BD and BC
    def angle_deg(v):
        return (np.degrees(np.arctan2(v[1], v[0])) + 360.0) % 360.0

    BA = A - B
    BD = D - B
    BC = C - B
    a1 = angle_deg(BA)
    a2 = angle_deg(BD)
    a3 = angle_deg(BC)

    def arc_between(center, r, ang_start, ang_end, color="black", lw=1.0):
        # Draw the smaller arc from ang_start to ang_end (degrees)
        d = (ang_end - ang_start) % 360.0
        if d > 180.0:
            ang_start, ang_end = ang_end, ang_start
            d = (ang_end - ang_start) % 360.0
        arc = Arc((center[0], center[1]), 2*r, 2*r, angle=0,
                  theta1=ang_start, theta2=ang_start + d,
                  color=color, linewidth=lw)
        plt.gca().add_patch(arc)

    r = 18
    arc_between(B, r, a1, a2, color="black", lw=1.0)
    arc_between(B, r, a2, a3, color="black", lw=1.0)

    # Labels for points
    offsets = {
        "A": (-14, -18),
        "B": (8, -18),
        "C": (8, 8),
        "D": (-18, 8),
        "E": (8, 6),
    }
    for name, p in pts.items():
        dx, dy = offsets[name]
        plt.text(p[0] + dx, p[1] + dy, name, color=label_col, fontsize=11)

    # Diagonal labels near midpoints
    mid_AC = (A + C) / 2.0
    mid_BD = (B + D) / 2.0
    plt.text(mid_AC[0] + 8, mid_AC[1] + 6, "AC", color=steel, fontsize=10)
    plt.text(mid_BD[0] - 18, mid_BD[1] + 6, "BD", color=steel, fontsize=10)

    # Clean axes
    plt.xticks([])
    plt.yticks([])
    for spine in plt.gca().spines.values():
        spine.set_visible(False)

    return fig
