
import numpy as np
import matplotlib.pyplot as plt

def GENERATE():
    # Domain
    x1 = np.linspace(-6, 0, 800)
    x2 = np.linspace(0, 3, 600)
    x3 = np.linspace(3, 10, 900)

    # Pieces
    f1 = 0.4*(x1 + 2)**2 - 1 + 0.3*np.sin(3*x1)
    f2 = -0.2 + 0.7*np.sqrt(x2) + 0.25*np.sin(4*x2)*np.exp(-x2)

    # Continuity at x=3
    f3_at_3 = -0.2 + 0.7*np.sqrt(3) + 0.25*np.sin(12)*np.exp(-3)
    f3 = f3_at_3 + 0.6*np.log(x3 - 2) - 0.5*np.exp(-(x3 - 3))*np.cos(2*x3)

    # Plot
    fig, ax = plt.subplots(figsize=(7, 4.2))
    ax.plot(x1, f1, color="black", linewidth=2)
    ax.plot(x2, f2, color="black", linewidth=2)
    ax.plot(x3, f3, color="black", linewidth=2)

    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.grid(True, alpha=0.25)

    return ax
