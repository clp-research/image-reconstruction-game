
import numpy as np
import matplotlib.pyplot as plt

def GENERATE():
    x = np.linspace(-6, 6, 4000)

    f = (
        np.tanh(0.6 * x)
        - 0.25 * np.log(1 + x**2)
        + 0.9 * np.exp(-(x + 0.8) ** 2) * np.sin(18 * x + 5 * x**2)
        + 0.45 * np.exp(-0.15 * (x - 2) ** 2) * np.cos(9 * x**3)
        + 0.2 * np.abs(x - 1.2) * np.sin(7 * x + np.log(1 + x**2))
        + 0.12 * np.sin(30 * np.sin(0.7 * x) + 4 * np.cos(2 * x))
    )

    fig, ax = plt.subplots(figsize=(8, 4.5), dpi=150)
    ax.plot(x, f, color="black", linewidth=1.2)
    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.grid(True, linewidth=0.4, alpha=0.35)

    return fig
