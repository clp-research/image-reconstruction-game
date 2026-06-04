
def GENERATE():
    import numpy as np
    import matplotlib.pyplot as plt

    x = np.linspace(-3.5, 3.5, 4000)

    baseline = (
        0.18 * x**3
        - 0.9 * x
        + 0.55 * np.log(1 + x**2)
        + 0.65 * np.tanh(0.7 * x)
    )

    term1 = np.exp(-0.6 * (x + 1.1) ** 2) * np.sin(22 * x**2 + 9 * np.sin(3 * x))

    term2 = 0.28 * np.exp(-4 * (x - 1.7) ** 2) * np.sin(32 / ((x - 1.7) ** 2 + 0.04))

    term3 = (0.22 / (1 + np.abs(x - 0.2))) * np.cos(18 * x + 7 * np.log(1 + (x - 0.2) ** 2))

    sgn = np.sign(x + 0.45)
    term4 = 0.16 * (np.abs(x + 0.45) ** (2 / 3)) * np.sin(14 * (x + 0.45)) * sgn

    f = baseline + term1 + term2 + term3 + term4

    fig, ax = plt.subplots(figsize=(7.2, 4.2), dpi=150)
    ax.plot(x, f, color="black", linewidth=1.2)
    ax.set_xlim(-3.5, 3.5)
    ax.grid(False)

    return fig
