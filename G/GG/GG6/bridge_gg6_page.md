# [044] Bridge GG6: Empirical Benchmark Against Published EHT Data (M87* and Sgr A*)

**Status:** Hypothesis and autonomous skeleton script ready; calculation NOT run yet (awaiting explicit user green light).<br>**Format:** Clean Unicode math, no LaTeX.<br>**Parent hypothesis:** [[044] Bridge GG: 3D Bulk Defect Geometry — Chiral Bobber, {7, 3, 3} Honeycomb and Non-Abelian Monodromy](../bridge_gg_page.md)<br>**Static Schwarzschild analogue:** [[044] Bridge GG4](../GG4/bridge_gg4_page.md)<br>**Rotating Kerr analogue:** [[044] Bridge GG5](../GG5/bridge_gg5_page.md)<br>**3D defect lattice:** [[044] Bridge GG7: 3D Lattice of Interacting Chiral Bobbers in {7, 3, 3} Honeycomb — Non-Abelian Monodromy and Emergent KMS State](../GG7/bridge_gg7_page.md)<br>**Synthesis of the GG chain:** [[044] Bridge GG8: Synthesis — 3D Chiral Bobber in {7, 3, 3} Incorporating GG2–GG7 — Stub](../GG8/bridge_gg8_page.md)<br>**Russian Notion page:** [[044] Bridge GG6](https://app.notion.com/p/44090e851bce8199802acffdb2aac8a4)<br>**Skeleton script:** [k3_bridge_gg6_eht_benchmark.py](./k3_bridge_gg6_eht_benchmark.py) · [README.md](./README.md)<br>**Root:** [[043] Root for Bridges: Flat Bands and Fractional Hall States via KMS](https://app.notion.com/p/43e90e851bce81968e14f4faae634187)

**Numbering note:** at the user's request the GG chain was cyclically renumbered so that the EHT benchmark follows the Kerr analogue `GG5` directly: the former `GG8` (this EHT benchmark) became `GG6`, the former `GG6` (3D bobber lattice) became `GG7`, and the former `GG7` (synthesis) became `GG8`.

---

## 1. Purpose and Hypothesis GG6

[Bridge GG4](../GG4/bridge_gg4_page.md) (commit `29df95e`) and [Bridge GG5](../GG5/bridge_gg5_page.md) (commit `6f4a9da`) produced dimensionless shadow, circularity and polarization observables of the effective Schwarzschild and Kerr metrics of the 3D topological defect. **Bridge GG6** confronts exactly these already computed numbers with the published horizon-scale observations of the Event Horizon Telescope (EHT) for `M87*` and `Sgr A*`, **without fitting any parameter**.

**Hypothesis GG6.** The dimensionless shadow diameter `d / r_g` and the fractional deviation `δ = (d / r_g) / (6√3) − 1` of `GG4` and `GG5`, and the `GG5` shadow shape at the `M87*`-like inclination `i = 17°`, are empirically consistent with the published EHT intervals for `M87*` and `Sgr A*`, while a flat / Newtonian ballistic capture baseline is rejected. The EHT linear-polarization angle `∠β_2` tests whether the static radial monopole of `GG4` (`γ_hel = 0`, `∠β_2 = 0°`) is excluded in favour of a helical / twisting defect (`γ_hel ≠ 0`, `GG5`).

The script reads the verified logs [../GG4/bridge_gg4_run.txt](../GG4/bridge_gg4_run.txt) and [../GG5/bridge_gg5_run.txt](../GG5/bridge_gg5_run.txt) when present (with verified fallback constants from the same logs) and cross-checks the parsed values against the fallback constants.

### Inputs from GG4 and GG5 (already computed, not refitted)

| Source | Quantity | Value |
|---|---|---|
| GG4 | `r_ph / r_H` | `1.5000000` |
| GG4 | `d / r_g` | `10.39230` (`= 6√3`) |
| GG4 | circularity / asymmetry | `1.00000000` / `0` |
| GG5, `i = 17°` | `d / r_g` for `a_* = 0, 0.3, 0.6, 0.9, 0.95` | `10.39230, 10.34096, 10.17756, 9.84880, 9.76589` |
| GG5, `i = 90°` | `d / r_g` for `a_* = 0, 0.3, 0.6, 0.9, 0.95` | `10.39230, 10.36556, 10.27612, 10.06638, 9.99784` |
| GG5, `i = 17°` | D-shape asymmetry | `0, 0.035081, 0.071960, 0.122503, 0.134558` |
| GG5, `i = 90°` | D-shape asymmetry | `0, 0.117371, 0.243951, 0.412112, 0.455838` |
| GG5, `i = 17°` / `90°` | axis ratio at `a_* = 0.95` | `0.987329` / `0.913234` |
| GG5 | `\|β_2\|`, `arg(β_2)` | `1.0000000`, `arg(β_2) = 2 γ_hel` |

---

## 2. Verified Published EHT Data

All values below were checked against the published papers (journal versions / arXiv full texts) before being written into the script.

| Observable | Published value | Source |
|---|---|---|
| `M87*` ring diameter `θ_d` | `42 ± 3 μas` | EHT Collaboration 2019, *First M87 EHT Results. I.*, ApJL 875, L1; Paper VI, ApJL 875, L6 |
| `M87*` angular gravitational radius `θ_g = GM / (D c²)` | `3.8 ± 0.4 μas` | EHT M87* Papers I and VI (2019) |
| `M87*` ratio `α = θ_d / θ_g` | `11.0 (+0.5, −0.3)` | EHT M87* Paper I (2019), Table 1 |
| `M87*` fractional deviation `δ` | `−0.01 ± 0.17` (68% credible interval) | Psaltis et al. 2020, PRL 125, 141104 (states consistency within ∼17% at the 68-percentile level); the value `δ = −0.01 ± 0.17` is quoted from the EHT M87* Paper VI posterior by Kocherlakota et al. 2021, *Constraints on black-hole charges with the 2017 EHT observations of M87\**, arXiv:2105.09343 |
| `M87*` axial ratio | `< 4:3` | EHT M87* Paper I, Table 1; Paper VI, Sec. 7.4 |
| `M87*` deviation from circularity | `≲ 10%` (rms distance from an average radius) | EHT M87* Paper I (2019) |
| `Sgr A*` ring diameter | `51.8 ± 2.3 μas` (68%) | EHT Collaboration 2022, *First Sgr A\* EHT Results. I.*, ApJL 930, L12 |
| `Sgr A*` shadow diameter | `48.7 ± 7.0 μas` | EHT Sgr A* Paper I (2022), summary table |
| `Sgr A*` `δ` (VLTI prior) | `−0.08 (+0.09, −0.09)` | EHT Sgr A* Paper VI, ApJL 930, L17 (2022); also Paper I summary table |
| `Sgr A*` `δ` (Keck prior) | `−0.04 (+0.09, −0.10)` | EHT Sgr A* Paper VI (2022); also Paper I summary table |
| `M87*` `\|β_2\|` | `0.04 – 0.07` | EHT Collaboration 2021, *First M87 EHT Results. VII.*, ApJL 910, L12, Table 2 |
| `M87*` `∠β_2` | `−163° … −127°` (Paper VIII text quotes `−163° … −129°`) | EHT M87* Paper VII, Table 2; Paper VIII, ApJL 910, L13 |
| `Sgr A*` `\|β_2\|` | `0.14 – 0.24` (combined, 90% confidence) | EHT Collaboration 2024, *First Sgr A\* EHT Results. VII.*, ApJL 964, L25; Paper VIII, ApJL 964, L26 |
| `Sgr A*` `∠β_2` as observed | `125° … 159°` | EHT Sgr A* Papers VII–VIII (2024) |
| `Sgr A*` `∠β_2` RM-derotated | `−168° … −85°` | EHT Sgr A* Papers VII–VIII (2024) |

EHT convention (M87* Paper VIII): `∠β_2 = 0°` is a radial EVPA pattern, `∠β_2 = ±180°` an azimuthal pattern, `±90°` left / right spirals.

---

## 3. Experimental Design (3 Blocks, Zero Parameter Fitting)

### Block 1 — shadow diameter `d / r_g` and fractional deviation `δ` vs `M87*` and `Sgr A*`

- `δ = (d / r_g) / (6√3) − 1` for `GG4` (`δ = 0`) and every `GG5` entry (`a_* ∈ {0, 0.3, 0.6, 0.9, 0.95}`, `i = 17°` and `90°`; expected range about `[−0.0603, 0]`).
- For each EHT dataset (`M87*`, `Sgr A*` VLTI, `Sgr A*` Keck): `z = \|δ_model − δ_EHT\| / σ_EHT`, using the published error on the side facing the model for the asymmetric `Sgr A*` intervals, and `χ²` summed over the three datasets.
- Null / falsification control: flat / Newtonian ballistic capture with `r_cap = r_H = 2 r_g`, i.e. `d_Newt / r_g = 4`, `δ_Newt ≈ −0.6151`.
- Checks: `gg4_within_m87_1sigma`, `gg4_within_sgra_1sigma`, `gg5_all_spins_within_eht_1sigma`, `newtonian_null_rejected_by_eht` (Newtonian `z > 3` for every dataset).

### Block 2 — ring circularity / asymmetry vs EHT bounds

- `GG4` circularity `1.0` and the `GG5` axis ratios (`min(width, height) / max(width, height)`) and D-shape asymmetries (`\|shift\| / (width / 2)`) at `i = 17°` (`M87*`-like) and `i = 90°`.
- EHT bounds used as published: axial ratio `< 4:3` (axis ratio `> 3/4`) and deviation from circularity `≲ 10%`.
- Inclination diagnostic: compare the maximal `i = 17°` asymmetry (about `0.135` at `a_* = 0.95`) with the edge-on value (about `0.456`), quantifying why `M87*` can look nearly circular even at high spin.
- Checks: `gg4_circularity_passes_eht`, `gg5_m87_inclination_asymmetry_suppressed`, `gg5_edge_on_stronger_than_m87_inclination`.

### Block 3 — linear polarization mode `β_2`

- Static `GG4` monopole: `γ_hel = 0`, `∠β_2 = 0°` (purely radial). Helical `GG5` defect: `∠β_2 = 2 γ_hel`, `γ_hel ∈ [−90°, +90°]`.
- Angle / chirality: test whether `∠β_2 = 0°` lies outside all EHT angle bands (`M87*`, `Sgr A*` observed, `Sgr A*` RM-derotated) and compute the implied uncalibrated helicity windows `γ_hel = ∠β_2 / 2`.
- Magnitude: compare the bare unit-normalized `GG5` texture `\|β_2\| = 1` with the EHT ranges `0.04 – 0.07` (`M87*`) and `0.14 – 0.24` (`Sgr A*`). An overprediction is recorded as an expected physical gap, never tuned away.
- Checks: `static_gg4_radial_ruled_out_by_eht_angle`, `gg5_helical_covers_m87_and_sgra_angle`, `bare_beta2_magnitude_gap_identified`. If the angle tests pass but the magnitude gap is present, Block 3 is reported as `PARTIAL`.

### Planned figures (written only on `--run`; `constrained_layout=True`, panel titles `fontsize=10`)

- `bridge_gg6_eht.png`: (1) `δ` of `GG4`, `GG5` and the Newtonian null against the EHT `1σ` / `2σ` bands; (2) `z`-scores; (3) asymmetry vs spin at `i = 17°` and `90°` with the EHT circularity bounds; (4) `∠β_2` of static `GG4`, the `GG5` helical sweep and the EHT bands.
- `bridge_gg6_rainbow.png`: (1) `d / r_g(a_*, i)` heatmap with EHT `1σ` contours; (2) sky-plane `GG4` circle, `GG5` `a_* = 0.9`, `i = 17°` shadow and EHT `1σ` bands; (3) `∠β_2(γ_hel)` with implied helicity windows; (4) bare `\|β_2\| = 1` vs EHT `\|β_2\|`.

---

## 4. What Bridge GG6 Tests and What It Does Not Prove

- **Tests:** whether the already computed `GG4` / `GG5` dimensionless shadow size, shape and polarization observables are consistent with published horizon-scale EHT data, and whether they are distinguished from a flat / Newtonian baseline.
- **Does not prove:** `GG4` / `GG5` share the exact Schwarzschild / Kerr null-geodesic sector, so matching `d / r_g` and `δ` alone does **not** distinguish the emergent topological metric from standard GR Kerr. Passing confirms empirical consistency, not uniqueness.
- **Polarization caveat:** `∠β_2` measured by the EHT reflects the magnetic-field and plasma geometry of the accretion flow (and, for `Sgr A*`, external Faraday rotation), not a direct measurement of a defect helicity. The mapping `γ_hel = ∠β_2 / 2` is an uncalibrated dictionary between the `GG5` texture and the EVPA pattern. The `Sgr A*` observed and RM-derotated angle bands have opposite signs, so both are reported.
- **Magnitude gap:** the bare `\|β_2\| = 1` of the vacuum texture is expected to exceed the observed `\|β_2\|`, because EHT images include plasma Faraday scrambling and finite (`≈ 20 μas`) VLBI beam dilution that `GG5` does not model.
- **Circularity definitions:** the `GG5` D-shape asymmetry, the axis ratio and the EHT fractional diameter spread are related but not identical measures; comparisons are made with the published axial-ratio and `≲ 10%` bounds.

## 5. Status

Hypothesis and autonomous skeleton script ready; calculation NOT run yet. Only `py_compile` and a dry import were verified. The run (`--run`) is possible only after an explicit green light from the user.
