
import numpy as np
import matplotlib.pyplot as plt

def GENERATE():
    fig, ax = plt.subplots(figsize=(8, 4.5))

    # Domains
    x1 = np.linspace(-6, 0, 2000)
    x2 = np.linspace(1e-4, 2, 2000)
    x3 = np.linspace(2, 8, 2500)

    # Piecewise function
    y1 = np.exp(x1 / 2.0) * np.cos(2.0 * x1) + (x1**2) / 4.0
    y2 = np.sqrt(x2 + 1.0) + np.log(x2 + 1.0) - x2 / 3.0 + np.sin(3.0 * x2)
    y3 = np.log(x3 + 1.0) + 1.0 / (x3 - 1.0) - ((x3 - 2.0) ** 2) / 10.0 * np.cos(x3)

    # Plot
    ax.plot(x1, y1, color="black", linewidth=1.6)
    ax.plot(x2, y2, color="black", linewidth=1.6)
    ax.plot(x3, y3, color="black", linewidth=1.6)

    # Axes styling
    ax.axhline(0, color="black", linewidth=0.8)
    ax.axvline(0, color="black", linewidth=0.8)
    ax.set_xlim(-6, 8)

    # Reasonable y-limits based on sampled values (robust to spike near x=1 in x>=2 piece)
    y_all = np.concatenate([y1, y2, y3])
    lo, hi = np.percentile(y_all, [1, 99])
    pad = 0.15 * (hi - lo) if hi > lo else 1.0
    ax.set_ylim(lo - pad, hi + pad)

    ax.tick_params(direction="out", length=4, width=0.8)
    for spine in ["top", "right"]:
        ax.spines[spine].set_visible(False)

    return ax
