
import numpy as np
import matplotlib.pyplot as plt

def GENERATE():
    # Domain and resolution (high to capture near-singular ripples around x=0.2)
    x = np.linspace(-3.0, 3.0, 20000)

    # Numerically stable softplus: ln(1+e^z)
    z = x + 0.3
    softplus = np.logaddexp(0.0, z)

    # Core terms
    term_poly = 0.08 * x**4 - 0.22 * x**2
    term_tanh = 0.6 * np.tanh(0.7 * x - softplus)
    term_log = 0.35 * np.log(1.0 + x**2)
    term_atan = 0.25 * np.arctan(3.0 * x)

    # Warped oscillation
    amp1 = 0.18 + 0.22 * np.exp(-(x - 0.9)**2)
    phase1 = 6.0 * x + 0.9 * x**3 + 2.0 / (1.0 + x**2) + 0.7 * np.sin(2.3 * x)
    term_osc1 = amp1 * np.sin(phase1)

    # Left Gaussian chirp
    term_osc2 = 0.14 * np.exp(-(x + 1.6)**2) * np.sin(42.0 * x + 12.0 * (x + 1.6)**2)

    # Near-singular ripple packet around x=0.2 (avoid division by zero)
    dx = x - 0.2
    eps = 1e-6
    dx_safe = np.where(np.abs(dx) < eps, np.sign(dx) * eps + (dx == 0) * eps, dx)

    term_ripple1 = (0.09 / (1.0 + (x + 0.2)**2)) * np.sin(11.0 / dx_safe)
    term_ripple2 = (0.06 * np.abs(dx)**(1.0 / 3.0) / (1.0 + dx**2)) * np.cos(9.0 / dx_safe)

    y = term_poly + term_tanh + term_log + term_atan + term_osc1 + term_osc2 + term_ripple1 + term_ripple2

    fig, ax = plt.subplots(figsize=(8, 4.8), dpi=150)
    ax.plot(x, y, color="black", linewidth=1.0)

    ax.set_xlim(-3, 3)
    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.grid(False)

    return fig
