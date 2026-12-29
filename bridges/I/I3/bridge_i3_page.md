**Status:** Completed — Executed with Zero Free Parameters (`k3_bridge_i3_kms_dynamics.py`).  
**Format:** Clean Unicode math, no LaTeX.  
**Parent Thesis / Cross-References:** [Bridge I: 2D Multi-Defect Planar Configuration — Braiding, Level-4 and Non-Abelian KMS Statistics](../bridge_i_page.md) · [Bridge I1: 2D Multi-Defect Configuration — Berry Braiding and Direct Level-4 KMS Test](../I1/bridge_i1_page.md) · [Bridge I2: 2D Lattice of Defects — Diffraction Across the Plane](../I2/bridge_i2_page.md) · [Bridge G3: Direct Hamiltonian Monodromy — Testing B24 and U(1)4 Without Intermediate Theta Series](../../G/G3/bridge_g3_page.md) · [Bridge GG: 3D Bulk Defect Geometry — Chiral Bobber, {7, 3, 3} Honeycomb and Non-Abelian Monodromy](../../G/GG/bridge_gg_page.md)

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

### 0) Baseline (`Bridge G3` and `Bridge I2`)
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

## 3. Full Executed Source Code ([`k3_bridge_i3_kms_dynamics.py`](./k3_bridge_i3_kms_dynamics.py))
Full source code: [`k3_bridge_i3_kms_dynamics.py`](./k3_bridge_i3_kms_dynamics.py) · Run log: [`bridge_i3_kms_dynamics_run.txt`](./bridge_i3_kms_dynamics_run.txt)
