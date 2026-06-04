
import numpy as np
import matplotlib.pyplot as plt

def GENERATE():
    x = np.linspace(-3.0, 3.0, 4000)

    f = (
        0.22 * x**3
        - 0.9 * x
        + 0.55 * np.log1p(np.exp(1.2 * x - 0.7))
        - 0.35 * np.log1p(np.exp(-1.6 * x - 0.4))
        + 0.3 * np.arctan(2 * x)
        + 0.75 * np.exp(-0.35 * (x + 1.1) ** 2) * np.sin((7.0 / 3.0) * x**3 + 2 * np.sin(3 * x) + np.log(1 + x**2))
        + 0.38 * np.exp(-1.2 * (x - 0.6) ** 2) * np.cos(16.0 / (1 + (x - 0.6) ** 2) + (5.0 / 2.0) * x**2)
        + 0.14 * np.sin(9 * x + np.tanh(1.3 * x) * np.sin(6 * x))
        + 0.09 * np.abs(x - 0.15) ** 0.7 * np.sin(28.0 / (1 + 40 * (x - 0.15) ** 4))
    )

    fig, ax = plt.subplots(figsize=(7.2, 4.2), dpi=140)
    ax.plot(x, f, color="black", linewidth=1.2)
    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.grid(True, linewidth=0.4, alpha=0.35)

    return fig
