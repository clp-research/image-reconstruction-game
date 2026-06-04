
import numpy as np
import matplotlib.pyplot as plt

def GENERATE():
    x = np.linspace(-4.0, 4.0, 4000)

    # Components
    baseline = 0.18 * x**3 - 0.9 * x
    soft_logs = np.log1p(np.exp(-(x + 0.6))) - np.log1p(np.exp(x - 1.2))
    tanh_term = 0.35 * np.tanh(1.1 * x)

    chirp = 0.8 * np.exp(-0.22 * (x + 2.0)**2) * np.sin(
        6 * x**2 + 5 * np.sin(2 * x) + 2 * np.log1p(x**2)
    )

    packet = 0.55 * np.exp(-1.3 * (x - 0.3)**2) * np.cos(
        (30 * x) / (1 + (x - 0.3)**2) + 8 * np.arctan(3 * x)
    )

    ax_abs = np.abs(x - 0.9)
    ripple = 0.25 * (ax_abs ** (1/3)) * np.sin(
        18 / (0.12 + ax_abs) + 4 * x
    )

    y = baseline + soft_logs + tanh_term + chirp + packet + ripple

    fig, ax = plt.subplots(figsize=(8, 4.5), dpi=150)
    ax.plot(x, y, color="black", linewidth=1.5)

    ax.set_xlim(-4, 4)
    ypad = 0.08 * (np.max(y) - np.min(y) + 1e-12)
    ax.set_ylim(np.min(y) - ypad, np.max(y) + ypad)

    ax.grid(True, linewidth=0.6, alpha=0.35)
    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")

    return fig
