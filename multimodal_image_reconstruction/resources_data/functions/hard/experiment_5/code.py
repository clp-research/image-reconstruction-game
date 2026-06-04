
import numpy as np
import matplotlib.pyplot as plt

def GENERATE():
    x = np.linspace(-3.0, 3.0, 4000)

    f = (
        0.18 * x**3
        - 0.9 * x
        + 0.6 * np.log1p(np.exp(-2.0 * x))
        - 0.45 * np.log1p(x**2)
        + 0.22 * np.abs(x - 0.8) ** 1.5
        + (0.35 * np.sin(5.0 * x**2 + 2.0 * np.sin(3.0 * x))) / (1.0 + 0.6 * x**2)
        + 0.28 * np.exp(-0.35 * (x + 1.3) ** 2) * np.sin(38.0 * x + 7.0 * np.sin(2.0 * x**2))
        + 0.12
        * np.sin(9.0 * np.arctan(2.0 * x) + 3.0 * np.log1p(x**2))
        * np.cos(6.0 * x + 2.0 * np.sin(4.0 * x))
    )

    fig, ax = plt.subplots(figsize=(7.2, 4.2), dpi=140)
    ax.plot(x, f, color="black", linewidth=1.2)
    ax.set_xlim(x.min(), x.max())
    ax.grid(False)

    return ax
