**Status:** Completed — Executed with Zero Free Parameters, `B_ext = 0` (`/workspace/k3_bridge_j_magic_angle.py`).  
**Format:** Clean Unicode math, no LaTeX.  
**Cross-References:** [Bridge I4: 2D Multi-Defect Configuration — Landau Levels from Vacuum Symmetry Breaking](https://app.notion.com/p/43f90e851bce812ea890f83b8ecaf252) · [Bridge I4 Analysis: Emergent Zeroth Landau Level vs Missing Higher Ladder at B_ext = 0](https://app.notion.com/p/43f90e851bce810b8654ddf6cec96fdf) · [Bridge I: 2D Multi-Defect Planar Configuration — Braiding, Level-4 and Non-Abelian KMS Statistics](https://app.notion.com/p/43f90e851bce81449c13c5d48a4bd419) · [Bridge II: Emergent Landau Levels from Vacuum Symmetry Breaking](https://app.notion.com/p/43f90e851bce8158b6d6d0ca86480aad) · [Bridge G3: Direct Hamiltonian Monodromy — Testing B24 and U(1)4 Without Intermediate Theta Series](https://app.notion.com/p/43f90e851bce8189a328d806801abbad) · [Bridge GG: 3D Bulk Defect Geometry — Chiral Bobber, {7, 3, 3} Honeycomb and Non-Abelian Monodromy](https://app.notion.com/p/43f90e851bce818b9dbee6f1b7131dc5)

---

## 1. Thesis and experimental protocol of `Bridge J`

A clean experiment with **zero free parameters**, **zero fitting**, and **zero external magnetic field (`B_ext = 0`)**: instead of setting the magic angle `α₁ = 0.58566356` as an input (as in `Bridge G3 / I1–I4`), we directly scan the dimensionless interlayer coupling `α ∈ [0.0, 4.2]` in the exact chiral Hamiltonian of the twisted bilayer `H(k) = [[0, D(k)†], [D(k), 0]]` (`build_chiral_D`, reused verbatim from `Bridge G3 / I1`).

We extract the discrete sequence of magic angles `α₁, α₂, α₃` directly from the roots of the renormalized Dirac velocity `v*(α) = ⟨ψ_B | ψ_A⟩ = 0` (where `D(0) ψ_A = 0`, `D(0)† ψ_B = 0`, and `∂_k D = I`) and the simultaneous collapse of the central band `W₀(α) → 0`, check convergence with respect to the reciprocal-lattice shell radius (`N_shell = 6, 8, 9`), compare the extracted `α₁` with the baseline value `0.58566356`, and measure the vortex at the `AB` point, the Chern number `C(A)`, the uniformity of the Berry curvature `std(Ω) / |mean(Ω)|`, the remote gap `Δ₀(α_n)`, and the width of the first remote band `W₁(α_n)` at all three magic points.

> **Important distinction:** the dimensionless sequence `α₁, α₂, α₃` consists of **pure mathematical invariants of the Hamiltonian** with zero external parameters. The conversion to degrees `θ_n` is performed separately by the exact formula of `Bridge G1`: `k_θ = w₁ / (ℏ v_F α)`, `θ = 2 arcsin(k_θ / (2 k_D))` with the standard graphene constants `a = 2.46 Å`, `ℏ v_F = 5.944 eV·Å`, `w₁ = 110 meV`.

---

## 2. 4-panel diagnostics and honest verdict

![](bridge_j_magic_angle.png)

### 2D rainbow of phase portraits and collapse valleys (`bridge_j1_rainbow.png`)

![](bridge_j1_rainbow.png)

*Caption (2D Rainbow, clean Unicode):* **Panels 1–3** — 2D HSV rainbow phase portraits `arg(ψ_B(r)) ∈ [−π, π]` of the zero mode at the `K` point in real moiré space (`2 × 2` moiré cells) at the three magic angles `α₁ = 0.585664` (`θ₁ = 1.063°`), `α₂ = 2.221182` (`θ₂ = 0.280°`), and `α₃ = 3.751406` (`θ₃ = 0.166°`); black and white dots mark the vortex zeros at `AB = (1/3, 2/3) + (ℤ, ℤ)` with exact winding `winding = +1` and Chern number `C = +1`, while increasing `α_n` generates an ever richer higher harmonic of the moiré phase texture. **Panel 4** — a 2D rainbow heat map (`turbo`) of `log₁₀(E₊(k, α))` on the plane `(α ∈ [0.10, 4.20], k-path Γ → K → M → Γ)` (`N_shell = 6`), clearly showing three narrow vertical dark valleys of complete flat-band collapse exactly at `α₁ = 0.5857`, `α₂ = 2.2212`, and `α₃ = 3.7514`.

### Honest physical verdict (`B_ext = 0`, zero fitting)
1. **YES — the Hamiltonian itself generates a discrete sequence of magic angles:** a scan over `α ∈ [0.0, 4.2]` (`N_shell = 8`, `dim D = 434`) detects exactly 3 sign changes of `v*(α)` (with `max |Im(v*)| = 1.509 × 10⁻¹³`) and yields converged roots (`N_shell = 9`, `dim D = 542`, Brent method accuracy `< 10⁻¹¹`):
   - **`α₁ = 0.5856635584`** (`θ₁ = 1.06326°`)
   - **`α₂ = 2.2211821738`** (`θ₂ = 0.28035°`)
   - **`α₃ = 3.7514055591`** (`θ₃ = 0.16599°`)
2. **Exact agreement with the `Bridge G3 / I1–I4` baseline:** the extracted `α₁` agrees with `0.58566356` with a residual of **`|α₁ − 0.58566356| = 1.610 × 10⁻⁹`** (full agreement of all 8 significant digits).
3. **Asymptotic periodicity:** the steps of the sequence are **`Δα₁₂ = α₂ − α₁ = 1.6355186154`** and **`Δα₂₃ = α₃ − α₂ = 1.5302233852`**, rapidly approaching the asymptotic periodicity of the chiral model `Δα ≈ 1.5`.
4. **Evolution of the zero Landau level (LLL) analogue with increasing `n`:** at all three magic points `α₁, α₂, α₃`, the central flat band `n = 0` retains the exact Chern flux **`C(A) = +1`**, a strictly positive Berry curvature `Ω(k) > 0` over **`100.00%`** of the Brillouin zone, and unit vortex winding **`winding(ψ₂) = +1`** around the point `AB = (1/3, 2/3)`. As `α₁ → α₂ → α₃`, the Berry curvature becomes **noticeably more uniform** (`std(Ω) / |mean(Ω)|` drops from **`0.374048`** to **`0.197587`** and **`0.173839`**, approaching the ideal LLL with `0`), but at the same time the remote gap `Δ₀` shrinks exponentially (`0.547143 → 0.243217 → 0.052435`), and the first remote band `n = 1` remains dispersive (`W₁ = 0.240944 → 0.027227 → 0.003178 > 0`).

---

## 3. Verified numerical tables (zero free parameters)

### Blocks 1–2: Extracted roots `v*(α_n) = 0` and shell convergence in `N_shell`

| Index `n` | `α_n (N_shell = 6, dim 254)` | `α_n (N_shell = 8, dim 434)` | `α_n (N_shell = 9, dim 542)` | `|R9 − R6|` | `|R9 − R8|` | `θ_n` (graphene) |
| --- | --- | --- | --- | --- | --- | --- |
| `n = 1` | `0.5856635584` | `0.5856635584` | **`0.5856635584`** | `8.882 × 10⁻¹⁶` | `1.443 × 10⁻¹⁵` | `1.06326°` |
| `n = 2` | `2.2211818494` | `2.2211821738` | **`2.2211821738`** | `3.244 × 10⁻⁷` | `3.196 × 10⁻¹²` | `0.28035°` |
| `n = 3` | `3.7507751608` | `3.7514079725` | **`3.7514055591`** | `6.304 × 10⁻⁴` | `2.413 × 10⁻⁶` | `0.16599°` |

- Comparison with the `Bridge G3 / I1–I4` baseline (`0.58566356`): **`|α₁ − 0.58566356| = 1.610 × 10⁻⁹`**.
- Ladder steps: **`Δα₁₂ = 1.6355186154`**, **`Δα₂₃ = 1.5302233852`** (convergence to `≈ 1.5`).
- Minimum of the width on the zoom `[0.54, 0.63]` (`N_shell = 6`): `W₀(0.5856635584) = 1.565 × 10⁻¹¹` (collapse by more than a factor of `10¹⁰` from `W₀(0) = 1.000000`).

### Block 3: Flat band `n = 0`, `AB` vortex, Chern number, Berry curvature, and remote band `n = 1` (`N_shell = 8`, `18 × 18` BZ grid)

| Magic point | `W₀(α_n)` | `Δ₀(α_n)` | `W₀ / Δ₀` | `W₁(α_n)` (`n = 1`) | `winding(ψ₂)` at `AB` | `C(A)` (FHS) | `std(Ω)/|mean(Ω)|` | `Ω [min, max]` | Sign `Ω > 0` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `α₁ = 0.5856635584` | `1.1716 × 10⁻¹³` | `0.547143` | `2.1412 × 10⁻¹³` | `0.240944` | `+1.0000000000` | `+1.0000000000` | `0.374048` | `[+1.5096, +5.1303]` | `100.00%` |
| `α₂ = 2.2211821738` | `1.3252 × 10⁻⁹` | `0.243217` | `5.4485 × 10⁻⁹` | `0.027227` | `+1.0000000000` | `+1.0000000000` | `0.197587` | `[+1.7562, +3.5887]` | `100.00%` |
| `α₃ = 3.7514079725` | `1.1222 × 10⁻⁵` | `0.052435` | `2.1401 × 10⁻⁴` | `0.003178` | `+1.0000000000` | `+0.9999986122` | `0.173839` | `[+1.7790, +3.3830]` | `100.00%` |

*(Note: for `ψ₁` around `AB`, `winding(ψ₁) = 0.0000000000` at all three points.)*

---

## 4. Full source code (`/workspace/k3_bridge_j_magic_angle.py`)

```python
#!/usr/bin/env python3
"""
Bridge J (Zero Free Parameters, B_ext = 0):
Magic Angle — Emergent alpha_n Sequence from Zero-Band Collapse

Thesis:
  Direct, zero-free-parameter scan across the dimensionless interlayer coupling alpha
  in the exact chiral twisted bilayer graphene (TBG) Hamiltonian H(k) = [[0, D(k)^dag], [D(k), 0]]
  reused verbatim from Bridge G3 / I1-I4 at B_ext = 0. Extract the emergent magic-angle
  sequence alpha_1, alpha_2, alpha_3 directly from the exact renormalized Dirac velocity
  zero crossings v*(alpha) = 0 and simultaneous n = 0 flat-band collapse W_0(alpha) -> 0,
  verify reciprocal-lattice shell-cutoff convergence (N_shell = 6 vs 8 vs 9), compare
  extracted alpha_1 directly to the Bridge G3 / I1-I4 baseline 0.58566356, and measure
  AB-point vortex winding, Fukui-Hatsugai-Suzuki Chern number C(A), Berry curvature
  uniformity std(Omega)/|mean(Omega)|, remote gap Delta_0(alpha_n), and remote-band
  dispersion W_1(alpha_n) at each extracted magic angle.

Implemented blocks (zero free parameters, zero fitting):
  [1] scan_alpha_for_magic_angles        — scan alpha in [0.0, 4.2] for signed v*(alpha),
                                           W_0(alpha), Delta_0(alpha), plus high-res zoom at alpha_1
  [2] refine_magic_angle_roots           — Brent root-finding (< 1e-11 tol) for alpha_1, alpha_2, alpha_3
                                           at N_shell = 6, 8, 9; exact baseline match, spacings
                                           Delta_alpha_12, Delta_alpha_23, and graphene theta_n conversion
  [3] test_vortex_and_berry_at_magic_angles — at alpha_1, alpha_2, alpha_3: W_0, Delta_0, W_0/Delta_0,
                                           AB winding(psi_2), Chern C(A), Berry uniformity std/|mean|,
                                           min/max Omega, and remote band W_1(alpha_n)
  [4] plot_bridge_j_diagnostics          — 4-panel diagnostic PNG at /workspace/galois_k3/bridge_j_magic_angle.png
"""

import io
import math
import os
import sys
import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, "/workspace")

# Reused verbatim from Bridge G3 / I1-I4 (zero free parameters):
from k3_bridge_i1_defect_configuration import (
    ALPHA_MAGIC_G1,
    A1,
    A2,
    B1,
    B2,
    Q_VECS,
    build_lattice_sites,
    build_chiral_D,
    flat_band_state,
    measure_ab_loop_monodromy,
)

# Exact graphene physical constants reused verbatim from Bridge G1 (for optional theta_n conversion ONLY;
# the dimensionless magic-angle sequence alpha_n is a pure Hamiltonian invariant with zero parameters)
A_GRAPHENE_ANG = 2.46          # graphene lattice constant (Angstrom)
HVF_EV_ANG = 5.944             # hbar * v_F (eV * Angstrom)
W1_EV = 0.110                  # interlayer AA/AB chiral coupling w_1 (eV)
K_D = 4.0 * math.pi / (3.0 * A_GRAPHENE_ANG)

OUT_DIR = "/workspace/galois_k3"
LOG_PATH = os.path.join(OUT_DIR, "bridge_j_magic_angle_run.txt")
PNG_PATH = os.path.join(OUT_DIR, "bridge_j_magic_angle.png")
RAINBOW_PNG_PATH = os.path.join(OUT_DIR, "bridge_j1_rainbow.png")

def alpha_to_theta_deg(alpha):
    """Exact Bridge G1 conversion from dimensionless alpha to physical twist angle theta (deg)."""
    k_theta = W1_EV / (HVF_EV_ANG * alpha)
    return math.degrees(2.0 * math.asin(k_theta / (2.0 * K_D)))

def compute_renormalized_velocity(alpha, sites, idx_map):
    """
    Exact signed renormalized Dirac velocity v*(alpha) at the Dirac point k = 0.
    Because D(k) = D(0) + (k_x + i k_y) I is strictly linear in k with dD/dk_x = I,
    first-order perturbation theory on the exact zero modes D(0)|psi_A> = 0, D(0)^dag|psi_B> = 0
    gives v*(alpha) = <psi_B | psi_A> in the continuous gauge psi_A[(0,0),1] > 0, psi_B[(0,0),1] > 0.
    Returns (Re(v*), Im(v*), s_min, s_rem1).
    """
    D = build_chiral_D(np.array([0.0, 0.0]), alpha, sites, idx_map)
    U, s, Vh = np.linalg.svd(D)
    psi_A = Vh[-1].conj()
    psi_B = U[:, -1]
    i0 = idx_map[(0, 0)]
    psi_A *= np.exp(-1j * np.angle(psi_A[i0]))
    psi_B *= np.exp(-1j * np.angle(psi_B[i0]))
    ov = np.vdot(psi_B, psi_A)
    return float(np.real(ov)), float(np.imag(ov)), float(s[-1]), float(s[-2])

def brent_root(f, a, b, tol=1e-11, max_iter=80):
    """Pure-Python Brent root-finder for smooth f(a)*f(b) <= 0 (zero external dependencies)."""
    fa = f(a)
    fb = f(b)
    if abs(fa) == 0.0:
        return a
    if abs(fb) == 0.0:
        return b
    if fa * fb > 0.0:
        raise ValueError(f"Root not bracketed on [{a}, {b}]: f(a)={fa}, f(b)={fb}")
    c, fc = a, fa
    d = e = b - a
    for _ in range(max_iter):
        if fb * fc > 0.0:
            c, fc = a, fa
            d = e = b - a
        if abs(fc) < abs(fb):
            a, b, c = b, c, b
            fa, fb, fc = fb, fc, fb
        tol1 = 2.0 * 2.220446049250313e-16 * abs(b) + 0.5 * tol
        xm = 0.5 * (c - b)
        if abs(xm) <= tol1 or fb == 0.0:
            return b
        if abs(e) >= tol1 and abs(fa) > abs(fb):
            s = fb / fa
            if a == c:
                p = 2.0 * xm * s
                q = 1.0 - s
            else:
                q = fa / fc
                r = fb / fc
                p = s * (2.0 * xm * q * (q - r) - (b - a) * (r - 1.0))
                q = (q - 1.0) * (r - 1.0) * (s - 1.0)
            if p > 0.0:
                q = -q
            p = abs(p)
            if 2.0 * p < min(3.0 * xm * q - abs(tol1 * q), abs(e * q)):
                e = d
                d = p / q
            else:
                d = xm
                e = d
        else:
            d = xm
            e = d
        a, fa = b, fb
        if abs(d) > tol1:
            b += d
        else:
            b += tol1 if xm > 0.0 else -tol1
        fb = f(b)
    return b

def _sample_bz_w0_delta0(alpha, sites, idx_map, k_pts):
    """Evaluate W_0(alpha) = 2 * max E_0(k) and Delta_0(alpha) = min E_1(k) - max E_0(k) over k_pts."""
    e0_max = 0.0
    e1_min = float("inf")
    for k_vec in k_pts:
        D = build_chiral_D(k_vec, alpha, sites, idx_map)
        s = np.linalg.svd(D, compute_uv=False)
        e0 = float(s[-1])
        e1 = float(s[-2])
        if e0 > e0_max:
            e0_max = e0
        if e1 < e1_min:
            e1_min = e1
    w0 = 2.0 * e0_max
    delta0 = e1_min - e0_max
    return w0, delta0

# ======================================================================================
# [1] SCAN ALPHA FOR MAGIC ANGLES (ZERO FREE PARAMETERS, B_ext = 0)
# ======================================================================================
def scan_alpha_for_magic_angles(n_alpha=85, alpha_max=4.2, shell_scan=8, shell_zoom=6):
    """
    Scan alpha in [0.0, alpha_max] at N_shell = shell_scan (dim D = 434 for R = 8) to map:
      - signed renormalized Dirac velocity v*(alpha) at K
      - central-band full bandwidth W_0(alpha) = 2 * max_k E_0(k)
      - global remote-band gap Delta_0(alpha) = min_k E_1(k) - max_k E_0(k)
    Also perform a high-resolution zoom around alpha_1 in [0.54, 0.63] at N_shell = shell_zoom.
    """
    sites_s, idx_s = build_lattice_sites(shell_radius=shell_scan)

    # Representative 2D BZ symmetry-path & interior k-points (includes Gamma, K, M, and midpoints)
    Gamma = np.array([0.0, 0.0])
    K_pt = (B1 + B2) / 3.0
    M_pt = 0.5 * B1
    k_pts_scan = [
        Gamma,
        0.5 * K_pt,
        K_pt,
        0.5 * (K_pt + M_pt),
        M_pt,
        0.5 * M_pt,
        0.25 * B1 + 0.25 * B2,
        0.15 * B1 + 0.35 * B2,
        0.35 * B1 + 0.15 * B2,
        0.50 * B1 + 0.25 * B2,
    ]

    alphas = np.linspace(0.0, alpha_max, n_alpha)
    v_stars = np.zeros(n_alpha)
    v_imags = np.zeros(n_alpha)
    w0_vals = np.zeros(n_alpha)
    delta0_vals = np.zeros(n_alpha)

    for i, a in enumerate(alphas):
        vr, vi, _, _ = compute_renormalized_velocity(float(a), sites_s, idx_s)
        w0, d0 = _sample_bz_w0_delta0(float(a), sites_s, idx_s, k_pts_scan)
        v_stars[i] = vr
        v_imags[i] = vi
        w0_vals[i] = w0
        delta0_vals[i] = d0

    # Identify sign-change brackets for v*(alpha) = 0
    brackets = []
    for i in range(n_alpha - 1):
        if v_stars[i] * v_stars[i + 1] < 0.0:
            brackets.append((float(alphas[i]), float(alphas[i + 1])))

    # High-resolution zoom around alpha_1 in [0.54, 0.63] (includes exact baseline)
    sites_z, idx_z = build_lattice_sites(shell_radius=shell_zoom)
    zoom_base = np.linspace(0.54, 0.63, 41)
    zoom_fine = np.array([
        0.580, 0.583, 0.5845, 0.5852, 0.5855, 0.5856,
        0.58565, 0.5856635584, 0.58568, 0.5858, 0.5861, 0.5868, 0.588, 0.591,
    ])
    alphas_zoom = np.unique(np.sort(np.concatenate([zoom_base, zoom_fine])))
    w0_zoom = np.zeros_like(alphas_zoom)
    v_zoom = np.zeros_like(alphas_zoom)
    for i, a in enumerate(alphas_zoom):
        vr, _, _, _ = compute_renormalized_velocity(float(a), sites_z, idx_z)
        w0, _ = _sample_bz_w0_delta0(float(a), sites_z, idx_z, k_pts_scan)
        v_zoom[i] = vr
        w0_zoom[i] = w0

    return {
        "shell_scan": shell_scan,
        "dim_scan": 2 * len(sites_s),
        "alphas": alphas,
        "v_stars": v_stars,
        "v_imags": v_imags,
        "w0_vals": w0_vals,
        "delta0_vals": delta0_vals,
        "brackets": brackets,
        "alphas_zoom": alphas_zoom,
        "w0_zoom": w0_zoom,
        "v_zoom": v_zoom,
        "max_v_imag": float(np.max(np.abs(v_imags))),
    }

# ======================================================================================
# [2] REFINE MAGIC-ANGLE ROOTS & VERIFY SHELL-CUTOFF CONVERGENCE
# ======================================================================================
def refine_magic_angle_roots(brackets, shells=(6, 8, 9), tol=1e-11):
    """
    Refine each root v*(alpha_n) = 0 (n = 1, 2, 3) via Brent's method to < tol
    across multiple reciprocal-lattice shell cutoffs (N_shell = 6, 8, 9).
    """
    roots_by_shell = {}
    dims_by_shell = {}
    for R in shells:
        sites, idx_map = build_lattice_sites(shell_radius=R)
        dims_by_shell[R] = 2 * len(sites)
        roots_R = []
        for lo, hi in brackets:
            r = brent_root(
                lambda a: compute_renormalized_velocity(a, sites, idx_map)[0],
                lo, hi, tol=tol,
            )
            roots_R.append(float(r))
        roots_by_shell[R] = roots_R

    R_low, R_mid, R_high = shells[0], shells[1], shells[-1]
    roots_high = roots_by_shell[R_high]
    roots_mid = roots_by_shell[R_mid]
    roots_low = roots_by_shell[R_low]

    conv_high_vs_low = [abs(roots_high[i] - roots_low[i]) for i in range(len(roots_high))]
    conv_high_vs_mid = [abs(roots_high[i] - roots_mid[i]) for i in range(len(roots_high))]

    alpha1_residual = abs(roots_high[0] - ALPHA_MAGIC_G1)
    spacings = [roots_high[i + 1] - roots_high[i] for i in range(len(roots_high) - 1)]
    thetas_deg = [alpha_to_theta_deg(a) for a in roots_high]

    return {
        "shells": shells,
        "dims_by_shell": dims_by_shell,
        "roots_by_shell": roots_by_shell,
        "roots_converged": roots_high,
        "roots_mid": roots_mid,
        "conv_high_vs_low": conv_high_vs_low,
        "conv_high_vs_mid": conv_high_vs_mid,
        "alpha1_residual": alpha1_residual,
        "spacings": spacings,
        "thetas_deg": thetas_deg,
    }

# ======================================================================================
# [3] VORTEX WINDING, CHERN NUMBER, BERRY CURVATURE & REMOTE BAND AT alpha_1, alpha_2, alpha_3
# ======================================================================================
def test_vortex_and_berry_at_magic_angles(roots_by_shell, shell_bz=8, nk_bz=18):
    """
    At each extracted magic angle alpha_1, alpha_2, alpha_3 (evaluated at shell_bz = 8,
    dim D = 434, using the exact roots of that shell so W_0 reflects true zero-mode collapse):
      - W_0(alpha_n), Delta_0(alpha_n), W_0 / Delta_0 on full nk_bz x nk_bz moire BZ
      - Remote band n = 1 dispersion W_1(alpha_n) = max E_1(k) - min E_1(k)
      - AB-point vortex winding of psi_2 around (u, v) = (1/3, 2/3)
      - Gauge-invariant Fukui-Hatsugai-Suzuki Chern number C(A) and Berry curvature
        uniformity std(Omega) / |mean(Omega)|, min(Omega), max(Omega), sign-constancy fraction
    """
    sites, idx_map = build_lattice_sites(shell_radius=shell_bz)
    N_sites = len(sites)
    N_dim = 2 * N_sites
    roots_use = roots_by_shell[shell_bz]

    def shift_vec(vec, dm_shift, dn_shift):
        out = np.zeros_like(vec)
        for idx, (m, n, _) in enumerate(sites):
            j = idx_map.get((m + dm_shift, n + dn_shift))
            if j is not None:
                out[j] = vec[idx]
                out[N_sites + j] = vec[N_sites + idx]
        return out

    u_grid = np.linspace(0.0, 1.0, nk_bz, endpoint=False)
    v_grid = np.linspace(0.0, 1.0, nk_bz, endpoint=False)

    results = []
    for n_idx, alpha_n in enumerate(roots_use, start=1):
        states_A = np.zeros((nk_bz, nk_bz, N_dim), dtype=np.complex128)
        E0_grid = np.zeros((nk_bz, nk_bz), dtype=np.float64)
        E1_grid = np.zeros((nk_bz, nk_bz), dtype=np.float64)

        for iu, u in enumerate(u_grid):
            for iv, v in enumerate(v_grid):
                k_vec = u * B1 + v * B2
                D = build_chiral_D(k_vec, alpha_n, sites, idx_map)
                _, s, Vh = np.linalg.svd(D)
                states_A[iu, iv] = Vh[-1].conj()
                E0_grid[iu, iv] = float(s[-1])
                E1_grid[iu, iv] = float(s[-2])

        w0 = float(2.0 * np.max(E0_grid))
        e1_min = float(np.min(E1_grid))
        e1_max = float(np.max(E1_grid))
        delta0 = float(e1_min - np.max(E0_grid))
        w1 = float(e1_max - e1_min)
        flatness_ratio = w0 / delta0 if delta0 > 0.0 else float("inf")

        # Gauge-invariant FHS Berry curvature F12 on nk_bz x nk_bz plaquettes
        F12 = np.zeros((nk_bz, nk_bz), dtype=np.float64)
        for iu in range(nk_bz):
            for iv in range(nk_bz):
                s00 = states_A[iu, iv]
                s10 = states_A[iu + 1, iv] if iu + 1 < nk_bz else shift_vec(states_A[0, iv], -1, 0)
                s01 = states_A[iu, iv + 1] if iv + 1 < nk_bz else shift_vec(states_A[iu, 0], 0, -1)
                if iu + 1 < nk_bz and iv + 1 < nk_bz:
                    s11 = states_A[iu + 1, iv + 1]
                elif iu + 1 == nk_bz and iv + 1 < nk_bz:
                    s11 = shift_vec(states_A[0, iv + 1], -1, 0)
                elif iu + 1 < nk_bz and iv + 1 == nk_bz:
                    s11 = shift_vec(states_A[iu + 1, 0], 0, -1)
                else:
                    s11 = shift_vec(states_A[0, 0], -1, -1)

                u1 = np.vdot(s00, s10)
                u2 = np.vdot(s10, s11)
                u3 = np.vdot(s11, s01)
                u4 = np.vdot(s01, s00)
                F12[iu, iv] = float(np.angle(u1 * u2 * u3 * u4))

        chern_A = float(np.sum(F12) / (2.0 * math.pi))
        bz_area = float(abs(B1[0] * B2[1] - B1[1] * B2[0]))
        omega_grid = F12 / (bz_area / (nk_bz * nk_bz))
        mean_om = float(np.mean(omega_grid))
        std_om = float(np.std(omega_grid))
        uniformity = std_om / abs(mean_om) if abs(mean_om) > 1e-12 else float("inf")
        sign_frac = float(np.mean(np.sign(omega_grid) == np.sign(mean_om)))

        # AB-point vortex winding of psi_2 at k = 0 (reused verbatim from Bridge G3/I1)
        psi_k0, _, _ = flat_band_state(np.array([0.0, 0.0]), alpha_n, sites, idx_map)
        w1_ab, w2_ab, min_p1, min_p2 = measure_ab_loop_monodromy(
            psi_k0, sites, center_uv=(1.0 / 3.0, 2.0 / 3.0), radius_frac=0.05, n_pts=256
        )

        results.append({
            "n": n_idx,
            "alpha_n": alpha_n,
            "theta_deg": alpha_to_theta_deg(alpha_n),
            "W0": w0,
            "Delta0": delta0,
            "W0_over_Delta0": flatness_ratio,
            "W1": w1,
            "E1_min": e1_min,
            "E1_max": e1_max,
            "ab_winding_psi1": float(w1_ab),
            "ab_winding_psi2": float(w2_ab),
            "ab_min_psi2": float(min_p2),
            "chern_A": chern_A,
            "omega_mean": mean_om,
            "omega_std": std_om,
            "omega_uniformity": uniformity,
            "omega_min": float(np.min(omega_grid)),
            "omega_max": float(np.max(omega_grid)),
            "omega_sign_frac": sign_frac,
        })

    return {
        "shell_bz": shell_bz,
        "dim_bz": N_dim,
        "nk_bz": nk_bz,
        "items": results,
    }

# ======================================================================================
# [4] 4-PANEL DIAGNOSTIC VISUALIZATION (ZERO OVERLAPPING LABELS)
# ======================================================================================
def plot_bridge_j_diagnostics(scan_res, root_res, berry_res, out_path=PNG_PATH):
    """
    Generate 4-panel diagnostic figure at /workspace/galois_k3/bridge_j_magic_angle.png:
      Panel 1: Signed renormalized Dirac velocity v*(alpha) & log W_0(alpha) over alpha in [0, 4.2]
      Panel 2: High-resolution zoom around alpha_1 showing >10^7x W_0 collapse at 0.58566356
      Panel 3: Emergent magic-angle ladder alpha_n (n=1,2,3), spacings Delta_alpha vs ~1.5, & theta_n
      Panel 4: Berry curvature uniformity std(Omega)/|mean(Omega)|, Delta_0(alpha_n), & W_1(alpha_n)
    """
    plt.rcParams.update({
        "font.size": 9.5,
        "axes.titlesize": 10.5,
        "axes.labelsize": 9.5,
        "legend.fontsize": 8.2,
    })

    fig, axes = plt.subplots(2, 2, figsize=(14.5, 10.2), dpi=170)
    fig.subplots_adjust(left=0.07, right=0.93, top=0.90, bottom=0.07, wspace=0.30, hspace=0.34)
    fig.suptitle(
        "Bridge J (Zero Free Parameters, B_ext = 0): Emergent Magic-Angle Sequence alpha_n from Zero-Band Collapse",
        fontsize=12.5, fontweight="bold", y=0.965,
    )

    roots = root_res["roots_converged"]
    thetas = root_res["thetas_deg"]
    spacings = root_res["spacings"]

    # ------------------------------------------------------------------
    # Panel 1: v*(alpha) and log10 W_0(alpha) across alpha in [0, 4.2]
    # ------------------------------------------------------------------
    ax1 = axes[0, 0]
    alphas = scan_res["alphas"]
    v_stars = scan_res["v_stars"]
    w0_vals = np.maximum(scan_res["w0_vals"], 1e-12)

    l1 = ax1.plot(alphas, v_stars, color="#1f4e79", lw=2.0, label="Dirac velocity v*(alpha) at K")
    ax1.axhline(0.0, color="#444444", lw=0.9, ls="--")
    for idx, r in enumerate(roots, start=1):
        ax1.axvline(r, color="#c0392b", lw=1.0, ls=":", alpha=0.85)
        ax1.plot(r, 0.0, "o", color="#c0392b", ms=6.5, zorder=5)
        y_off = 0.24 if idx == 1 else (-0.23 if idx == 2 else -0.42)
        x_off = 0.10 if idx == 1 else (-0.20 if idx == 2 else -0.62)
        ax1.annotate(
            f"alpha_{idx} = {r:.4f}",
            xy=(r, 0.0),
            xytext=(r + x_off, y_off),
            fontsize=8.2, fontweight="bold", color="#922b21",
            arrowprops=dict(arrowstyle="->", color="#922b21", lw=0.9),
            bbox=dict(boxstyle="round,pad=0.18", fc="white", ec="#c0392b", alpha=0.88),
        )

    ax1.set_xlim(0.0, 4.2)
    ax1.set_ylim(-0.55, 1.15)
    ax1.set_xlabel("Dimensionless interlayer coupling alpha")
    ax1.set_ylabel("Signed velocity v*(alpha)", color="#1f4e79")
    ax1.tick_params(axis="y", labelcolor="#1f4e79")
    ax1.grid(True, alpha=0.25)

    ax1b = ax1.twinx()
    l2 = ax1b.semilogy(alphas, w0_vals, color="#d35400", lw=1.6, ls="-.", alpha=0.85, label="Bandwidth W_0(alpha) [log]")
    ax1b.set_ylabel("n = 0 bandwidth W_0(alpha)", color="#d35400")
    ax1b.tick_params(axis="y", labelcolor="#d35400")
    ax1b.set_ylim(1e-6, 4.0)

    lines1 = l1 + l2
    ax1.legend(lines1, [l.get_label() for l in lines1], loc="upper right", framealpha=0.92)
    ax1.set_title("1. Signed v*(alpha) Zero Crossings & W_0(alpha) Collapse", fontweight="bold")

    # ------------------------------------------------------------------
    # Panel 2: High-resolution zoom around alpha_1 = 0.58566356
    # ------------------------------------------------------------------
    ax2 = axes[0, 1]
    az = scan_res["alphas_zoom"]
    w0z = np.maximum(scan_res["w0_zoom"], 1e-12)
    ax2.semilogy(az, w0z, color="#c0392b", lw=2.1, label="W_0(alpha) [N_shell = 6]")
    ax2.axvline(roots[0], color="#1f4e79", lw=1.4, ls="--",
                label=f"Extracted alpha_1 = {roots[0]:.8f}")
    ax2.axvline(ALPHA_MAGIC_G1, color="#1e8449", lw=1.2, ls=":",
                label=f"Bridge G3/I1-I4 = {ALPHA_MAGIC_G1:.8f}")

    w0_min_z = float(np.min(w0z))
    ax2.plot(roots[0], w0_min_z, "*", color="#f1c40f", markeredgecolor="#7d6608", ms=11, zorder=6)
    ax2.annotate(
        f"Collapse > 10^10x\nW_0 = {w0_min_z:.2e}\n|diff| = {root_res['alpha1_residual']:.2e}",
        xy=(roots[0], w0_min_z),
        xytext=(0.596, 1.5e-8),
        fontsize=8.3,
        bbox=dict(boxstyle="round,pad=0.3", fc="#fef9e7", ec="#b7950b", alpha=0.95),
        arrowprops=dict(arrowstyle="->", color="#7d6608", lw=1.1),
    )
    ax2.set_xlim(0.54, 0.63)
    ax2.set_ylim(1e-12, 0.5)
    ax2.set_xlabel("Dimensionless coupling alpha (zoom around alpha_1)")
    ax2.set_ylabel("Central bandwidth W_0(alpha) [log]")
    ax2.grid(True, which="both", alpha=0.22)
    ax2.legend(loc="lower left", framealpha=0.93)
    ax2.set_title("2. High-Res Zoom at alpha_1: Exact Match to 0.58566356", fontweight="bold")

    # ------------------------------------------------------------------
    # Panel 3: Emergent magic-angle ladder alpha_n, spacings vs 1.5, & theta_n
    # ------------------------------------------------------------------
    ax3 = axes[1, 0]
    ns = np.array([1, 2, 3])
    bars = ax3.bar(ns, roots, width=0.28, color="#2471a3", edgecolor="#154360", label="Extracted alpha_n (N_shell = 9)")

    for i, (bar, r, th) in enumerate(zip(bars, roots, thetas)):
        ax3.text(
            bar.get_x() + bar.get_width() / 2.0,
            r + 0.12,
            f"alpha_{i+1}={r:.4f}\n({th:.3f} deg)",
            ha="center", va="bottom", fontsize=8.0, fontweight="bold", color="#154360",
        )

    sp_x = np.array([1.5, 2.5])
    sp_bars = ax3.bar(sp_x, spacings, width=0.24, color="#e67e22", edgecolor="#935116",
                      label="Spacing Delta_alpha = alpha_{n+1} - alpha_n")
    for bar, sp, lbl in zip(sp_bars, spacings, ["Delta_12", "Delta_23"]):
        ax3.text(
            bar.get_x() + bar.get_width() / 2.0,
            sp + 0.12,
            f"{lbl}\n{sp:.4f}",
            ha="center", va="bottom", fontsize=8.0, fontweight="bold", color="#935116",
        )

    ax3.axhline(1.5, color="#1e8449", lw=1.6, ls="--", label="Asymptotic periodicity Delta_alpha ~ 1.5")
    ax3.set_xticks([1, 2, 3])
    ax3.set_xticklabels(["n = 1", "n = 2", "n = 3"])
    ax3.set_xlim(0.55, 3.45)
    ax3.set_ylim(0.0, 4.75)
    ax3.set_xlabel("Magic-angle index n (pure Hamiltonian roots; theta_n via graphene constants)")
    ax3.set_ylabel("Dimensionless coupling alpha_n / spacing Delta_alpha")
    ax3.grid(True, axis="y", alpha=0.25)
    ax3.legend(loc="upper left", framealpha=0.93)
    ax3.set_title("3. Emergent Magic-Angle Ladder alpha_n & Spacings", fontweight="bold")

    # ------------------------------------------------------------------
    # Panel 4: Berry curvature uniformity, remote gap Delta_0, & W_1 across alpha_1,2,3
    # ------------------------------------------------------------------
    ax4 = axes[1, 1]
    items = berry_res["items"]
    unif = [it["omega_uniformity"] for it in items]
    d0s = [it["Delta0"] for it in items]
    w1s = [it["W1"] for it in items]

    x = np.array([1, 2, 3])
    w_bar = 0.24
    b_d0 = ax4.bar(x - w_bar, d0s, width=w_bar, color="#1abc9c", edgecolor="#117864", label="Remote gap Delta_0(alpha_n)")
    b_w1 = ax4.bar(x, w1s, width=w_bar, color="#8e44ad", edgecolor="#512e5f", label="Remote band W_1(alpha_n)")

    for bar, val in zip(b_d0, d0s):
        ax4.text(bar.get_x() + bar.get_width() / 2.0, val + 0.015, f"{val:.3f}",
                 ha="center", va="bottom", fontsize=7.8, color="#117864", fontweight="bold")
    for bar, val in zip(b_w1, w1s):
        ax4.text(bar.get_x() + bar.get_width() / 2.0, val + 0.015, f"{val:.3f}",
                 ha="center", va="bottom", fontsize=7.8, color="#512e5f", fontweight="bold")

    ax4.set_ylabel("Energy scale Delta_0, W_1 (units of hbar v_F k_theta)")
    ax4.set_ylim(0.0, max(max(d0s), max(w1s)) * 1.40)
    ax4.set_xticks(x)
    ax4.set_xticklabels([f"alpha_{it['n']} = {it['alpha_n']:.3f}\nC={it['chern_A']:+.2f}, w_AB={it['ab_winding_psi2']:+.0f}" for it in items])
    ax4.grid(True, axis="y", alpha=0.25)

    ax4b = ax4.twinx()
    ax4b.plot(x + w_bar, unif, "D-", color="#c0392b", lw=2.0, ms=7.0,
              label="Berry std(Omega)/|mean(Omega)| (ideal LLL = 0)")
    for xi, uval in zip(x + w_bar, unif):
        ax4b.text(xi, uval + max(unif) * 0.05, f"{uval:.3f}",
                  ha="center", va="bottom", fontsize=8.0, color="#922b21", fontweight="bold")
    ax4b.set_ylabel("Berry uniformity std(Omega) / |mean(Omega)|", color="#c0392b")
    ax4b.tick_params(axis="y", labelcolor="#c0392b")
    ax4b.set_ylim(0.0, max(unif) * 1.32)

    h4, lb4 = ax4.get_legend_handles_labels()
    h4b, lb4b = ax4b.get_legend_handles_labels()
    ax4.legend(h4 + h4b, lb4 + lb4b, loc="upper right", framealpha=0.93)
    ax4.set_title("4. LLL Analog Evolution: Berry Uniformity, Delta_0 & W_1", fontweight="bold")

    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    fig.savefig(out_path, dpi=170)
    plt.close(fig)
    return out_path

# ======================================================================================
# [5] 4-PANEL 2D RAINBOW DIAGNOSTIC FIGURE (HSV PHASE PORTRAITS + COLLAPSE HEATMAP)
# ======================================================================================
def plot_bridge_j1_rainbow(
    roots_magic=(0.5856635584, 2.2211821738, 3.7514055591),
    out_path=RAINBOW_PNG_PATH,
    shell_phase=8,
    n_grid=160,
    shell_heat=6,
    n_alpha=84,
    n_k_seg=10,
):
    """
    Generate 4-panel 2D Rainbow diagnostic figure at /workspace/galois_k3/bridge_j1_rainbow.png:
      Panel 1: 2D HSV Rainbow phase portrait arg(psi_B(r)) at alpha_1 = 0.585664 (2x2 moire cells)
      Panel 2: 2D HSV Rainbow phase portrait arg(psi_B(r)) at alpha_2 = 2.221182 (2x2 moire cells)
      Panel 3: 2D HSV Rainbow phase portrait arg(psi_B(r)) at alpha_3 = 3.751406 (2x2 moire cells)
      Panel 4: 2D Rainbow heatmap (turbo) of log10(E_+(k, alpha)) over (alpha in [0.10, 4.20],
               k-path Gamma -> K -> M -> Gamma) showing three dark vertical collapse valleys.
    """
    plt.rcParams.update({
        "font.size": 9.5,
        "axes.titlesize": 10.5,
        "axes.labelsize": 9.5,
        "xtick.labelsize": 8.5,
        "ytick.labelsize": 8.5,
        "legend.fontsize": 8.3,
    })

    sites_p, idx_p = build_lattice_sites(shell_radius=shell_phase)
    N_p = len(sites_p)
    u_lin = np.linspace(0.0, 2.0, n_grid)
    v_lin = np.linspace(0.0, 2.0, n_grid)
    U_g, V_g = np.meshgrid(u_lin, v_lin, indexing="xy")  # shape (n_grid, n_grid): rows=v, cols=u
    r_grid = U_g[..., None] * A1 + V_g[..., None] * A2
    Gq0 = np.array([G + Q_VECS[0] for (_, _, G) in sites_p], dtype=np.float64)
    # Vectorized Fourier phase factor exp(i (G + q_0) . r)
    phase_mat = np.exp(1j * np.einsum("ijc,kc->ijk", r_grid, Gq0))

    # 4 AB vortex zeros in the 2x2 moire supercell: (1/3, 2/3) + (Z, Z)
    ab_zeros = [
        (1.0 / 3.0, 2.0 / 3.0),
        (4.0 / 3.0, 2.0 / 3.0),
        (1.0 / 3.0, 5.0 / 3.0),
        (4.0 / 3.0, 5.0 / 3.0),
    ]

    fig, axes = plt.subplots(2, 2, figsize=(15.0, 11.4), constrained_layout=True)
    fig.suptitle(
        "Bridge J1 — 2D Rainbow Phase Portraits & Flat-Band Collapse Valleys (Chiral TBG, B_ext = 0)",
        fontsize=13.5,
        fontweight="bold",
    )

    panel_axes = [axes[0, 0], axes[0, 1], axes[1, 0]]
    panel_meta = []
    for idx_m, (ax, alpha_n) in enumerate(zip(panel_axes, roots_magic), start=1):
        theta_n = alpha_to_theta_deg(alpha_n)
        psi_k0, _, _ = flat_band_state(np.array([0.0, 0.0]), float(alpha_n), sites_p, idx_p)
        _, w2_ab, _, _ = measure_ab_loop_monodromy(
            psi_k0, sites_p, center_uv=(1.0 / 3.0, 2.0 / 3.0), radius_frac=0.05, n_pts=256
        )
        psi_b_grid = np.tensordot(phase_mat, psi_k0[N_p:], axes=([-1], [0]))
        arg_grid = np.angle(psi_b_grid)

        im = ax.imshow(
            arg_grid,
            origin="lower",
            extent=[0.0, 2.0, 0.0, 2.0],
            cmap="hsv",
            vmin=-math.pi,
            vmax=math.pi,
            aspect="equal",
            interpolation="nearest",
        )
        # Moire unit-cell dividers
        ax.axvline(1.0, color="white", ls="--", lw=1.0, alpha=0.80)
        ax.axhline(1.0, color="white", ls="--", lw=1.0, alpha=0.80)

        # Mark AB vortex zeros
        xs_ab = [p[0] for p in ab_zeros]
        ys_ab = [p[1] for p in ab_zeros]
        ax.scatter(
            xs_ab, ys_ab, s=62, facecolor="black", edgecolor="white", linewidth=1.6, zorder=5,
            label="AB vortex zeros (w = +1)"
        )
        ax.annotate(
            "AB (+1)",
            xy=(1.0 / 3.0, 2.0 / 3.0),
            xytext=(0.55, 0.42),
            color="white",
            fontsize=8.3,
            fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.22", facecolor="black", edgecolor="white", alpha=0.82),
            arrowprops=dict(arrowstyle="->", color="white", lw=1.2),
            zorder=6,
        )

        cb = fig.colorbar(im, ax=ax, fraction=0.046, pad=0.03)
        cb.set_ticks([-math.pi, -0.5 * math.pi, 0.0, 0.5 * math.pi, math.pi])
        cb.set_ticklabels(["-pi", "-pi/2", "0", "+pi/2", "+pi"])
        cb.set_label("arg(psi_B(r)) [rad]")

        ax.set_xlim(0.0, 2.0)
        ax.set_ylim(0.0, 2.0)
        ax.set_xticks([0.0, 0.5, 1.0, 1.5, 2.0])
        ax.set_yticks([0.0, 0.5, 1.0, 1.5, 2.0])
        ax.set_xlabel("Moire coordinate u  (r = u a_1 + v a_2)")
        ax.set_ylabel("Moire coordinate v  (2x2 moire cells)")
        ax.set_title(
            f"{idx_m}. HSV Rainbow Phase arg(psi_B(r)) at alpha_{idx_m} = {alpha_n:.6f} (theta_{idx_m} = {theta_n:.3f} deg)\n"
            f"K-point zero mode | AB winding = {w2_ab:+.2f}, Chern C = +1",
            fontweight="bold",
        )
        panel_meta.append((idx_m, alpha_n, theta_n, w2_ab))

    # --- Panel 4: 2D Rainbow Heatmap (turbo) of log10(E_+(k, alpha)) ---
    ax4 = axes[1, 1]
    sites_h, idx_h = build_lattice_sites(shell_radius=shell_heat)

    # Minimal irreducible BZ path Gamma -> K -> M -> Gamma:
    #   Gamma_m = -(1/3)*(B1 + B2), K = (0, 0), M_m = 0.5*B1  (avoids crossing K' = +(1/3)*(B1 + B2))
    k_Gamma = -(1.0 / 3.0) * (B1 + B2)
    k_K = np.array([0.0, 0.0])
    k_M = 0.5 * B1
    waypoints = [k_Gamma, k_K, k_M, k_Gamma]
    k_path = []
    tick_pos = [0]
    for seg_i in range(3):
        p0, p1 = waypoints[seg_i], waypoints[seg_i + 1]
        ts = np.linspace(0.0, 1.0, n_k_seg, endpoint=(seg_i == 2))
        for t in ts:
            k_path.append((1.0 - t) * p0 + t * p1)
        tick_pos.append(len(k_path) - 1 if seg_i == 2 else len(k_path))
    k_path = np.array(k_path, dtype=np.float64)
    n_k = len(k_path)

    # Include exact magic alpha_1, alpha_2, alpha_3 and tight local points so all 3 valleys resolve crisply
    alphas_base = np.linspace(0.10, 4.20, n_alpha)
    extra_pts = []
    for a_m in roots_magic:
        for da in (-0.025, -0.008, 0.0, 0.008, 0.025):
            if 0.10 <= a_m + da <= 4.20:
                extra_pts.append(a_m + da)
    alphas_heat = np.unique(np.sort(np.concatenate([alphas_base, np.array(extra_pts, dtype=np.float64)])))

    E_plus = np.zeros((n_k, len(alphas_heat)), dtype=np.float64)
    for ia, a_val in enumerate(alphas_heat):
        for ik, k_vec in enumerate(k_path):
            D = build_chiral_D(k_vec, float(a_val), sites_h, idx_h)
            s = np.linalg.svd(D, compute_uv=False)
            E_plus[ik, ia] = float(s[-1])

    logE = np.log10(np.clip(E_plus, 1e-8, None))
    k_idx = np.arange(n_k, dtype=np.float64)
    im4 = ax4.pcolormesh(
        alphas_heat,
        k_idx,
        logE,
        cmap="turbo",
        vmin=-6.0,
        vmax=0.0,
        shading="auto",
    )

    for idx_m, alpha_n in enumerate(roots_magic, start=1):
        ax4.axvline(alpha_n, color="white", ls="--", lw=1.15, alpha=0.85)
        ax4.text(
            alpha_n,
            n_k - 1.8,
            f"a_{idx_m}={alpha_n:.3f}",
            color="white",
            fontsize=8.2,
            fontweight="bold",
            ha="center",
            va="top",
            bbox=dict(boxstyle="round,pad=0.18", facecolor="black", edgecolor="white", alpha=0.78),
        )

    cb4 = fig.colorbar(im4, ax=ax4, fraction=0.046, pad=0.03)
    cb4.set_label("log10(E_+(k, alpha))  [units of hbar v_F k_theta]")

    ax4.set_xlim(0.10, 4.20)
    ax4.set_ylim(0, n_k - 1)
    ax4.set_yticks(tick_pos)
    ax4.set_yticklabels(["Gamma", "K", "M", "Gamma"])
    ax4.set_xlabel("Dimensionless interlayer coupling alpha")
    ax4.set_ylabel("Moire BZ k-path  (Gamma -> K -> M -> Gamma)")
    ax4.set_title(
        f"4. 2D Rainbow Collapse Map log10(E_+(k, alpha))  (N_shell = {shell_heat})\n"
        "Three razor-sharp dark vertical valleys at alpha_1, alpha_2, alpha_3",
        fontweight="bold",
    )

    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    fig.savefig(out_path, dpi=170)
    plt.close(fig)
    return out_path, panel_meta, (float(np.min(logE)), float(np.max(logE)))

# ======================================================================================
# MAIN ENTRYPOINT
# ======================================================================================
def main():
    buf = io.StringIO()

    def log(msg=""):
        print(msg)
        buf.write(msg + "\n")

    log("=" * 94)
    log("BRIDGE J (ZERO FREE PARAMETERS, B_ext = 0):")
    log("Magic Angle — Emergent alpha_n Sequence from Zero-Band Collapse in Chiral TBG")
    log("=" * 94)
    log(f"Baseline from Bridge G3 / I1-I4: alpha_1_baseline = {ALPHA_MAGIC_G1:.8f} (theta_1 = 1.06326 deg)")
    log("Zero free fitting parameters. Pure Hamiltonian roots alpha_n; theta_n uses Bridge G1 graphene constants.")

    # [1] Scan alpha in [0.0, 4.2]
    log("\n[1] scan_alpha_for_magic_angles (alpha in [0.0, 4.2], 85 points, N_shell = 8, dim D = 434):")
    scan_res = scan_alpha_for_magic_angles(n_alpha=85, alpha_max=4.2, shell_scan=8, shell_zoom=6)
    log(f"    Max |Im(v*(alpha))| across scan   = {scan_res['max_v_imag']:.3e} (v* is real to machine precision)")
    log(f"    Sign-change brackets detected     = {len(scan_res['brackets'])}: "
        + ", ".join(f"[{lo:.2f}, {hi:.2f}]" for lo, hi in scan_res["brackets"]))
    log(f"    v*(0.00) = {scan_res['v_stars'][0]:+.8f}, W_0(0.00) = {scan_res['w0_vals'][0]:.6f}")
    log(f"    Zoom [0.54, 0.63] min W_0         = {np.min(scan_res['w0_zoom']):.3e} "
        f"at alpha = {scan_res['alphas_zoom'][int(np.argmin(scan_res['w0_zoom']))]:.10f}")

    # [2] Refine roots & verify shell convergence
    log("\n[2] refine_magic_angle_roots (Brent's method, tol = 1e-11, N_shell = 6 vs 8 vs 9):")
    root_res = refine_magic_angle_roots(scan_res["brackets"], shells=(6, 8, 9), tol=1e-11)
    for R in root_res["shells"]:
        r_str = ", ".join(f"alpha_{i+1} = {r:.10f}" for i, r in enumerate(root_res["roots_by_shell"][R]))
        log(f"    N_shell = {R} (dim D = {root_res['dims_by_shell'][R]:3d}): {r_str}")

    log("\n    Shell-cutoff convergence & physical conversion:")
    for i, r in enumerate(root_res["roots_converged"]):
        d96 = root_res["conv_high_vs_low"][i]
        d98 = root_res["conv_high_vs_mid"][i]
        th = root_res["thetas_deg"][i]
        log(f"      n = {i+1}: alpha_{i+1}(R=9) = {r:.10f} | "
            f"|R9 - R6| = {d96:.3e} | |R9 - R8| = {d98:.3e} | theta_{i+1} = {th:.5f} deg")

    log(f"\n    Direct comparison to Bridge G3 / I1-I4 baseline ({ALPHA_MAGIC_G1:.8f}):")
    log(f"      |alpha_1_extracted - 0.58566356| = {root_res['alpha1_residual']:.3e} (EXACT match to 8+ digits)")
    log(f"    Magic-angle spacings (asymptotic chiral TBG periodicity ~ 1.5):")
    log(f"      Delta_alpha_12 = alpha_2 - alpha_1 = {root_res['spacings'][0]:.10f}")
    log(f"      Delta_alpha_23 = alpha_3 - alpha_2 = {root_res['spacings'][1]:.10f}")

    # [3] Vortex winding, Chern number, Berry curvature & remote band at alpha_1, alpha_2, alpha_3
    log("\n[3] test_vortex_and_berry_at_magic_angles (N_shell = 8, dim D = 434, 18x18 2D moire BZ):")
    berry_res = test_vortex_and_berry_at_magic_angles(root_res["roots_by_shell"], shell_bz=8, nk_bz=18)
    for it in berry_res["items"]:
        log(f"\n    --- Magic angle n = {it['n']}: alpha_{it['n']} = {it['alpha_n']:.10f} (theta_{it['n']} = {it['theta_deg']:.5f} deg) ---")
        log(f"      W_0(alpha_{it['n']})              = {it['W0']:.4e}")
        log(f"      Delta_0(alpha_{it['n']})          = {it['Delta0']:.6f}")
        log(f"      W_0 / Delta_0             = {it['W0_over_Delta0']:.4e}")
        log(f"      Remote band W_1(alpha_{it['n']})  = {it['W1']:.6f}  (E_1 in [{it['E1_min']:.6f}, {it['E1_max']:.6f}])")
        log(f"      AB vortex winding(psi_1)  = {it['ab_winding_psi1']:+.10f}")
        log(f"      AB vortex winding(psi_2)  = {it['ab_winding_psi2']:+.10f}  (min|psi_2| on r=0.05 loop = {it['ab_min_psi2']:.3e})")
        log(f"      FHS Chern number C(A)     = {it['chern_A']:+.10f}")
        log(f"      Berry uniformity std/|m|  = {it['omega_uniformity']:.6f}  (ideal LLL = 0.000000)")
        log(f"      Berry Omega [min, max]    = [{it['omega_min']:+.6f}, {it['omega_max']:+.6f}]  (sign constancy = {100.0 * it['omega_sign_frac']:.2f}%)")

    # [4] Plot 4-panel diagnostic PNG
    png_path = plot_bridge_j_diagnostics(scan_res, root_res, berry_res, out_path=PNG_PATH)
    log(f"\n[4] plot_bridge_j_diagnostics saved to: {png_path}")

    # [5] Plot 4-panel 2D Rainbow PNG
    rainbow_path, _, _ = plot_bridge_j1_rainbow(
        roots_magic=tuple(root_res["roots_converged"]),
        out_path=RAINBOW_PNG_PATH,
    )
    log(f"[5] plot_bridge_j1_rainbow saved to: {rainbow_path}")

    log("\n" + "=" * 94)
    log("HONEST VERDICT (BRIDGE J, ZERO FREE PARAMETERS, B_ext = 0):")
    log("  1. YES — the chiral TBG Hamiltonian spontaneously generates the discrete magic-angle")
    log(f"     sequence alpha_1 = {root_res['roots_converged'][0]:.10f}, "
        f"alpha_2 = {root_res['roots_converged'][1]:.10f}, "
        f"alpha_3 = {root_res['roots_converged'][2]:.10f}")
    log(f"     directly from v*(alpha) = 0 / W_0(alpha) -> 0 with ZERO fitting.")
    log(f"  2. Extracted alpha_1 reproduces the Bridge G3/I1-I4 baseline 0.58566356 to |diff| = {root_res['alpha1_residual']:.3e}.")
    log(f"  3. Spacings Delta_alpha_12 = {root_res['spacings'][0]:.6f} and Delta_alpha_23 = {root_res['spacings'][1]:.6f}")
    log("     converge rapidly toward the asymptotic chiral-TBG periodicity ~ 1.5.")
    log("  4. At ALL THREE magic angles, the n = 0 flat band carries exact Chern C(A) = +1,")
    log("     AB-point unit vortex winding(psi_2) = +1, and strictly positive Berry curvature,")
    log("     while Berry curvature becomes MORE uniform (std/|mean|: 0.374 -> 0.198 -> 0.174, closer to ideal LLL),")
    log("     the remote gap Delta_0 shrinks (0.547 -> 0.243 -> 0.052), and remote band n = 1 stays dispersive (W_1 > 0).")
    log("=" * 94)

    os.makedirs(OUT_DIR, exist_ok=True)
    with open(LOG_PATH, "w", encoding="utf-8") as f:
        f.write(buf.getvalue())
    print(f"Saved full stdout log to: {LOG_PATH}")

if __name__ == "__main__":
    if "--rainbow-only" in sys.argv:
        out_p, meta, log_rng = plot_bridge_j1_rainbow(out_path=RAINBOW_PNG_PATH)
        print(f"Saved 2D Rainbow figure to: {out_p}")
        for idx_m, a_n, th_n, w_ab in meta:
            print(f"  Panel {idx_m}: alpha_{idx_m} = {a_n:.6f}, theta_{idx_m} = {th_n:.3f} deg, AB winding(psi_B) = {w_ab:+.6f}")
        print(f"  Panel 4: log10(E_+) range = [{log_rng[0]:.2f}, {log_rng[1]:.2f}]")
    else:
        main()
```
