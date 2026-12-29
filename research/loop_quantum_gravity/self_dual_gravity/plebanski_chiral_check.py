# plebanski_chiral_check.py
# Run: python3 plebanski_chiral_check.py
# Only numpy and matplotlib are needed.
#
# Check of the chiral structure of the splitting of the eigenvalues
# of connection sections on an elliptic K3.
#
# The same elliptic K3 as in plebanski_connection_section_k3.py is used:
#   y^2 = x^3 + (t^8 - 1) x + t^12.
# The connection section is given by the same combination of three self-dual 2-forms:
#   Sigma(theta, phi) = sin(theta) cos(phi) Sigma_1
#                     + sin(theta) sin(phi) Sigma_2
#                     + cos(theta) Sigma_3.
#
# Classification: an eigenvalue with positive imaginary part
# is called "right", and one with negative imaginary part is called "left".
# This is a naming convention, not a physical definition of chirality.
#
# Limitation: the section is represented by a model matrix.
# The script does not solve the Plebanski equations.

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path

np.set_printoptions(precision=6, suppress=True, linewidth=140)

# ---------------------------------------------------------------
# Elliptic K3 from the previous script
# ---------------------------------------------------------------
def f(t):
    return t**8 - 1

def g(t):
    return t**12

def delta(t):
    return -16 * (4 * f(t)**3 + 27 * g(t)**2)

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
# Three self-dual 2-forms, as in the previous script
# ---------------------------------------------------------------
S1 = np.array([[0, 1, 0, 0],
               [-1, 0, 0, 0],
               [0, 0, 0, 1],
               [0, 0, -1, 0]], dtype=float)
S2 = np.array([[0, 0, 1, 0],
               [0, 0, 0, -1],
               [-1, 0, 0, 0],
               [0, 1, 0, 0]], dtype=float)
S3 = np.array([[0, 0, 0, 1],
               [0, 0, 1, 0],
               [0, -1, 0, 0],
               [-1, 0, 0, 0]], dtype=float)

# Anti-self-dual matrix by which the previous script modeled
# the addition along the Kahler class.
A_K = np.array([[0, 1, 0, 0],
                [-1, 0, 0, 0],
                [0, 0, 0, -1],
                [0, 0, 1, 0]], dtype=float)

def section(theta, phi, eps=0.0):
    return (np.sin(theta) * np.cos(phi) * S1
            + np.sin(theta) * np.sin(phi) * S2
            + np.cos(theta) * S3
            + eps * A_K)

TOL = 1e-9

def classify(M):
    ev = np.linalg.eigvals(M)
    right = int(np.sum(ev.imag > TOL))
    left = int(np.sum(ev.imag < -TOL))
    zero = int(np.sum(np.abs(ev.imag) <= TOL))
    return ev, left, right, zero

def run_case(title, eps, thetas, phis):
    print()
    print("===", title, "===")
    print(f"{'theta':>8} {'phi':>8} {'left':>7} {'right':>7} {'zero':>8} {'difference':>9}   eigenvalues (imaginary part)")
    rows = []
    differences = []
    for th in thetas:
        for ph in phis:
            ev, left, right, zero = classify(section(th, ph, eps))
            diff = right - left
            differences.append(diff)
            rows.append((th, ph, left, right, zero, diff))
            ims = ", ".join(f"{z.imag:+.6f}" for z in sorted(ev, key=lambda z: z.imag))
            print(f"{th:8.4f} {ph:8.4f} {left:7d} {right:7d} {zero:8d} {diff:9d}   {ims}")
    differences = np.array(differences)
    asymmetric = np.all(differences != 0)
    stable = np.all(differences == differences[0])
    print("Difference of right and left modes over all angles:",
          sorted(set(int(d) for d in differences)))
    if asymmetric and stable:
        verdict = "chiral"
    else:
        verdict = "non-chiral"
    print("Asymmetry of left and right modes is present at all angles:", bool(asymmetric))
    print("The asymmetry is the same at all angles:", bool(stable))
    print("Result:", verdict)
    return rows, verdict

# Angles on the sphere: theta from 0 to pi, phi from 0 to 2 pi.
thetas = np.linspace(0, np.pi, 13)
phis = np.linspace(0, 2 * np.pi, 5)

rows0, verdict0 = run_case(
    "Section without the addition of the hidden class (eps = 0)", 0.0, thetas, phis)

rows_eps, verdict_eps = run_case(
    "Section with the addition along the model Kahler class (eps = 0.5)", 0.5, thetas, phis)

# ---------------------------------------------------------------
# Plot: number of left and right modes against the angle theta at phi = pi/5
# ---------------------------------------------------------------
theta_dense = np.linspace(0, np.pi, 361)
phi_fixed = np.pi / 5

fig, axes = plt.subplots(1, 2, figsize=(14, 5.5), sharey=True)
for ax, eps, title in [
    (axes[0], 0.0, "Without the addition of the hidden class, eps = 0"),
    (axes[1], 0.5, "With the addition along the model Kahler class, eps = 0.5"),
]:
    lefts, rights = [], []
    for th in theta_dense:
        _, left, right, _ = classify(section(th, phi_fixed, eps))
        lefts.append(left)
        rights.append(right)
    ax.plot(theta_dense, lefts, color="tab:blue", linewidth=3, label="left modes (Im < 0)")
    ax.plot(theta_dense, rights, color="tab:orange", linewidth=1.5, linestyle="--",
            label="right modes (Im > 0)")
    ax.set_title(title)
    ax.set_xlabel("angle theta on the holonomy sphere of SU(2), phi = pi/5")
    ax.set_ylim(-0.2, 4.2)
    ax.grid(alpha=0.3)
    ax.legend(loc="center right")
axes[0].set_ylabel("number of modes")
fig.suptitle("Number of left and right modes of the section as a function of the angle")
fig.tight_layout()
out = Path(__file__).resolve().parent / "plebanski_chiral_check.png"
fig.savefig(out, dpi=160)

print()
print("=== Summary ===")
print("Without the addition of the hidden class:", verdict0)
print("With the addition eps = 0.5:", verdict_eps)
print("Plot:", out)
print("The names \"left\" and \"right\" are fixed by the sign of the imaginary part of the eigenvalue.")
print("This is a model calculation: the script does not solve the Plebanski equations.")
