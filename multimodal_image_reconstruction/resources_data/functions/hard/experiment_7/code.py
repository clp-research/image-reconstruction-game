
import numpy as np
import matplotlib.pyplot as plt

def GENERATE():
    x = np.linspace(-4.0, 4.0, 6000)

    term1 = (0.12*x**3 - 0.55*x + np.log(2 + x**2) - 1.1*np.arctan(2*x)) * np.exp(-0.06*x**2)

    term2 = (0.9*np.exp(-np.abs(x + 1.6)) - 0.6*np.exp(-np.abs(x - 0.4))) * np.sin(6*x**2 + 2*x + (4*x)/(1 + x**2))

    term3 = (0.35/(1 + (x - 0.9)**2)) * np.cos(40*(x - 0.9)**3 + 10*np.log(1 + x**2))

    term4 = 0.28 * np.sin(3*x + 1.2*np.sin(5*x) + 0.7*np.cos(7*np.log(1 + x**2)))

    term5 = 0.18 * np.abs(x - 0.2)**(1.5)

    y = term1 + term2 + term3 + term4 + term5

    fig, ax = plt.subplots(figsize=(8, 4.5), dpi=150)
    ax.plot(x, y, color="black", linewidth=1.2)
    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.grid(True, linewidth=0.4, alpha=0.35)

    return fig
