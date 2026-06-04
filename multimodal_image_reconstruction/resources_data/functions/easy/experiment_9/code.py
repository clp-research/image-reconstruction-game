
import numpy as np
import matplotlib.pyplot as plt

def GENERATE():
    # Domain
    x = np.linspace(-4, 6, 2000)

    # Piece definitions (base forms)
    def f1_base(x):
        return 0.3*(x+3)**3 - 1.2*(x+3) + 0.4*np.exp(x+3)*np.sin(3*x)

    def f2_base(x):
        return 0.6*np.log(x+2) + 0.5*(x+1) - 0.7*np.abs(x) + 0.25*np.sin(5*x)

    def f3_base(x):
        return np.sqrt(x-2) + 0.3*np.log(x-1) + 0.8/(x+1) - 0.2*np.cos(2*x)

    # Continuity adjustments:
    # Match f1 to f2 at x=-1 by shifting f1
    x_m1 = -1.0
    c1 = f2_base(x_m1) - f1_base(x_m1)

    # Match f3 to f2 at x=2 by shifting f3
    x_2 = 2.0
    c3 = f2_base(x_2) - f3_base(x_2)

    def f1(x):
        return f1_base(x) + c1

    def f2(x):
        return f2_base(x)

    def f3(x):
        return f3_base(x) + c3

    # Piecewise assembly
    y = np.empty_like(x)
    m1 = x <= -1
    m2 = (x > -1) & (x <= 2)
    m3 = x > 2
    y[m1] = f1(x[m1])
    y[m2] = f2(x[m2])
    y[m3] = f3(x[m3])

    # Plot
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.plot(x, y, color="black", linewidth=2)

    # Clean axes (no title/legend)
    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.grid(True, linewidth=0.5, alpha=0.4)

    return ax
