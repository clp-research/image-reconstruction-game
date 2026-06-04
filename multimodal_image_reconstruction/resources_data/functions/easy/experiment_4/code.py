
import numpy as np
import matplotlib.pyplot as plt

def GENERATE():
    fig, ax = plt.subplots(figsize=(8, 4.5))

    # Piece 1: x <= -1
    x1 = np.linspace(-8, -1, 1200)
    y1 = -((x1 + 2) ** 2) / 3 + 0.6 * np.sin(3 * (x1 + 2)) - 1

    # Piece 2: -1 < x < 1
    x2 = np.linspace(-1, 1, 1200, endpoint=False)[1:]  # avoid exactly -1
    y2 = 0.5 * np.abs(x2) + x2 - (x2 ** 3) / 6

    # Piece 3: x >= 1
    x3 = np.linspace(1, 8, 1200)
    y3 = np.log(x3) + 2 - 1 / x3 + 0.4 * np.cos(4 * x3) * np.exp(-0.7 * (x3 - 1))

    ax.plot(x1, y1, color="black", linewidth=2)
    ax.plot(x2, y2, color="black", linewidth=2)
    ax.plot(x3, y3, color="black", linewidth=2)

    ax.axhline(0, color="black", linewidth=1)
    ax.axvline(0, color="black", linewidth=1)

    ax.set_xlim(-8, 8)
    y_all = np.concatenate([y1, y2, y3])
    ypad = 0.08 * (y_all.max() - y_all.min() + 1e-9)
    ax.set_ylim(y_all.min() - ypad, y_all.max() + ypad)

    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.grid(False)

    return ax
