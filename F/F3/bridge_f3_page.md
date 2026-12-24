**Status:** Completed — Algebraic Part Executed (Zero Free Parameters; `k3_bridge_f3_shimura_b24.py`); Physical 2D-Material Transition to 24 Layers Explicitly Left as Unverified Hypothesis.  
**Format:** Clean Unicode math, no LaTeX.  
**Parent / Reference:** [Bridge F: KMS States as Generators of Non-Abelian Statistics and Theta Series](https://app.notion.com/p/43e90e851bce815f814ef88d8248021e) · [Bridge F2: Odd Sector Theta 2 and Theta 1 — Boundary and Defect Behaviour (Unit Defect)](https://app.notion.com/p/43f90e851bce815abd8fc84bfee50506) · [Shimura Varieties, Braid Groups, and KMS States — Working Hypothesis](https://app.notion.com/p/43e90e851bce817aa6cbd574589de098) · [Pre-Bridge 0: FQH Modular SL(2, Z) Representation and K3 Monodromy](https://app.notion.com/p/43e90e851bce81babc54d77c13df4768)

---

## 1. Clarification of terminology: Shimura varieties

The “Shamuro / Shamura varieties” mentioned in conversation are **Shimura varieties**, as fixed on our base page [Shimura Varieties, Braid Groups, and KMS States — Working Hypothesis](https://app.notion.com/p/43e90e851bce817aa6cbd574589de098):

- The moduli space of lattice-polarized K3 surfaces is an orthogonal Shimura variety `Sh(SO(2, n))` (and, via the Kuga–Satake construction, a spinor Shimura variety into which the Galois representation on `H²_ét(K3)` embeds).
- According to Connes–Marcolli, the Bost–Connes quantum statistical system is generalized on Shimura varieties: **KMS states** are governed by zeta and `L`-functions (`β_c = 1` for `H⁰`, `β_c = 2` of order `ρ(ℚ) = 3` for `H²_alg`, `β_c = 3` for `H⁴`), and the Galois group `Gal(ℚ̄/ℚ)` acts on the low-temperature KMS states.
- For our elliptic K3 `y² = x³ + (t⁸ − 1)x + t¹²`, the discriminant `D(t) = 31 t²⁴ − 12 t¹⁶ + 12 t⁸ − 4` defines **24 singular fibers of type `I₁`** with 24 parabolic monodromy matrices in `SL(2, ℤ)` (alternating `U = [[1, 0], [1, 1]]` and `T⁻¹ = [[1, −1], [0, 1]]`), the global identity `(U T⁻¹)¹² = I`, and the action of the braid group `B₂₄` via Hurwitz moves.

---

## 2. Thesis of `Bridge F3` and the honest boundary

1. **Algebraic-modular part (verified numerically below, zero free parameters):** the derivative of the odd Jacobi defect `∂_z ϑ₁(0 | τ) = 2π η(τ)³` defines the Dedekind eta function `η(τ)` in the denominator of the KMS character vector `χ_a(τ) = θ_a(τ) / η(τ)` (`a = 0, 1, 2, 3`, `U(1)₄`), and its 8th power is the **modular discriminant of weight 12**: `Δ(τ) = η(τ)²⁴ = (∂_z ϑ₁(0 | τ) / (2π))⁸`. It is precisely the 24 parabolic twists `(U T⁻¹)¹²` that remove the framing anomaly `−I₄` at 12 layers (`dP₉`) back to `+I₄` on the full K3 and preserve the action of the braid group `B₂₄` (Hurwitz moves and Artin relations) on the live KMS vector `χ(τ)`.
2. **Honest boundary (NOT proven):** the physical transition from the unit defect (`unit defect`, vortex `+1` on a single layer) in the 2D twisted bilayer at `θ₁ = 1.06326°` to the 24 singular fibers of a real material **explicitly remains an unverified working hypothesis** — the `Bridge F3` test checks exclusively the exact algebraic-modular construction.

---

## 3. Verified Numerical Results — Algebraic Part (Zero Free Parameters)

![](bridge_f3_shimura_b24.png)

### A. The defect chain `ϑ₁ → η³ → Δ = η²⁴` and the live modularity of the KMS vector `χ(τ)` at all 6 points of `Bridge F1/F2`

| Modulus `τ` | Rel. error `∂_z ϑ₁(0) = 2π η³` | Rel. error `Δ = η²⁴ = (∂_z ϑ₁(0)/(2π))⁸` | Rel. error `χ(τ + 1) = T_framed χ(τ)` | Rel. error `χ(−1/τ) = S χ(τ)` |
| --- | --- | --- | --- | --- |
| `0.3i` | `6.368 × 10⁻¹⁶` | `7.328 × 10⁻¹⁵` | `3.604 × 10⁻¹⁶` | `2.933 × 10⁻¹⁶` |
| `0.5i` | `1.443 × 10⁻¹⁵` | `1.117 × 10⁻¹⁴` | `3.513 × 10⁻¹⁶` | `4.826 × 10⁻¹⁶` |
| `1.0i` | `3.118 × 10⁻¹⁶` | `2.551 × 10⁻¹⁵` | `3.201 × 10⁻¹⁶` | `1.132 × 10⁻¹⁶` |
| `2.0i` | `5.100 × 10⁻¹⁶` | `3.279 × 10⁻¹⁵` | `1.951 × 10⁻¹⁶` | `4.488 × 10⁻¹⁶` |
| `0.25 + 0.3i` | `4.852 × 10⁻¹⁶` | `3.044 × 10⁻¹⁵` | `5.130 × 10⁻¹⁶` | `1.765 × 10⁻¹⁶` |
| `e^{2πi/3}` (hexagonal torus) | `8.712 × 10⁻¹⁶` | `7.234 × 10⁻¹⁵` | `3.096 × 10⁻¹⁶` | `2.310 × 10⁻¹⁶` |

- **Maximum errors over all 6 points:** `∂_z ϑ₁(0) = 2π η³`: **`1.443 × 10⁻¹⁵`**, `Δ = η²⁴`: **`1.117 × 10⁻¹⁴`**, `T_framed` on the live `χ(τ)`: **`5.130 × 10⁻¹⁶`**, `S` on the live `χ(τ)`: **`4.826 × 10⁻¹⁶`**.

### B. Framing anomaly before and after the 24 parabolic twists (`6`, `12`, and `24` layers)

- **In the bare `U(1)₄` representation (before the framing phase `η⁻¹`, only `θ_a`):**
  - **6 layers (`k = 3`):** `(U T⁻¹)³ = −i C` (`C = S²`), error `1.175 × 10⁻¹⁵`.
  - **12 layers (`k = 6`, half of K3 / `dP₉`):** `(U T⁻¹)⁶ = −I₄`, error `2.610 × 10⁻¹⁵` (on the live `χ(τ)` over all 6 points: max. error `1.224 × 10⁻¹⁵`) — **the framing anomaly equals `−1`**.
  - **24 layers (`k = 12`, full K3):** `(U T⁻¹)¹² = +I₄`, error `5.219 × 10⁻¹⁵` (on the live `χ(τ)` over all 6 points: max. error `2.336 × 10⁻¹⁵`) — **the anomaly is completely removed, return to `+1`**.
- **In the full KMS representation (`χ_a = θ_a / η`, factor `e^{−2πi/24}` in `T_framed` for `c = 1`):**
  - Each pair `(U T⁻¹)` carries a scalar framing phase `e^{+2πi · 2/24} = e^{+iπ/6}`: on 12 layers it gives `e^{+iπ} = −1` (compensating `−I₄` to `+I₄`, error `6.169 × 10⁻¹⁵`), and on 24 layers it gives the full phase `e^{+2πi} = +1` (preserving `+I₄`, error `1.232 × 10⁻¹⁴`).

### C. Check of the action of the braid group `B₂₄` (Hurwitz moves and Artin relations)

- **Preservation of the global product `M₁ … M₂₄ = +I₄` for all 23 generators `σ₁, …, σ₂₃ ∈ B₂₄`:** `5.864 × 10⁻¹⁵` (bare `U(1)₄`) / `1.243 × 10⁻¹⁴` (full KMS `c = 1`).
- **After a word of 200 Hurwitz moves in `B₂₄`:** matrix error `1.003 × 10⁻¹⁴` (bare) / `1.465 × 10⁻¹⁴` (full); on the live KMS vector `χ(τ)` over all 6 points: **`4.625 × 10⁻¹⁵`**.
- **Artin braid relations `σ_i σ_{i+1} σ_i = σ_{i+1} σ_i σ_{i+1}` (all 22 adjacent pairs):** `8.629 × 10⁻¹⁶` (bare) / `8.328 × 10⁻¹⁶` (full).
- **Far commutativity `σ_i σ_j = σ_j σ_i` (`|i − j| ≥ 2`, all 231 pairs):** **`0.000`** (exact).

> **Honest summary:** the entire algebraic chain `ϑ₁ → η³ → Δ = η²⁴ → (U T⁻¹)¹² = +I₄` and the action of the braid group `B₂₄` on the live KMS vector `χ(τ)` hold to `10⁻¹⁴–10⁻¹⁶` without free parameters at all 6 points. The physical mechanism realizing 24 layers in a 2D twisted material at `1.06326°` remains an **unverified hypothesis**.

---

## 4. Full Source Code (`k3_bridge_f3_shimura_b24.py`, exact executed code)

```py
"""
Experiment 22 — Bridge F3 (Clean Algebraic Test — Zero Free Parameters):
KMS Modular Lift on the Elliptic K3 / Shimura Variety:
From the Odd-Sector Jacobi Defect vartheta_1 (Bridge F1/F2 & Bridge G1 at theta_1 = 1.06326 deg)
to the 24 Parabolic SL(2, Z) Monodromy Matrices and Hurwitz B_24 Action on the KMS Character Vector.

Zero-parameter numerical checks across all six Bridge F1/F2 moduli
(0.3i, 0.5i, 1.0i, 2.0i, 0.25 + 0.3i, and hexagonal tau = exp(2*pi*i/3)):
  1) Exact analytic chain from the odd-sector defect derivative:
       d_z vartheta_1(0 | tau) = 2*pi * eta(tau)^3
       Delta(tau) = eta(tau)^24 = (d_z vartheta_1(0 | tau) / (2*pi))^8
  2) Exact live U(1)_4 KMS character vector chi_a(tau) = theta_a(tau) / eta(tau) (a = 0,1,2,3),
     with eta(tau) reconstructed from d_z vartheta_1(0 | tau):
       chi(tau + 1) = T_framed * chi(tau),   chi(-1/tau) = S * chi(tau)
     verifying the c = 1 framing factor exp(-2*pi*i/24) directly on the live KMS characters.
  3) 24 parabolic SL(2, Z) monodromy matrices of the elliptic K3 y^2 = x^3 + (t^8 - 1)x + t^12
     (alternating U = S^{-1} T^{-1} S and T^{-1}):
       - Compare framing phase / anomaly at 6 fibers (k=3), 12 fibers (k=6, dP_9), and 24 fibers (k=12, K3)
         both in bare U(1)_4 (where (U T^{-1})^6 = -I_4 and (U T^{-1})^12 = +I_4) and in framed U(1)_4
         (showing the exact c = 1 framing factor exp(+2*pi*i/12)^k = (-1) at k=6 and (+1) at k=12).
  4) B_24 Hurwitz braid group action on the 24-tuple (M_1, ..., M_24) acting on chi(tau):
       - Global product invariance under all 23 generators sigma_1, ..., sigma_23 and a 200-move braid word.
       - Artin braid relations sigma_i sigma_{i+1} sigma_i = sigma_{i+1} sigma_i sigma_{i+1}
         and far commutativity sigma_i sigma_j = sigma_j sigma_i (|i - j| >= 2).
"""

import cmath
import math
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

TAU_HEX = cmath.exp(2j * math.pi / 3.0)
ALPHA_MAGIC_G1 = 0.58566356   # verified Bridge G1 magic coupling (theta_1 = 1.06326 deg)
MODULI_F1_F2 = [
    ("0.3i", 0.3j),
    ("0.5i", 0.5j),
    ("1.0i", 1.0j),
    ("2.0i", 2.0j),
    ("0.25+0.3i", 0.25 + 0.3j),
    ("exp(2pi*i/3)", TAU_HEX),
]

def vartheta1_prime0(tau, N=80):
    s = 0j
    for n in range(N):
        m = n + 0.5
        s += ((-1) ** n) * (2 * n + 1) * cmath.exp(1j * math.pi * m * m * tau)
    return 2.0 * math.pi * s

def dedekind_eta(tau, N=300):
    q = cmath.exp(2j * math.pi * tau)
    prod = 1.0 + 0j
    for n in range(1, N + 1):
        prod *= (1.0 - q ** n)
    return cmath.exp(1j * math.pi * tau / 12.0) * prod

def lattice_theta_a(a, tau, N=100):
    return sum(cmath.exp(2j * math.pi * tau * (((4 * n + a) ** 2) / 8.0)) for n in range(-N, N + 1))

def kms_chi_vector(tau):
    """Exact 4-component U(1)_4 KMS character vector chi_a(tau) = theta_a(tau) / eta(tau)."""
    eta = dedekind_eta(tau)
    return np.array([lattice_theta_a(a, tau) / eta for a in range(4)], dtype=np.complex128)

def u1_level4_modular_generators():
    """Exact 4x4 unitary S, T_bare, and T_framed = exp(-2*pi*i/24) * T_bare for U(1)_4 (c = 1)."""
    m, c = 4, 1.0
    S = np.array(
        [[(1.0 / math.sqrt(m)) * cmath.exp(-2j * math.pi * a * b / m) for b in range(m)] for a in range(m)],
        dtype=np.complex128,
    )
    T_bare = np.diag([cmath.exp(2j * math.pi * (a * a / (2.0 * m))) for a in range(m)])
    T_framed = np.diag([cmath.exp(2j * math.pi * (a * a / (2.0 * m) - c / 24.0)) for a in range(m)])
    return S, T_bare, T_framed

def product_mats(mats):
    res = np.eye(mats[0].shape[0], dtype=np.complex128)
    for M in mats:
        res = res @ M
    return res

def hurwitz_move(mats, idx):
    """Apply B_24 Hurwitz generator sigma_{idx+1} (0-indexed): (M_i, M_{i+1}) -> (M_i M_{i+1} M_i^{-1}, M_i)."""
    out = [M.copy() for M in mats]
    Mi, Mj = out[idx], out[idx + 1]
    out[idx] = Mi @ Mj @ np.linalg.inv(Mi)
    out[idx + 1] = Mi
    return out

def tuple_max_diff(t1, t2):
    return max(float(np.linalg.norm(a - b)) for a, b in zip(t1, t2))

def main():
    os.makedirs("/workspace/galois_k3", exist_ok=True)
    log_lines = []

    def out(msg=""):
        print(msg)
        log_lines.append(msg)

    out("=" * 88)
    out("BRIDGE F3: KMS MODULAR LIFT ON SHIMURA VARIETIES & K3 -> 24 PARABOLIC MATRICES & B_24")
    out("Clean Algebraic Test — Zero Free Parameters (6 Bridge F1/F2 moduli)")
    out("=" * 88)

    S, T_bare, T_framed = u1_level4_modular_generators()
    S_inv = np.linalg.inv(S)

    # Parabolic K3 generators in U(1)_4 (bare and framed)
    Tinv_bare = np.linalg.inv(T_bare)
    U_bare = S_inv @ Tinv_bare @ S
    pair_bare = U_bare @ Tinv_bare

    Tinv_fr = np.linalg.inv(T_framed)
    U_fr = S_inv @ Tinv_fr @ S
    pair_fr = U_fr @ Tinv_fr

    I4 = np.eye(4, dtype=np.complex128)

    # [1] Odd-sector defect -> eta^3 -> Delta = eta^24 & live KMS character modular check
    out("\n[1] Odd-Sector Defect Chain (d_z v1 -> eta^3 -> Delta = eta^24) & Live KMS Modularity:")
    out(f"  {'tau':14s} | {'err(dv1=2pi*eta^3)':18s} | {'err(Delta=eta^24)':17s} | {'err(T on chi)':13s} | {'err(S on chi)':13s}")

    err_dv1_list, err_delta_list, err_T_list, err_S_list = [], [], [], []
    err_24_bare_list, err_12_bare_list, err_b24_chi_list = [], [], []

    P6_bare = np.linalg.matrix_power(pair_bare, 3)    # 6 fibers
    P12_bare = np.linalg.matrix_power(pair_bare, 6)   # 12 fibers (dP_9)
    P24_bare = np.linalg.matrix_power(pair_bare, 12)  # 24 fibers (K3)

    P6_fr = np.linalg.matrix_power(pair_fr, 3)
    P12_fr = np.linalg.matrix_power(pair_fr, 6)
    P24_fr = np.linalg.matrix_power(pair_fr, 12)

    # Build 24-tuple of parabolic matrices (bare & framed)
    tuple24_bare = [U_bare if i % 2 == 0 else Tinv_bare for i in range(24)]
    tuple24_fr = [U_fr if i % 2 == 0 else Tinv_fr for i in range(24)]

    # Deterministic 200-step B_24 Hurwitz braid word
    braided_bare = [M.copy() for M in tuple24_bare]
    braided_fr = [M.copy() for M in tuple24_fr]
    for step in range(200):
        idx = (step * 7 + 3) % 23
        braided_bare = hurwitz_move(braided_bare, idx)
        braided_fr = hurwitz_move(braided_fr, idx)
    G_braided_bare = product_mats(braided_bare)
    G_braided_fr = product_mats(braided_fr)

    for label, tau in MODULI_F1_F2:
        dv1 = vartheta1_prime0(tau)
        eta = dedekind_eta(tau)
        e_dv1 = abs(dv1 - 2.0 * math.pi * (eta ** 3)) / abs(2.0 * math.pi * (eta ** 3))

        delta_eta = eta ** 24
        delta_v1 = (dv1 / (2.0 * math.pi)) ** 8
        e_delta = abs(delta_eta - delta_v1) / abs(delta_eta)

        chi = kms_chi_vector(tau)
        chi_T = kms_chi_vector(tau + 1.0)
        chi_S = kms_chi_vector(-1.0 / tau)
        e_T = float(np.linalg.norm(chi_T - T_framed @ chi) / np.linalg.norm(chi_T))
        e_S = float(np.linalg.norm(chi_S - S @ chi) / np.linalg.norm(chi_S))

        e_12_bare = float(np.linalg.norm(P12_bare @ chi - (-chi)) / np.linalg.norm(chi))
        e_24_bare = float(np.linalg.norm(P24_bare @ chi - (+chi)) / np.linalg.norm(chi))
        e_b24_chi = float(np.linalg.norm(G_braided_bare @ chi - (+chi)) / np.linalg.norm(chi))

        err_dv1_list.append(e_dv1)
        err_delta_list.append(e_delta)
        err_T_list.append(e_T)
        err_S_list.append(e_S)
        err_12_bare_list.append(e_12_bare)
        err_24_bare_list.append(e_24_bare)
        err_b24_chi_list.append(e_b24_chi)

        out(f"  {label:14s} | {e_dv1:18.3e} | {e_delta:17.3e} | {e_T:13.3e} | {e_S:13.3e}")

    out(f"  MAX ERRORS -> dv1=2pi*eta^3: {max(err_dv1_list):.3e}, Delta=eta^24: {max(err_delta_list):.3e}, T_framed: {max(err_T_list):.3e}, S: {max(err_S_list):.3e}")

    # [2] Framing anomaly at 6, 12, and 24 parabolic twists
    out("\n[2] Parabolic Monodromy & Framing Anomaly (6, 12, and 24 Fibers):")
    out(f"  Bare U(1)_4 (theta_a only, before eta^{{-1}} framing):")
    out(f"    6 fibers  ||(U T^-1)^3 - (-i C)||_F = {np.linalg.norm(P6_bare - (-1j * (S @ S))):.3e}  (C = S^2)")
    out(f"    12 fibers ||(U T^-1)^6 - (-I_4)||_F = {np.linalg.norm(P12_bare - (-I4)):.3e}  [dP_9 half-K3: framing anomaly = -1]")
    out(f"    24 fibers ||(U T^-1)^12 - (+I_4)||_F = {np.linalg.norm(P24_bare - (+I4)):.3e}  [full K3: anomaly cancelled -> +1]")
    out(f"  Framed U(1)_4 (full KMS character chi_a = theta_a / eta, with c = 1 factor exp(-2*pi*i/24) in T):")
    out(f"    Scalar framing phase per pair (U T^-1): exp(+2*pi*i * 2/24) = exp(+i*pi/6)")
    out(f"    At 12 fibers (k=6):  framing phase = exp(+i*pi) = -1 -> cancels -I_4 to +I_4: ||P12_fr - I_4|| = {np.linalg.norm(P12_fr - I4):.3e}")
    out(f"    At 24 fibers (k=12): framing phase = exp(+2*pi*i) = +1 -> preserves +I_4:     ||P24_fr - I_4|| = {np.linalg.norm(P24_fr - I4):.3e}")
    out(f"  Action on live KMS vector chi(tau) across all 6 moduli:")
    out(f"    max ||P12_bare chi - (-chi)|| / ||chi|| = {max(err_12_bare_list):.3e}")
    out(f"    max ||P24_bare chi - (+chi)|| / ||chi|| = {max(err_24_bare_list):.3e}")
    out(f"    max ||G_braided_bare chi - (+chi)|| / ||chi|| = {max(err_b24_chi_list):.3e}")

    # [3] B_24 Hurwitz Braid Group Verification
    out("\n[3] B_24 Hurwitz Braid Group Action & Artin Relations on 24 Parabolic Matrices:")
    max_gen_inv_bare = 0.0
    max_gen_inv_fr = 0.0
    for j in range(23):
        t_b = hurwitz_move(tuple24_bare, j)
        t_f = hurwitz_move(tuple24_fr, j)
        max_gen_inv_bare = max(max_gen_inv_bare, float(np.linalg.norm(product_mats(t_b) - I4)))
        max_gen_inv_fr = max(max_gen_inv_fr, float(np.linalg.norm(product_mats(t_f) - I4)))

    max_artin_bare = 0.0
    max_artin_fr = 0.0
    for j in range(22):
        lhs_b = hurwitz_move(hurwitz_move(hurwitz_move(tuple24_bare, j), j + 1), j)
        rhs_b = hurwitz_move(hurwitz_move(hurwitz_move(tuple24_bare, j + 1), j), j + 1)
        max_artin_bare = max(max_artin_bare, tuple_max_diff(lhs_b, rhs_b))

        lhs_f = hurwitz_move(hurwitz_move(hurwitz_move(tuple24_fr, j), j + 1), j)
        rhs_f = hurwitz_move(hurwitz_move(hurwitz_move(tuple24_fr, j + 1), j), j + 1)
        max_artin_fr = max(max_artin_fr, tuple_max_diff(lhs_f, rhs_f))

    max_far_comm = 0.0
    for i in range(23):
        for j in range(i + 2, 23):
            lhs = hurwitz_move(hurwitz_move(tuple24_bare, i), j)
            rhs = hurwitz_move(hurwitz_move(tuple24_bare, j), i)
            max_far_comm = max(max_far_comm, tuple_max_diff(lhs, rhs))

    out(f"  Global product invariance across all 23 generators sigma_1..sigma_23 (bare):   {max_gen_inv_bare:.3e}")
    out(f"  Global product invariance across all 23 generators sigma_1..sigma_23 (framed): {max_gen_inv_fr:.3e}")
    out(f"  Global product after 200-step B_24 Hurwitz word (bare):                        {np.linalg.norm(G_braided_bare - I4):.3e}")
    out(f"  Global product after 200-step B_24 Hurwitz word (framed):                      {np.linalg.norm(G_braided_fr - I4):.3e}")
    out(f"  Artin braid relation sigma_i sigma_{{i+1}} sigma_i = sigma_{{i+1}} sigma_i sigma_{{i+1}}:")
    out(f"    max error over all 22 adjacent pairs (bare / framed): {max_artin_bare:.3e} / {max_artin_fr:.3e}")
    out(f"  Far commutativity sigma_i sigma_j = sigma_j sigma_i (|i-j|>=2, 231 pairs):     {max_far_comm:.3e}")

    # [4] 24-fiber trajectory of ||(U T^-1)^k - I_4|| for k = 1..12 (2..24 fibers)
    ks = list(range(1, 13))
    fibers = [2 * k for k in ks]
    dist_bare_I = [float(np.linalg.norm(np.linalg.matrix_power(pair_bare, k) - I4)) for k in ks]
    dist_bare_mI = [float(np.linalg.norm(np.linalg.matrix_power(pair_bare, k) + I4)) for k in ks]
    dist_fr_I = [float(np.linalg.norm(np.linalg.matrix_power(pair_fr, k) - I4)) for k in ks]

    # Save log
    log_path = "/workspace/galois_k3/bridge_f3_shimura_b24_run.txt"
    with open(log_path, "w") as f:
        f.write("\n".join(log_lines) + "\n")

    # 4-panel figure
    fig, axes = plt.subplots(2, 2, figsize=(13, 9.5))
    fig.suptitle(
        "Bridge F3 (Zero Free Parameters): KMS Lift via vartheta_1 -> eta^3 -> Delta = eta^24 to 24 Parabolic Matrices & B_24",
        fontsize=12.5,
        fontweight="bold",
    )

    # Panel 1: Relative errors across the 6 Bridge F1/F2 moduli
    ax = axes[0, 0]
    x = np.arange(len(MODULI_F1_F2))
    labels = [m[0] for m in MODULI_F1_F2]
    w = 0.2
    ax.bar(x - 1.5 * w, [max(v, 1e-17) for v in err_dv1_list], width=w, label="d_z v1 = 2pi eta^3")
    ax.bar(x - 0.5 * w, [max(v, 1e-17) for v in err_delta_list], width=w, label="Delta = eta^24 = (dv1/2pi)^8")
    ax.bar(x + 0.5 * w, [max(v, 1e-17) for v in err_T_list], width=w, label="T_framed on chi(tau)")
    ax.bar(x + 1.5 * w, [max(v, 1e-17) for v in err_S_list], width=w, label="S on chi(tau)")
    ax.set_yscale("log")
    ax.set_ylim(1e-17, 1e-10)
    ax.set_xticks(x)
    ax.set_xticklabels(labels, rotation=20, ha="right", fontsize=8.5)
    ax.set_ylabel("Relative error (log scale)")
    ax.set_title("1. Odd-Sector Defect & KMS Modularity (6 Moduli)")
    ax.legend(fontsize=7.5, loc="upper left")
    ax.grid(True, which="both", alpha=0.3)

    # Panel 2: Framing anomaly vs number of parabolic I_1 fibers (2 to 24)
    ax = axes[0, 1]
    ax.plot(fibers, dist_bare_I, "o-", linewidth=2, label="Bare U(1)_4: ||(U T^-1)^k - I_4||")
    ax.plot(fibers, dist_bare_mI, "s--", linewidth=1.8, label="Bare U(1)_4: ||(U T^-1)^k + I_4||")
    ax.plot(fibers, dist_fr_I, "^:", linewidth=2, label="Framed KMS (c=1): ||(U T^-1)^k - I_4||")
    ax.axvline(12, color="crimson", linestyle="--", alpha=0.6, label="12 fibers (dP_9: bare = -I_4)")
    ax.axvline(24, color="forestgreen", linestyle="--", alpha=0.7, label="24 fibers (full K3: +I_4)")
    ax.set_xlabel("Number of parabolic I_1 fibers (2k)")
    ax.set_ylabel("Frobenius norm distance")
    ax.set_title("2. Framing Anomaly: 12 Fibers (-I_4) vs 24 Fibers (+I_4)")
    ax.legend(fontsize=7.5, loc="upper right")
    ax.grid(True, alpha=0.3)

    # Panel 3: Live KMS vector chi(tau) invariance under 24 fibers & 200-step B_24 Hurwitz word
    ax = axes[1, 0]
    ax.bar(x - w, [max(v, 1e-17) for v in err_12_bare_list], width=w, label="||P_12 chi - (-chi)|| / ||chi||")
    ax.bar(x, [max(v, 1e-17) for v in err_24_bare_list], width=w, label="||P_24 chi - (+chi)|| / ||chi||")
    ax.bar(x + w, [max(v, 1e-17) for v in err_b24_chi_list], width=w, label="||G_B24(200) chi - (+chi)|| / ||chi||")
    ax.set_yscale("log")
    ax.set_ylim(1e-17, 1e-11)
    ax.set_xticks(x)
    ax.set_xticklabels(labels, rotation=20, ha="right", fontsize=8.5)
    ax.set_ylabel("Relative error on chi(tau)")
    ax.set_title("3. 24-Fiber & B_24 Action on Live KMS Vector chi(tau)")
    ax.legend(fontsize=7.5, loc="upper left")
    ax.grid(True, which="both", alpha=0.3)

    # Panel 4: B_24 Artin braid relations & Hurwitz invariants summary
    ax = axes[1, 1]
    checks = [
        "sigma_1..23\n(bare)",
        "sigma_1..23\n(framed)",
        "200-move\n(bare)",
        "200-move\n(framed)",
        "Artin rel.\n(22 pairs)",
        "Far comm.\n(231 pairs)",
    ]
    vals = [
        max(max_gen_inv_bare, 1e-17),
        max(max_gen_inv_fr, 1e-17),
        max(float(np.linalg.norm(G_braided_bare - I4)), 1e-17),
        max(float(np.linalg.norm(G_braided_fr - I4)), 1e-17),
        max(max_artin_bare, 1e-17),
        max(max_far_comm, 1e-17),
    ]
    ax.bar(checks, vals, color=["#2b6cb0", "#3182ce", "#2f855a", "#38a169", "#805ad5", "#d69e2e"])
    ax.set_yscale("log")
    ax.set_ylim(1e-17, 1e-11)
    ax.set_ylabel("Max matrix error (Frobenius)")
    ax.set_title("4. B_24 Hurwitz Invariance & Artin Braid Relations")
    ax.grid(True, which="both", alpha=0.3)

    plt.tight_layout(rect=[0, 0, 1, 0.95])
    png_path = "/workspace/galois_k3/bridge_f3_shimura_b24.png"
    plt.savefig(png_path, dpi=150)
    plt.close()
    out(f"\nSaved log -> {log_path}")
    out(f"Saved plot -> {png_path}")

if __name__ == "__main__":
    main()
```

---

## 5. Related Pages (Full Bridge Spine)

- [Bridge F: KMS States as Generators of Non-Abelian Statistics and Theta Series](https://app.notion.com/p/43e90e851bce815f814ef88d8248021e)
- [Bridge F1: Theta Series from Jacobi Identities — Vacuum Character Decomposition](https://app.notion.com/p/43e90e851bce81f686ead2232cd6dc60)
- [Bridge F2: Odd Sector Theta 2 and Theta 1 — Boundary and Defect Behaviour (Unit Defect)](https://app.notion.com/p/43f90e851bce815abd8fc84bfee50506)
- [Shimura Varieties, Braid Groups, and KMS States — Working Hypothesis](https://app.notion.com/p/43e90e851bce817aa6cbd574589de098)
- [Bridge G: Twisted Bilayer Hexagonal Lattices and KMS Theta Structure](https://app.notion.com/p/43e90e851bce817a8137ce1bedfde2c4)
- [Bridge G1: Twisted Bilayer Hexagonal Lattice — Flat Zone and Theta One Vortex](https://app.notion.com/p/43e90e851bce814b9770cb48856aa7fa)
- [Bridge G1 Analysis: Theta One in 2D Bulk vs Theta Three on 1D Edge — Path to B24](https://app.notion.com/p/43e90e851bce81c88c70feb31daee014)
- [Reference: Jacobi Identities and Theta Functions](https://app.notion.com/p/43e90e851bce818d8e62f5655c0d639f)
- [Bridge E: Majorana Zero Modes from Chern Edge States via Particle-Hole Symmetry](https://app.notion.com/p/43e90e851bce8130adbbd6bb69a52568)
- [Bridge E3 (E1 + E2): Majorana Braiding — Non-Abelian Sign from Mode Exchange](https://app.notion.com/p/43e90e851bce815fb871f4e119e20c17)
- [Bridge E3 Analysis: Non-Abelian Statistics and Ivanov Matrix from Majorana Braiding](https://app.notion.com/p/43e90e851bce8149b5e7db11f4168396)
- [Bridge D: Bulk-Edge Correspondence — SL(2, Z) Duality Meets Hofstadter Bulk Zones](https://app.notion.com/p/43e90e851bce81b7b8d8f4eb5ad37d90)
- [Bridge C: KMS Poles vs. Hofstadter Flat Bands — Spectral Boundary](https://app.notion.com/p/43e90e851bce8123ab26d9068d6771c7)
- [Bridge B: V_odd Galois Motive and Automorphic Form](https://app.notion.com/p/43e90e851bce81bab421d26722dd1cf2)
- [Bridge A: Borcherds Products and Kudla-Millson Theta on K3](https://app.notion.com/p/43e90e851bce817384b5dd93f5bb6b1b)
- [Pre-Bridge 0: FQH Modular SL(2, Z) Representation and K3 Monodromy](https://app.notion.com/p/43e90e851bce81babc54d77c13df4768)
- [Root for Bridges: Flat Bands and Fractional Hall States via KMS](https://app.notion.com/p/43e90e851bce81968e14f4faae634187)
- [Pre-Root: Hofstadter Butterfly, Chern Flat Bands, and KMS Comparison](https://app.notion.com/p/43e90e851bce81a28fc8f0f0db1de201)
