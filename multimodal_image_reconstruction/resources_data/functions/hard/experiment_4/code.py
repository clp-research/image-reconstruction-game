
import numpy as np
import matplotlib.pyplot as plt

def GENERATE():
    x = np.linspace(-4, 4, 6000)

    f = (
        0.22 * x
        - np.log1p(np.exp(0.8 * (x + 1)))
        + 0.6 * np.exp(-0.35 * (x - 1.5) ** 2) * np.cos(5 * x + 0.9 * x ** 3)
        + 0.18 * np.sin(9 * np.log(1 + x ** 2))
        + 0.12 * np.arctan(3 * np.sin(2 * x)) * np.sin(30 * x ** 2 + 4 * np.sin(3 * x))
        + 0.25 * (np.abs(x - 0.4) / (1 + (x - 0.4) ** 2)) * np.sin(20 * (x - 0.4))
        + (0.08 / (1 + np.exp(10 * (x - 2)))) * np.sin(55 * x)
    )

    fig, ax = plt.subplots(figsize=(8, 4.5), dpi=150)
    ax.plot(x, f, color="black", linewidth=1.2)
    ax.set_xlim(x.min(), x.max())
    ax.grid(False)

    return fig
