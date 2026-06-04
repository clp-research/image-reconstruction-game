
import numpy as np
import matplotlib.pyplot as plt

def GENERATE():
    fig, ax = plt.subplots(figsize=(7, 4.5))

    # Domains
    x1 = np.linspace(-6, -1, 1200)
    x2 = np.linspace(-1, 1, 1600)
    x3 = np.linspace(1, 8, 1400)

    # Piecewise definitions
    y1 = -1 + ((x1 + 3)**2)/5 + 0.6*np.sin(3*(x1 + 3))
    y2 = 0.4*(x2 + 1)**3 - 1.2*(x2 + 1) + 0.5*np.exp(-2*(x2 + 1)**2)*np.cos(6*x2)
    y3 = 1 + np.sqrt(x3 - 1) + 0.3*np.log(x3 + 2) - 0.8/(x3 + 2) + 0.4*np.cos(2*np.log(x3 + 2))

    # Plot
    ax.plot(x1, y1, color="black", linewidth=2)
    ax.plot(x2, y2, color="black", linewidth=2)
    ax.plot(x3, y3, color="black", linewidth=2)

    # Axes styling
    ax.axhline(0, color="black", linewidth=1)
    ax.axvline(0, color="black", linewidth=1)
    ax.set_xlim(-6, 8)

    # Reasonable y-limits based on sampled values
    y_all = np.concatenate([y1, y2, y3])
    y_min, y_max = np.min(y_all), np.max(y_all)
    pad = 0.08 * (y_max - y_min + 1e-9)
    ax.set_ylim(y_min - pad, y_max + pad)

    ax.tick_params(direction="out", length=4, width=1)
    for spine in ax.spines.values():
        spine.set_linewidth(1)

    return ax
