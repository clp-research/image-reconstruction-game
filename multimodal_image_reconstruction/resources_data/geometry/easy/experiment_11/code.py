
import matplotlib.pyplot as plt
import numpy as np

def GENERATE():
    fig = plt.figure(figsize=(8, 6), dpi=120)
    ax = plt.gca()
    ax.set_aspect('equal', adjustable='box')

    # Limits with padding so everything fits
    ax.set_xlim(0, 10)
    ax.set_ylim(0.5, 8.5)

    # Faint grid (10% opacity)
    ax.set_xticks(np.arange(0, 11, 1))
    ax.set_yticks(np.arange(0, 10, 1))
    ax.grid(True, color='#BFBFBF', linewidth=1.0, alpha=0.10)

    # Hide spines and tick labels (keep grid)
    for spine in ax.spines.values():
        spine.set_visible(False)
    ax.tick_params(left=False, bottom=False, labelleft=False, labelbottom=False)

    # Points
    A = np.array([1.0, 2.0])
    B = np.array([9.0, 2.0])
    C = np.array([3.0, 7.0])
    D = np.array([7.0, 7.0])

    main_col = '#2B2B2B'
    tick_col = '#B0127B'
    blue = '#2E6BE6'

    # Main segments (stroke width 2 px)
    lw_main = 2.0
    ax.plot([A[0], B[0]], [A[1], B[1]], color=main_col, linewidth=lw_main)
    ax.plot([A[0], C[0]], [A[1], C[1]], color=main_col, linewidth=lw_main)
    ax.plot([B[0], C[0]], [B[1], C[1]], color=main_col, linewidth=lw_main)
    ax.plot([A[0], D[0]], [A[1], D[1]], color=main_col, linewidth=lw_main)
    ax.plot([B[0], D[0]], [B[1], D[1]], color=main_col, linewidth=lw_main)

    # Dashed diagonal CD (6 on, 4 off)
    ax.plot([C[0], D[0]], [C[1], D[1]], color=blue, linewidth=1.8, linestyle=(0, (6, 4)))

    # Intersection E of CD with AB (y=2). CD is horizontal at y=7, so extend line to meet AB at x=5.
    E = np.array([5.0, 2.0])
    # Draw extended dashed line from C to E and D to E to show intersection with AB
    ax.plot([C[0], E[0]], [C[1], E[1]], color=blue, linewidth=1.8, linestyle=(0, (6, 4)))
    ax.plot([D[0], E[0]], [D[1], E[1]], color=blue, linewidth=1.8, linestyle=(0, (6, 4)))

    # Mark E
    ax.scatter([E[0]], [E[1]], s=35, color=blue, zorder=5)

    # Labels (sans-serif 14 pt)
    font = dict(fontsize=14, fontfamily='sans-serif', color='black')

    # Point labels with slight offsets
    ax.text(A[0]-0.25, A[1]-0.35, "A", **font)
    ax.text(B[0]+0.10, B[1]-0.35, "B", **font)
    ax.text(C[0]-0.25, C[1]+0.20, "C", **font)
    ax.text(D[0]+0.10, D[1]+0.20, "D", **font)
    ax.text(E[0]+0.12, E[1]-0.35, "E", **font)

    # Label AB centered below
    midAB = (A + B) / 2
    ax.text(midAB[0]-0.25, midAB[1]-0.55, "AB", **font)

    # Tick mark helper
    def draw_ticks(P, Q, n=1, color=tick_col, lw=1.5, tick_len=0.22, gap=0.12):
        P = np.array(P, dtype=float)
        Q = np.array(Q, dtype=float)
        v = Q - P
        L = np.hypot(v[0], v[1])
        if L == 0:
            return
        u = v / L
        perp = np.array([-u[1], u[0]])
        M = (P + Q) / 2.0
        # Place multiple ticks along the segment direction, centered at midpoint
        offsets = []
        if n == 1:
            offsets = [0.0]
        else:
            start = -gap * (n - 1) / 2.0
            offsets = [start + i * gap for i in range(n)]
        for t in offsets:
            center = M + u * t
            a = center - perp * (tick_len / 2.0)
            b = center + perp * (tick_len / 2.0)
            ax.plot([a[0], b[0]], [a[1], b[1]], color=color, linewidth=lw, solid_capstyle='round', zorder=6)

    # Congruency ticks: AC=AD (single), BC=BD (double)
    draw_ticks(A, C, n=1)
    draw_ticks(A, D, n=1)
    draw_ticks(B, C, n=2)
    draw_ticks(B, D, n=2)

    # Right-angle box at E between AB (horizontal) and CD (vertical through E)
    # Draw a small square with corner at E, extending right and up
    s = 0.35
    ax.plot([E[0], E[0] + s], [E[1], E[1]], color=blue, linewidth=1.5)
    ax.plot([E[0] + s, E[0] + s], [E[1], E[1] + s], color=blue, linewidth=1.5)
    ax.plot([E[0] + s, E[0]], [E[1] + s, E[1] + s], color=blue, linewidth=1.5)

    # Optional perpendicular label near the box
    ax.text(E[0] + s + 0.10, E[1] + s - 0.05, "⊥", fontsize=14, fontfamily='sans-serif', color=blue)

    return fig
