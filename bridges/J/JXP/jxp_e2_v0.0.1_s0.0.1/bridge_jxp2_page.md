# [044] Bridge jxp_e2 (v0.0.1, s0.0.1): Kummer Surface T⁴/ℤ₂ (16 Conical Nodes on Coupled 2D × 2D Tori) and the JXY2 ν = +3 vs ν = +1 Gap Asymmetry — Experiment Specification

**Status:** Stub / Not yet run (`B_ext = 0`, zero fitting parameters; no numerical calculation has been executed).<br>**Format:** clean Unicode, no LaTeX.<br>**Related pages:** [[044] Bridge JXP: From Magic-Angle Graphene to Pillowcase (T²/ℤ₂) and Kummer (T⁴/ℤ₂) Orbifolds — Hypothesis](../bridge_jxp_page.md) · [[044] Bridge jxp_e1 (v0.0.1, s0.0.1, stub)](../jxp_e1_v0.0.1_s0.0.1_FAIL/bridge_jxp1_page.md) · [[044] Bridge jxp_e3 (v0.0.1, s0.0.1, stub)](../jxp_e3_v0.0.1_s0.0.1/bridge_jxp3_page.md) · [[044] Bridge jxp_e4 (v0.0.1, s0.0.1, stub)](../jxp_e4_v0.0.1_s0.0.1/bridge_jxp4_page.md) · [[044] Bridge JXY1](../../JXY/JXY1/bridge_jxy1_page.md) · [[044] Bridge JXY2](../../JXY/JXY2/bridge_jxy2_page.md) · [K3 Surface (Kummer limit)](../../../../research/minimal_surfaces/k3/k3_surface.md)

---

## 1. Purpose

`Bridge jxp_e2 (v0.0.1, s0.0.1)` is the second step of the `Bridge JXP` ladder. Two coupled 2D tori (the two valleys `T²_K × T²_K'` of `JXY2`), quotiented by simultaneous inversion `ℤ₂`, form the singular **Kummer surface `T⁴/ℤ₂`** with **16 conical nodes** (`4 × 4 = 16`), the flat orbifold limit of smooth `K3`. The test asks whether the 4D topological curvature localizes at these 16 nodes and whether symmetry breaking among their orbits tracks the `JXY2` asymmetry: a gapped spin–valley-polarized insulator at `ν = +1`, no uniform-filling gapped state at `ν = +3`.

## 2. Fixed inputs (no new free parameters)

| Source | Input | Value |
|---|---|---|
| `JXY1` / `JXY2` | realistic benchmark | `κ = 0.75`, `θ₁ = 1.07647°`, `Δ_hBN = 15 meV`, one-sided hBN |
| `JXY2` | interaction | `ε_r = 10` (scan `4, 6, 8, 10, 12, 15`), `d_g = 40 nm` |
| `JXY2` | phase map | `Δ_hBN = 5, 10, 15, 20, 25 meV` × `ε_r` scan (30 points) |
| `JXY2` | discretization | `N_shell = 6`, Hartree–Fock mesh `6×6` |
| `JXY2` | fillings | `ν = +1`, `ν = +3` |
| all | external field | `B_ext = 0` |

Recorded `JXY2` outcomes (reference, not recomputed here):
- `ν = +1`: gapped spin–valley-polarized insulator, `E_gap = 19.098 meV`, `C_total = +1`, `σ_xy = +1.000 · e²/h`.
- `ν = +3`: no uniform-filling gapped state; `0/30` gapped points on the `(ε_r, Δ_hBN)` map.

## 3. The 16 Kummer fixed points

The fixed points of simultaneous inversion on `T² × T²` are all pairs of TRIM points of the two factors:

| | `Γ` | `M₁` | `M₂` | `M₃` |
|---|---|---|---|---|
| `Γ` | (`Γ`, `Γ`) | (`Γ`, `M₁`) | (`Γ`, `M₂`) | (`Γ`, `M₃`) |
| `M₁` | (`M₁`, `Γ`) | (`M₁`, `M₁`) | (`M₁`, `M₂`) | (`M₁`, `M₃`) |
| `M₂` | (`M₂`, `Γ`) | (`M₂`, `M₁`) | (`M₂`, `M₂`) | (`M₂`, `M₃`) |
| `M₃` | (`M₃`, `Γ`) | (`M₃`, `M₁`) | (`M₃`, `M₂`) | (`M₃`, `M₃`) |

Orbit decomposition under `C₃ × C₃` (each `C₃` fixes `Γ` and cycles `M₁, M₂, M₃`):

| Orbit | Size |
|---|---|
| (`Γ`, `Γ`) | 1 |
| (`Γ`, `M_j`) | 3 |
| (`M_i`, `Γ`) | 3 |
| (`M_i`, `M_j`), `i = j` | 3 |
| (`M_i`, `M_j`), `i ≠ j` | 6 |
| total | 16 |

The same coordinate caveat as in `jxp_e1 (v0.0.1, s0.0.1)` applies: inversion in each factor is about `Γ_m`, not about the helper-module origin `K_m`.

## 4. Planned observables

1. A 4D Berry curvature / second Chern character density `ch₂` on `T²_K × T²_K'`. Its definition (which states enter the 4D bundle and how the two valley tori are coupled) must be written down and frozen **before** the run, so that it cannot act as a fit.
2. Localization of `ch₂` at the 16 Kummer fixed points versus the rest of `T⁴`.
3. Orbit weights of `ch₂` over the five `C₃ × C₃` orbits at `ν = +1` and at `ν = +3`.
4. Comparison of the orbit pattern between the two fillings.

**Caveat:** at `ν = +3` the `JXY2` state is not a uniform-filling insulator, so the Berry curvature of gapless bands can be singular. The occupied projector must be treated with a rule fixed before the run; if the curvature is undefined, the result is *inconclusive*, not PASS.

## 5. Pass / fail criteria (declared in advance)

- **C1 (geometry):** simultaneous inversion has exactly 16 fixed points, the pairs listed above, split into `C₃ × C₃` orbits of sizes `1 + 3 + 3 + 3 + 6`.
- **C2 (localization at `ν = +1`):** in the gapped `ν = +1` state, the maxima of `|ch₂|` lie at Kummer nodes.
- **C3 (orbit symmetry at `ν = +1`):** at `ν = +1`, the orbit weights are constant within each `C₃ × C₃` orbit.
- **C4 (orbit breaking at `ν = +3`):** at `ν = +3`, at least one `C₃ × C₃` orbit carries inequivalent weights, i.e. the orbit symmetry is broken.

**PASS:** C1–C4 all hold. **FAIL:** C1 fails, or `ν = +1` and `ν = +3` show the same orbit pattern, or `ch₂` does not localize at the nodes in the gapped `ν = +1` state. **INCONCLUSIVE:** `ch₂` is undefined at `ν = +3` because of gapless bands.

## 6. Files

- [`k3_bridge_jxp2_kummer.py`](./k3_bridge_jxp2_kummer.py) — stub script. Default / `--dry-check` prints the 16 Kummer fixed points, the orbit decomposition and the planned observables and exits 0; `--run` is a locked stub (`NotImplementedError`) awaiting an explicit user green light.
- `k3_bridge_i1_defect_configuration.py`, `k3_bridge_jx1_real_graphene.py`, `k3_bridge_jxy1_topological_insulator.py`, `k3_bridge_jxy2_spin_valley_qahe.py` — local helper copies from [`../../JXY/JXY2/`](../../JXY/JXY2/) (stand-alone folder).
