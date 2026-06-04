
import numpy as np
import matplotlib.pyplot as plt

def GENERATE():
    x = np.linspace(-8, 8, 4000)

    softplus = np.log1p(np.exp(x - 1.4))
    term_trend = 0.35 * x - softplus

    term1 = 0.8 * np.sin(2.7 * x)
    term2 = 0.25 * np.sin(7 * x + 0.6 * np.sin(2.7 * x))

    gauss = np.exp(-0.12 * (x + 2.0) ** 2)
    term3 = 0.55 * gauss * np.cos(9 * x ** 2)

    term4 = 0.18 * np.arctan(4 * np.sin(x) + np.cos(3 * x))

    term5 = 0.22 * np.abs(x + 0.3) ** 1.5

    y = term_trend + term1 + term2 + term3 + term4 + term5 - 0.45

    fig, ax = plt.subplots(figsize=(8, 4.5), dpi=150)
    ax.plot(x, y, color="black", linewidth=1.2)
    ax.set_xlim(x.min(), x.max())
    ax.grid(False)
    ax.set_xlabel("")
    ax.set_ylabel("")
    return fig
