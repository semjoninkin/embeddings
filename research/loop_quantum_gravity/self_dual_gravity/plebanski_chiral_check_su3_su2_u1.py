# plebanski_chiral_check_su3_su2_u1.py
# Run: python3 plebanski_chiral_check_su3_su2_u1.py
# Only numpy and matplotlib are needed.
#
# Second variant of the chirality check: instead of su(2) and su(3),
# the direct sum su(3) ⊕ su(2) ⊕ u(1) is used, twelve generators:
# 8 + 3 + 1 = 12.
#
# The elliptic K3 is the same as in plebanski_connection_section_k3.py:
#   y^2 = x^3 + (t^8 - 1) x + t^12.
#
# Representation: direct sum of the fundamental representations,
# 6 x 6 matrices, block-diagonal:
#   a 3 x 3 block for su(3), a 2 x 2 block for su(2), a 1 x 1 block for u(1).
# The u(1) generator is taken as i times the identity matrix of the 1 x 1 block.
#
# Classification: an eigenvalue with negative imaginary part is
# "left", and one with positive imaginary part is "right". This is a naming convention.
#
# Limitation: this is a model parametrization of the section by matrices
# of the direct sum. The script does not solve the Plebanski equations, and the relation
# of these matrices to the elliptic K3 is not computed. The choice of representation
# and of the sign of the u(1) generator affects the count of modes.

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path

np.set_printoptions(precision=6, suppress=True, linewidth=150)

def f(t):
    return t**8 - 1

def g(t):
    return t**12

def j_invariant(t):
    return 1728 * 4 * f(t)**3 / (4 * f(t)**3 + 27 * g(t)**2)

print("=== Elliptic K3 ===")
print("y^2 = x^3 + (t^8 - 1) x + t^12")
delta_coeffs = -16 * np.polynomial.polynomial.polyadd(
    4 * np.polynomial.polynomial.polypow(np.array([-1] + [0]*7 + [1], dtype=float), 3),
    27 * np.polynomial.polynomial.polypow(np.array([0]*12 + [1], dtype=float), 2))
print("Degree of the discriminant:", len(np.trim_zeros(delta_coeffs, 'b')) - 1)
for t in [0.0, 0.75, 1.5]:
    print(f"  t = {t:4.2f}: j = {j_invariant(t):.6f}")

# su(3): Gell-Mann matrices
l1 = np.array([[0, 1, 0], [1, 0, 0], [0, 0, 0]], dtype=complex)
l2 = np.array([[0, -1j, 0], [1j, 0, 0], [0, 0, 0]], dtype=complex)
l3 = np.array([[1, 0, 0], [0, -1, 0], [0, 0, 0]], dtype=complex)
l4 = np.array([[0, 0, 1], [0, 0, 0], [1, 0, 0]], dtype=complex)
l5 = np.array([[0, 0, -1j], [0, 0, 0], [1j, 0, 0]], dtype=complex)
l6 = np.array([[0, 0, 0], [0, 0, 1], [0, 1, 0]], dtype=complex)
l7 = np.array([[0, 0, 0], [0, 0, -1j], [0, 1j, 0]], dtype=complex)
l8 = np.array([[1, 0, 0], [0, 1, 0], [0, 0, -2]], dtype=complex) / np.sqrt(3)
su3 = [1j * L for L in [l1, l2, l3, l4, l5, l6, l7, l8]]

# su(2): Pauli matrices
s1 = np.array([[0, 1], [1, 0]], dtype=complex)
s2 = np.array([[0, -1j], [1j, 0]], dtype=complex)
s3 = np.array([[1, 0], [0, -1]], dtype=complex)
su2 = [1j * S for S in [s1, s2, s3]]

# u(1)
u1 = [np.array([[1j]], dtype=complex)]

def embed(block, start, size=6):
    M = np.zeros((size, size), dtype=complex)
    n = block.shape[0]
    M[start:start+n, start:start+n] = block
    return M

generators = ([embed(B, 0) for B in su3]
              + [embed(B, 3) for B in su2]
              + [embed(B, 5) for B in u1])
labels = [f"su(3)_{k}" for k in range(1, 9)] + [f"su(2)_{k}" for k in range(1, 4)] + ["u(1)"]

print()
print("=== Generators of su(3) ⊕ su(2) ⊕ u(1) ===")
print("Number of generators:", len(generators), "(8 + 3 + 1)")
print("Size of the matrices:", generators[0].shape)
print("All generators are anti-Hermitian:",
      all(np.allclose(G.conj().T, -G) for G in generators))
print("Generators of different summands commute:",
      all(np.allclose(A @ B - B @ A, 0)
          for A in generators[:8] for B in generators[8:]))

def section_from_vector(v):
    v = np.asarray(v, dtype=float)
    v = v / np.linalg.norm(v)
    M = np.zeros((6, 6), dtype=complex)
    for c, G in zip(v, generators):
        M = M + c * G
    return M

TOL = 1e-9

def classify(M):
    ev = np.linalg.eigvals(M)
    right = int(np.sum(ev.imag > TOL))
    left = int(np.sum(ev.imag < -TOL))
    zero = int(np.sum(np.abs(ev.imag) <= TOL))
    return ev, left, right, zero

def verdict_from(diffs):
    diffs = np.asarray(diffs)
    if len(diffs) and np.all(diffs != 0) and np.all(diffs == diffs[0]):
        return "chiral"
    return "non-chiral"

# ---------------------------------------------------------------
# Grid of parameters: angles that set the contribution of each summand,
# and a direction inside su(3) and su(2).
# ---------------------------------------------------------------
print()
print("=== Sections over the grid of parameters ===")
print("w3, w2, w1 are the relative weights of the contributions of su(3), su(2), u(1);")
print("alpha is the direction inside su(3), beta is the direction inside su(2).")
print(f"{'w3':>6} {'w2':>6} {'w1':>6} {'alpha':>7} {'beta':>7} {'left':>6} {'right':>7} {'zero':>8} {'difference':>9}   imaginary parts of the eigenvalues")

weights = [(1, 1, 1), (1, 1, 0.2), (1, 0.3, 1), (0.5, 1, 1), (1, 1, -1)]
alphas = np.linspace(0, np.pi, 4)
betas = np.linspace(0, np.pi, 3)
grid_diffs = []
for w3, w2, w1 in weights:
    for alpha in alphas:
        for beta in betas:
            v = np.zeros(12)
            # direction in su(3): a mixture of lambda_3 and lambda_8
            v[2] = w3 * np.cos(alpha)
            v[7] = w3 * np.sin(alpha)
            # direction in su(2)
            v[8] = w2 * np.sin(beta)
            v[10] = w2 * np.cos(beta)
            v[11] = w1
            M = section_from_vector(v)
            ev, left, right, zero = classify(M)
            diff = right - left
            grid_diffs.append(diff)
            ims = ", ".join(f"{z.imag:+.6f}" for z in sorted(ev, key=lambda z: z.imag))
            print(f"{w3:6.2f} {w2:6.2f} {w1:6.2f} {alpha:7.4f} {beta:7.4f} {left:6d} {right:7d} {zero:8d} {diff:9d}   {ims}")

grid_diffs = np.array(grid_diffs)
print()
print("Number of parameter sets in the grid:", len(grid_diffs))
values, counts = np.unique(grid_diffs, return_counts=True)
print("Difference (right - left) and number of sets:")
for val, cnt in zip(values, counts):
    print(f"  difference {int(val):+d}: {int(cnt)} sets")
verdict_grid = verdict_from(grid_diffs)
print("Result over the grid of parameters:", verdict_grid)

# ---------------------------------------------------------------
# Random directions
# ---------------------------------------------------------------
rng = np.random.default_rng(20261220)
N = 20000
random_diffs = []
spectra_types = {}
for _ in range(N):
    v = rng.normal(size=12)
    _, left, right, zero = classify(section_from_vector(v))
    random_diffs.append(right - left)
    key = (left, right, zero)
    spectra_types[key] = spectra_types.get(key, 0) + 1
random_diffs = np.array(random_diffs)

print()
print("=== Random directions on the unit sphere in su(3) ⊕ su(2) ⊕ u(1) ===")
print("Number of directions:", N)
print("Combinations (left, right, zero) and number of directions:")
for key in sorted(spectra_types):
    print(f"  {key}: {spectra_types[key]}")
values, counts = np.unique(random_diffs, return_counts=True)
print("Difference (right - left):")
for val, cnt in zip(values, counts):
    print(f"  difference {int(val):+d}: {int(cnt)} directions")
verdict_random = verdict_from(random_diffs)
print("Result over the random directions:", verdict_random)

# Individual generators
print()
print("=== Each generator separately ===")
for lab, G in zip(labels, generators):
    ev, left, right, zero = classify(G)
    ims = ", ".join(f"{z.imag:+.6f}" for z in sorted(ev, key=lambda z: z.imag))
    print(f"  {lab:>7}: left {left}, right {right}, zero {zero}, difference {right-left:+d}; imaginary parts {ims}")

# Sign of the u(1) generator
print()
print("Check of the sign of u(1):")
for sign in [1, -1]:
    v = np.zeros(12)
    v[11] = sign
    ev, left, right, zero = classify(section_from_vector(v))
    print(f"  coefficient of u(1) = {sign:+d}: left {left}, right {right}, zero {zero}, difference {right-left:+d}")

# ---------------------------------------------------------------
# Plot
# ---------------------------------------------------------------
fig, axes = plt.subplots(1, 2, figsize=(14, 5.5))

alpha_dense = np.linspace(0, np.pi, 400)
for (w3, w2, w1), col in zip(weights, ["tab:blue", "tab:orange", "tab:green", "tab:red", "tab:purple"]):
    ds = []
    for alpha in alpha_dense:
        v = np.zeros(12)
        v[2] = w3 * np.cos(alpha)
        v[7] = w3 * np.sin(alpha)
        v[8] = w2 * np.sin(0.7)
        v[10] = w2 * np.cos(0.7)
        v[11] = w1
        _, left, right, _ = classify(section_from_vector(v))
        ds.append(right - left)
    offset = 0.04 * (weights.index((w3, w2, w1)) - 2)
    axes[0].plot(alpha_dense, np.array(ds) + offset, color=col, linewidth=1.8,
                 label=f"weights {w3}, {w2}, {w1}")
axes[0].axhline(0, color="black", linewidth=0.8)
axes[0].set_title("su(3) ⊕ su(2) ⊕ u(1): difference of right and left modes\nalong the angle alpha; the lines are slightly offset vertically")
axes[0].set_xlabel("angle alpha")
axes[0].set_ylabel("right - left")
axes[0].grid(alpha=0.3)
axes[0].legend(fontsize=8)

vals, cnts = np.unique(random_diffs, return_counts=True)
axes[1].bar([str(int(v)) for v in vals], cnts, color="tab:purple")
axes[1].set_title(f"su(3) ⊕ su(2) ⊕ u(1): distribution of the difference\nover {N} random directions")
axes[1].set_xlabel("right - left")
axes[1].set_ylabel("number of directions")
axes[1].grid(alpha=0.3, axis="y")

fig.suptitle("Chirality check of sections with the algebra su(3) ⊕ su(2) ⊕ u(1)")
fig.tight_layout()
out = Path(__file__).resolve().parent / "plebanski_chiral_check_su3_su2_u1.png"
fig.savefig(out, dpi=160)

print()
print("=== Summary ===")
print("Over the grid of parameters:", verdict_grid)
print("Over the random directions:", verdict_random)
print("Plot:", out)
print("This is a model calculation: the script does not solve the Plebanski equations.")
