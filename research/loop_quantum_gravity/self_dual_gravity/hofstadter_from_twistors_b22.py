# hofstadter_from_twistors.py
# Version with 22nd roots of unity, after the Betti number b2 = 22 of K3.
# The previous version with order 24 is kept in hofstadter_from_twistors_order24.py.
#
# Rough model: an attempt to obtain a "spectrum" in the direction
# from the Galois group and twistors to the Hofstadter butterfly.
#
# HONEST CAVEAT:
#   This is an analogy, not a computation of the twistor transform,
#   of an action of the Galois group, or of the spectrum of the Harper operator.
#   The Frobenius matrix here is assigned by hand as a diagonal
#   matrix of 22nd roots of unity. These are not the genuine
#   Frobenius eigenvalues on H^2 of a specific K3 over F_p.
#   By the Weil theorem, the moduli of the Frobenius eigenvalues
#   on H^2 of a surface over F_p equal p, not 1.
#   The twistor bundle here is only named as a model;
#   the holomorphic bundle on CP^3 and the self-dual connection
#   are not constructed.
#
# Problem with the given rule:
#   the modulus of any root of unity equals 1, so
#   log |period| = 0 for all periods. Such a spectrum degenerates
#   into a single horizontal line at level 0.
#
# Run: python3 hofstadter_from_twistors.py

from fractions import Fraction
from math import gcd

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

PRIMES = [p for p in range(5, 14) if all(p % d for d in range(2, int(p ** 0.5) + 1))]
RANK_H2 = 22  # dimension of H^2 of a K3 surface
ROOT_ORDER = 22  # Betti number b2 of a K3 surface; previously this was 24, the degree of the discriminant
Q_MAX = 50


def frobenius_matrix(p):
    """Diagonal 22 x 22 matrix of 22nd roots of unity.
    The choice of exponents depends on p, so that different fields give different sets.
    This is a model choice, not a computation of Frobenius."""
    exponents = [(p * (j + 1) + j * j) % ROOT_ORDER for j in range(RANK_H2)]
    eigenvalues = np.exp(2j * np.pi * np.array(exponents) / ROOT_ORDER)
    return np.diag(eigenvalues), exponents


def rational_fluxes():
    return sorted({
        Fraction(a, q)
        for q in range(1, Q_MAX + 1)
        for a in range(0, q + 1)
        if gcd(a, q) == 1
    })


def main():
    print("Primes p:", PRIMES)
    all_moduli = []
    phase_points = []  # (flux, argument/(2*pi)) - additional check of the phases

    fluxes = rational_fluxes()

    for p in PRIMES:
        F, exponents = frobenius_matrix(p)
        # "Periods" of the model twistor bundle = eigenvalues.
        periods = np.linalg.eigvals(F)
        moduli = np.abs(periods)
        log_moduli = np.log(moduli)
        all_moduli.extend(log_moduli)
        phases = np.angle(periods) / (2 * np.pi) % 1.0

        print(f"p = {p}: root exponents {sorted(set(exponents))}")
        print(f"   moduli of periods from {moduli.min():.12f} to {moduli.max():.12f};"
              f" log of moduli from {log_moduli.min():.3e} to {log_moduli.max():.3e}")

        # Scaling to the flux: to each rational flux
        # the whole set of values log |period| is assigned.
        for i, phi in enumerate(fluxes):
            for ph in phases:
                phase_points.append((float(phi), float(ph)))

    all_moduli = np.array(all_moduli)
    print("Total number of values log |period|:", len(all_moduli))
    print("Maximum deviation of log |period| from zero:",
          float(np.max(np.abs(all_moduli))))

    # Spectrum by the given rule: log of the moduli of the periods against the flux.
    xs = []
    ys = []
    for phi in fluxes:
        for value in np.unique(np.round(all_moduli, 12)):
            xs.append(float(phi))
            ys.append(float(value))

    fig, axes = plt.subplots(2, 1, figsize=(10, 10), dpi=150)
    axes[0].scatter(xs, ys, s=2, c="#b3261e")
    axes[0].set_ylim(-4, 4)
    axes[0].set_xlim(0, 1)
    axes[0].set_xlabel("flux phi = p/q")
    axes[0].set_ylabel("log |period|")
    axes[0].set_title("Spectrum by the rule log |period|: all values equal 0\n"
                      "(vertical scale from -4 to 4, as for the butterfly)")

    px = [a for a, b in phase_points]
    py = [b for a, b in phase_points]
    axes[1].scatter(px, py, s=1, c="#1f3b73")
    axes[1].set_xlim(0, 1)
    axes[1].set_ylim(0, 1)
    axes[1].set_xlabel("flux phi = p/q")
    axes[1].set_ylabel("argument of the period / (2 pi)")
    axes[1].set_title("For comparison: phases of the periods (not part of the given rule)\n"
                      "horizontal lines, no butterfly")

    fig.suptitle("Rough model, roots of unity of order 22 (b2 = 22)")
    fig.tight_layout()
    fig.savefig("hofstadter_from_twistors_b22.png")
    print("Distinct phases of the periods:", len(set(round(b, 10) for b in py)))
    print("Image saved: hofstadter_from_twistors_b22.png")


if __name__ == "__main__":
    main()
