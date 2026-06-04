
import numpy as np
import matplotlib.pyplot as plt

def GENERATE():
    x = np.linspace(-3.0, 3.0, 6000)

    f = (
        0.22 * x**3
        - 0.6 * x
        + np.log1p(np.exp(-2 * x))
        - np.log1p(x**2)
        + 0.35 * np.tanh(1.3 * x)
        + np.exp(-0.9 * (x + 0.8) ** 2) * np.sin(18 * x**2 + 3 * x + np.sin(5 * x))
        + np.exp(-3.5 * (x - 1.4) ** 2) * np.cos(22 / (0.05 + (x - 1.4) ** 2) + 4 * x)
        + np.sin(9 * np.log1p(x**2) + 7 * x + 2 * np.arctan(3 * x)) / (1 + 0.4 * x**2)
        + 0.28 * np.abs(x - 0.15) ** (1 / 3) * np.sin(40 * x / (1 + 20 * (x - 0.15) ** 2))
        + 0.12 * np.sin(6 * np.sin(2 * x) + x**3 / 3)
    )

    fig, ax = plt.subplots(figsize=(8, 4.5), dpi=150)
    ax.plot(x, f, color="black", linewidth=1.2)
    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.grid(True, linewidth=0.4, alpha=0.35)

    return fig
