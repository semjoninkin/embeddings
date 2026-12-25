# hofstadter_butterfly.py
# Hofstadter butterfly: spectrum of the Harper operator on a square lattice.
#
# Comments on the meaning of the construction:
#   1. The Harper operator can be regarded as a discrete analogue of a
#      self-dual connection: the magnetic flux through a lattice cell
#      enters the hopping phase, that is, the discrete connection.
#      This is an analogy for visualization, not a computed Plebanski
#      connection or a twistor transform.
#   2. The spectrum is regarded as a data package: for each flux
#      phi = p/q, a set of energy eigenvalues.
#   3. The highlighting of the levels at phi = 1/2, 1/3 and 2/5 denotes "masks":
#      the selection of individual sections of the spectrum among the other fluxes.
#      It does not compute an action of the Galois group.
#
# Run: python3 hofstadter_butterfly.py
# Output: hofstadter_butterfly.png

from fractions import Fraction
from math import gcd

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

Q_MAX = 50
N_K = 12  # number of values of each quasimomentum
MASK_FLUXES = {Fraction(1, 2), Fraction(1, 3), Fraction(2, 5)}


def harper_matrix(phi, kx, ky):
    """Harper matrix q x q for flux phi = p/q and quasimomenta kx, ky."""
    q = phi.denominator
    p = phi.numerator
    H = np.zeros((q, q), dtype=complex)
    m = np.arange(q)
    # Diagonal: hoppings along one direction with the magnetic phase.
    np.fill_diagonal(H, 2.0 * np.cos(2.0 * np.pi * phi * m + ky))
    # Hoppings along the other direction.
    for i in range(q - 1):
        H[i, i + 1] += 1.0
        H[i + 1, i] += 1.0
    if q == 1:
        # For q = 1 both hoppings close onto the same site.
        H[0, 0] += 2.0 * np.cos(kx)
    else:
        # Closure across the boundary of the magnetic cell with phase kx.
        H[q - 1, 0] += np.exp(1j * q * kx)
        H[0, q - 1] += np.exp(-1j * q * kx)
    return H


def spectrum(phi):
    """All energy eigenvalues for flux phi over the grid of quasimomenta."""
    q = phi.denominator
    ks = 2.0 * np.pi * np.arange(N_K) / (N_K * q)
    energies = []
    for kx in ks:
        for ky in 2.0 * np.pi * np.arange(N_K) / N_K:
            energies.append(np.linalg.eigvalsh(harper_matrix(phi, kx, ky)))
    return np.concatenate(energies)


def main():
    fluxes = sorted({
        Fraction(p, q)
        for q in range(1, Q_MAX + 1)
        for p in range(0, q + 1)
        if gcd(p, q) == 1
    })

    xs, ys = [], []
    mx, my = [], []
    mask_counts = {}
    for phi in fluxes:
        e = spectrum(phi)
        if phi in MASK_FLUXES:
            mx.extend([float(phi)] * len(e))
            my.extend(e)
            mask_counts[str(phi)] = len(e)
        else:
            xs.extend([float(phi)] * len(e))
            ys.extend(e)

    fig, ax = plt.subplots(figsize=(10, 7), dpi=150)
    ax.scatter(xs, ys, s=0.15, c="#1f3b73", marker=".", linewidths=0,
               label="spectrum of the Harper operator")
    ax.scatter(mx, my, s=3.0, c="#e4572e", marker=".", linewidths=0,
               label="\"masks\": phi = 1/2, 1/3, 2/5", zorder=3)
    ax.set_xlabel("magnetic flux phi = p/q")
    ax.set_ylabel("energy E")
    ax.set_title("Hofstadter butterfly, q from 1 to 50")
    ax.set_xlim(0, 1)
    ax.legend(loc="upper right", markerscale=6)
    fig.tight_layout()
    fig.savefig("hofstadter_butterfly.png")

    print("Number of distinct fluxes phi = p/q with q from 1 to", Q_MAX, ":", len(fluxes))
    print("Total number of spectral points:", len(xs) + len(mx))
    print("Energy range:", float(min(min(ys), min(my))), "...",
          float(max(max(ys), max(my))))
    for name in ["1/2", "1/3", "2/5"]:
        phi = Fraction(name)
        e = spectrum(phi)
        print("Mask phi =", name, ": q =", phi.denominator,
              ", points:", mask_counts[name],
              ", energy from", round(float(e.min()), 6),
              "to", round(float(e.max()), 6))
    print("Image saved: hofstadter_butterfly.png")


if __name__ == "__main__":
    main()
