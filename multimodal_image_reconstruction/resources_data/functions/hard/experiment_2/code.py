
import numpy as np
import matplotlib.pyplot as plt

def GENERATE():
    x = np.linspace(-6, 6, 4000)

    f = (
        (x**2 - 1.6*x + 0.2) * np.exp(-0.25 * x**2)
        + 0.65 * np.log(1 + x**2)
        - 0.9 * np.arctan(1.2 * x)
        + 0.55 * np.sqrt(np.abs(np.sin(1.7 * x)))
        + (0.28 * np.sin(9 * x**2 + 2 * x)) / (1 + 0.35 * x**2)
        + 0.22 * np.exp(-6 * (x - 1.1)**2) * np.sin(28 * (x - 1.1))
        + 0.18 * np.cos(3 * x + np.log(1 + x**2))
    )

    fig, ax = plt.subplots(figsize=(8, 4.5), dpi=150)
    ax.plot(x, f, color="black", linewidth=1.5)
    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.grid(True, linewidth=0.5, alpha=0.35)

    return ax
