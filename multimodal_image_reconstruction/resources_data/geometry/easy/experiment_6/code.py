
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Arc, Polygon

def GENERATE():
    fig = plt.figure(figsize=(7, 5), facecolor="white")
    plt.axis("equal")
    plt.axis("off")

    # Geometry
    R = 1.0
    O = np.array([0.0, 0.0])
    A = np.array([-R, 0.0])
    B = np.array([ R, 0.0])

    # Choose P on upper-right arc
    theta = np.deg2rad(55)
    P = np.array([R*np.cos(theta), R*np.sin(theta)])

    # Circle
    plt.gca().add_patch(Circle((O[0], O[1]), R, fill=False, lw=2, ec="#1F3A93"))

    # Diameter AB
    plt.plot([A[0], B[0]], [A[1], B[1]], color="#1F3A93", lw=2)

    # Chords PA and PB
    plt.plot([P[0], A[0]], [P[1], A[1]], color="#0B6E4F", lw=2)
    plt.plot([P[0], B[0]], [P[1], B[1]], color="#0B6E4F", lw=2)

    # Labels
    plt.text(A[0]-0.06, A[1]-0.08, "A", color="black", fontsize=12, ha="right", va="top")
    plt.text(B[0]+0.06, B[1]-0.08, "B", color="black", fontsize=12, ha="left", va="top")
    plt.text(O[0], O[1]+0.08, "O", color="black", fontsize=12, ha="center", va="bottom")
    plt.text(P[0]+0.05, P[1]+0.05, "P", color="black", fontsize=12, ha="left", va="bottom")

    # Angle arc at P between vectors to A and B
    vA = A - P
    vB = B - P
    angA = np.degrees(np.arctan2(vA[1], vA[0]))
    angB = np.degrees(np.arctan2(vB[1], vB[0]))

    # Ensure arc is the smaller one
    def wrap(a):
        return (a + 360) % 360

    a1, a2 = wrap(angA), wrap(angB)
    d = (a2 - a1) % 360
    if d > 180:
        a1, a2 = a2, a1
        d = (a2 - a1) % 360

    arc_r = 0.22
    plt.gca().add_patch(Arc((P[0], P[1]), 2*arc_r, 2*arc_r, angle=0,
                            theta1=a1, theta2=a2, lw=2, ec="#F39C12"))

    # "90°" label near arc (mid-angle)
    mid = np.deg2rad((a1 + d/2) % 360)
    tpos = P + (arc_r + 0.08) * np.array([np.cos(mid), np.sin(mid)])
    plt.text(tpos[0], tpos[1], "90°", color="#F39C12", fontsize=12, ha="center", va="center")

    # Right-angle square marker at P aligned with chords
    u1 = vA / np.linalg.norm(vA)
    u2 = vB / np.linalg.norm(vB)
    s = 0.12
    Q1 = P + s * u1
    Q2 = P + s * u2
    Q3 = Q1 + s * u2
    plt.gca().add_patch(Polygon([P, Q1, Q3, Q2], closed=True, fill=False, ec="#F39C12", lw=2))

    # Optional caption
    plt.text(0.0, -1.25, "Angle in a semicircle", color="#666666",
             fontsize=12, ha="center", va="top", family="sans-serif")

    # Limits with padding so everything fits
    plt.xlim(-1.35, 1.35)
    plt.ylim(-1.35, 1.25)

    return plt.gcf()
