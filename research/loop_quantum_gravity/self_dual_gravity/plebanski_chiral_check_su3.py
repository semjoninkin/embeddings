# plebanski_chiral_check_su3.py
# Run: python3 plebanski_chiral_check_su3.py
# Only numpy and matplotlib are needed.
#
# Check of the chiral structure of the splitting of the eigenvalues
# of connection sections on an elliptic K3, with the algebra su(3)
# instead of su(2): eight generators.
#
# The elliptic K3 is the same as in plebanski_connection_section_k3.py:
#   y^2 = x^3 + (t^8 - 1) x + t^12.
#
# Generators: i * lambda_a, where lambda_a are the eight Gell-Mann matrices.
# They are anti-Hermitian and traceless, that is, they lie in su(3).
#
# Parametrization: the section is given by a unit vector in the eight-dimensional
# space su(3). The vector is built from a point of the complex
# projective space CP^2 and an angle that sets the overall phase.
# In addition, a random sample of directions over the whole
# unit sphere in su(3) is checked.
#
# Classification: an eigenvalue with negative imaginary part is
# "left", and one with positive imaginary part is "right". This is a naming convention.
#
# Limitation: this is a model parametrization of the section by su(3) matrices.
# The script does not solve the Plebanski equations, and the relation of these matrices
# to the elliptic K3 is not computed.

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path

np.set_printoptions(precision=6, suppress=True, linewidth=150)

# ---------------------------------------------------------------
# Elliptic K3
# ---------------------------------------------------------------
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

# ---------------------------------------------------------------
# Generators of su(3): Gell-Mann matrices multiplied by i
# ---------------------------------------------------------------
l1 = np.array([[0, 1, 0], [1, 0, 0], [0, 0, 0]], dtype=complex)
l2 = np.array([[0, -1j, 0], [1j, 0, 0], [0, 0, 0]], dtype=complex)
l3 = np.array([[1, 0, 0], [0, -1, 0], [0, 0, 0]], dtype=complex)
l4 = np.array([[0, 0, 1], [0, 0, 0], [1, 0, 0]], dtype=complex)
l5 = np.array([[0, 0, -1j], [0, 0, 0], [1j, 0, 0]], dtype=complex)
l6 = np.array([[0, 0, 0], [0, 0, 1], [0, 1, 0]], dtype=complex)
l7 = np.array([[0, 0, 0], [0, 0, -1j], [0, 1j, 0]], dtype=complex)
l8 = np.array([[1, 0, 0], [0, 1, 0], [0, 0, -2]], dtype=complex) / np.sqrt(3)
gell_mann = [l1, l2, l3, l4, l5, l6, l7, l8]
generators = [1j * L for L in gell_mann]

print()
print("=== Generators of su(3) ===")
print("Number of generators:", len(generators))
print("All generators are anti-Hermitian:",
      all(np.allclose(G.conj().T, -G) for G in generators))
print("The trace of each generator is zero:",
      all(abs(np.trace(G)) < 1e-12 for G in generators))
gram = np.array([[np.real(np.trace(A @ B.conj().T)) for B in gell_mann] for A in gell_mann])
print("Normalization tr(lambda_a lambda_b) = 2 delta_ab:",
      np.allclose(gram, 2 * np.eye(8)))

def section_from_vector(v, gens=generators):
    v = np.asarray(v, dtype=float)
    v = v / np.linalg.norm(v)
    M = np.zeros_like(gens[0], dtype=complex)
    for c, G in zip(v, gens):
        M = M + c * G
    return M

TOL = 1e-9

def classify(M):
    ev = np.linalg.eigvals(M)
    right = int(np.sum(ev.imag > TOL))
    left = int(np.sum(ev.imag < -TOL))
    zero = int(np.sum(np.abs(ev.imag) <= TOL))
    return ev, left, right, zero

# ---------------------------------------------------------------
# Parametrization through CP^2
# ---------------------------------------------------------------
# Point of CP^2: [z0 : z1 : z2], |z0|^2 + |z1|^2 + |z2|^2 = 1.
# z0 = cos(a)
# z1 = sin(a) cos(b) exp(i c)
# z2 = sin(a) sin(b) exp(i d)
# From it the Hermitian matrix z z^* is built, whose trace equals 1.
# The traceless part, multiplied by i, lies in su(3).

def cp2_vector(a, b, c, d):
    z = np.array([np.cos(a),
                  np.sin(a) * np.cos(b) * np.exp(1j * c),
                  np.sin(a) * np.sin(b) * np.exp(1j * d)])
    H = np.outer(z, z.conj())
    H0 = H - np.trace(H) / 3 * np.eye(3)
    X = 1j * H0  # anti-Hermitian traceless matrix
    # Coordinates in the basis i * lambda_a: tr(lambda_a lambda_b) = 2 delta_ab
    v = np.array([np.real(np.trace((-1j * X) @ L)) / 2 for L in gell_mann])
    return v, X

def verdict_from(diffs):
    diffs = np.asarray(diffs)
    if np.all(diffs != 0) and np.all(diffs == diffs[0]):
        return "chiral"
    return "non-chiral"

print()
print("=== Sections over the CP^2 parameters ===")
a_vals = np.linspace(0.05, np.pi / 2 - 0.05, 5)
b_vals = np.linspace(0.05, np.pi / 2 - 0.05, 4)
c_vals = [0.0, np.pi / 2]
d_vals = [0.0, np.pi / 3]
print(f"{'a':>7} {'b':>7} {'c':>7} {'d':>7} {'left':>6} {'right':>7} {'zero':>8} {'difference':>9}   imaginary parts of the eigenvalues")
rows = []
diffs = []
max_reconstruction_error = 0.0
for a in a_vals:
    for b in b_vals:
        for c in c_vals:
            for d in d_vals:
                v, X = cp2_vector(a, b, c, d)
                M = section_from_vector(v)
                max_reconstruction_error = max(max_reconstruction_error,
                                               np.max(np.abs(M - X / np.linalg.norm(
                                                   [np.real(np.trace((-1j * X) @ L)) / 2 for L in gell_mann]))))
                ev, left, right, zero = classify(M)
                diff = right - left
                diffs.append(diff)
                rows.append((a, b, c, d, left, right, zero, diff))
                ims = ", ".join(f"{z.imag:+.6f}" for z in sorted(ev, key=lambda z: z.imag))
                print(f"{a:7.4f} {b:7.4f} {c:7.4f} {d:7.4f} {left:6d} {right:7d} {zero:8d} {diff:9d}   {ims}")

diffs = np.array(diffs)
print()
print("Number of sets of CP^2 parameters:", len(diffs))
values, counts = np.unique(diffs, return_counts=True)
print("Difference (right - left) and number of sets:")
for val, cnt in zip(values, counts):
    print(f"  difference {int(val):+d}: {int(cnt)} sets")
verdict_cp2 = verdict_from(diffs)
print("Result over the CP^2 parameters:", verdict_cp2)

# ---------------------------------------------------------------
# Random directions over the whole unit sphere in su(3)
# ---------------------------------------------------------------
rng = np.random.default_rng(20261220)
N = 20000
random_diffs = []
spectra_types = {}
for _ in range(N):
    v = rng.normal(size=8)
    ev, left, right, zero = classify(section_from_vector(v))
    random_diffs.append(right - left)
    key = (left, right, zero)
    spectra_types[key] = spectra_types.get(key, 0) + 1
random_diffs = np.array(random_diffs)
print()
print("=== Random directions on the unit sphere in su(3) ===")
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

# Example of a direction with asymmetry, if there is one
example = None
for v_try in [np.array([0, 0, 0, 0, 0, 0, 0, 1.0]),
              np.array([0, 0, 1.0, 0, 0, 0, 0, 0])]:
    ev, left, right, zero = classify(section_from_vector(v_try))
    print(f"Direction {v_try.astype(int).tolist()}: left {left}, right {right}, "
          "imaginary parts " + ", ".join(f"{z.imag:+.6f}" for z in sorted(ev, key=lambda z: z.imag)))

# ---------------------------------------------------------------
# Plot
# ---------------------------------------------------------------
fig, axes = plt.subplots(1, 2, figsize=(14, 5.5))

# Left plot: difference along the variation of the angle a with the others fixed
a_dense = np.linspace(0.001, np.pi / 2 - 0.001, 400)
for b, col in zip([0.2, 0.6, 1.0, 1.4], ["tab:blue", "tab:orange", "tab:green", "tab:red"]):
    ds = []
    for a in a_dense:
        v, _ = cp2_vector(a, b, 0.3, 0.7)
        _, left, right, _ = classify(section_from_vector(v))
        ds.append(right - left)
    axes[0].plot(a_dense, ds, color=col, linewidth=2, label=f"b = {b}")
axes[0].axhline(0, color="black", linewidth=0.8)
axes[0].set_title("su(3): difference of right and left modes\nalong the angle a of the CP^2 parametrization")
axes[0].set_xlabel("angle a")
axes[0].set_ylabel("right - left")
axes[0].set_yticks([-2, -1, 0, 1, 2])
axes[0].grid(alpha=0.3)
axes[0].legend()

vals, cnts = np.unique(random_diffs, return_counts=True)
axes[1].bar([str(int(v)) for v in vals], cnts, color="tab:purple")
axes[1].set_title(f"su(3): distribution of the difference\nover {N} random directions")
axes[1].set_xlabel("right - left")
axes[1].set_ylabel("number of directions")
axes[1].grid(alpha=0.3, axis="y")

fig.suptitle("Chirality check of sections with the algebra su(3)")
fig.tight_layout()
out = Path(__file__).resolve().parent / "plebanski_chiral_check_su3.png"
fig.savefig(out, dpi=160)

print()
print("=== Summary ===")
print("Over the CP^2 parameters:", verdict_cp2)
print("Over the random directions:", verdict_random)
print("Plot:", out)
print("This is a model calculation: the script does not solve the Plebanski equations.")
