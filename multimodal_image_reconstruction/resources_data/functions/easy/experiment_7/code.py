
import numpy as np
import matplotlib.pyplot as plt

def GENERATE():
    fig, ax = plt.subplots(figsize=(8, 4.8))

    # Domains
    x1 = np.linspace(-10, -2, 2000)
    x2 = np.linspace(-2, 1, 2000, endpoint=True)
    x3 = np.linspace(1.001, 10, 2000)

    # Piecewise function
    y1 = -0.3 * (x1 + 3)**2 + 1 + 0.5 * np.exp(x1 + 3) * np.sin(3 * x1)
    y2 = 0.8 * np.abs(x2 + 2) + 0.2 * x2**3 - 0.4 + np.cos(4 * x2)
    y3 = np.log(x3) + 1 / (x3 + 1) + 0.3 * np.sin(np.pi * x3) - 0.2 * (x3 - 1)

    # Plot
    ax.plot(x1, y1, color="black", linewidth=1.6)
    ax.plot(x2, y2, color="black", linewidth=1.6)
    ax.plot(x3, y3, color="black", linewidth=1.6)

    # Axes styling
    ax.axhline(0, color="black", linewidth=0.8)
    ax.axvline(0, color="black", linewidth=0.8)
    ax.set_xlim(-10, 10)

    # Reasonable y-limits based on sampled values
    y_all = np.concatenate([y1, y2, y3])
    y_min, y_max = np.percentile(y_all, [1, 99])
    pad = 0.15 * (y_max - y_min + 1e-9)
    ax.set_ylim(y_min - pad, y_max + pad)

    ax.grid(False)
    return ax
