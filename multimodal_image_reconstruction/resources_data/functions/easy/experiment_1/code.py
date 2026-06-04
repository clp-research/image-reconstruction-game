
import numpy as np
import matplotlib.pyplot as plt

def GENERATE():
    # Domain
    x = np.linspace(-6, 6, 4000)

    # Piecewise definition
    y = np.empty_like(x)

    left = x <= -1
    mid = (x > -1) & (x < 1)
    right = x >= 1

    y[left] = x[left]**2 + 0.6 * np.sin(3 * x[left])
    y[mid] = 0.8 * np.abs(x[mid]) + 0.4 * np.cos(4 * x[mid]) - 0.5
    y[right] = np.log(x[right] + 1) + np.exp(-(x[right] - 1)) + 0.3 * (x[right] - 1)

    # Plot
    fig, ax = plt.subplots(figsize=(8, 4.5), dpi=150)
    ax.plot(x, y, color="black", linewidth=2)

    ax.set_xlim(-6, 6)
    ax.set_xlabel("x")
    ax.set_ylabel("y")

    ax.grid(True, linewidth=0.6, alpha=0.35)

    return fig
