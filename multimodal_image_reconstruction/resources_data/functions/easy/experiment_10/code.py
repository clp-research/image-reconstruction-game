
import numpy as np
import matplotlib.pyplot as plt

def GENERATE():
    fig, ax = plt.subplots(figsize=(8, 4.5))

    x_min, x_max = -6.0, 6.0
    x = np.linspace(x_min, x_max, 4000)

    # Piecewise definitions
    f_left = -1 + 1/(1 + (x + 2)**2) + 0.4*np.sin(3*x)
    f_mid = 0.6*(x + 1) - 0.3*(x + 1)**2 + 0.25*np.cos(5*x)
    f_right = np.log(x + 1) - 1/(x + 1) + 0.2*np.exp(-(x - 2))*np.sin(4*x)

    mask_left = x <= -1
    mask_mid = (x > -1) & (x <= 1)
    mask_right = x > 1

    ax.plot(x[mask_left], f_left[mask_left], color="black", linewidth=2)
    ax.plot(x[mask_mid], f_mid[mask_mid], color="black", linewidth=2)
    ax.plot(x[mask_right], f_right[mask_right], color="black", linewidth=2)

    # Axes styling (no title/legend)
    ax.axhline(0, color="black", linewidth=1)
    ax.axvline(0, color="black", linewidth=1)
    ax.set_xlim(x_min, x_max)

    # Reasonable y-limits based on sampled values
    y = np.empty_like(x)
    y[mask_left] = f_left[mask_left]
    y[mask_mid] = f_mid[mask_mid]
    y[mask_right] = f_right[mask_right]
    y_min, y_max = np.nanmin(y), np.nanmax(y)
    pad = 0.08 * (y_max - y_min + 1e-9)
    ax.set_ylim(y_min - pad, y_max + pad)

    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.tick_params(direction="out", length=4, width=1)

    return ax
