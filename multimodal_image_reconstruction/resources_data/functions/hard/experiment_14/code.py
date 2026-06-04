
import numpy as np
import matplotlib.pyplot as plt

def GENERATE():
    x = np.linspace(-4, 4, 4000)

    f = (
        0.22 * x**3
        - 0.55 * x
        + np.log(1 + x**2)
        - 0.9 * np.tanh(0.7 * x)
        + np.exp(-0.35 * (x + 1.8) ** 2)
        * np.sin(12 * x**2 + 4 * np.sin(3 * x) - 2 * np.log(1 + x**2))
        + np.exp(-0.8 * (x - 0.9) ** 2)
        * np.cos(18 / (0.2 + (x - 0.9) ** 2) + 5 * x)
        + (0.35 / (1 + 2 * x**2))
        * np.sin(9 * x + 6 * np.arctan(3 * x) + 2 * np.sin(5 * x**3))
        + 0.25 * np.abs(x - 0.15) ** (2 / 3) * np.sin(22 * x)
    )

    fig, ax = plt.subplots(figsize=(7.2, 4.2), dpi=150)
    ax.plot(x, f, color="black", linewidth=1.6)
    ax.set_xlim(-4, 4)
    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.grid(False)

    return ax
