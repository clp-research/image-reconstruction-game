
import numpy as np
import matplotlib.pyplot as plt

def GENERATE():
    fig, ax = plt.subplots(figsize=(8, 4.5))

    # Domains
    x1 = np.linspace(-6, -1, 2000)
    x2 = np.linspace(-1 + 1e-6, 1 - 1e-6, 2000)
    x3 = np.linspace(1, 6, 2000)

    # Piecewise definitions
    y1 = -2 + 0.5 * x1**3 + np.exp(x1 + 1) * np.sin(3 * x1)
    y2 = np.abs(x2 + 0.5) + np.log(x2 + 2) - np.cos(4 * x2)
    y3 = np.sqrt(x3 - 1) + 2 / (x3 + 1) + np.sin(x3)

    # Plot
    ax.plot(x1, y1, color="black", linewidth=1.5)
    ax.plot(x2, y2, color="black", linewidth=1.5)
    ax.plot(x3, y3, color="black", linewidth=1.5)

    # Axes styling
    ax.axhline(0, color="black", linewidth=0.8)
    ax.axvline(0, color="black", linewidth=0.8)
    ax.set_xlim(-6, 6)

    # Reasonable y-limits based on sampled values
    y_all = np.concatenate([y1, y2, y3])
    y_min, y_max = np.nanmin(y_all), np.nanmax(y_all)
    pad = 0.08 * (y_max - y_min if y_max > y_min else 1.0)
    ax.set_ylim(y_min - pad, y_max + pad)

    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.grid(True, linewidth=0.4, alpha=0.35)

    return ax
