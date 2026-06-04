
import numpy as np
import matplotlib.pyplot as plt

def GENERATE():
    # Domain split
    x1 = np.linspace(-6, -1, 1200)
    x2 = np.linspace(-1, 1, 1200)
    x3 = np.linspace(1, 6, 1200)

    # Piecewise definition
    y1 = -1 + ((x1 + 2) ** 2) / 4 + 0.5 * np.sin(3 * x1)
    y2 = x2 * np.exp(-x2**2) + np.abs(x2 + 0.5) - 0.75
    y3 = np.log(x3 + 1) + 1 / (x3 + 2) + 0.5 * np.cos(2 * (x3 - 1))

    fig, ax = plt.subplots(figsize=(8, 4.8), dpi=150)

    ax.plot(x1, y1, color="black", linewidth=2)
    ax.plot(x2, y2, color="black", linewidth=2)
    ax.plot(x3, y3, color="black", linewidth=2)

    # Axes styling (no title/legend)
    ax.axhline(0, color="black", linewidth=1)
    ax.axvline(0, color="black", linewidth=1)
    ax.set_xlim(-6, 6)

    y_all = np.concatenate([y1, y2, y3])
    y_min, y_max = np.min(y_all), np.max(y_all)
    pad = 0.08 * (y_max - y_min + 1e-9)
    ax.set_ylim(y_min - pad, y_max + pad)

    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.grid(False)

    return fig
