
import numpy as np
import matplotlib.pyplot as plt

def GENERATE():
    x = np.linspace(-3.0, 3.0, 4000)

    f = (
        0.12 * x**3
        - 0.55 * x
        + np.log1p(np.exp(-(x + 0.6)))
        - np.log1p(np.exp(x - 1.8))
        + 0.65 * np.exp(-(x - 0.1) ** 2) * np.sin(14 * x + 3 * x**2)
        + 0.28
        * np.arctan(6 * (x + 0.2))
        * np.sin(9 * np.sqrt(np.abs(x) + 0.05) + 2 * np.sin(5 * x))
        + 0.18
        * np.cos(8 * x + 7 / (1 + x**2))
        * np.sin(10 / (0.2 + np.abs(x - 1.1)))
    )

    fig, ax = plt.subplots(figsize=(8, 4.5), dpi=150)
    ax.plot(x, f, color="black", linewidth=1.2)
    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.grid(True, linewidth=0.4, alpha=0.35)

    return fig
