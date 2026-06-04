
import matplotlib.pyplot as plt
import numpy as np

def GENERATE():
    fig = plt.figure(figsize=(7.2, 5.2), dpi=150)
    plt.gca().set_aspect('equal', adjustable='box')
    plt.gca().set_facecolor('white')

    # Points
    A = np.array([1.0, 1.0])
    B = np.array([8.5, 1.0])
    C = np.array([8.5, 6.0])
    D = np.array([1.0, 6.0])
    E = (A + C) / 2.0
    F = np.array([4.5, 1.0])

    # Limits
    xmin, xmax = 0.3, 9.2
    ymin, ymax = 0.3, 6.7
    plt.xlim(xmin, xmax)
    plt.ylim(ymin, ymax)

    # Grid (faint light-gray square grid)
    plt.xticks(np.arange(np.floor(xmin), np.ceil(xmax) + 1, 1))
    plt.yticks(np.arange(np.floor(ymin), np.ceil(ymax) + 1, 1))
    plt.grid(True, which='major', color='#e6e6e6', linewidth=0.8)

    # Hide spines and tick labels
    for spine in plt.gca().spines.values():
        spine.set_visible(False)
    plt.tick_params(left=False, bottom=False, labelleft=False, labelbottom=False)

    # Styles
    main_color = '#333333'
    main_lw = 2.2
    aux_lw = 1.2
    dash = (0, (5, 4))

    # Rectangle ABCD
    rect_x = [A[0], B[0], C[0], D[0], A[0]]
    rect_y = [A[1], B[1], C[1], D[1], A[1]]
    plt.plot(rect_x, rect_y, color=main_color, linewidth=main_lw)

    # Diagonals
    plt.plot([A[0], C[0]], [A[1], C[1]], color='#b22222', linewidth=2.2)  # deep red
    plt.plot([B[0], D[0]], [B[1], D[1]], color='#1f4aa8', linewidth=2.2)  # deep blue

    # Dashed vertical line l through E
    plt.plot([E[0], E[0]], [ymin, ymax], color='#7a3db8', linewidth=aux_lw, linestyle=dash)

    # Segment EF
    plt.plot([E[0], F[0]], [E[1], F[1]], color='#2e8b57', linewidth=2.2)

    # Right angle marker at F between EF and AB
    # AB is horizontal; EF is vertical at F (since E.x == F.x)
    s = 0.28
    x0, y0 = F[0], F[1]
    plt.plot([x0, x0], [y0, y0 + s], color=main_color, linewidth=1.6)
    plt.plot([x0, x0 + s], [y0 + s, y0 + s], color=main_color, linewidth=1.6)
    plt.plot([x0 + s, x0 + s], [y0 + s, y0], color=main_color, linewidth=1.6)

    # Tick marks on diagonals: single on AE and EC, double on BE and ED
    def draw_ticks(P, Q, t, n=1, tick_len=0.22, gap=0.10, color=main_color, lw=1.6):
        P = np.array(P); Q = np.array(Q)
        v = Q - P
        L = np.hypot(v[0], v[1])
        if L == 0:
            return
        u = v / L
        perp = np.array([-u[1], u[0]])
        center = P + t * v
        offsets = [0.0] if n == 1 else [-(gap/2), (gap/2)]
        for off in offsets:
            c = center + off * u
            a = c - (tick_len/2) * perp
            b = c + (tick_len/2) * perp
            plt.plot([a[0], b[0]], [a[1], b[1]], color=color, linewidth=lw)

    # Single ticks on AE and EC (place near midpoints of each half)
    draw_ticks(A, E, t=0.55, n=1)
    draw_ticks(E, C, t=0.45, n=1)

    # Double ticks on BE and ED
    draw_ticks(B, E, t=0.55, n=2)
    draw_ticks(E, D, t=0.45, n=2)

    # Labels (black, 10 pt) just outside rectangle
    fs = 10
    plt.text(A[0]-0.25, A[1]-0.35, "A", fontsize=fs, color='black')
    plt.text(B[0]+0.10, B[1]-0.35, "B", fontsize=fs, color='black')
    plt.text(C[0]+0.10, C[1]+0.10, "C", fontsize=fs, color='black')
    plt.text(D[0]-0.25, D[1]+0.10, "D", fontsize=fs, color='black')
    plt.text(E[0]+0.12, E[1]+0.10, "E", fontsize=fs, color='black')
    plt.text(F[0]+0.12, F[1]-0.35, "F", fontsize=fs, color='black')

    # Label line l in purple near its top
    plt.text(E[0]+0.12, ymax-0.25, "ℓ", fontsize=fs, color='#7a3db8')

    return plt.gcf()
