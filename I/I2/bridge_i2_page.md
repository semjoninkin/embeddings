**Status:** Completed — Executed with Zero Free Parameters (`k3_bridge_i2_defect_lattice.py`).  
**Format:** Clean Unicode math, no LaTeX.  
**Parent Thesis / Cross-References:** [Bridge I: 2D Multi-Defect Planar Configuration — Braiding, Level-4 and Non-Abelian KMS Statistics](../bridge_i_page.md) · [Bridge I1: 2D Multi-Defect Configuration — Berry Braiding and Direct Level-4 KMS Test](../I1/bridge_i1_page.md) · `Bridge I3` (reserved on the `Bridge I` page) · [Bridge G3: Direct Hamiltonian Monodromy — Testing B24 and U(1)4 Without Intermediate Theta Series](../../G/G3/bridge_g3_page.md) · [Bridge GG: 3D Bulk Defect Geometry — Chiral Bobber, {7, 3, 3} Honeycomb and Non-Abelian Monodromy](../../G/GG/bridge_gg_page.md)

---

## 1. Thesis of the `Bridge I2` experiment

Transition from a one-dimensional chain of defects in the plane (`Bridge I1`) to a **full 2D representation of defect interaction**: a periodic two-dimensional `4 × 4` lattice (16 unit vortices `+1`) on the plane, constructed without free fitting parameters.

- Instead of one-dimensional diffraction (as from a slit), the 2D lattice generates a **full two-dimensional Bragg diffraction lattice across the entire plane `(k_x, k_y)`** with exact 2D isotropy.
- It is checked whether the non-Abelian `2 × 2` Berry matrices under horizontal–vertical exchanges on a plaquette and the exact 4-sector level `U(1)₄` are preserved on the 2D lattice (including stability under deformation of the 2D lattice).

---

## 2. Verified Numerical Results (Zero Free Parameters)

![](bridge_i2_defect_lattice.png)

### 0) Control baseline from `Bridge G3`
- Chiral bilayer at `α₁ = 0.58566356` (`θ₁ = 1.06326°`): `E₀(K) = 3.720 × 10⁻¹⁵`, `Δ_remote = 0.788087`, `AB winding(ψ₂) = +1.000000000000`, cylinder `N_y = 24` → `2` modes (`U(1)₁`, Abelian rank `1`).

### 1) Block 1: Periodic 2D lattice `4 × 4` of unit defects `+1` (16 vortices)
- Direct phase winding around each of the 16 vortices of the Abrikosov / `ϑ₁` lattice: `min = +1.000000000000`, `max = +1.000000000000` (maximum deviation from `+1` over all 16 cores: **`2.220 × 10⁻¹⁶`**).
- Coupled 2D `π`-flux lattice of Majorana modes: Bloch bandwidth `2.828427` (`= 2√2`), `4` Dirac nodes; rank of the degenerate subspace on an elementary `2 × 2` plaquette: **`d = 2 (> 1)`**.

### 2) Block 2: Full 2D diffraction pattern `I(k_x, k_y)` across the plane (vs the 1D chain)

| 2D diffraction metric | 2D lattice `4 × 4` (`Bridge I2`) | 1D chain (`Bridge I1` control) |
| --- | --- | --- |
| Isotropy `min(⟨k_x²⟩, ⟨k_y²⟩) / max` | **`1.000000`** (exact 2D symmetry) | `0.674751` (one-dimensional anisotropy) |
| Number of 2D Bragg peaks (`I > 1% max`) | **`8`** (`4` axial + `4` diagonal) | — |
| Fraction of off-axis 2D diffraction (`k_x ≠ 0, k_y ≠ 0`) | **`0.041427`** | — |
| Principal peaks `(±1, 0), (0, ±1) · (2π/a)` | `I_norm = 1.000000` | — |
| Diagonal peaks `(±1, ±1) · (2π/a)` | `I_norm = 0.043214` (`= e^{−π}`) | — |

### 3) Block 3: Preservation of non-Abelian Berry matrices and the level `U(1)₄` on the 2D lattice

#### (a) 2D braiding on a plaquette (horizontal exchange `σ_x`, vertical `σ_y`, opposite edge `σ_x'`)

| 2D Berry braiding metric | Measured value | Conclusion |
| --- | --- | --- |
| Constant adiabatic gap `min(Δ)` | `2.0000` on all three contours | Adiabaticity satisfied |
| Unitarity error `max ‖U† U − I₂‖_F` | `1.167 × 10⁻¹⁴` | Strictly unitary |
| 2D commutator `‖U(σ_x) U(σ_y) − U(σ_y) U(σ_x)‖_F` | **`1.414214`** (`= √2`) | **Non-Abelian character preserved** |
| Artin relation error `‖U_x U_y U_x − U_y U_x U_y‖_F` | **`6.974 × 10⁻¹⁵`** | **Exact braiding** |
| Locality of opposite edges `‖[U(σ_x), U(σ_x')]‖_F` | **`3.355 × 10⁻¹⁵`** | **Exact 2D locality** |

#### (b) Stability of the level `U(1)₄` on the 2D torus (`ν = 1/4`, `N_b = 2`, `N_φ = 8`)

| 2D lattice geometry | `d_gs` | Gap `Δ_mb` | `‖[W₁, W₂]‖_F` | Error of `W₁ W₂ = (−i) W₂ W₁` | Phase `/ 2π` | Low-T KMS (`20 / Δ_mb`) |
| --- | --- | --- | --- | --- | --- | --- |
| Square (`L_x / L_y = 1.00`) | **`4`** | `0.047285` | `2.828427` | **`6.460 × 10⁻¹⁶`** | `−0.250000` | `Z = 4.000000`, `S = 1.386294 = ln(4)` |
| Deformed (`L_x / L_y = 1.25`) | **`4`** | `0.040062` | `2.828427` | **`2.408 × 10⁻¹⁵`** | `−0.250000` | `Z = 4.000000`, `S = 1.386294 = ln(4)` |

### 4) Honest verdict of `Bridge I2`
- **Confirmed directly:** (a) a periodic `4 × 4` 2D lattice of 16 unit vortices `+1` (winding accuracy `2.220 × 10⁻¹⁶` over all 16 cores) gives a full 2D Bragg diffraction lattice across the entire plane (`8` peaks `> 1%`, exact 2D isotropy `1.000000` vs `0.674751` for the 1D chain, diagonal peaks `I = e^{−π} = 0.043214`); (b) the non-Abelian `2 × 2` Berry matrices on a 2D plaquette are fully preserved (`‖[U_x, U_y]‖_F = 1.414214`, Artin error `6.974 × 10⁻¹⁵`, opposite-edge locality `3.355 × 10⁻¹⁵`); (c) the exact 4-fold degeneracy of `U(1)₄` (`d_gs = 4`), the algebra `W₁ W₂ = (−i) W₂ W₁` (error `≤ 2.408 × 10⁻¹⁵`), and the low-temperature direct KMS state `Z → 4`, `S → ln(4)` are stably preserved on both the square and the deformed 2D lattices.

---

## 3. Full Executed Source Code (`/workspace/k3_bridge_i2_defect_lattice.py`, verbatim)

Full source code: [`k3_bridge_i2_defect_lattice.py`](./k3_bridge_i2_defect_lattice.py) · Run log: [`bridge_i2_defect_lattice_run.txt`](./bridge_i2_defect_lattice_run.txt)

---

## 4. Related Pages (Cross-References)

- [Bridge I: 2D Multi-Defect Planar Configuration — Braiding, Level-4 and Non-Abelian KMS Statistics](../bridge_i_page.md) (including the reserved thesis `Bridge I3`)
- [Bridge I1: 2D Multi-Defect Configuration — Berry Braiding and Direct Level-4 KMS Test](../I1/bridge_i1_page.md)
- [Bridge G3: Direct Hamiltonian Monodromy — Testing B24 and U(1)4 Without Intermediate Theta Series](../../G/G3/bridge_g3_page.md)
- [Bridge GG: 3D Bulk Defect Geometry — Chiral Bobber, {7, 3, 3} Honeycomb and Non-Abelian Monodromy](../../G/GG/bridge_gg_page.md)
- [Root for Bridges: Flat Bands and Fractional Hall States via KMS](https://app.notion.com/p/43e90e851bce81968e14f4faae634187)
