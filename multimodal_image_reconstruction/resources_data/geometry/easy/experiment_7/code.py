
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

def GENERATE():
    # Canvas
    fig = plt.figure(figsize=(7.2, 5.2), facecolor="white")
    ax = plt.gca()
    ax.set_facecolor("white")
    ax.set_aspect("equal", adjustable="box")
    ax.set_xlim(80, 580)
    ax.set_ylim(60, 420)
    ax.axis("off")

    # Border (thin light-gray)
    border = Rectangle((0, 0), 1, 1, transform=ax.transAxes, fill=False,
                       edgecolor="#D0D0D0", linewidth=1.0, clip_on=False)
    ax.add_patch(border)

    # Points
    A = (140, 360)
    B = (520, 360)
    C = (520, 120)
    D = ((A[0] + C[0]) / 2, (A[1] + C[1]) / 2)  # midpoint of AC

    # Colors and widths
    charcoal = "#2E2E2E"
    blue = "#1E5AA8"
    magenta = "#B0006D"
    lw_main = 2.0
    lw_aux = 1.5

    # Triangle edges
    ax.plot([A[0], B[0]], [A[1], B[1]], color=charcoal, linewidth=lw_main)  # AB
    ax.plot([B[0], C[0]], [B[1], C[1]], color=charcoal, linewidth=lw_main)  # BC
    ax.plot([A[0], C[0]], [A[1], C[1]], color=blue, linewidth=lw_main)      # AC

    # Median BD
    ax.plot([B[0], D[0]], [B[1], D[1]], color=magenta, linewidth=lw_aux)

    # Right angle marker at B (small square)
    s = 22
    right_sq = Rectangle((B[0] - s, B[1] - s), s, s, fill=False,
                         edgecolor=charcoal, linewidth=lw_aux)
    ax.add_patch(right_sq)

    # 90° label near marker
    ax.text(B[0] - s - 28, B[1] - s + 6, "90°", color="black", fontsize=12,
            ha="left", va="center")

    # Helper: draw tick marks on a segment
    def draw_ticks(P, Q, t=0.5, n=1, length=12, color="black", lw=1.5):
        x1, y1 = P
        x2, y2 = Q
        mx = x1 + t * (x2 - x1)
        my = y1 + t * (y2 - y1)
        dx = x2 - x1
        dy = y2 - y1
        L = (dx * dx + dy * dy) ** 0.5
        if L == 0:
            return
        # unit perpendicular
        px = -dy / L
        py = dx / L

        # spacing between multiple ticks
        gap = 6
        offsets = [0] if n == 1 else [-(n - 1) / 2 * gap + i * gap for i in range(n)]
        for off in offsets:
            cx = mx + (dx / L) * off
            cy = my + (dy / L) * off
            ax.plot([cx - px * length / 2, cx + px * length / 2],
                    [cy - py * length / 2, cy + py * length / 2],
                    color=color, linewidth=lw)

    # Single blue ticks on AD and DC
    draw_ticks(A, D, t=0.5, n=1, length=12, color=blue, lw=lw_aux)
    draw_ticks(D, C, t=0.5, n=1, length=12, color=blue, lw=lw_aux)

    # Double magenta ticks on BD, AD, DC (to indicate BD = AD = DC)
    draw_ticks(B, D, t=0.55, n=2, length=12, color=magenta, lw=lw_aux)
    draw_ticks(A, D, t=0.35, n=2, length=12, color=magenta, lw=lw_aux)
    draw_ticks(D, C, t=0.65, n=2, length=12, color=magenta, lw=lw_aux)

    # Point labels
    ax.text(A[0] - 18, A[1] + 10, "A", color="black", fontsize=13, ha="right", va="bottom")
    ax.text(B[0] + 10, B[1] + 10, "B", color="black", fontsize=13, ha="left", va="bottom")
    ax.text(C[0] + 10, C[1] - 6, "C", color="black", fontsize=13, ha="left", va="top")
    ax.text(D[0] - 10, D[1] - 12, "D", color="black", fontsize=13, ha="right", va="top")

    return plt.gcf()
