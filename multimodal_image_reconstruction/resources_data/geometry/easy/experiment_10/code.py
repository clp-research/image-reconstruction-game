
import matplotlib.pyplot as plt
import numpy as np

def GENERATE():
    fig = plt.figure(figsize=(7.2, 4.2), dpi=150)
    plt.figure(fig.number)
    plt.axis('equal')
    plt.xlim(-0.8, 8.8)
    plt.ylim(-0.8, 4.8)
    plt.gca().set_facecolor('white')

    # Faint grid (5% opacity)
    plt.grid(True, color='#B0B0B0', linewidth=1.0, alpha=0.05)

    maroon = '#6B1F2B'
    blue = '#3E6B8A'
    orange = '#F2A23A'
    textc = '#222222'

    # Points
    A = np.array([0.0, 0.0])
    B = np.array([8.0, 0.0])
    C = np.array([8.0, 4.0])
    D = np.array([0.0, 4.0])
    E = np.array([4.0, 2.0])

    # Rectangle edges (2 px)
    rect = np.array([A, B, C, D, A])
    plt.plot(rect[:, 0], rect[:, 1], color=maroon, linewidth=2)

    # Diagonals (2 px)
    plt.plot([A[0], C[0]], [A[1], C[1]], color=blue, linewidth=2)
    plt.plot([B[0], D[0]], [B[1], D[1]], color=blue, linewidth=2)

    # Right-angle marker at B (small square aligned to BA and BC)
    s = 0.45
    ra_x = [B[0], B[0]-s, B[0]-s, B[0], B[0]]
    ra_y = [B[1], B[1], B[1]+s, B[1]+s, B[1]]
    plt.plot(ra_x, ra_y, color=orange, linewidth=1)

    # Point E (filled dot) and label
    plt.scatter([E[0]], [E[1]], s=28, color=blue, zorder=5)
    plt.text(E[0] + 0.18, E[1] + 0.12, "E", color=textc, fontsize=11, ha='left', va='bottom')

    # Vertex labels (offset ~0.25)
    plt.text(A[0] - 0.25, A[1] - 0.25, "A", color=textc, fontsize=11, ha='right', va='top')
    plt.text(B[0] + 0.25, B[1] - 0.25, "B", color=textc, fontsize=11, ha='left', va='top')
    plt.text(C[0] + 0.25, C[1] + 0.25, "C", color=textc, fontsize=11, ha='left', va='bottom')
    plt.text(D[0] - 0.25, D[1] + 0.25, "D", color=textc, fontsize=11, ha='right', va='bottom')

    def draw_tick(p1, p2, center, tick_len=0.28, color=maroon, lw=1, n=1, spacing=0.14):
        v = p2 - p1
        vn = v / (np.linalg.norm(v) + 1e-12)
        perp = np.array([-vn[1], vn[0]])
        offsets = [0.0] if n == 1 else [-(n-1)/2.0*spacing + i*spacing for i in range(n)]
        for off in offsets:
            c = center + vn * off
            a = c - perp * (tick_len / 2.0)
            b = c + perp * (tick_len / 2.0)
            plt.plot([a[0], b[0]], [a[1], b[1]], color=color, linewidth=lw)

    # Tick marks: AE = CE (one tick each), BE = DE (two ticks each)
    draw_tick(A, E, (A + E) / 2.0, n=1, lw=1)
    draw_tick(C, E, (C + E) / 2.0, n=1, lw=1)
    draw_tick(B, E, (B + E) / 2.0, n=2, lw=1)
    draw_tick(D, E, (D + E) / 2.0, n=2, lw=1)

    # Clean axes
    plt.xticks([])
    plt.yticks([])
    for spine in plt.gca().spines.values():
        spine.set_visible(False)

    return plt.gcf()
