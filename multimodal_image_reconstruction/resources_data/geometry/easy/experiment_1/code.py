
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle
import numpy as np

def GENERATE():
    # Canvas setup (900x600 px)
    dpi = 100
    fig = plt.figure(figsize=(900/dpi, 600/dpi), dpi=dpi, facecolor="#FAF7F0")
    axp = fig.add_axes([0, 0, 1, 1])
    axp.set_xlim(0, 900)
    axp.set_ylim(600, 0)  # invert y to use pixel-like coordinates
    axp.set_aspect('equal', adjustable='box')
    axp.axis('off')

    navy = "#1E3A8A"
    gray = "#6B7280"
    crimson = "#B91C1C"
    textc = "#2B2B2B"

    # Key points
    A = (200, 350)
    B = (700, 350)
    M = (450, 350)
    C = (450, 190)

    # Perpendicular bisector (behind points)
    axp.plot([M[0], M[0]], [120, 580], color=gray, linewidth=2.5, solid_capstyle='round', zorder=1)

    # AB segment
    axp.plot([A[0], B[0]], [A[1], B[1]], color=navy, linewidth=3, solid_capstyle='round', zorder=2)

    # Triangle sides CA and CB
    axp.plot([C[0], A[0]], [C[1], A[1]], color=crimson, linewidth=3, solid_capstyle='round', zorder=3)
    axp.plot([C[0], B[0]], [C[1], B[1]], color=crimson, linewidth=3, solid_capstyle='round', zorder=3)

    # Right-angle marker at M (outline)
    s = 14
    rect = Rectangle((M[0], M[1]-s), s, s, fill=False, edgecolor=gray, linewidth=2.5, zorder=4)
    axp.add_patch(rect)

    # Tick marks on CA and CB (single tick near midpoints)
    def tick_at(point, direction, length=16, color=crimson, lw=3, z=5):
        dx, dy = direction
        n = (dx*dx + dy*dy) ** 0.5
        if n == 0:
            return
        dx, dy = dx/n, dy/n
        # perpendicular direction
        px, py = -dy, dx
        x0, y0 = point
        x1, y1 = x0 - px*length/2, y0 - py*length/2
        x2, y2 = x0 + px*length/2, y0 + py*length/2
        axp.plot([x1, x2], [y1, y2], color=color, linewidth=lw, solid_capstyle='round', zorder=z)

    # Use given approximate locations for ticks
    tick_CA = (325, 270)
    tick_CB = (575, 270)
    dir_CA = (A[0]-C[0], A[1]-C[1])
    dir_CB = (B[0]-C[0], B[1]-C[1])
    tick_at(tick_CA, dir_CA)
    tick_at(tick_CB, dir_CB)

    # Points on top
    axp.add_patch(Circle(A, radius=5, facecolor=navy, edgecolor='none', zorder=10))
    axp.add_patch(Circle(B, radius=5, facecolor=navy, edgecolor='none', zorder=10))
    axp.add_patch(Circle(M, radius=4, facecolor=navy, edgecolor='none', zorder=10))
    axp.add_patch(Circle(C, radius=5, facecolor=crimson, edgecolor='none', zorder=10))

    # Labels (Times New Roman)
    axp.text(A[0]-12, A[1]+18, "A", ha='right', va='top', fontsize=22, fontname="Times New Roman", color=textc, zorder=20)
    axp.text(B[0]+12, B[1]+18, "B", ha='left', va='top', fontsize=22, fontname="Times New Roman", color=textc, zorder=20)
    axp.text(M[0]+10, M[1]+22, "M", ha='left', va='top', fontsize=22, fontname="Times New Roman", color=textc, zorder=20)
    axp.text(C[0]+12, C[1]-8, "C", ha='left', va='bottom', fontsize=22, fontname="Times New Roman", color=textc, zorder=20)

    # Measurement note
    axp.text(450, 265, "CA = CB", ha='center', va='center', fontsize=20, fontname="Times New Roman", color=crimson, zorder=15)

    return fig
