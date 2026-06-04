
import numpy as np
import matplotlib.pyplot as plt

def GENERATE():
    # Domain chosen to capture key features: left soft-saturation, packet near -2.25, burst near 1.6, cusp ripple near 0.1
    x = np.linspace(-4.0, 4.0, 6000)

    # Baseline B(x)
    B = (
        0.15 * x**3
        - 0.9 * x
        + np.log(1.0 + (x - 0.4) ** 4)
        - 0.75 * np.arctan(2.0 * x)
        - 0.6 * np.log(1.0 + np.exp(-(x + 1.2)))
    )

    # O1(x)
    O1 = (
        0.9 / (1.0 + (x - 0.7) ** 2)
        * np.sin(6.0 * x + 3.0 * x**2 + 2.0 * np.log(1.0 + x**2) + 1.8 * np.sin(3.0 * x))
    )

    # O2(x) with safe handling near x = -2.25
    denom = x + 2.25
    denom_safe = np.where(np.abs(denom) < 1e-6, np.sign(denom) * 1e-6 + (denom == 0) * 1e-6, denom)
    O2 = np.exp(-0.35 * (x + 2.0) ** 2) * np.cos(
        18.0 * (x + 2.0) ** 3 + 6.0 / denom_safe + np.log(1.0 + (x + 2.0) ** 2)
    )

    # O3(x)
    abs_cusp = np.abs(x - 0.1)
    O3 = (
        np.exp(-0.12 * (x - 1.6) ** 2) * np.sin(32.0 * x**2 + 7.0 * np.cos(4.0 * x))
        + 0.18 * np.power(abs_cusp, 1.0 / 3.0) * np.sin(14.0 / (0.2 + abs_cusp))
    )

    f = B + O1 + O2 + O3

    fig, ax = plt.subplots(figsize=(9, 4.8), dpi=150)
    ax.plot(x, f, color="black", linewidth=1.2)
    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.grid(True, linewidth=0.4, alpha=0.35)

    return fig
