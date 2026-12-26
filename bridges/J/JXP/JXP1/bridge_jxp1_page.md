# [044] Bridge JXP1: 2D Pillowcase T²/ℤ₂ (C₂ Orbifold, 4 TRIM Conical Points) on J1 / JX1 / JXY1 — Experiment Specification

**Status:** Stub / Not yet run (`B_ext = 0`, zero fitting parameters; no numerical calculation has been executed).<br>**Format:** clean Unicode, no LaTeX.<br>**Related pages:** [[044] Bridge JXP: From Magic-Angle Graphene to Pillowcase (T²/ℤ₂) and Kummer (T⁴/ℤ₂) Orbifolds — Hypothesis](../bridge_jxp_page.md) · [[044] Bridge JXP2 (stub)](../JXP2/bridge_jxp2_page.md) · [[044] Bridge JXP3 (stub)](../JXP3/bridge_jxp3_page.md) · [[044] Bridge J1](../../J1/bridge_j1_page.md) · [[044] Bridge JX1](../../JX/JX1/bridge_jx1_page.md) · [[044] Bridge JXY1](../../JXY/JXY1/bridge_jxy1_page.md) · [Pillowcases and Quasi-Modular Forms](../../../../research/quasi_modular_forms/pillowcases_and_quasi_modular_forms.md) · [Majorana Knot & Quasiholes (Arf Invariant)](../../../../research/majorana_particles/majorana_knot_quasiholes.md)

---

## 1. Purpose

`Bridge JXP1` is the pure 2D foundation of the `Bridge JXP` ladder (Pillowcase `T²/ℤ₂` → Kummer `T⁴/ℤ₂` → smooth `K3`). It tests whether the moiré Brillouin zone `T²` of the already verified `J1`, `JX1` and `JXY1` models, quotiented by `C₂` inversion, behaves as a flat **pillowcase orbifold `T²/ℤ₂`** whose geometry is controlled by its **4 conical fixed points**.

## 2. Fixed inputs (no new free parameters)

| Source | Input | Value |
|---|---|---|
| `J1` | chiral magic couplings | `α₁ = 0.5856635584`, `α₂ = 2.2211821738`, `α₃ = 3.7514055591` |
| `J1` | chiral magic angles | `θ₁ = 1.06326°`, `θ₂ = 0.28035°`, `θ₃ = 0.16599°`; `κ = 0` |
| `JX1` / `JXY1` | realistic benchmark | `κ = 0.75`, `θ₁ = 1.07647°` |
| `JXY1` | one-sided hBN mass | `Δ_hBN = 15 meV` |
| all | graphene constants | `a₀ = 2.46 Å`, `ℏv_F = 5.944 eV·Å`, `w₁ = 110 meV` |
| all | external field | `B_ext = 0` |

## 3. The pillowcase and its 4 TRIM points

The fixed points of `C₂` inversion on the moiré torus `T²` are the four time-reversal-invariant momenta (TRIM), written in fractional coordinates `(s, t)` with `k = Γ_m + s·B₁ + t·B₂`:

| Point | `(s, t)` |
|---|---|
| `Γ` | `(0, 0)` |
| `M₁` | `(1/2, 0)` |
| `M₂` | `(0, 1/2)` |
| `M₃` | `(1/2, 1/2)` |

`T²/ℤ₂` with these 4 conical points is the pillowcase. The moiré corners `K_m` and `K_m'` are `C₃` points and are **not** inversion fixed points.

**Coordinate caveat (to be respected in the implementation):** in the local helper modules the momentum origin is the layer-1 Dirac point `K_m`, and `Γ_m = −(B₁ + B₂)/3`. Inversion must therefore be taken about `Γ_m`, i.e. `k → 2·Γ_m − k`, not about the coordinate origin.

**Symmetry caveat:** the one-sided hBN mass `Δ_hBN·σ_z` of `JXY1` breaks `C_2z`. `C₂` inversion parities are therefore defined only in the inversion-symmetric setting `Δ_hBN = 0`; at `Δ_hBN = 15 meV` the parity and Arf checks are reported as *not applicable*, not forced.

## 4. Planned observables

1. Berry curvature `Ω(k)` of the isolated flat bands and its distribution around the 4 TRIM points (on the parameter-free partition of the BZ into the Voronoi cells of the 4 TRIM points).
2. `C₂` inversion parities `ξ_i ∈ {+1, −1}` at `Γ, M₁, M₂, M₃` (only for `Δ_hBN = 0`).
3. Parity product `∏_i ξ_i` and its consistency with the recorded band topology.
4. Spin-structure **Arf invariant** `Arf(q) ∈ ℤ₂`, built from the TRIM parity data through the fixed correspondence between spin structures and theta characteristics (Atiyah, 1971); the discrete rule is to be written into the script before the run, with no adjustable parameter.
5. Mesh convergence on the `24×24` and `36×36` BZ grids already used in `JXY1`.

## 5. Pass / fail criteria (declared in advance)

- **C1 (geometry):** the fixed-point set of inversion about `Γ_m` consists of exactly 4 points, identical to `Γ, M₁, M₂, M₃`, and contains neither `K_m` nor `K_m'`.
- **C2 (descent to the pillowcase):** for `Δ_hBN = 0`, `Ω(k)` is `C₂`-even, so it descends to `T²/ℤ₂`.
- **C3 (`C₃` consistency):** `Ω(M₁) = Ω(M₂) = Ω(M₃)` within the numerical precision already used in `JXY1`, since `C₃` cycles the three `M` points.
- **C4 (localization):** every grid maximum of `|Ω(k)|` lies at one of the 4 TRIM points, at `α₁, α₂, α₃` (chiral) and at the `JX1` benchmark.
- **C5 (parities and Arf):** for `Δ_hBN = 0`, all `ξ_i` are well defined (`±1`) and `Arf(q)` is uniquely determined by the 4 TRIM data.

**PASS:** C1–C5 all hold. **FAIL:** any of C1–C4 is violated. **INCONCLUSIVE:** the bands are not isolated at a TRIM point, or the Arf assignment is ambiguous. Localization fractions per Voronoi cell are reported descriptively and are not thresholded (a threshold would be a free parameter).

## 6. Files

- [`k3_bridge_jxp1_pillowcase.py`](./k3_bridge_jxp1_pillowcase.py) — stub script. Default / `--dry-check` prints the fixed inputs, the 4 TRIM points and the planned observables and exits 0; `--run` is a locked stub (`NotImplementedError`) awaiting an explicit user green light.
- `k3_bridge_i1_defect_configuration.py`, `k3_bridge_jx1_real_graphene.py`, `k3_bridge_jxy1_topological_insulator.py` — local helper copies from [`../../JXY/JXY1/`](../../JXY/JXY1/) (stand-alone folder).
