# [044] Bridge F1: Theta Series from Jacobi Identities — Vacuum Character Decomposition

<b>Status:</b> Completed — Zero Free Parameters (<code>k3_bridge_f1_jacobi_theta.py</code>, precision <code>10⁻¹⁶</code>–<code>10⁻¹⁵</code>).<br /><b>Format:</b> Clean Unicode math, no LaTeX.<br /><b>Parent / Reference:</b> <mention url="https://app.notion.com/p/43e90e851bce815f814ef88d8248021e">[044] Bridge F: KMS States as Generators of Non-Abelian Statistics and Theta Series</mention> · <mention url="https://app.notion.com/p/43e90e851bce818d8e62f5655c0d639f">[044] Bridge H: Jacobi Identities and Theta Functions</mention> · <mention url="https://app.notion.com/p/43e90e851bce81babc54d77c13df4768">[041] Pre-Bridge 0: FQH Modular SL(2, Z) Representation and K3 Monodromy</mention>

---

## 1. Experiment Setup (Zero Free Parameters)

From <mention url="https://app.notion.com/p/43e90e851bce81babc54d77c13df4768">[041] Pre-Bridge 0: FQH Modular SL(2, Z) Representation and K3 Monodromy</mention> we take the even rank-1 lattice <code>Λ = ⟨v⟩</code> (<code>v = P − S − 2F</code>, <code>|v²| = 4</code>, discriminant group <code>A_M ≅ ℤ/4ℤ</code>) of our elliptic K3 surface <code>y² = x³ + (t⁸ − 1)x + t¹²</code> with the vacuum theta series:

- <code>Θ_{⟨v⟩}(τ) = ∑_{n ∈ ℤ} q^{2 n²} = 1 + 2 q² + 2 q⁸ + 2 q¹⁸ + …</code> (<code>q = e^{2πi τ}</code>)

The script <code>k3_bridge_f1_jacobi_theta.py</code>, with not a single fitting parameter, checks at six values of the modulus <code>τ</code> (including the high-temperature regime <code>τ = 0.3 i</code>, the self-dual point <code>τ = i</code>, the complex modulus <code>τ = 0.25 + 0.3 i</code>, and the hexagonal torus <code>τ = e^{2πi/3}</code>):

1. The exact decomposition of <code>Θ_{⟨v⟩}(τ)</code> and of all four numerators of the <code>U(1)₄</code> characters (<code>θ_a(τ) = ∑_{n ∈ ℤ} q^{2 (n + a/4)²}</code>, <code>a = 0, 1, 2, 3</code>) in terms of the classical Jacobi theta constants <code>ϑ₂, ϑ₃, ϑ₄</code>:
   - <code>θ₀(τ) = Θ_{⟨v⟩}(τ) = ϑ₃(0 | 4τ) = (ϑ₃(0 | τ) + ϑ₄(0 | τ)) / 2</code>
   - <code>θ₂(τ) = ϑ₂(0 | 4τ) = (ϑ₃(0 | τ) − ϑ₄(0 | τ)) / 2</code>
   - <code>θ₁(τ) = θ₃(τ) = ϑ₂(0 | τ) / 2</code>
2. The relation of the even theta functions to the <b>odd </b><b><code>ϑ₁(z | τ)</code></b> and the Dedekind denominator <code>η(τ)</code>:
   - Jacobi identity: <code>ϑ₃(0 | τ)⁴ − ϑ₂(0 | τ)⁴ − ϑ₄(0 | τ)⁴ = 0</code>
   - Derivative at zero: <code>∂_z ϑ₁(0 | τ) = π ϑ₂(0 | τ) ϑ₃(0 | τ) ϑ₄(0 | τ) = 2π η(τ)³</code>
   - The “even → odd” transition by a shift by the torus half-period <code>(1 + τ) / 2</code>: <code>ϑ₃(z + (1 + τ)/2 | τ) = i q^{−1/8} e^{−iπ z} ϑ₁(z | τ)</code>
3. Modular <code>S</code>-duality (<code>τ ↦ −1/τ</code>) and the vortex winding number of the phase <code>arg ϑ₁(z | 0.3 i)</code> around the zero <code>z = 0</code>.

---

## 2. Verified Numerical Results (<code>10⁻¹⁶</code>–<code>10⁻¹⁵</code>)

<image source="../../files/2cd6dc60/bridge_f1_jacobi_theta.png" />

### Table 1 — Decomposition of <code>Θ_{⟨v⟩}(τ)</code> and of all four <code>U(1)₄</code> numerators in terms of <code>ϑ₂, ϑ₃, ϑ₄</code>

\| Modulus <code>τ</code> \| <code>|Θ_{⟨v⟩}(τ)|</code> \| Error <code>Θ_{⟨v⟩} − (ϑ₃ + ϑ₄)/2</code> \| Error <code>θ₀ − Θ_{⟨v⟩}</code> \| Error <code>θ₂ − (ϑ₃ − ϑ₄)/2</code> \| Error <code>θ₁,₃ − ϑ₂/2</code> \|<br />\| --- \| --- \| --- \| --- \| --- \| --- \|<br />\| <code>0.3 i</code> (high-temp. KMS) \| <code>1.046109</code> \| <code>2.123 × 10⁻¹⁶</code> \| <code>2.123 × 10⁻¹⁶</code> \| <code>1.110 × 10⁻¹⁶</code> \| <code>1.110 × 10⁻¹⁶</code> \|<br />\| <code>0.5 i</code> \| <code>1.003735</code> \| <code>2.212 × 10⁻¹⁶</code> \| <code>0.000</code> \| <code>5.551 × 10⁻¹⁷</code> \| <code>0.000</code> \|<br />\| <code>1.0 i</code> (self-dual) \| <code>1.000007</code> \| <code>0.000</code> \| <code>0.000</code> \| <code>2.776 × 10⁻¹⁷</code> \| <code>0.000</code> \|<br />\| <code>2.0 i</code> (low-temp.) \| <code>1.000000</code> \| <code>0.000</code> \| <code>0.000</code> \| <code>7.026 × 10⁻¹⁷</code> \| <code>0.000</code> \|<br />\| <code>0.25 + 0.3 i</code> \| <code>0.953892</code> \| <code>5.646 × 10⁻¹⁸</code> \| <code>1.110 × 10⁻¹⁶</code> \| <code>0.000</code> \| <code>0.000</code> \|<br />\| <code>e^{2πi/3}</code> (hexagonal) \| <code>1.000038</code> \| <code>1.093 × 10⁻¹⁹</code> \| <code>0.000</code> \| <code>9.576 × 10⁻¹⁷</code> \| <code>5.551 × 10⁻¹⁷</code> \|

Maximum relative error over all moduli and all four <code>U(1)₄</code> sectors: <b><code>2.212 × 10⁻¹⁶</code></b>.

### Table 2 — Jacobi identities and the “even <code>ϑ₃</code> ↔ odd <code>ϑ₁</code>” transition

| Modulus <code>τ</code> | Error <code>ϑ₃⁴ − ϑ₂⁴ − ϑ₄⁴</code> | Error <code>∂_z ϑ₁(0) − π ϑ₂ϑ₃ϑ₄</code> | Error <code>∂_z ϑ₁(0) − 2π η³</code> | Error of the shift <code>ϑ₃ → ϑ₁</code> |
| --- | --- | --- | --- | --- |
| <code>0.3 i</code> | <code>4.612 × 10⁻¹⁶</code> | <code>0.000</code> | <code>4.776 × 10⁻¹⁶</code> | <code>2.657 × 10⁻¹⁶</code> |
| <code>0.5 i</code> | <code>2.256 × 10⁻¹⁶</code> | <code>1.202 × 10⁻¹⁶</code> | <code>1.443 × 10⁻¹⁵</code> | <code>4.827 × 10⁻¹⁶</code> |
| <code>1.0 i</code> | <code>6.375 × 10⁻¹⁶</code> | <code>0.000</code> | <code>3.118 × 10⁻¹⁶</code> | <code>5.393 × 10⁻¹⁷</code> |
| <code>2.0 i</code> | <code>6.563 × 10⁻¹⁶</code> | <code>0.000</code> | <code>5.100 × 10⁻¹⁶</code> | <code>2.149 × 10⁻¹⁶</code> |
| <code>0.25 + 0.3 i</code> | <code>7.276 × 10⁻¹⁶</code> | <code>2.589 × 10⁻¹⁶</code> | <code>2.287 × 10⁻¹⁶</code> | <code>8.046 × 10⁻¹⁷</code> |
| <code>e^{2πi/3}</code> | <code>1.160 × 10⁻¹⁵</code> | <code>1.377 × 10⁻¹⁶</code> | <code>8.712 × 10⁻¹⁶</code> | <code>2.559 × 10⁻¹⁶</code> |

### Check at the point <code>τ = 0.3 i</code> (<code>S: τ ↦ −1/τ = 3.3333 i</code>)

- <code>|q(0.3 i)| = 0.151836</code>, <code>|q(−1 / 0.3 i)| = 8.020 × 10⁻¹⁰</code>
- <code>Θ_{⟨v⟩}(0.3 i) = (ϑ₃(0 | 0.3 i) + ϑ₄(0 | 0.3 i)) / 2 = 1.046108786494</code>
- Error of modular <code>S</code>-duality for the odd <code>ϑ₁(z | 0.3 i)</code>: <b><code>1.271 × 10⁻¹⁶</code></b>
- Error of modular <code>S</code>-duality for the 4-vector of characters <code>χ_a(0.3 i)</code> (<code>U(1)₄</code>): <b><code>1.608 × 10⁻¹⁶</code></b>
- Topological winding number of the phase <code>arg ϑ₁(z | 0.3 i)</code> around the zero <code>z = 0</code>: <b><code>+1.000000000000</code></b> (an exact point vortex zero).

<b>Conclusion of the experiment:</b> the agreement <code>Θ_{⟨v⟩}(τ) = (ϑ₃(0 | τ) + ϑ₄(0 | τ)) / 2</code> is not a coincidence at a single point, but an exact modular identity over the entire upper half-plane <code>Im(τ) > 0</code> (including <code>τ = 0.3 i</code> and the hexagonal torus <code>τ = e^{2πi/3}</code>). When the argument <code>z</code> is shifted to the half-period <code>(1 + τ)/2</code>, the even vacuum function <code>ϑ₃</code> smoothly vanishes and turns into the odd <code>ϑ₁</code> with exact vortex winding <code>+1</code> (panels C and D).

---

## 3. Unverified working hypothesis: connection with Twisted Bilayer Graphene (TBG) and the magic angle

> <b>Status: open question, not verified (this script checks only the Jacobi identities for K3 / </b><b><code>U(1)₄</code></b><b>, not the graphene Hamiltonian).</b>

- In twisted bilayer graphene (TBG) at the magic angle (in the chiral limit of Tarnopolsky–Kruchkov–Vishwanath), the flat-band wave functions on the moiré hexagonal torus (<code>τ = e^{2πi/3}</code>) have the form of ratios of odd Jacobi theta functions <code>ϑ₁(z − z₀ | τ)</code> with simple zeros at the moiré defect points.
- <b>Working hypothesis:</b> the Hofstadter flat bands associated with our K3 lattice (<code>Pre-Root</code>, <code>Bridge C</code>, <code>Bridge D</code>) and the magic-angle flat bands in TBG may be described by a single modular structure via Jacobi theta series (even lattice series for the vacuum characters and the odd <code>ϑ₁(z | τ)</code> for point zeros / flat bands on the torus). Verifying this connection requires a separate clean numerical test of the chiral TBG Hamiltonian and remains an open question.

---

## 4. Full Source Code (<code>k3_bridge_f1_jacobi_theta.py</code>)

```py
"""
Experiment 19 — Bridge F1 (Clean Test — Zero Parameter Fitting):
Explicit Jacobi-identity decomposition of the Pre-Bridge 0 K3 lattice theta series
Theta_{<v>}(tau) (v = P - S - 2F, |v^2| = 4) and all four U(1)_4 character numerators,
verified across modular parameters tau (including tau = 0.3i and hexagonal tau = exp(2*pi*i/3)),
together with Jacobi's abstruse identity, the odd-even derivative lock
d_z theta_1(0 | tau) = pi * theta_2 * theta_3 * theta_4 = 2*pi * eta(tau)^3,
and the half-period even-to-odd transition theta_3 -> theta_1 (point vortex zero).
"""

import cmath
import math
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def theta1(z, tau, N=80):
    q_half = cmath.exp(1j * math.pi * tau)  # q^(1/2) = exp(i*pi*tau)
    q = q_half * q_half
    s = 0j
    for n in range(N):
        term = ((-1) ** n) * (q_half ** ((n + 0.5) ** 2)) * cmath.sin((2 * n + 1) * math.pi * z)
        s += term
    return 2.0 * s


def theta1_dz0(tau, N=80):
    """Exact analytic derivative d/dz theta_1(z | tau) at z = 0."""
    q_half = cmath.exp(1j * math.pi * tau)
    s = 0j
    for n in range(N):
        s += ((-1) ** n) * (2 * n + 1) * (q_half ** ((n + 0.5) ** 2))
    return 2.0 * math.pi * s


def theta2(z, tau, N=80):
    q_half = cmath.exp(1j * math.pi * tau)
    s = 0j
    for n in range(N):
        s += (q_half ** ((n + 0.5) ** 2)) * cmath.cos((2 * n + 1) * math.pi * z)
    return 2.0 * s


def theta3(z, tau, N=80):
    q_half = cmath.exp(1j * math.pi * tau)
    s = 1.0 + 0j
    for n in range(1, N + 1):
        s += 2.0 * (q_half ** (n * n)) * cmath.cos(2 * n * math.pi * z)
    return s


def theta4(z, tau, N=80):
    q_half = cmath.exp(1j * math.pi * tau)
    s = 1.0 + 0j
    for n in range(1, N + 1):
        s += 2.0 * ((-1) ** n) * (q_half ** (n * n)) * cmath.cos(2 * n * math.pi * z)
    return s


def dedekind_eta(tau, N=400):
    q = cmath.exp(2j * math.pi * tau)
    prod = 1.0 + 0j
    for n in range(1, N + 1):
        prod *= (1.0 - q ** n)
    return cmath.exp(1j * math.pi * tau / 12.0) * prod


def lattice_theta_v(tau, N=80):
    """Pre-Bridge 0 lattice theta series Theta_{<v>}(tau) = sum_{n in Z} q^{2 n^2}, |v^2| = 4."""
    q = cmath.exp(2j * math.pi * tau)
    s = 1.0 + 0j
    for n in range(1, N + 1):
        s += 2.0 * (q ** (2 * n * n))
    return s


def u14_theta_a(a, tau, N=80):
    """U(1)_4 character numerator theta_a(tau) = sum_{n in Z} q^{2 (n + a/4)^2} for a = 0,1,2,3."""
    q = cmath.exp(2j * math.pi * tau)
    s = 0j
    for n in range(-N, N + 1):
        exp_val = 2.0 * ((n + a / 4.0) ** 2)
        s += q ** exp_val
    return s


def main():
    os.makedirs("/workspace/galois_k3", exist_ok=True)
    log_lines = []

    def out(msg=""):
        print(msg)
        log_lines.append(msg)

    out("=" * 78)
    out("BRIDGE F1: THETA SERIES FROM JACOBI IDENTITIES — VACUUM CHARACTER DECOMPOSITION")
    out("Zero free parameters; Pre-Bridge 0 lattice <v> (v = P - S - 2F, |v^2| = 4)")
    out("=" * 78)

    test_taus = [
        ("0.3i (high-T KMS)", 0.3j),
        ("0.5i", 0.5j),
        ("1.0i (self-dual)", 1.0j),
        ("2.0i (low-T)", 2.0j),
        ("0.25 + 0.3i (complex)", 0.25 + 0.3j),
        ("exp(2pi i/3) (hexagonal)", cmath.exp(2j * math.pi / 3.0)),
    ]

    out("
[1] Exact Jacobi Decomposition of Theta_{<v>}(tau) and all U(1)_4 numerators:")
    header = (
        f"{'tau':24s} | {'|Theta_<v>|':>11s} | {'err(Theta-avg)':>14s} | "
        f"{'err(th0-Theta)':>14s} | {'err(th2-diff)':>14s} | {'err(th1-th2/2)':>14s}"
    )
    out(header)
    out("-" * len(header))

    max_err_decomp = 0.0
    for label, tau in test_taus:
        th_v = lattice_theta_v(tau)
        t2 = theta2(0.0, tau)
        t3 = theta3(0.0, tau)
        t4 = theta4(0.0, tau)
        t3_4tau = theta3(0.0, 4.0 * tau)

        jacobi_avg = 0.5 * (t3 + t4)
        jacobi_diff = 0.5 * (t3 - t4)

        u0 = u14_theta_a(0, tau)
        u1 = u14_theta_a(1, tau)
        u2 = u14_theta_a(2, tau)
        u3 = u14_theta_a(3, tau)

        e_avg = abs(th_v - jacobi_avg) / max(1.0, abs(th_v))
        e_4tau = abs(th_v - t3_4tau) / max(1.0, abs(th_v))
        e_u0 = abs(u0 - th_v) / max(1.0, abs(th_v))
        e_u2 = abs(u2 - jacobi_diff) / max(1.0, abs(u2))
        e_u1 = max(abs(u1 - 0.5 * t2), abs(u3 - 0.5 * t2)) / max(1.0, abs(u1))
        max_err_decomp = max(max_err_decomp, e_avg, e_4tau, e_u0, e_u2, e_u1)

        out(
            f"{label:24s} | {abs(th_v):11.6f} | {e_avg:14.3e} | "
            f"{e_u0:14.3e} | {e_u2:14.3e} | {e_u1:14.3e}"
        )

    out(f"Max relative error across all moduli & all four U(1)_4 sectors: {max_err_decomp:.3e}")

    out("
[2] Classical Jacobi Identities & Even-to-Odd Lock (theta_2, theta_3, theta_4 <-> theta_1):")
    header2 = (
        f"{'tau':24s} | {'err(th3^4-th2^4-th4^4)':>22s} | "
        f"{'err(th1p - pi*t2t3t4)':>21s} | {'err(th1p - 2pi*eta^3)':>21s} | {'err(half-shift t3->t1)':>22s}"
    )
    out(header2)
    out("-" * len(header2))

    z_probe = 0.17 + 0.09j
    max_err_id = 0.0
    for label, tau in test_taus:
        t2 = theta2(0.0, tau)
        t3 = theta3(0.0, tau)
        t4 = theta4(0.0, tau)
        t1p = theta1_dz0(tau)
        eta = dedekind_eta(tau)

        e_abstruse = abs(t3 ** 4 - t2 ** 4 - t4 ** 4) / max(1.0, abs(t3 ** 4))
        e_prod = abs(t1p - math.pi * t2 * t3 * t4) / max(1.0, abs(t1p))
        e_eta = abs(t1p - 2.0 * math.pi * (eta ** 3)) / max(1.0, abs(t1p))

        # Exact half-period shift converting even theta_3 into odd theta_1:
        # theta_3(z + (1 + tau)/2 | tau) = i * q^(-1/8) * exp(-i*pi*z) * theta_1(z | tau)
        q_m18 = cmath.exp(-1j * math.pi * tau / 4.0)  # q^(-1/8) = exp(-i*pi*tau/4)
        lhs = theta3(z_probe + 0.5 * (1.0 + tau), tau)
        rhs = 1j * q_m18 * cmath.exp(-1j * math.pi * z_probe) * theta1(z_probe, tau)
        e_shift = abs(lhs - rhs) / max(1.0, abs(lhs))

        max_err_id = max(max_err_id, e_abstruse, e_prod, e_eta, e_shift)
        out(
            f"{label:24s} | {e_abstruse:22.3e} | "
            f"{e_prod:21.3e} | {e_eta:21.3e} | {e_shift:22.3e}"
        )

    out(f"Max relative error across all Jacobi identities & even->odd shift: {max_err_id:.3e}")

    out("
[3] High-T Modular S-Duality Check at tau = 0.3i (S: tau -> -1/tau = 3.3333i):")
    tau0 = 0.3j
    tau_s = -1.0 / tau0
    lhs_s1 = theta1(z_probe / tau0, tau_s)
    rhs_s1 = -1j * cmath.sqrt(-1j * tau0) * cmath.exp(1j * math.pi * (z_probe ** 2) / tau0) * theta1(z_probe, tau0)
    err_s1 = abs(lhs_s1 - rhs_s1) / abs(lhs_s1)

    chi_tau0 = np.array([u14_theta_a(a, tau0) / dedekind_eta(tau0) for a in range(4)])
    chi_taus = np.array([u14_theta_a(a, tau_s) / dedekind_eta(tau_s) for a in range(4)])
    S_u14 = np.array([[0.5 * cmath.exp(-2j * math.pi * a * b / 4.0) for b in range(4)] for a in range(4)])
    err_s_chi = np.linalg.norm(chi_tau0 - S_u14 @ chi_taus) / np.linalg.norm(chi_tau0)

    r = 0.05
    phis = np.linspace(0.0, 2.0 * math.pi, 400, endpoint=False)
    vals = np.array([theta1(r * cmath.exp(1j * ph), tau0) for ph in phis])
    dphase = np.angle(vals[1:] / vals[:-1])
    dphase = np.append(dphase, np.angle(vals[0] / vals[-1]))
    winding_03i = float(np.sum(dphase) / (2.0 * math.pi))

    out(f"  |q(0.3i)| = {abs(cmath.exp(2j*math.pi*tau0)):.6f}, |q(-1/0.3i)| = {abs(cmath.exp(2j*math.pi*tau_s)):.3e}")
    out(f"  Theta_<v>(0.3i) = {lattice_theta_v(tau0).real:.12f}")
    out(f"  (theta_3(0|0.3i) + theta_4(0|0.3i))/2 = {(0.5*(theta3(0, tau0)+theta4(0, tau0))).real:.12f}")
    out(f"  S-duality error on odd theta_1(z | 0.3i): {err_s1:.3e}")
    out(f"  S-duality error on U(1)_4 character vector chi_a(0.3i): {err_s_chi:.3e}")
    out(f"  Topological phase winding of theta_1(z | 0.3i) around z = 0: {winding_03i:+.12f} (exact +1)")

    fig, axes = plt.subplots(2, 2, figsize=(13.5, 9.6), dpi=160)

    ys = np.linspace(0.18, 2.2, 160)
# ... Full verbatim script in this folder: k3_bridge_f1_theta_jacobi.py
```
