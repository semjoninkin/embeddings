# leech_harper_bridge.py
# Version with increased vertical resolution: q up to 60, 96 values of k,
# the full range and enlarged energy ranges near the upper and lower edges.
# The version with q up to 60 and 32 values of k is kept in leech_harper_bridge_q60.py.
# The previous version with q up to 30 is kept in leech_harper_bridge_q30.py.
#
# Model attempt to connect the Leech lattice, a 22-dimensional slice and a Harper-type spectrum.
#
# HONEST CAVEAT:
#   This is a model analogy, not a proven connection between the Leech lattice
#   and the spectrum of the Harper operator.
#
# Step 1. First the construction named in the request is checked:
#   D24 (vectors in Z^24 with even coordinate sum) plus vectors
#   of the form (+-1/2, ..., +-1/2) with an even number of minus signs.
#   Then the standard Leech lattice is built via the extended
#   binary Golay code [24, 12, 8], and the number of its minimal vectors
#   is compared with 196560.
#
# Run: python3 leech_harper_bridge.py

from fractions import Fraction
from itertools import combinations, product
from math import gcd

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

Q_MAX = 60  # increased resolution; the previous version used 30
MASK_FLUXES = {Fraction(1, 2), Fraction(1, 3), Fraction(2, 5)}


# ---------------------------------------------------------------
# Step 1a. Construction from the request: D24 + half-integer vectors
# ---------------------------------------------------------------
def check_requested_construction():
    # Minimal vectors of D24: permutations of (+-1, +-1, 0, ..., 0).
    d24_min = 4 * (24 * 23 // 2)  # choice of two positions and two signs
    d24_norm = 2

    # A half-integer vector (+-1/2)^24 has squared length 24 * 1/4 = 6.
    half_norm = 24 * 0.25
    half_count_even_minus = 2 ** 23

    print("=== 1a. Construction from the request: D24 + (+-1/2, ..., +-1/2) ===")
    print("Minimal vectors of D24 with squared length", d24_norm, ":", d24_min)
    print("Squared length of the half-integer vector (+-1/2)^24:", half_norm)
    print("Number of half-integer vectors with an even number of minus signs:", half_count_even_minus)
    print("Vectors with squared length 2 in this construction:", d24_min)
    print("Agrees with 196560:", d24_min == 196560)
    return d24_min


# ---------------------------------------------------------------
# Step 1b. Extended Golay code and the Leech lattice
# ---------------------------------------------------------------
def golay_code():
    """Extended binary Golay code [24, 12, 8] via quadratic residues modulo 23."""
    residues = {(i * i) % 23 for i in range(1, 23)}
    # Row for the cyclic code: positions of quadratic non-residues and 0 - no,
    
    # Generating row: ones at the positions of the quadratic residues.
    base = np.zeros(23, dtype=np.int8)
    for i in residues:
        base[i] = 1
    rows = []
    for shift in range(23):
        r = np.roll(base, shift)
        rows.append(np.concatenate([r, [r.sum() % 2]]))
    # Linear span over F_2
    words = set()
    G = np.array(rows, dtype=np.int8)
    # Basis via Gaussian elimination
    basis = []
    for row in G:
        v = row.copy()
        for b in basis:
            piv = np.flatnonzero(b)[0]
            if v[piv]:
                v ^= b
        if v.any():
            basis.append(v)
    basis = np.array(basis)
    for coeffs in product([0, 1], repeat=len(basis)):
        w = np.zeros(24, dtype=np.int8)
        for c, b in zip(coeffs, basis):
            if c:
                w ^= b
        words.add(tuple(int(x) for x in w))
    code = np.array(sorted(words), dtype=np.int8)
    weights = code.sum(axis=1)
    dist = {}
    for w in weights:
        dist[int(w)] = dist.get(int(w), 0) + 1
    return code, len(basis), dist


def leech_minimal_vectors(code):
    """Minimal vectors of the Leech lattice in the scale where the squared length equals 4.
    The coordinates are stored multiplied by sqrt(8), that is, as integers,
    and the squared length is divided by 8.

    Three types:
      (a) (+-4^2, 0^22): 2 positions, independent signs;
      (b) (+-2^8, 0^16) on the octads of the Golay code, with an even number of minus signs;
      (c) (-+3, +-1^23), where the position of -+3 and the signs are tied to a codeword.
    """
    vectors = []

    # (a)
    for i, j in combinations(range(24), 2):
        for si, sj in product([-1, 1], repeat=2):
            v = np.zeros(24, dtype=np.int16)
            v[i] = 4 * si
            v[j] = 4 * sj
            vectors.append(v)

    # (b)
    octads = [np.flatnonzero(w) for w in code if w.sum() == 8]
    for supp in octads:
        for signs in product([-1, 1], repeat=8):
            if signs.count(-1) % 2 == 0:
                v = np.zeros(24, dtype=np.int16)
                v[supp] = 2 * np.array(signs)
                vectors.append(v)

    # (c) x = c + 4 e_i  (mod 8 componentwise in the sense of signs),
    # standard form: coordinates +-1, except for one coordinate +-3;
    # the sign of the coordinate +-3 is opposite, and the set of signs is given by a codeword.
    for w in code:
        base = np.where(w == 1, -1, 1).astype(np.int16)
        for i in range(24):
            v = base.copy()
            v[i] = -3 * base[i]
            vectors.append(v)

    V = np.array(vectors, dtype=np.int16)
    norms = (V.astype(np.int64) ** 2).sum(axis=1) / 8.0
    V = np.unique(V, axis=0)
    norms = (V.astype(np.int64) ** 2).sum(axis=1) / 8.0
    return V, norms, len(octads)


# ---------------------------------------------------------------
# Step 2. 22-dimensional projection
# ---------------------------------------------------------------
def slice_22(V):
    """Remove the last two coordinate directions ("hidden roots")
    and keep the vectors whose two removed coordinates are both zero."""
    mask = (V[:, 22] == 0) & (V[:, 23] == 0)
    return V[mask][:, :22]


# ---------------------------------------------------------------
# Step 3. Harper-type matrix
# ---------------------------------------------------------------
def model_matrix(phi, coords, k):
    """22 x 22 matrix.
    Diagonal: 2 cos(2 pi phi * c_m + k), where c_m are the coordinates
    of a chosen vector of the 22-dimensional slice.
    Off-diagonal entries: hoppings to neighbouring sites, as in the Harper matrix.
    """
    n = len(coords)
    H = np.diag(2.0 * np.cos(2.0 * np.pi * float(phi) * coords + k)).astype(complex)
    for i in range(n - 1):
        H[i, i + 1] += 1
        H[i + 1, i] += 1
    H[n - 1, 0] += 1
    H[0, n - 1] += 1
    return H


def main():
    check_requested_construction()

    code, dim, dist = golay_code()
    print()
    print("=== 1b. Extended Golay code ===")
    print("Dimension of the code:", dim, "; number of words:", len(code))
    print("Weight distribution:", dict(sorted(dist.items())))

    V, norms, n_octads = leech_minimal_vectors(code)
    print()
    print("=== 1b. Leech lattice ===")
    print("Number of octads:", n_octads)
    print("Number of distinct minimal vectors:", len(V))
    print("Squared lengths of these vectors:", sorted(set(np.round(norms, 9))))
    print("Agrees with 196560:", len(V) == 196560)

    S = slice_22(V)
    print()
    print("=== 2. 22-dimensional slice ===")
    print("Coordinate directions 23 and 24 (\"hidden roots\") were removed.")
    print("Minimal Leech vectors whose two removed coordinates are both 0:", len(S))

    # Basic set: for the phases the coordinates of slice vectors are taken,
    # averaged over... a vector with the largest number of nonzero coordinates is used,
    # and the spectra are also combined over several slice vectors.
    rng = np.random.default_rng(0)
    chosen_idx = rng.choice(len(S), size=min(12, len(S)), replace=False)
    chosen = S[chosen_idx].astype(float) / np.sqrt(8.0)
    print("Slice vectors taken for the phases:", len(chosen))

    fluxes = sorted({
        Fraction(p, q)
        for q in range(1, Q_MAX + 1)
        for p in range(0, q + 1)
        if gcd(p, q) == 1
    })
    N_K = 96  # denser grid in k for a higher density of points along the energy axis; previously 32
    ks = np.linspace(0, 2 * np.pi, N_K, endpoint=False)

    # The points are stored in float32 arrays to avoid running out of memory.
    per_flux = len(chosen) * len(ks) * chosen.shape[1]
    xs_parts, ys_parts, mx_parts, my_parts = [], [], [], []
    for phi in fluxes:
        vals = np.empty(per_flux, dtype=np.float32)
        pos = 0
        for coords in chosen:
            for k in ks:
                ev = np.linalg.eigvalsh(model_matrix(phi, coords, k))
                vals[pos:pos + len(ev)] = ev
                pos += len(ev)
        fl = np.full(per_flux, float(phi), dtype=np.float32)
        if phi in MASK_FLUXES:
            mx_parts.append(fl)
            my_parts.append(vals)
        else:
            xs_parts.append(fl)
            ys_parts.append(vals)
    xs = np.concatenate(xs_parts)
    ys = np.concatenate(ys_parts)
    mx = np.concatenate(mx_parts)
    my = np.concatenate(my_parts)

    fig, axes = plt.subplots(3, 1, figsize=(16, 24), dpi=220)
    panels = [
        (axes[0], None, "Full energy range"),
        (axes[1], (2.6, 4.05), "Enlarged range: E from 2.6 to 4.05"),
        (axes[2], (-4.05, -2.6), "Enlarged range: E from -4.05 to -2.6"),
    ]
    for ax, ylim, title in panels:
        ax.scatter(xs, ys, s=0.03, rasterized=True, c="#1f3b73", marker=".", linewidths=0,
                   label="spectrum of the model matrix on the 22-dimensional slice")
        ax.scatter(mx, my, s=0.3, c="#e4572e", marker=".", linewidths=0,
                   label="phi = 1/2, 1/3, 2/5", zorder=3)
        ax.set_xlim(0, 1)
        if ylim is not None:
            ax.set_ylim(*ylim)
        ax.set_xlabel("flux phi = p/q")
        ax.set_ylabel("energy E")
        ax.set_title("Model spectrum on the 22-dimensional slice of the Leech lattice, q up to 60. " + title)
    axes[0].legend(loc="upper right", markerscale=10)
    fig.savefig("leech_harper_bridge_q60_vertical.png")

    allv = np.concatenate([ys, my])
    print()
    print("=== 3-4. Spectrum ===")
    print("Number of fluxes:", len(fluxes))
    print("Number of spectral points:", len(allv))
    print("Energy range:", round(float(allv.min()), 6), "...", round(float(allv.max()), 6))
    print("Number of values of k:", N_K)
    print("Image saved: leech_harper_bridge_q60_vertical.png")


if __name__ == "__main__":
    main()
