**Status:** Completed — Executed with Zero Free Parameters (`k3_bridge_i1_defect_configuration.py`).  
**Format:** Clean Unicode math, no LaTeX.  
**Parent Thesis / Cross-References:** [Bridge I: 2D Multi-Defect Planar Configuration — Braiding, Level-4 and Non-Abelian KMS Statistics](../bridge_i_page.md) · [Bridge G3: Direct Hamiltonian Monodromy — Testing B24 and U(1)4 Without Intermediate Theta Series](../../G/G3/bridge_g3_page.md) · [Bridge G2: Theta 3 on 1D Boundary of Twisted Bilayer — Bulk-Edge KMS Correspondence](../../G/G2/bridge_g2_page.md) · [Bridge F2: Odd Sector Theta 2 and Theta 1 — Boundary and Defect Behaviour (Unit Defect)](../../F/F2/bridge_f2_page.md) · [Bridge F3: KMS Lift on Shimura Varieties and K3 — From Odd Sector Theta 1 to 24 Parabolic Matrices and B24](../../F/F3/bridge_f3_page.md) · [Bridge GG: 3D Bulk Defect Geometry — Chiral Bobber, {7, 3, 3} Honeycomb and Non-Abelian Monodromy](../../G/GG/bridge_gg_page.md)

---

## 1. Thesis of the `Bridge I1` experiment

The first computational test under the thesis of [Bridge I](../bridge_i_page.md): to check directly in the 2D plane, without free fitting parameters, how the transition from a **single non-interacting bilayer** (`Bridge G3`, Abelian rank `1`, `U(1)₁`) to a **joint 2D configuration of several unit defects `+1` and an interacting flat band `C = +1`** generates:

1. non-Abelian unitary Berry–Wilczek–Zee matrices `U(σ₁), U(σ₂) ∈ U(2)` under adiabatic exchange of defects (`[U(σ₁), U(σ₂)] ≠ 0`, Artin relation `σ₁ σ₂ σ₁ = σ₂ σ₁ σ₂`);
2. the exact 4-sector level `U(1)₄` (`d_gs = 4`, non-commuting matrix algebra of Wilson loops `W₁ W₂ = (−i) W₂ W₁`) and the direct KMS state `Z_conf(β) → 4`, `S_KMS → ln(4)` without inserting intermediate theta series.

---

## 2. Verified Numerical Results (Zero Free Parameters)

![](bridge_i1_defect_configuration.png)

### 0) Control baseline from `Bridge G3` (single non-interacting layer)
- Chiral bilayer at `α₁ = 0.58566356` (`θ₁ = 1.06326°`): `E₀(K) = 6.052 × 10⁻¹³`, `Δ_remote = 0.788087`, `winding(ψ₂)` around the AB point `= +1.000000000000`.
- Open cylinder `N_y = 24`: `2` zero modes in the gap (`1` chiral branch per edge → `U(1)₁`, Abelian holonomy of rank `1`).

### 1) Block 1: 2D configuration of `N = 4` unit defects `+1` in the plane
- Positions of the four vortices in the plane: `v₁ = (−2.4, 0)`, `v₂ = (−0.8, 0)`, `v₃ = (+0.8, 0)`, `v₄ = (+2.4, 0)`.
- Direct phase winding around each of the 4 cores: **`+1.000000000000`** on all four defects.
- Rank of the degenerate even-parity subspace (4 paired vortices in the chiral `C = +1` band): **`d = 2 (> 1)`**.

### 2) Block 2: Adiabatic exchange of defects — non-Abelian `2 × 2` Berry–Wilczek–Zee matrices
- Constant adiabatic gap along both closed Y-shaped exchange contours: `min(Δ₁) = 2.000000`, `min(Δ₂) = 2.000000`.
- Computed by direct numerical parallel transport (SVD projection of the eigenvectors of `H(t)`):
  - `U(σ₁) = [[+0.707107 − 0.707107i, 0], [0, +0.707107 + 0.707107i]]` (`= diag(e^{−iπ/4}, e^{+iπ/4})`),
  - `U(σ₂) = [[+0.707107, −0.707107i], [−0.707107i, +0.707107]]` (`= (1/√2) [[1, −i], [−i, 1]]`).

| Braiding metric (`2 × 2` Berry matrices) | Measured value | Conclusion |
| --- | --- | --- |
| Unitarity error `max ‖U† U − I₂‖_F` | `1.224 × 10⁻¹⁴` | Strictly unitary |
| Commutator `‖U(σ₁) U(σ₂) − U(σ₂) U(σ₁)‖_F` | **`1.414214`** (`= √2`) | **Strictly non-Abelian** (`≠ 0`) |
| Artin relation error `‖U₁ U₂ U₁ − U₂ U₁ U₂‖_F` | **`1.066 × 10⁻¹⁴`** | **Exact braiding** (`σ₁ σ₂ σ₁ = σ₂ σ₁ σ₂`) |

### 3) Block 3: Interacting flat band `C = +1` on the torus `T²` at `ν = 1/4` (`N_b = 2`, `N_φ = 8`, `dim = 36`, Haldane pseudopotential `V₀ + V₂`)
- Exact ground-state degeneracy (`E − E₀ < 10⁻⁶`): **`d_gs = 4`** (exact level `4`, `U(1)₄`!).
- Many-body topological gap: **`Δ_mb = 0.047285`**.
- Commutator of the `4 × 4` Wilson loops / magnetic translations: **`‖W₁ W₂ − W₂ W₁‖_F = 2.828427`** (`= 2√2`, non-commuting!).
- Exact level-4 algebra: **`‖W₁ W₂ W₁⁻¹ W₂⁻¹ − (−i) I₄‖_F = 6.460 × 10⁻¹⁶`** (measured braiding phase on the torus `−0.250000`, `|phase / 2π| = 1/4`!).

| Modulus `τ` / regime | `β` | `Z_conf(β)` (without theta series) | `S_KMS(β)` | Comparison with `ln(4) = 1.386294` |
| --- | --- | --- | --- | --- |
| `0.3i` | `1.8850` | `31.556329` | `3.581894` | excited states active (`β Δ_mb < 1`) |
| `0.5i` | `3.1416` | `28.956004` | `3.578867` | excited states active |
| `1.0i` | `6.2832` | `23.516261` | `3.563498` | excited states active |
| `2.0i` | `12.5664` | `16.034577` | `3.492175` | decrease towards the ground multiplet |
| `0.25 + 0.3i` | `1.8850` | `31.556329` | `3.581894` | depends only on `Im(τ)` |
| `e^{2πi/3}` | `5.4414` | `24.839654` | `3.568789` | excited states active |
| `low-T (20 / Δ_mb)` | `422.9703` | **`4.000000`** | **`1.386294`** | **Exact agreement `Z → 4`, `S → ln(4)`** |

### 4) Honest verdict of `Bridge I1`
- **Confirmed directly:** (a) a 2D configuration of 4 paired unit defects `+1` directly generates exact non-Abelian `2 × 2` Berry–Wilczek–Zee matrices (`‖[U₁, U₂]‖_F = 1.414214`, Artin relation error `1.066 × 10⁻¹⁴`); (b) the interacting flat band `C = +1` on the torus at `ν = 1/4` directly gives the exact 4-fold degeneracy of `U(1)₄` (`d_gs = 4`), the non-commuting algebra `W₁ W₂ = (−i) W₂ W₁` (error `6.460 × 10⁻¹⁶`), and the low-temperature limit of the direct KMS state `Z_conf → 4.000000`, `S_KMS → ln(4) = 1.386294` without inserting theta series.
- **Important caveat (the boundary between `G3` and `I1`):** non-Abelian braiding (`d = 2`) and level 4 (`d = 4`) arise **only** when pairing / interparticle interaction is switched on in a multi-defect system (confirming the thesis of `Bridge I` and explaining the negative result for a single non-interacting layer in `Bridge G3`). Moreover, at finite `β = 2π Im(τ)` the direct partition function `Z_conf(β)` still depends only on `Im(τ)` and reaches exactly 4 sectors at `β ≫ 1 / Δ_mb`.

---

## 3. Full Executed Source Code (`k3_bridge_i1_defect_configuration.py`, verbatim)

Full source code: [`k3_bridge_i1_defect_configuration.py`](./k3_bridge_i1_defect_configuration.py) · Run log: [`bridge_i1_defect_configuration_run.txt`](./bridge_i1_defect_configuration_run.txt)

---

## 4. Related Pages (Cross-References)

- [Bridge I: 2D Multi-Defect Planar Configuration — Braiding, Level-4 and Non-Abelian KMS Statistics](../bridge_i_page.md)
- [Bridge G3: Direct Hamiltonian Monodromy — Testing B24 and U(1)4 Without Intermediate Theta Series](../../G/G3/bridge_g3_page.md)
- [Bridge G2: Theta 3 on 1D Boundary of Twisted Bilayer — Bulk-Edge KMS Correspondence](../../G/G2/bridge_g2_page.md)
- [Bridge F2: Odd Sector Theta 2 and Theta 1 — Boundary and Defect Behaviour (Unit Defect)](../../F/F2/bridge_f2_page.md)
- [Bridge F3: KMS Lift on Shimura Varieties and K3 — From Odd Sector Theta 1 to 24 Parabolic Matrices and B24](../../F/F3/bridge_f3_page.md)
- [Bridge GG: 3D Bulk Defect Geometry — Chiral Bobber, {7, 3, 3} Honeycomb and Non-Abelian Monodromy](../../G/GG/bridge_gg_page.md)
- [Root for Bridges: Flat Bands and Fractional Hall States via KMS](https://app.notion.com/p/43e90e851bce81968e14f4faae634187)
