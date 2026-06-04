
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def GENERATE():
    x = np.linspace(-3.0, 3.0, 6000)

    f = (
        0.18 * x**3
        - 0.85 * x
        + 0.5 * np.log(2.0 + x**2)
        + 0.6 * np.tanh(1.3 * np.sin(0.7 * x) + 0.4 * x)
        + 0.35 * np.abs(x - 0.25) ** (3.0 / 4.0)
        * np.sin(8.0 * x + 2.0 * np.log(1.0 + x**2) - 3.0 * np.arctan(1.8 * x))
        + np.exp(-(x + 0.9) ** 2)
        * (np.sin(18.0 * x**2 + 7.0 * x) + 0.7 * np.sin(55.0 * x + 8.0 * np.sin(3.0 * x)))
        + np.exp(-3.0 * (x - 1.6) ** 2)
        * np.sin(12.0 / (0.05 + (x - 1.6) ** 2) + 10.0 * x)
        * np.cos(20.0 * x**3 - 5.0 * x)
    )

    fig, ax = plt.subplots(figsize=(8, 4.5), dpi=150)
    ax.plot(x, f, color="black", linewidth=1.2)

    ax.set_xlim(x.min(), x.max())
    ypad = 0.08 * (np.max(f) - np.min(f) + 1e-12)
    ax.set_ylim(np.min(f) - ypad, np.max(f) + ypad)

    ax.grid(False)
    for spine in ax.spines.values():
        spine.set_linewidth(1.0)
    ax.tick_params(direction="out", length=4, width=0.8)

    return fig
