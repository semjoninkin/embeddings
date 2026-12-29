# plebanski_connection_section_k3.py
# Run: python3 plebanski_connection_section_k3.py
# Only numpy and matplotlib are needed.
#
# The script studies a section of the connection on an elliptically fibered K3:
#   1. An elliptic K3 in Weierstrass form with a non-constant, nonzero j-invariant.
#   2. Periods of the holomorphic 1-form on the fibers and periods of the holomorphic 2-form
#      over cycles built above paths between singular fibers.
#   3. A section of the Plebanski connection as a self-dual 2-form,
#      given by an angle on the holonomy sphere of SU(2).
#   4. The change of the spectrum when a small component along the Kahler class is added.
#
# Limitation: the Plebanski connection is represented here by a model matrix
# of a self-dual 2-form. The script does not solve the Plebanski equations and does not construct
# a connection on a bundle. The two classes called hidden in the request
# (the Kahler class and the holomorphic volume form) are represented by the fiber class
# of the elliptic fibration and by the periods of the holomorphic 2-form.

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path

np.set_printoptions(precision=6, suppress=True, linewidth=140)

# ---------------------------------------------------------------
# 1. Elliptic K3 in Weierstrass form
# ---------------------------------------------------------------
# y^2 = x^3 + f(t) x + g(t),  f(t) = t^8 - 1,  g(t) = t^12
def f(t):
    return t**8 - 1

def g(t):
    return t**12

def delta(t):
    # Delta = -16 (4 f^3 + 27 g^2)
    return -16 * (4 * f(t)**3 + 27 * g(t)**2)

def j_invariant(t):
    # j = 1728 * 4 f^3 / (4 f^3 + 27 g^2)
    return 1728 * 4 * f(t)**3 / (4 * f(t)**3 + 27 * g(t)**2)

print("=== 1. Elliptic K3 in Weierstrass form ===")
print("y^2 = x^3 + f(t) x + g(t)")
print("f(t) = t^8 - 1,   g(t) = t^12")
delta_coeffs = np.polynomial.polynomial.polyadd(
    4 * np.polynomial.polynomial.polypow(np.array([-1] + [0]*7 + [1], dtype=float), 3),
    27 * np.polynomial.polynomial.polypow(np.array([0]*12 + [1], dtype=float), 2))
delta_coeffs = -16 * delta_coeffs
print("Degree of the discriminant:", len(np.trim_zeros(delta_coeffs, 'b')) - 1)
singular = np.roots(delta_coeffs[::-1])
singular = singular[np.argsort(np.angle(singular))]
print("Number of roots of the discriminant:", len(singular))
print("Number of distinct singular values of t:",
      len({(round(z.real, 6), round(z.imag, 6)) for z in singular}))

sample_t = np.array([0.0, 0.25, 0.5, 0.75, 1.5])
print("j-invariant at several points of the base:")
for t in sample_t:
    print(f"  t = {t:5.2f}:  j = {j_invariant(t): .6f}")
print("The j-invariant is non-constant and not identically zero:",
      bool(np.ptp(j_invariant(sample_t)) > 1))

# ---------------------------------------------------------------
# 2. Periods
# ---------------------------------------------------------------
def fiber_roots(t):
    # Roots of x^3 + f x + g = 0
    return np.roots([1.0, 0.0, f(t), g(t)])

def agm_period_integral(e_from, e_to, e_other, n=4000):
    # Integral of dx / sqrt((x-e_from)(x-e_to)(x-e_other)) over the segment
    # between e_from and e_to. The substitution x = e_from + (e_to-e_from) sin^2 u
    # removes the singularities at the endpoints.
    u = (np.arange(n) + 0.5) * (np.pi / 2) / n
    s = np.sin(u)
    x = e_from + (e_to - e_from) * s**2
    # dx = 2 (e_to - e_from) sin u cos u du
    # sqrt((x-e_from)(x-e_to)) = (e_to-e_from) sin u cos u * i  (taking the sign into account)
    integrand = 2.0 / np.sqrt((e_from - e_to) * (x - e_other) + 0j)
    return np.sum(integrand) * (np.pi / 2) / n

def fiber_periods(t):
    e = fiber_roots(t)
    # Order the roots by real part
    e = e[np.argsort(e.real)]
    p1 = agm_period_integral(e[0], e[1], e[2])
    p2 = agm_period_integral(e[1], e[2], e[0])
    return np.array([p1, p2])

print()
print("=== 2. Periods ===")
print("Periods of the holomorphic 1-form dx/y on the elliptic fiber over the two closed cycles.")
fiber_table = []
for t in [0.0, 0.3, 0.6, 1.5, 2.0]:
    p = 2 * fiber_periods(t)
    fiber_table.append(p)
    print(f"  t = {t:4.2f}:  fiber periods = {p[0]: .6f}, {p[1]: .6f}")
fiber_table = np.array(fiber_table)

# Periods of the holomorphic 2-form Omega = dt ^ dx/(2y).
# Cycle: a closed cycle of the fiber, transported along a path in the base
# from one singular value to another. The integral over such a cycle
# equals the integral of the fiber period along the path.
def two_form_period(t_start, t_end, which, n=600):
    s = (np.arange(n) + 0.5) / n
    ts = t_start + (t_end - t_start) * s
    vals = np.array([2 * fiber_periods(complex(t))[which] for t in ts])
    return np.sum(vals) * (t_end - t_start) / n

# Singular values on the real axis: roots of t^8 = 1, that is t = +-1,
# and the other roots of the discriminant.
real_sing = sorted({round(z.real, 10) for z in singular if abs(z.imag) < 1e-8})
print("Real singular values of t:", real_sing)

paths = []
if len(real_sing) >= 2:
    for a, b in zip(real_sing[:-1], real_sing[1:]):
        paths.append((a, b))
paths += [(0.0, 0.5), (0.5j, 0.0)]

print("Periods of the holomorphic 2-form over cycles above paths in the base:")
two_periods = []
for a, b in paths:
    q1 = two_form_period(complex(a), complex(b), 0)
    q2 = two_form_period(complex(a), complex(b), 1)
    two_periods.append([q1, q2])
    print(f"  path {a} -> {b}:  {q1: .6f}, {q2: .6f}")
two_periods = np.array(two_periods)

# Period matrix: rows are paths, columns are the two cycles of the fiber.
period_matrix = two_periods
print("Period matrix of the holomorphic 2-form (rows are cycles above paths):")
print(period_matrix)

# Two classes from the ladder 26 -> 24 -> 22.
# The Kahler class is represented by the fiber class F of the elliptic fibration.
# The holomorphic volume form is represented by a row of periods of Omega.
# Lattice generated by the fiber class F and the zero section S:
# F^2 = 0, F.S = 1, S^2 = -2.
intersection_U = np.array([[0, 1],
                           [1, -2]])
print("Intersection matrix of the fiber class F and the zero section S:")
print(intersection_U)
print("Determinant:", round(np.linalg.det(intersection_U)))
kahler_class = np.array([1.0, 1.0])  # F + S, (F+S)^2 = 0 + 2 - 2 = 0? check below
print("Class F + S, square:", kahler_class @ intersection_U @ kahler_class)
amp = np.array([2.0, 1.0])  # 2F + S
print("Class 2F + S, square:", amp @ intersection_U @ amp,
      "(positive; it is taken as the model Kahler class)")

# ---------------------------------------------------------------
# 3. Section of the Plebanski connection
# ---------------------------------------------------------------
# Three self-dual 2-forms in the basis e0, e1, e2, e3 as skew-symmetric matrices.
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

def section(theta, phi):
    return (np.sin(theta) * np.cos(phi) * S1
            + np.sin(theta) * np.sin(phi) * S2
            + np.cos(theta) * S3)

print()
print("=== 3. Section of the Plebanski connection on the holonomy sphere of SU(2) ===")
print("Sigma(theta, phi) = sin(theta) cos(phi) Sigma_1 + sin(theta) sin(phi) Sigma_2 + cos(theta) Sigma_3")
print("Check of the relations Sigma_i^2 = -I:")
for i, S in enumerate([S1, S2, S3], 1):
    print(f"  Sigma_{i}^2 + I = 0:", np.allclose(S @ S, -np.eye(4)))

for theta, phi in [(0.0, 0.0), (np.pi/4, np.pi/6), (np.pi/2, np.pi/3)]:
    ev = np.linalg.eigvals(section(theta, phi))
    print(f"  theta = {theta:.4f}, phi = {phi:.4f}: eigenvalues = "
          + ", ".join(f"{z.real:+.6f}{z.imag:+.6f}i" for z in ev))

# ---------------------------------------------------------------
# 4. Reviving the hidden class
# ---------------------------------------------------------------
# A small component eps along the model Kahler class is added.
# Model: eps * A_K is added to the matrix of the section, where A_K is an
# anti-self-dual matrix representing a class transverse
# to the self-dual triple. This is a model choice.
A_K = np.array([[0, 1, 0, 0],
                [-1, 0, 0, 0],
                [0, 0, 0, -1],
                [0, 0, 1, 0]], dtype=float)

print()
print("=== 4. Reviving the hidden Kahler class ===")
theta0, phi0 = np.pi / 3, np.pi / 5
eps_values = np.array([0.0, 0.01, 0.05, 0.1, 0.2, 0.5])
for eps in eps_values:
    M = section(theta0, phi0) + eps * A_K
    ev = np.linalg.eigvals(M)
    ev = ev[np.argsort(ev.imag)]
    print(f"  eps = {eps:4.2f}: eigenvalues = "
          + ", ".join(f"{z.real:+.6f}{z.imag:+.6f}i" for z in ev))

# Plot: spectrum as a function of the section angle and of eps.
thetas = np.linspace(0, np.pi, 181)
eps_grid = np.linspace(0, 0.6, 121)

fig, axes = plt.subplots(1, 2, figsize=(14, 6))

for th in thetas:
    ev = np.linalg.eigvals(section(th, phi0))
    axes[0].plot([th] * 4, ev.imag, '.', color='navy', markersize=2)
axes[0].set_title("Spectrum of the section Sigma(theta, phi) against the angle theta\n"
                  f"phi = {phi0:.4f}, without the addition of the hidden class")
axes[0].set_xlabel("section angle theta on the holonomy sphere of SU(2)")
axes[0].set_ylabel("imaginary part of the eigenvalue")
axes[0].grid(alpha=0.3)

colors = plt.cm.viridis(np.linspace(0, 0.9, len(eps_values)))
for eps, col in zip(eps_values, colors):
    for th in thetas:
        ev = np.linalg.eigvals(section(th, phi0) + eps * A_K)
        axes[1].plot([th] * 4, ev.imag, '.', color=col, markersize=2)
    axes[1].plot([], [], '.', color=col, label=f"eps = {eps:.2f}")
axes[1].set_title("Spectrum with an added component eps\nalong the model Kahler class")
axes[1].set_xlabel("section angle theta on the holonomy sphere of SU(2)")
axes[1].set_ylabel("imaginary part of the eigenvalue")
axes[1].legend(loc="best", fontsize=8)
axes[1].grid(alpha=0.3)

fig.suptitle("Section of the Plebanski connection on an elliptic K3: model spectrum")
fig.tight_layout()
out = Path(__file__).resolve().parent / "plebanski_connection_section_k3.png"
fig.savefig(out, dpi=160)

# Dependence of the eigenvalues on eps for a fixed section
fig2, ax = plt.subplots(figsize=(8, 6))
for eps in eps_grid:
    ev = np.linalg.eigvals(section(theta0, phi0) + eps * A_K)
    ax.plot([eps] * 4, ev.imag, '.', color='darkred', markersize=3)
ax.set_title(f"Spectrum against the parameter eps at theta = {theta0:.4f}, phi = {phi0:.4f}")
ax.set_xlabel("eps: component along the model Kahler class")
ax.set_ylabel("imaginary part of the eigenvalue")
ax.grid(alpha=0.3)
fig2.tight_layout()
out2 = Path(__file__).resolve().parent / "plebanski_connection_section_k3_eps.png"
fig2.savefig(out2, dpi=160)

print()
print("=== Summary ===")
print("Elliptic K3: y^2 = x^3 + (t^8 - 1) x + t^12; the j-invariant is non-constant.")
print("The period matrix of the holomorphic 2-form has size", period_matrix.shape)
print("The eigenvalues of the section without the addition have imaginary parts +-1 for every angle,")
base_ev = np.linalg.eigvals(section(theta0, phi0))
print("  for example:", np.round(base_ev, 6))
ev_end = np.linalg.eigvals(section(theta0, phi0) + 0.5 * A_K)
print("At eps = 0.5 the eigenvalues are:", np.round(ev_end, 6))
print("Plot of the spectrum against the section angle:", out)
print("Plot of the spectrum against the parameter eps:", out2)
print("This is a model analogy: the script does not solve the Plebanski equations.")
