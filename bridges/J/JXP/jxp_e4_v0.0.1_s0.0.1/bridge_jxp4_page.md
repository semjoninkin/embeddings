# [044] Bridge jxp_e4 (v0.0.1, s0.0.1): Phase-Space Kummer Orbifold (T²_real × T²_BZ) / ℤ₂ (16 Conical Nodes on Moiré Real Space × Brillouin Zone) — Experiment Specification

**Status:** Stub / Not yet run (`B_ext = 0`, zero fitting parameters; no numerical calculation has been executed).<br>**Format:** clean Unicode, no LaTeX.<br>**Related pages:** [[044] Bridge JXP: From Magic-Angle Graphene to Pillowcase (T²/ℤ₂) and Kummer (T⁴/ℤ₂) Orbifolds — Hypothesis](../bridge_jxp_page.md) · [[044] Bridge jxp_e1 (v0.0.1, s0.0.1, stub)](../jxp_e1_v0.0.1_s0.0.1_FAIL/bridge_jxp1_page.md) · [[044] Bridge jxp_e2 (v0.0.1, s0.0.1, stub)](../jxp_e2_v0.0.1_s0.0.1/bridge_jxp2_page.md) · [[044] Bridge jxp_e3 (v0.0.1, s0.0.1, stub)](../jxp_e3_v0.0.1_s0.0.1/bridge_jxp3_page.md) · [[044] Bridge J1](../../J1/bridge_j1_page.md) · [[044] Bridge JX1](../../JX/JX1/bridge_jx1_page.md) · [[044] Bridge JXY1](../../JXY/JXY1/bridge_jxy1_page.md) · [K3 Surface (Kummer limit)](../../../../research/minimal_surfaces/k3/k3_surface.md)

---

## 1. Purpose

`Bridge jxp_e4 (v0.0.1, s0.0.1)` tests the **phase-space** realization of the Kummer orbifold `T⁴/ℤ₂` (complementary to the two-valley realization `T²_K × T²_K'` in `Bridge jxp_e2 (v0.0.1, s0.0.1)`). Pairing the 2D moiré real-space unit cell `T²_real` with the 2D moiré Brillouin zone `T²_BZ` under simultaneous `C₂` inversion `(r, k) ↦ (−r, −k)` defines the singular **phase-space Kummer surface `(T²_real × T²_BZ) / ℤ₂`** with **16 conical nodes** (`4 × 4 = 16`). The test asks whether the real-space/momentum-space joint density (e.g., Wigner / Husimi phase-space density and mixed real–momentum curvature of the `J1`/`JX1`/`JXY1` flat-band Bloch states) localizes at these 16 phase-space Kummer nodes at the magic angles `α₁, α₂, α₃`.

## 2. Fixed inputs (no new free parameters)

| Source | Input | Value |
|---|---|---|
| `J1` | chiral magic angles (`κ = 0`) | `α₁ = 0.5856635584`, `α₂ = 2.2211821738`, `α₃ = 3.7514055591` |
| `JX1` | realistic benchmark | `κ = 0.75`, `θ₁ = 1.07647°`, `w₁ = 110 meV`, `a₀ = 2.46 Å` |
| `JXY1` | sublattice mass check | `Δ_hBN = 0 meV` (strict `C₂`-symmetric) and `Δ_hBN = 15 meV` (broken `C₂`) |
| all | external field | `B_ext = 0` |

## 3. The 16 phase-space Kummer fixed points

Under `C₂` inversion `r ↦ −r (mod Λ)` on the moiré real-space torus `T²_real` (with lattice vectors `L₁, L₂`), the 4 fixed points are:
- `AA = (0, 0)` (the AA stacking center),
- `SP₁ = L₁ / 2`, `SP₂ = L₂ / 2`, `SP₃ = (L₁ + L₂) / 2` (the 3 saddle-point / domain-wall midpoints; note that `AB` and `BA` at `±(L₁ + L₂)/3` are exchanged by `C₂`, not fixed).

Under `C₂` inversion `k ↦ −k (mod G)` about `Γ_m` on `T²_BZ`, the 4 fixed points are the TRIM points `Γ, M₁, M₂, M₃`. Their Cartesian product gives **16 phase-space Kummer nodes**:

| `T²_real` \ `T²_BZ` | `Γ` | `M₁` | `M₂` | `M₃` |
|---|---|---|---|---|
| `AA` | (`AA`, `Γ`) | (`AA`, `M₁`) | (`AA`, `M₂`) | (`AA`, `M₃`) |
| `SP₁` | (`SP₁`, `Γ`) | (`SP₁`, `M₁`) | (`SP₁`, `M₂`) | (`SP₁`, `M₃`) |
| `SP₂` | (`SP₂`, `Γ`) | (`SP₂`, `M₁`) | (`SP₂`, `M₂`) | (`SP₂`, `M₃`) |
| `SP₃` | (`SP₃`, `Γ`) | (`SP₃`, `M₁`) | (`SP₃`, `M₂`) | (`SP₃`, `M₃`) |

Under simultaneous `C₃` rotation on `(T²_real, T²_BZ)` (diagonal `C₃`) or `C₃ × C₃`, the 16 nodes decompose into orbits of sizes `1 + 3 + 3 + 3 + 6 = 16`.

**Coordinate caveat:** as in `jxp_e1 (v0.0.1, s0.0.1)` and `jxp_e2 (v0.0.1, s0.0.1)`, momentum inversion is taken about `Γ_m` (`k → 2·Γ_m − k`), not about the helper-module origin `K_m`.

## 4. Planned observables

1. **Joint phase-space weight `|ψ_k(r)|²`** of the flat-band Bloch states on `T²_real × T²_BZ` at `α₁, α₂, α₃` (`J1`) and `κ = 0.75` (`JX1`), measuring the concentration fraction around the 16 Kummer nodes (and specifically the `AA` vs `SP_i` slices).
2. **Mixed real–momentum curvature / phase-space symplectic-Berry density** on `T²_real × T²_BZ` (exact gauge-invariant definition to be frozen before `--run`).
3. **Comparison between `Δ_hBN = 0` (`C₂`-symmetric) and `Δ_hBN = 15 meV` (`C₂`-broken)**, and comparison with the two-valley Kummer orbit weights of `jxp_e2 (v0.0.1, s0.0.1)`.

## 5. Pass / fail criteria (declared in advance)

- **PASS:** at `B_ext = 0` with zero free parameters, the flat-band phase-space weight and mixed curvature exhibit sharp, reproducible localization on the 16 phase-space Kummer nodes (with statistically significant enhancement over the bulk complement of `T⁴`) and respect the `C₃` orbit structure at `Δ_hBN = 0`.
- **FAIL:** the phase-space density and curvature are uniform across `T²_real × T²_BZ` or peak away from the 16 `C₂` fixed points with no node localization.
- **INCONCLUSIVE:** grid sensitivity or gauge-definition ambiguity prevents a stable localization ratio.
