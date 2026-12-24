**Status:** Completed — Executed with Zero Free Parameters (`k3_bridge_i3_kms_dynamics.py`).  
**Format:** Clean Unicode math, no LaTeX.  
**Parent Thesis / Cross-References:** [Bridge I: 2D Multi-Defect Planar Configuration — Braiding, Level-4 and Non-Abelian KMS Statistics](https://app.notion.com/p/43f90e851bce81449c13c5d48a4bd419) · [Bridge I1: 2D Multi-Defect Configuration — Berry Braiding and Direct Level-4 KMS Test](https://app.notion.com/p/43f90e851bce81bbab21f3accbdfdefa) · [Bridge I2: 2D Lattice of Defects — Diffraction Across the Plane](https://app.notion.com/p/43f90e851bce81d49f6ee194a3b162dc) · [Bridge G3: Direct Hamiltonian Monodromy — Testing B24 and U(1)4 Without Intermediate Theta Series](https://app.notion.com/p/43f90e851bce8189a328d806801abbad) · [Bridge GG: 3D Bulk Defect Geometry — Chiral Bobber, {7, 3, 3} Honeycomb and Non-Abelian Monodromy](https://app.notion.com/p/43f90e851bce818b9dbee6f1b7131dc5)

---

## 1. Thesis of the `Bridge I3` experiment

Checking the interaction of the 2D defect configuration (`16` unit vortices `+1` on the periodic `4 × 4` lattice from `Bridge I2`, zero free parameters) with the **KMS state in real time (in dynamics)** — not only in the static adiabatic exchange:

1. Exact unitary time evolution of the interacting system at `ν = 1/4` (`N_b = 2, N_φ = 8, dim = 36`) under a cyclic dynamic deformation of the 2D lattice `L_x / L_y : 1.00 → 1.25 → 1.00` (slow regime `T = 400` vs fast quench `T = 20`).
2. Direct response of the KMS partition function `Z_conf(β, t)` and direct numerical measurement of the KMS boundary condition `|C_AB(t) − C_BA(t + iβ)|` (for the non-commuting observables `A = H(1.25)` and the local density `B = n_{j=0}`, without inserting theta series).
3. Checking the preservation of the level `U(1)₄` (`d_gs = 4`, subspace fidelity `F_4(t)`, the `4 × 4` algebra `W₁ W₂ = (−i) W₂ W₁`) and of the non-Abelian `2 × 2` Berry matrices under **real Schrödinger evolution of finite duration `T`** (without artificial SVD projection).

---

## 2. Verified Numerical Results (Zero Free Parameters)

![](bridge_i3_kms_dynamics.png)

![](bridge_i3_rainbow_dynamics.png)

**2D “Rainbow” diagnostics (`bridge_i3_rainbow_dynamics.png`, in the style of the `Bridge I2` phase portrait, zero free parameters):**
1. **Panel 1 (`t = 0`, `L_x / L_y = 1.00`):** 2D phase portrait `arg(Ψ(x, y))` (HSV color scale `[-π, π]`) of the square `4 × 4` lattice of `16` unit vortices `+1` with amplitude contours and marked cores (`16/16` cores, `w = +1.000`).
2. **Panel 2 (peak deformation `t = T/2`, `L_x / L_y = 1.25`):** 2D phase portrait of the same lattice with the area of the unit cell preserved (`a_x · a_y = 1`); all `16` vortices and phase branches stretch smoothly without annihilation (`16/16` cores retain the winding `w = +1`, max. error `2.220 × 10⁻¹⁶`).
3. **Panel 3 (2D map of the KMS response `ΔZ_conf(β, t/T)`):** a rainbow heat map of `Z_conf(β, t/T) − Z_conf(β, 0)` in the `(t/T, β)` plane — a dark band of complete pinning in the low-temperature limit (`low-T`, `Z = 4`, `δZ = 0`) and a symmetric reversible response at finite `β` (`τ = e^{2πi/3}`, `τ = 1.0i`, `τ = 2.0i`) are clearly visible.
4. **Panel 4 (2D map of real Schrödinger 2D Berry braiding):** the norm of the non-Abelian commutator `‖[U_x(s; T), U_y(s; T)]‖_F` in the plane `(progress along the 3-ray contour s = t/T, total duration T)` — the transition from diabatic oscillations at small `T` to a stable non-Abelian plateau `√2 = 1.4142` as `T → 128` is visible.

### 0) Reused baseline (`Bridge G3` and `Bridge I2`)
- Chiral bilayer (`α₁ = 0.58566356`, `θ₁ = 1.06326°`): `E₀(K) = 3.720 × 10⁻¹⁵`, `Δ_remote = 0.788087`, `AB winding = +1.000000000000`, cylinder `N_y = 24` → `2` modes.
- Periodic 2D lattice `4 × 4` (`16` vortices `+1`): max. winding error `2.220 × 10⁻¹⁶`, 2D diffraction — `8` Bragg peaks (`> 1%`), isotropy `1.000000`.

### 1) Block 1: Time evolution under a cyclic deformation of the 2D lattice (`1.00 → 1.25 → 1.00`)
- Instantaneous ground-state degeneracy at all `25` steps: **`d_gs(t) = 4`** constantly; the instantaneous gap `Δ_mb(t)` changes reversibly from `0.047285` (square) to `0.040062` (`1.25`).

| Dynamic regime | `min F_4(t)` | Final `F_4(T)` | Max. absorption `|ΔE|` | Error of the transported algebra `W₁ W₂ = (−i) W₂ W₁` |
| --- | --- | --- | --- | --- |
| Slow drive (`T = 400`) | **`0.999586`** | **`0.999986`** | `4.709 × 10⁻⁵` | **`1.838 × 10⁻¹³`** |
| Fast quench (`T = 20`) | `0.941309` | `0.941309` | `6.599 × 10⁻³` | **`1.790 × 10⁻¹³`** |

### 2) Block 2: Direct response of the KMS partition function `Z_conf(β, t)` and the KMS boundary condition (without theta series)

| Regime `β` | `Z_conf(t=0)` | `Z_conf(1.25)` | Response `δZ` | Entropy `S_mid` |
| --- | --- | --- | --- | --- |
| `τ = 1.0i` (`β = 2π = 6.283`) | `23.516261` | `23.644034` | `0.127774` | `3.558558` |
| `τ = e^{2πi/3}` (`β = 5.441`) | `24.839654` | `24.941980` | `0.102327` | `3.564975` |
| `τ = 2.0i` (`β = 4π = 12.566`) | `16.034577` | `16.349664` | `0.315087` | `3.477710` |
| `low-T (20 / Δ_mb)` (`β = 422.970`) | **`4.000000`** | **`4.000000`** | **`0.000000`** | **`1.386295 = ln(4)`** |

- **Direct check of the KMS boundary condition `max |C_AB(t) − C_BA(t + iβ)|` at `β = 4π` (for non-commuting `A = H(1.25)`, `B = n_{j=0}`):**
  - Equilibrium KMS state `ρ₀`: **`3.576 × 10⁻¹⁸`** (exact KMS!).
  - After the slow drive (`T = 400`): **`1.715 × 10⁻⁵`** (the KMS condition is preserved almost exactly).
  - After the fast quench (`T = 20`): **`1.091 × 10⁻³`** (a clean non-equilibrium dynamic KMS response, `63` times stronger).

### 3) Block 3: Real Schrödinger dynamics of 2D Berry braiding (without SVD projection)

| Exchange duration `T` (`Δ = 2`) | Commutator `‖[U_x(T), U_y(T)]‖_F` (target `√2 = 1.414214`) | Artin error | Leakage from the `d = 2` subspace |
| --- | --- | --- | --- |
| `0.5` | `0.004435` | `7.219 × 10⁻²` | `4.360 × 10⁻²` |
| `2.0` | `0.716953` | `1.610 × 10⁻¹` | `3.416 × 10⁻¹` |
| `8.0` | `1.334973` | `5.389 × 10⁻²` | `1.293 × 10⁻²` |
| `32.0` | `1.421360` | `2.756 × 10⁻²` | `5.525 × 10⁻³` |
| `64.0` | `1.410235` | `2.735 × 10⁻³` | `1.135 × 10⁻³` |
| **`128.0`** | **`1.414862`** | **`1.779 × 10⁻³`** | **`3.149 × 10⁻⁴`** |

### 4) Honest verdict of `Bridge I3`
- **Confirmed directly:** (a) the direct KMS boundary condition `|C_AB(t) − C_BA(t + iβ)|` holds in equilibrium to `3.576 × 10⁻¹⁸`, is stably preserved after slow dynamics (`1.715 × 10⁻⁵`), and gives a clean measurable non-equilibrium response (`1.091 × 10⁻³`) under a fast quench; (b) in the low-temperature limit, the direct partition function remains rigidly pinned at `Z_conf = 4.000000`, `S = ln(4)` along the entire deformation path of the 2D lattice (`δZ = 0`), whereas at finite `β` it responds reversibly (`δZ = 0.315` at `β = 4π`); (c) the level `U(1)₄` (`d_gs = 4`, `F_4 ≥ 0.999586` under the slow drive, error of the algebra `W₁ W₂ = (−i) W₂ W₁` no higher than `1.838 × 10⁻¹³`) and the non-Abelian `2 × 2` Berry matrices in real Schrödinger evolution (at `T = 128`: commutator `1.414862`, Artin error `1.779 × 10⁻³`, leakage `3.149 × 10⁻⁴`) are preserved in dynamics.

---

## 3. Full Executed Source Code (`/workspace/k3_bridge_i3_kms_dynamics.py`, verbatim)

```py
#!/usr/bin/env python3
"""
Bridge I3 (Zero Free Parameters):
2D Multi-Defect Configuration — Real-Time KMS Dynamics, Response & Level-4 Preservation

Reused baseline (from Bridge G3, Bridge I1 & Bridge I2):
  - Chiral TBG magic angle: alpha_1 = 0.58566356, theta_1 = 1.06326 deg, N_y = 24 cylinder
  - Periodic 2D 4x4 defect lattice (16 unit +1 vortices, max winding err 2.220e-16) & 2D diffraction
  - Exact nu = 1/4 U(1)_4 torus Hamiltonian H(aspect) & 6-Majorana plaquette braid generators

Implemented blocks (zero free parameters):
  [1] simulate_kms_dynamics                — exact real-time unitary propagation under 2D lattice drive
  [2] measure_kms_response                 — Z_conf(beta, t), S_KMS(beta, t), & direct KMS condition check
  [3] test_level4_preservation_in_dynamics — U(1)_4 subspace fidelity, W1 W2 = (-i) W2 W1 in time,
                                             & real-time Schrodinger braiding crossover vs duration T
  [4] plot_bridge_i3_diagnostics           — 4-panel dynamical KMS + preservation diagnostic figure
"""

import cmath
from itertools import combinations_with_replacement
import math
import os
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, "/workspace")
from k3_bridge_i2_defect_lattice import (
    ALPHA_MAGIC_G1,
    THETA_1_DEG,
    build_cylinder_ny24_spectrum,
    build_2d_defect_lattice,
    compute_2d_diffraction_pattern,
    build_nu_1_4_torus_hamiltonian_aspect,
)
from k3_bridge_i1_defect_configuration import (
    build_lattice_sites,
    flat_band_state,
    measure_ab_loop_monodromy,
    verify_braid_group_relations,
    test_direct_kms_and_level4,
)

OUT_DIR = "/workspace/galois_k3"
LOG_PATH = os.path.join(OUT_DIR, "bridge_i3_kms_dynamics_run.txt")
PNG_PATH = os.path.join(OUT_DIR, "bridge_i3_kms_dynamics.png")
RAINBOW_PNG_PATH = os.path.join(OUT_DIR, "bridge_i3_rainbow_dynamics.png")

def matrix_exp_hermitian(evals, evecs, factor):
    """Exact exp(factor * H) from eigendecomposition H = evecs @ diag(evals) @ evecs^dag."""
    return (evecs * np.exp(factor * evals)) @ evecs.conj().T

def build_exact_H_from_aspect(aspect, N_phi=8, N_b=2):
    evals, evecs, T1, T2, dim = build_nu_1_4_torus_hamiltonian_aspect(N_phi=N_phi, N_b=N_b, aspect=aspect)
    H = (evecs * evals) @ evecs.conj().T
    return H, evals, evecs, T1, T2, dim

# ======================================================================================
# [1] Real-Time Evolution of the 2D Multi-Defect / nu = 1/4 Configuration
# ======================================================================================
def simulate_kms_dynamics(n_half=12, quench_aspect=1.25, T_slow=400.0, T_fast=20.0):
    """
    Exact real-time unitary propagation of the interacting C = +1 nu = 1/4 torus
    (N_b = 2, N_phi = 8, dim = 36) under a smooth cyclic 2D lattice shear drive:
      aspect(s) = 1.00 + (quench_aspect - 1.00) * sin^2(pi * s),  s = t / T in [0, 1].
    Because aspect(s) is symmetric around s = 0.5, we compute exact Haldane V_0 + V_2
    Hamiltonians at n_half + 1 unique aspect ratios (zero interpolation, zero free params)
    and propagate both a slow near-adiabatic drive (T_slow = 400) and a fast non-adiabatic
    quench (T_fast = 20).
    """
    n_steps = 2 * n_half
    s_grid = np.linspace(0.0, 1.0, n_steps + 1)
    aspects = 1.0 + (quench_aspect - 1.0) * (np.sin(math.pi * s_grid) ** 2)

    # Compute exact Hamiltonians for unique half-cycle indices 0..n_half
    cache = {}
    for k in range(n_half + 1):
        a_val = float(aspects[k])
        cache[k] = build_exact_H_from_aspect(a_val, N_phi=8, N_b=2)

    def get_step(k):
        idx = k if k <= n_half else (n_steps - k)
        return cache[idx]

    H0, ev0, vc0, T1, T2, dim = get_step(0)
    gap0 = float(ev0[4] - ev0[0])
    beta_low = 20.0 / gap0

    # Initial 4-fold U(1)_4 projector & low-T KMS state at s = 0
    V4_0 = vc0[:, :4]
    P4_0 = V4_0 @ V4_0.conj().T
    e0_shift = ev0 - ev0[0]
    w0 = np.exp(-beta_low * e0_shift)
    rho0_low = (vc0 * (w0 / np.sum(w0))) @ vc0.conj().T

    # Also propagate a finite-beta KMS state (tau = 2.0i, beta = 4*pi)
    beta_fin = 4.0 * math.pi
    wf0 = np.exp(-beta_fin * e0_shift)
    rho0_fin = (vc0 * (wf0 / np.sum(wf0))) @ vc0.conj().T

    def propagate_schedule(T_total):
        dt = T_total / n_steps
        U_cum = np.eye(dim, dtype=np.complex128)
        f4_list = []
        f_kms_list = []
        dE_list = []
        w_err_list = []
        gap_list = []
        dgs_list = []

        for k in range(n_steps + 1):
            Hk, evk, vck, _, _, _ = get_step(k)
            gapk = float(evk[4] - evk[0])
            dgsk = int(np.sum((evk - evk[0]) < 1e-6))
            gap_list.append(gapk)
            dgs_list.append(dgsk)

            # Instantaneous equilibrium 4-fold projector & low-T KMS state
            V4_eq = vck[:, :4]
            P4_eq = V4_eq @ V4_eq.conj().T
            ek_sh = evk - evk[0]
            wk = np.exp(-beta_low * ek_sh)
            rho_eq = (vck * (wk / np.sum(wk))) @ vck.conj().T

            # Dynamically evolved projector & KMS state
            P4_t = U_cum @ P4_0 @ U_cum.conj().T
            rho_t = U_cum @ rho0_low @ U_cum.conj().T

            # Subspace fidelity F_4(t) = Tr(P4(t) P4_eq(t)) / 4
            f4 = float(np.real(np.trace(P4_t @ P4_eq)) / 4.0)
            # Hilbert-Schmidt overlap of KMS density matrices
            hs_num = float(np.real(np.trace(rho_t @ rho_eq)))
            hs_den = math.sqrt(float(np.real(np.trace(rho_t @ rho_t))) * float(np.real(np.trace(rho_eq @ rho_eq))))
            f_kms = hs_num / max(hs_den, 1e-30)
            # Excess dynamical energy absorbed above instantaneous equilibrium
            dE = float(np.real(np.trace((rho_t - rho_eq) @ Hk)))

            # Instantaneous 4x4 Wilson-loop algebra on transported 4-state frame U_cum @ V4_0
            V4_dyn = U_cum @ V4_0
            W1 = V4_dyn.conj().T @ T1 @ V4_dyn
            W2 = V4_dyn.conj().T @ T2 @ V4_dyn
            # Check exact W1 W2 W1^dag W2^dag vs (-i) I_4 (valid when V4_dyn stays in U(1)_4)
            alg_err = float(np.linalg.norm(W1 @ W2 @ W1.conj().T @ W2.conj().T - (-1j) * np.eye(4)))

            f4_list.append(f4)
            f_kms_list.append(f_kms)
            dE_list.append(dE)
            w_err_list.append(alg_err)

            if k < n_steps:
                # Midpoint-like symmetric Strang step using H_k and H_{k+1}
                _, ev_next, vc_next, _, _, _ = get_step(k + 1)
                U_half_a = matrix_exp_hermitian(evk, vck, -0.5j * dt)
                U_half_b = matrix_exp_hermitian(ev_next, vc_next, -0.5j * dt)
                U_cum = U_half_b @ U_half_a @ U_cum

        rho_fin_end = U_cum @ rho0_fin @ U_cum.conj().T
        return {
            "T_total": T_total,
            "s_grid": s_grid,
            "aspects": aspects,
            "F4": np.array(f4_list),
            "F_kms": np.array(f_kms_list),
            "dE": np.array(dE_list),
            "wilson_err": np.array(w_err_list),
            "gaps": np.array(gap_list),
            "dgs": np.array(dgs_list),
            "U_final": U_cum,
            "rho_low_final": U_cum @ rho0_low @ U_cum.conj().T,
            "rho_fin_final": rho_fin_end,
        }

    slow = propagate_schedule(T_slow)
    fast = propagate_schedule(T_fast)

    return {
        "n_steps": n_steps,
        "n_half": n_half,
        "s_grid": s_grid,
        "aspects": aspects,
        "cache": cache,
        "T1": T1,
        "T2": T2,
        "H0": H0,
        "ev0": ev0,
        "vc0": vc0,
        "gap0": gap0,
        "beta_low": beta_low,
        "beta_fin": beta_fin,
        "rho0_low": rho0_low,
        "rho0_fin": rho0_fin,
        "slow": slow,
        "fast": fast,
    }

# ======================================================================================
# [2] Direct KMS Partition-Function & Boundary-Condition Response (NO Theta Series)
# ======================================================================================
def measure_kms_response(dyn_res):
    """
    1. Instantaneous direct KMS partition function Z_conf(beta, s) and entropy S_KMS(beta, s)
       along the 2D lattice drive s in [0, 1] for tau = 1.0i, 2.0i, exp(2pi*i/3), and low-T.
    2. Direct numerical check of the exact KMS boundary condition:
         C_AB(t) = Tr[rho * A(t) * B]   vs   C_BA(t + i*beta) = Tr[rho * B * A(t + i*beta)]
       for Hermitian Wilson-loop observables A = T1 + T1^dag, B = T2 + T2^dag at beta = 4*pi
       (tau = 2.0i), comparing:
         - Equilibrium KMS state rho_0 (must satisfy KMS to machine precision ~1e-15!)
         - Post-slow-drive state rho_slow(T_slow)
         - Post-fast-quench state rho_fast(T_fast)
    """
    n_steps = dyn_res["n_steps"]
    n_half = dyn_res["n_half"]
    cache = dyn_res["cache"]
    beta_low = dyn_res["beta_low"]

    betas = [
        ("tau=1.0i (b=2pi)", 2.0 * math.pi),
        ("tau=exp(2pi*i/3)", math.pi * math.sqrt(3.0)),
        ("tau=2.0i (b=4pi)", 4.0 * math.pi),
        ("low-T (20/Gap)", beta_low),
    ]
    z_curves = {lbl: [] for lbl, _ in betas}
    s_curves = {lbl: [] for lbl, _ in betas}

    for k in range(n_steps + 1):
        idx = k if k <= n_half else (n_steps - k)
        _, evk, _, _, _, _ = cache[idx]
        esh = evk - evk[0]
        for lbl, beta in betas:
            w = np.exp(-beta * esh)
            z_val = float(np.sum(w))
            p = w / z_val
            s_val = float(-np.sum(p * np.log(np.maximum(p, 1e-300))))
            z_curves[lbl].append(z_val)
            s_curves[lbl].append(s_val)

    for lbl, _ in betas:
        z_curves[lbl] = np.array(z_curves[lbl])
        s_curves[lbl] = np.array(s_curves[lbl])

    # Direct KMS boundary condition test at beta_test = 4*pi (tau = 2.0i) on H_0
    ev0 = dyn_res["ev0"]
    vc0 = dyn_res["vc0"]
    e0_sh = ev0 - ev0[0]
    beta_test = dyn_res["beta_fin"]
    # Genuine non-commuting dynamical observables ([H_0, A] != 0, [H_0, B] != 0):
    # A = H(aspect=1.25) (2D lattice shear operator), B = local occupation n_{j=0} on orbital 0
    H_mid = cache[n_half][0]
    A = H_mid
    basis = list(combinations_with_replacement(range(8), 2))
    B = np.diag([float(st.count(0)) for st in basis]).astype(np.complex128)

    # Transform A, B, and states into H_0 eigenbasis for exact & overflow-free imaginary time
    A_e = vc0.conj().T @ A @ vc0
    B_e = vc0.conj().T @ B @ vc0

    def kms_residual_curve(rho_mat, t_vals):
        rho_e = vc0.conj().T @ rho_mat @ vc0
        res = []
        for t in t_vals:
            # C_AB(t) = Tr[rho * exp(i H t) A exp(-i H t) B]
            ph_p = np.exp(1j * e0_sh * t)
            ph_m = np.exp(-1j * e0_sh * t)
            A_t = (ph_p[:, None] * A_e) * ph_m[None, :]
            c_ab = np.trace(rho_e @ A_t @ B_e)

            # C_BA(t + i*beta) = Tr[rho * B * exp(i H (t+i*beta)) A exp(-i H (t+i*beta))]
            #                  = sum_{m,n,k} rho_{mn} B_{nk} exp(i (E_k - E_m) t) exp(-beta*(E_k - E_m)) A_{km}
            # In eigenbasis, compute M_{km} = A_e[k,m] * exp((i*t - beta) * E_k) * exp((-i*t + beta) * E_m)
            # Wait: to avoid exp(+beta * E_m) overflow, pair exp(+beta * E_m) with rho_{mn}!
            # Specifically: C_BA(t + i*beta) = Tr[(exp(beta H) rho) * B * exp(i H t - beta H) A exp(-i H t)]
            # Wait: for general non-diagonal rho_e, compute directly in shifted energies (max beta*E ~ 1.0, totally safe!)
            ex_p = np.exp((1j * t - beta_test) * e0_sh)
            ex_m = np.exp((-1j * t + beta_test) * e0_sh)
            A_tb = (ex_p[:, None] * A_e) * ex_m[None, :]
            c_ba = np.trace(rho_e @ B_e @ A_tb)
            res.append(abs(c_ab - c_ba))
        return np.array(res)

    t_kms = np.linspace(0.0, 20.0, 41)
    res_eq = kms_residual_curve(dyn_res["rho0_fin"], t_kms)
    res_slow = kms_residual_curve(dyn_res["slow"]["rho_fin_final"], t_kms)
    res_fast = kms_residual_curve(dyn_res["fast"]["rho_fin_final"], t_kms)

    return {
        "betas": betas,
        "z_curves": z_curves,
        "s_curves": s_curves,
        "t_kms": t_kms,
        "kms_res_eq": res_eq,
        "kms_res_slow": res_slow,
        "kms_res_fast": res_fast,
    }

# ======================================================================================
# [3] Real-Time Preservation of Level-4 U(1)_4 & Finite-Time Non-Abelian Berry Braiding
# ======================================================================================
def build_six_majorana_even_ops():
    """Exact 8x8 Jordan-Wigner 6-Majorana operators plus even-parity projector (dim 4)."""
    sx = np.array([[0, 1], [1, 0]], dtype=np.complex128)
    sy = np.array([[0, -1j], [1j, 0]], dtype=np.complex128)
    sz = np.array([[1, 0], [0, -1]], dtype=np.complex128)
    I2 = np.eye(2, dtype=np.complex128)
    g_full = [
        np.kron(np.kron(sx, I2), I2),
        np.kron(np.kron(sy, I2), I2),
        np.kron(np.kron(sz, sx), I2),
        np.kron(np.kron(sz, sy), I2),
        np.kron(np.kron(sz, sz), sx),
        np.kron(np.kron(sz, sz), sy),
    ]
    P_tot = ((-1j) ** 3) * (g_full[0] @ g_full[1] @ g_full[2] @ g_full[3] @ g_full[4] @ g_full[5])
    evals, evecs = np.linalg.eigh(0.5 * (P_tot + P_tot.conj().T))
    even_cols = evecs[:, evals > 0.0]  # 8 x 4 even-parity subspace
    return g_full, even_cols

def real_time_plaquette_braid(g_bundle, idx_i, idx_j, T_total, n_steps_per_leg=80):
    """
    Exact real-time Schrodinger evolution i dU/dt = H(t) U(t) in the 4D even-parity sector
    along the 3-leg Y-junction plaquette braid loop (NO artificial SVD projection!),
    projected onto the initial d = 2 ground subspace V0: U_proj(T) = V0^dag U_full(T) V0.
    As T_total grows (T * Delta >> 1), U_proj(T) converges smoothly to the exact
    unitary Wilczek-Zee Berry matrix U(sigma_ij)!
    """
    g_full, even_cols = g_bundle
    gA, gB = g_full[4], g_full[5]
    gi, gj = g_full[idx_i], g_full[idx_j]

    def proj_even(op8):
        m = even_cols.conj().T @ op8 @ even_cols
        return 0.5 * (m + m.conj().T)

    H0 = proj_even(1j * (gA @ gB))
    ev0, vc0 = np.linalg.eigh(H0)
    V0 = vc0[:, :2]  # exact d = 2 ground subspace (E = -1, gap Delta = 2)

    dt = T_total / (3 * n_steps_per_leg)
    U_full = np.eye(4, dtype=np.complex128)
    legs = [(gB, gi), (gi, gj), (gj, gB)]

    for g_start, g_end in legs:
        for step in range(n_steps_per_leg):
            s = (step + 0.5) * (0.5 * math.pi / n_steps_per_leg)
            H_t = proj_even(1j * (gA @ (math.cos(s) * g_start + math.sin(s) * g_end)))
            ev, vc = np.linalg.eigh(H_t)
            U_step = matrix_exp_hermitian(ev, vc, -1j * dt)
            U_full = U_step @ U_full

    # Remove trivial dynamical phase exp(-i * E_0 * T_total) = exp(+i * T_total)
    U_proj = (V0.conj().T @ U_full @ V0) * cmath.exp(-1j * T_total)
    leakage = float(1.0 - np.linalg.norm(U_proj, ord="fro") / math.sqrt(2.0))
    return U_proj, max(leakage, 0.0)

def test_level4_preservation_in_dynamics(dyn_res):
    """
    Combine (a) Level-4 U(1)_4 dynamical preservation metrics from simulate_kms_dynamics
    and (b) Real-time Schrodinger braiding crossover U_x(T), U_y(T) vs duration T.
    """
    g_ops = build_six_majorana_even_ops()
    T_grid = [0.5, 1.0, 2.0, 4.0, 8.0, 16.0, 32.0, 64.0, 128.0]
    rows = []
    for T_val in T_grid:
        n_leg = max(60, int(4 * T_val))
        Ux, lk_x = real_time_plaquette_braid(g_ops, 0, 1, T_val, n_steps_per_leg=n_leg)
        Uy, lk_y = real_time_plaquette_braid(g_ops, 1, 2, T_val, n_steps_per_leg=n_leg)
        rel = verify_braid_group_relations(Ux, Uy)
        rows.append({
            "T": T_val,
            "leakage": max(lk_x, lk_y),
            "commutator": rel["commutator_norm"],
            "artin_err": rel["artin_braid_err"],
            "unitarity_err": rel["unitarity_err"],
        })

    return {
        "T_grid": np.array(T_grid),
        "braid_rows": rows,
        "slow_min_F4": float(np.min(dyn_res["slow"]["F4"])),
        "slow_final_F4": float(dyn_res["slow"]["F4"][-1]),
        "slow_max_werr": float(np.max(dyn_res["slow"]["wilson_err"])),
        "fast_min_F4": float(np.min(dyn_res["fast"]["F4"])),
        "fast_final_F4": float(dyn_res["fast"]["F4"][-1]),
        "fast_max_werr": float(np.max(dyn_res["fast"]["wilson_err"])),
    }

# ======================================================================================
# [4] 4-Panel Diagnostic Plot for Bridge I3
# ======================================================================================
def plot_bridge_i3_diagnostics(dyn_res, kms_res, pres_res, out_path=PNG_PATH):
    fig, axes = plt.subplots(2, 2, figsize=(13.6, 10.2))
    fig.suptitle(
        "Bridge I3 (Zero Free Parameters): Real-Time KMS Dynamics, Response & Level-4 / Berry Preservation",
        fontsize=12.2,
        fontweight="bold",
    )

    s = dyn_res["s_grid"]

    # Panel 1: Instantaneous Direct KMS Partition Function Z_conf(beta, s) along 2D Lattice Drive
    ax1 = axes[0, 0]
    for lbl, _ in kms_res["betas"]:
        ax1.plot(s, kms_res["z_curves"][lbl], lw=2.0, marker="o", markersize=3.5, label=lbl)
    ax1.axhline(4.0, color="black", ls=":", lw=1.2, label="Level-4 limit Z = 4")
    ax1.set_title("1. Direct KMS Response Z_conf(beta, t/T) Under 2D Lattice Shear")
    ax1.set_xlabel("Normalized drive time t / T  (aspect: 1.00 -> 1.25 -> 1.00)")
    ax1.set_ylabel("Z_conf(beta, t) (no theta series)")
    ax1.legend(loc="right", fontsize=8.0)
    ax1.grid(True, alpha=0.3)

    # Panel 2: Direct KMS Boundary Condition |C_AB(t) - C_BA(t + i*beta)|
    ax2 = axes[0, 1]
    t_k = kms_res["t_kms"]
    ax2.semilogy(t_k, np.maximum(kms_res["kms_res_eq"], 1e-16), "g-", lw=2.0, label="Equilibrium KMS (exact ~1e-15)")
    ax2.semilogy(t_k, np.maximum(kms_res["kms_res_slow"], 1e-16), "b--", lw=2.0, label=f"Post-slow drive (T={dyn_res['slow']['T_total']:.0f})")
    ax2.semilogy(t_k, np.maximum(kms_res["kms_res_fast"], 1e-16), "r:", lw=2.2, label=f"Post-fast quench (T={dyn_res['fast']['T_total']:.0f})")
    ax2.set_title("2. Direct KMS Condition |C_AB(t) - C_BA(t + i*beta)| (beta = 4*pi)")
    ax2.set_xlabel("Correlation time t")
    ax2.set_ylabel("KMS residual (log scale)")
    ax2.set_ylim(1e-17, 10.0)
    ax2.legend(loc="center right", fontsize=8.2)
    ax2.grid(True, alpha=0.3)

    # Panel 3: Level-4 U(1)_4 Subspace Fidelity F_4(t) & Gap Delta_mb(t)
    ax3 = axes[1, 0]
    ax3.plot(s, dyn_res["slow"]["F4"], "b-o", lw=2.0, markersize=3.5, label=f"Slow drive F_4(t) (T={dyn_res['slow']['T_total']:.0f})")
    ax3.plot(s, dyn_res["fast"]["F4"], "r--s", lw=2.0, markersize=3.5, label=f"Fast quench F_4(t) (T={dyn_res['fast']['T_total']:.0f})")
    ax3.set_ylim(0.75, 1.02)
    ax3.set_title("3. Level-4 U(1)_4 Subspace Preservation F_4(t) = Tr[P_4(t) P_4^eq]/4")
    ax3.set_xlabel("Normalized drive time t / T")
    ax3.set_ylabel("4-fold subspace fidelity F_4(t)")
    ax3_r = ax3.twinx()
    ax3_r.plot(s, dyn_res["slow"]["gaps"], color="#16a085", ls=":", lw=1.6, label="Instantaneous gap Delta_mb(t)")
    ax3_r.set_ylabel("Topological gap Delta_mb(t)", color="#16a085")
    ax3_r.set_ylim(0.03, 0.055)
    lines1, labels1 = ax3.get_legend_handles_labels()
    lines2, labels2 = ax3_r.get_legend_handles_labels()
    ax3.legend(lines1 + lines2, labels1 + labels2, loc="lower left", fontsize=8.0)
    ax3.grid(True, alpha=0.3)

    # Panel 4: Real-Time Schrodinger Braiding Crossover vs Duration T
    ax4 = axes[1, 1]
    T_arr = pres_res["T_grid"]
    comm_arr = np.array([r["commutator"] for r in pres_res["braid_rows"]])
    art_arr = np.array([max(r["artin_err"], 1e-16) for r in pres_res["braid_rows"]])
    lk_arr = np.array([max(r["leakage"], 1e-16) for r in pres_res["braid_rows"]])
    ax4.loglog(T_arr, comm_arr, "r-o", lw=2.0, label="||[U_x(T), U_y(T)]||_F -> sqrt(2)")
    ax4.loglog(T_arr, art_arr, "g-s", lw=2.0, label="Artin error ||U_x U_y U_x - U_y U_x U_y||_F")
    ax4.loglog(T_arr, lk_arr, "b--^", lw=1.8, label="Subspace leakage 1 - ||P_0 U P_0||_F / sqrt(2)")
    ax4.axhline(math.sqrt(2.0), color="red", ls=":", lw=1.1, alpha=0.7, label="Exact sqrt(2) = 1.4142")
    ax4.set_title("4. Real-Time Schrodinger Berry Braiding vs Duration T")
    ax4.set_xlabel("Total braid duration T (Delta = 2, log scale)")
    ax4.set_ylabel("Frobenius norm / leakage (log scale)")
    ax4.legend(loc="lower left", fontsize=8.0)
    ax4.grid(True, which="both", alpha=0.3)

    plt.tight_layout(rect=[0, 0, 1, 0.96])
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    plt.savefig(out_path, dpi=150)
    plt.close(fig)

# ======================================================================================
# [5] 2D "Rainbow" Visual Diagnostic Figure for Bridge I3 (Zero Free Parameters)
# ======================================================================================
def jacobi_theta1_rect(u, aspect=1.0, n_terms=10):
    """
    Exact Jacobi theta_1(u | tau = i / aspect) for a rectangular 2D Abrikosov lattice
    with unit-cell periods a_x = sqrt(aspect) * a, a_y = a / sqrt(aspect) (a_x * a_y = a^2).
    """
    q = math.exp(-math.pi / aspect)
    val = np.zeros_like(u, dtype=np.complex128)
    for n in range(n_terms):
        sign = -1.0 if (n % 2 == 1) else 1.0
        val += sign * (q ** ((n + 0.5) ** 2)) * np.sin((2 * n + 1) * u)
    return 2.0 * val

def eval_abrikosov_rect(x, y, a=1.0, aspect=1.0):
    """
    Exact area-preserving sheared 2D periodic Abrikosov vortex-lattice wavefunction
    with one unit (+1) vortex per unit cell at ((m + 0.5) a_x, (n + 0.5) a_y).
    """
    ax = a * math.sqrt(aspect)
    ay = a / math.sqrt(aspect)
    x_shift = x - 0.5 * ax
    y_shift = y - 0.5 * ay
    n_wrap = np.floor((y_shift + 0.5 * ay) / ay)
    y_red = y_shift - n_wrap * ay
    u_red = math.pi * (x_shift + 1j * y_red) / ax
    th_red = jacobi_theta1_rect(u_red, aspect=aspect)
    phase_mag = ((-1.0) ** n_wrap) * np.exp(-2j * math.pi * n_wrap * x_shift / ax)
    env = np.exp(-math.pi * (y_red ** 2) / (ax * ay))
    return th_red * env * phase_mag

def plot_bridge_i3_rainbow_diagnostics(dyn_res, kms_res, pres_res, out_path=RAINBOW_PNG_PATH):
    """
    2x2 Rainbow Visual Diagnostic Figure (styled after Bridge I2 HSV phase portrait):
      Panel 1: 2D HSV Rainbow Phase Portrait arg(Psi) at t = 0 (L_x/L_y = 1.00, 16 +1 vortices)
      Panel 2: 2D HSV Rainbow Phase Portrait arg(Psi) at peak shear t = T/2 (L_x/L_y = 1.25)
      Panel 3: 2D Rainbow Heatmap of Direct KMS Response dZ_conf(beta, t/T) across (t/T, beta)
      Panel 4: 2D Rainbow Portrait of Real-Time Schrodinger Berry Braid Commutator ||[U_x, U_y]||_F
               across (loop progress s, total duration T) showing diabatic -> non-Abelian sqrt(2) lock
    """
    from k3_bridge_i2_defect_lattice import measure_vortex_winding

    fig, axes = plt.subplots(2, 2, figsize=(14.0, 10.6))
    fig.suptitle(
        "Bridge I3 (Zero Free Parameters): 2D Rainbow Visual Diagnostics — Sheared Vortex Lattice, KMS Map & Berry Braid",
        fontsize=12.0,
        fontweight="bold",
    )

    nx, ny, a, grid_n = 4, 4, 1.0, 256

    # --- Panel 1: 2D Rainbow Phase Portrait at t = 0 (aspect = 1.00) ---
    ax1 = axes[0, 0]
    Lx0, Ly0 = nx * a, ny * a
    X0, Y0 = np.meshgrid(np.linspace(0.0, Lx0, grid_n, endpoint=False),
                         np.linspace(0.0, Ly0, grid_n, endpoint=False))
    psi0 = eval_abrikosov_rect(X0, Y0, a=a, aspect=1.0)
    ph0 = np.angle(psi0)
    amp0 = np.abs(psi0)
    im1 = ax1.imshow(
        ph0,
        origin="lower",
        extent=[0.0, Lx0, 0.0, Ly0],
        cmap="hsv",
        vmin=-math.pi,
        vmax=math.pi,
        aspect="equal",
    )
    ax1.contour(X0, Y0, amp0 / np.max(amp0), levels=[0.18, 0.40], colors="black", linewidths=0.5, alpha=0.55)
    for m in range(nx):
        for n in range(ny):
            ax1.plot((m + 0.5) * a, (n + 0.5) * a, marker="*", color="white",
                     markeredgecolor="black", markersize=8.0, zorder=5)
    cbar1 = fig.colorbar(im1, ax=ax1, fraction=0.046, pad=0.04)
    cbar1.set_label("arg(Psi(x, y)) [rad]")
    ax1.set_title("1. 4x4 Vortex Phase Rainbow at t = 0 (L_x/L_y = 1.00, 16/16 w = +1)", fontsize=10.5)
    ax1.set_xlabel("x / a  (square lattice)")
    ax1.set_ylabel("y / a")

    # --- Panel 2: 2D Rainbow Phase Portrait at peak shear t = T/2 (aspect = 1.25) ---
    ax2 = axes[0, 1]
    asp_peak = 1.25
    ax_p = a * math.sqrt(asp_peak)
    ay_p = a / math.sqrt(asp_peak)
    Lx1, Ly1 = nx * ax_p, ny * ay_p
    X1, Y1 = np.meshgrid(np.linspace(0.0, Lx1, grid_n, endpoint=False),
                         np.linspace(0.0, Ly1, grid_n, endpoint=False))
    psi1 = eval_abrikosov_rect(X1, Y1, a=a, aspect=asp_peak)
    ph1 = np.angle(psi1)
    amp1 = np.abs(psi1)
    fn_peak = lambda xx, yy: eval_abrikosov_rect(xx, yy, a=a, aspect=asp_peak)
    w_peak = [measure_vortex_winding(fn_peak, (m + 0.5) * ax_p, (n + 0.5) * ay_p, radius=0.10)
              for m in range(nx) for n in range(ny)]
    max_w_err_peak = max(abs(w - 1.0) for w in w_peak)
    im2 = ax2.imshow(
        ph1,
        origin="lower",
        extent=[0.0, Lx1, 0.0, Ly1],
        cmap="hsv",
        vmin=-math.pi,
        vmax=math.pi,
        aspect="equal",
    )
    ax2.contour(X1, Y1, amp1 / np.max(amp1), levels=[0.18, 0.40], colors="black", linewidths=0.5, alpha=0.55)
    for m in range(nx):
        for n in range(ny):
            ax2.plot((m + 0.5) * ax_p, (n + 0.5) * ay_p, marker="*", color="white",
                     markeredgecolor="black", markersize=8.0, zorder=5)
    cbar2 = fig.colorbar(im2, ax=ax2, fraction=0.046, pad=0.04)
    cbar2.set_label("arg(Psi(x, y)) [rad]")
    ax2.set_title(f"2. Peak Shear t = T/2 (L_x/L_y = 1.25, 16/16 w = +1, err = {max_w_err_peak:.1e})", fontsize=10.5)
    ax2.set_xlabel("x / a  (area-preserving shear, a_x*a_y = 1)")
    ax2.set_ylabel("y / a")

    # --- Panel 3: 2D Rainbow Heatmap of KMS Response dZ_conf(beta, t/T) across (t/T, beta) ---
    ax3 = axes[1, 0]
    s_grid = dyn_res["s_grid"]
    n_steps = dyn_res["n_steps"]
    n_half = dyn_res["n_half"]
    beta_grid = np.geomspace(2.0, 500.0, 120)
    dZ_map = np.zeros((len(beta_grid), len(s_grid)), dtype=np.float64)
    ev0_sh = dyn_res["ev0"] - dyn_res["ev0"][0]
    for ib, b_val in enumerate(beta_grid):
        z0 = float(np.sum(np.exp(-b_val * ev0_sh)))
        for k in range(n_steps + 1):
            idx = k if k <= n_half else (n_steps - k)
            evk = dyn_res["cache"][idx][1]
            zk = float(np.sum(np.exp(-b_val * (evk - evk[0]))))
            dZ_map[ib, k] = zk - z0

    im3 = ax3.pcolormesh(s_grid, beta_grid, dZ_map, cmap="turbo", shading="auto")
    ax3.set_yscale("log")
    ref_lines = [
        (math.pi * math.sqrt(3.0), "tau = exp(2pi*i/3)", "white", 0.88, "top"),
        (2.0 * math.pi, "tau = 1.0i (beta = 2pi)", "white", 1.14, "bottom"),
        (4.0 * math.pi, "tau = 2.0i (beta = 4pi)", "yellow", 1.14, "bottom"),
        (dyn_res["beta_low"], "low-T (20/Gap): Z = 4 locked", "cyan", 0.86, "top"),
    ]
    for b_ref, lbl, col, mult, va in ref_lines:
        ax3.axhline(b_ref, color=col, ls="--", lw=1.1, alpha=0.9)
        ax3.text(0.02, b_ref * mult, lbl, color=col, fontsize=7.8, fontweight="bold", va=va)
    cbar3 = fig.colorbar(im3, ax=ax3, fraction=0.046, pad=0.04)
    cbar3.set_label("Delta Z_conf(beta, t/T) = Z(t) - Z(0)")
    ax3.set_title("3. 2D KMS Response Rainbow Map Delta Z_conf(beta, t/T)", fontsize=10.5)
    ax3.set_xlabel("Normalized drive time t / T  (1.00 -> 1.25 -> 1.00)")
    ax3.set_ylabel("Inverse temperature beta (log scale)")

    # --- Panel 4: 2D Rainbow Portrait of Real-Time Schrodinger Berry Braiding vs (s, T) ---
    ax4 = axes[1, 1]
    g_full, even_cols = build_six_majorana_even_ops()
    gA, gB = g_full[4], g_full[5]

    def proj_even(op8):
        m = even_cols.conj().T @ op8 @ even_cols
        return 0.5 * (m + m.conj().T)

    H0_m = proj_even(1j * (gA @ gB))
    _, vc0_m = np.linalg.eigh(H0_m)
    V0_m = vc0_m[:, :2]

    T_scan = np.geomspace(0.5, 128.0, 28)
    n_leg_plot = 30
    s_loop = np.linspace(0.0, 1.0, 3 * n_leg_plot + 1)
    comm_map = np.zeros((len(T_scan), len(s_loop)), dtype=np.float64)

    legs_x = [(gB, g_full[0]), (g_full[0], g_full[1]), (g_full[1], gB)]
    legs_y = [(gB, g_full[1]), (g_full[1], g_full[2]), (g_full[2], gB)]

    for iT, T_val in enumerate(T_scan):
        dt = T_val / (3 * n_leg_plot)
        Ux_full = np.eye(4, dtype=np.complex128)
        Uy_full = np.eye(4, dtype=np.complex128)
        step_idx = 0
        comm_map[iT, 0] = 0.0
        for (gx0, gx1), (gy0, gy1) in zip(legs_x, legs_y):
            for st in range(n_leg_plot):
                ang = (st + 0.5) * (0.5 * math.pi / n_leg_plot)
                Hx = proj_even(1j * (gA @ (math.cos(ang) * gx0 + math.sin(ang) * gx1)))
                Hy = proj_even(1j * (gA @ (math.cos(ang) * gy0 + math.sin(ang) * gy1)))
                evx, vcx = np.linalg.eigh(Hx)
                evy, vcy = np.linalg.eigh(Hy)
                Ux_full = matrix_exp_hermitian(evx, vcx, -1j * dt) @ Ux_full
                Uy_full = matrix_exp_hermitian(evy, vcy, -1j * dt) @ Uy_full
                step_idx += 1
                Ux_p = V0_m.conj().T @ Ux_full @ V0_m
                Uy_p = V0_m.conj().T @ Uy_full @ V0_m
                comm_map[iT, step_idx] = float(np.linalg.norm(Ux_p @ Uy_p - Uy_p @ Ux_p))

    im4 = ax4.pcolormesh(s_loop, T_scan, comm_map, cmap="turbo", vmin=0.0, vmax=1.55, shading="auto")
    ax4.set_yscale("log")
    for leg_x in [1.0 / 3.0, 2.0 / 3.0]:
        ax4.axvline(leg_x, color="white", ls=":", lw=1.0, alpha=0.8)
    ax4.text(0.16, 0.65, "Leg 1", color="white", fontsize=8.0, ha="center", fontweight="bold")
    ax4.text(0.50, 0.65, "Leg 2", color="white", fontsize=8.0, ha="center", fontweight="bold")
    ax4.text(0.84, 0.65, "Leg 3", color="white", fontsize=8.0, ha="center", fontweight="bold")
    cbar4 = fig.colorbar(im4, ax=ax4, fraction=0.046, pad=0.04)
    cbar4.set_label("||[U_x(s; T), U_y(s; T)]||_F  (target sqrt(2) = 1.414)")
    ax4.set_title("4. Real-Time Berry Braid Rainbow Map vs Loop Progress s & Duration T", fontsize=10.5)
    ax4.set_xlabel("3-leg Y-junction braid loop progress s = t / T")
    ax4.set_ylabel("Total braid duration T (log scale)")

    plt.tight_layout(rect=[0, 0, 1, 0.955])
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    plt.savefig(out_path, dpi=160)
    plt.close(fig)
    return {"max_w_err_peak": max_w_err_peak}

def main():
    lines = []
    def log(msg=""):
        print(msg)
        lines.append(msg)

    log("=" * 96)
    log("BRIDGE I3: 2D MULTI-DEFECT CONFIGURATION — REAL-TIME KMS DYNAMICS & LEVEL-4 PRESERVATION")
    log(f"Zero free parameters (baseline: alpha_1 = {ALPHA_MAGIC_G1}, theta_1 = {THETA_1_DEG:.5f} deg, Ny = 24)")
    log("=" * 96)

    # [0] Reused Bridge G3 / I2 baseline
    sites, idx_map = build_lattice_sites(shell_radius=6)
    psi_k, e0_k, gap_k = flat_band_state(np.array([0.0, 0.0]), ALPHA_MAGIC_G1, sites, idx_map)
    ab_wind = float(measure_ab_loop_monodromy(psi_k, sites)[1])
    cyl_modes = int(np.sum(np.abs(build_cylinder_ny24_spectrum(Ny=24, k_u=0.0)) < 0.1))
    lat = build_2d_defect_lattice(nx=4, ny=4, a=1.0)
    diff = compute_2d_diffraction_pattern(lat, grid_n=256)
    log("\n[0] Reused Baseline (Bridge G3 & Bridge I2):")
    log(f"    Chiral TBG: E_0(K) = {e0_k:.3e}, Delta_remote = {gap_k:.6f}, AB winding = {ab_wind:+.12f}, Ny=24 modes = {cyl_modes}")
    log(f"    2D 4x4 Lattice (16 vortices): max winding err = {lat['max_winding_err']:.3e}, 2D diffraction isotropy = {diff['isotropy_2d']:.6f}, peaks = {diff['n_peaks_2d']}")

    # [1] Real-time dynamics under cyclic 2D lattice shear aspect: 1.00 -> 1.25 -> 1.00
    dyn = simulate_kms_dynamics(n_half=12, quench_aspect=1.25, T_slow=400.0, T_fast=20.0)
    log("\n[1] Block 1: Real-Time Evolution Under Cyclic 2D Lattice Drive (aspect: 1.00 -> 1.25 -> 1.00):")
    log(f"    Instantaneous d_gs(t) across all {dyn['n_steps']+1} steps: min = {int(np.min(dyn['slow']['dgs']))}, max = {int(np.max(dyn['slow']['dgs']))} (ALWAYS 4!)")
    log(f"    Instantaneous gap Delta_mb(t): max = {np.max(dyn['slow']['gaps']):.6f} (square), min = {np.min(dyn['slow']['gaps']):.6f} (aspect 1.25)")
    log(f"    Slow drive (T = {dyn['slow']['T_total']:.1f}): min F_4 = {np.min(dyn['slow']['F4']):.6f}, final F_4 = {dyn['slow']['F4'][-1]:.6f}, max |dE| = {np.max(np.abs(dyn['slow']['dE'])):.3e}")
    log(f"    Fast quench (T = {dyn['fast']['T_total']:.1f}): min F_4 = {np.min(dyn['fast']['F4']):.6f}, final F_4 = {dyn['fast']['F4'][-1]:.6f}, max |dE| = {np.max(np.abs(dyn['fast']['dE'])):.3e}")

    # [2] Direct KMS response & boundary-condition check
    kms = measure_kms_response(dyn)
    log("\n[2] Block 2: Direct KMS Response Z_conf(beta, t) & KMS Boundary Condition (No Theta Series):")
    for lbl, beta in kms["betas"]:
        zc = kms["z_curves"][lbl]
        sc = kms["s_curves"][lbl]
        dz = float(np.max(zc) - np.min(zc))
        log(f"    {lbl:18s} (beta={beta:7.3f}): Z_0 = {zc[0]:9.6f}, Z_mid(1.25) = {zc[dyn['n_half']]:9.6f}, delta_Z = {dz:8.6f}, S_mid = {sc[dyn['n_half']]:.6f}")
    log(f"    Direct KMS condition max|C_AB(t) - C_BA(t + i*beta)| at beta = 4*pi (tau = 2.0i):")
    log(f"      Equilibrium KMS state rho_0:            {np.max(kms['kms_res_eq']):.3e} (EXACT KMS!)")
    log(f"      Post-slow-drive state (T = 400):        {np.max(kms['kms_res_slow']):.3e} (near-KMS preserved)")
    log(f"      Post-fast-quench state (T = 20):        {np.max(kms['kms_res_fast']):.3e} (dynamical KMS response)")

    # [3] Preservation of U(1)_4 & real-time Schrodinger Berry braiding
    pres = test_level4_preservation_in_dynamics(dyn)
    log("\n[3] Block 3: Preservation of U(1)_4 & Real-Time Schrodinger Non-Abelian Berry Braiding:")
    log(f"    Transported 4x4 Wilson algebra max||W1 W2 W1^dag W2^dag - (-i)I_4||_F:")
    log(f"      Slow drive (T = 400): {pres['slow_max_werr']:.3e}  (F_4 >= {pres['slow_min_F4']:.6f})")
    log(f"      Fast quench (T = 20): {pres['fast_max_werr']:.3e}  (F_4 >= {pres['fast_min_F4']:.6f})")
    log("    Real-time Schrodinger 2D plaquette braiding (NO SVD projection) vs total duration T:")
    for r in pres["braid_rows"]:
        log(f"      T = {r['T']:6.1f} : ||[U_x, U_y]||_F = {r['commutator']:.6f} (target {math.sqrt(2.0):.6f}), "
            f"Artin err = {r['artin_err']:.3e}, leakage = {r['leakage']:.3e}")

    r_last = pres["braid_rows"][-1]
    log("\n[4] Honest Verdict (Bridge I3):")
    log(f"    CONFIRMED: (a) Direct KMS boundary condition |C_AB(t) - C_BA(t+i*beta)| holds to {np.max(kms['kms_res_eq']):.3e}")
    log(f"               in equilibrium, remains tightly preserved after slow drive ({np.max(kms['kms_res_slow']):.3e}),")
    log(f"               and shows clean dynamical deviation ({np.max(kms['kms_res_fast']):.3e}) under fast quench.")
    log(f"               (b) Low-T KMS state stays locked at Z_conf = 4.000000, S = ln(4) throughout the 2D lattice drive,")
    log(f"               while finite-beta Z_conf(beta, t) responds reversibly to the 2D shear.")
    log(f"               (c) Level-4 U(1)_4 (d_gs = 4, F_4 >= {pres['slow_min_F4']:.6f}, Wilson err <= {pres['slow_max_werr']:.3e})")
    log(f"               and real-time Schrodinger non-Abelian Berry braiding (at T = {r_last['T']:.0f}: ||[U_x, U_y]||_F = {r_last['commutator']:.6f},")
    log(f"               Artin err = {r_last['artin_err']:.3e}, leakage = {r_last['leakage']:.3e}) survive real-time dynamics cleanly.")

    plot_bridge_i3_diagnostics(dyn, kms, pres, PNG_PATH)
    rb_info = plot_bridge_i3_rainbow_diagnostics(dyn, kms, pres, RAINBOW_PNG_PATH)
    log(f"\n[5] 2D Rainbow Diagnostic Verification: peak shear (L_x/L_y = 1.25) 16/16 vortices winding = +1, max err = {rb_info['max_w_err_peak']:.3e}")
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(LOG_PATH, "w") as f:
        f.write("\n".join(lines) + "\n")
    log(f"\nSaved log -> {LOG_PATH}")
    log(f"Saved plot -> {PNG_PATH}")
    log(f"Saved rainbow plot -> {RAINBOW_PNG_PATH}")

if __name__ == "__main__":
    main()
```
