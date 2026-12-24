# [044] Bridge GG4: Topological Defect as a Microscopic Static Schwarzschild Black Hole

**Status:** Hypothesis and autonomous skeleton script ready; calculation NOT run yet (awaiting explicit user green light).<br>**Format:** Clean Unicode math, no LaTeX.<br>**Skeleton script:** [k3_bridge_gg4_schwarzschild.py](./k3_bridge_gg4_schwarzschild.py) · [README.md](./README.md)<br>**Parent hypothesis:** [[044] Bridge GG: 3D Bulk Defect Geometry — Chiral Bobber, {7, 3, 3} Honeycomb and Non-Abelian Monodromy](../bridge_gg_page.md)<br>**Predecessor (effective metric, surface gravity, Hawking / KMS temperature):** [[044] Bridge GG3](../GG3/bridge_gg3_page.md)<br>**Earlier experiments:** [[044] Bridge GG1](../GG1/bridge_gg1_page.md) · [[044] Bridge GG2](../GG2/bridge_gg2_page.md)<br>**Rotating extension:** [[044] Bridge GG5: Rotating Topological Defect as a Microscopic Kerr Black Hole — Stub](../GG5/bridge_gg5_page.md)<br>**Defect lattice:** [[044] Bridge GG6](../GG6/bridge_gg6_page.md)<br>**Synthesis:** [[044] Bridge GG7](../GG7/bridge_gg7_page.md)<br>**Comparison with EHT observations:** [[044] Bridge GG8: Comparison with Published EHT Observations (M87* and Sgr A*) — Photon Ring, Shadow, and Polarization — Stub](../GG8/bridge_gg8_page.md)<br>**Russian Notion page:** [[044] Bridge GG4](https://app.notion.com/p/44090e851bce81588fc8dd974f5da42b)<br>**Root:** [[043] Root for Bridges: Flat Bands and Fractional Hall States via KMS](https://app.notion.com/p/43e90e851bce81968e14f4faae634187)

---

## 1. Place in the GG Chain and Continuity from GG3

- [Bridge GG1](../GG1/bridge_gg1_page.md) verified a single 3D chiral bobber whose core ends in a Bloch point.
- [Bridge GG2](../GG2/bridge_gg2_page.md) treated the 2D slices of the bobber as a 2D horizon and found a holographic boundary law for the entanglement entropy.
- [Bridge GG3](../GG3/bridge_gg3_page.md) built the effective Painlevé–Gullstrand metric of those 2D slices: the horizon `f(R_H) = 0` sits on the `n_z = 0` ring, the surface gravity scales as `κ ∝ 1 / R_H`, and the first law `ΔE` vs `S_ent(R_H)` is linear (`R² = 0.99570`). The KMS temperature had the same order of magnitude as `κ / (2π)` but did not track it across slices.
- **Bridge GG4** moves from 2D slices to the **full 3D static defect**: the Bloch point itself is treated as a microscopic analogue of a static (non-rotating) Schwarzschild black hole. It also provides the dimensionless photon-sphere and shadow pre-check that feeds the comparison with published EHT data in [Bridge GG8](../GG8/bridge_gg8_page.md).

**Hypothesis GG4.** A static radial hedgehog / Bloch point `n(r) = r̂ = (x, y, z) / |r|` with quantized topological charge `|Q_BP| = 1` carries an emergent magnetic monopole field `B_em(r) = r̂ / r²`. Its `1 / r` integrated potential fixes a radial free-fall velocity `v_r(r) / c_eff = −√(r_H / r)`, which in Painlevé–Gullstrand form gives the **static Schwarzschild effective metric** `f(r) = 1 − v_r² / c_eff² = 1 − r_H / r`. The null geodesics of this metric must reproduce the Schwarzschild photon sphere `r_ph / r_H = 3/2` and the apparent shadow radius `r_sh / r_H = 3√3 / 2 ≈ 2.598`, with a perfectly circular shadow (static `SO(3)` symmetry). In the 3D quantum tight-binding model the entanglement entropy of concentric 3D balls around the defect should follow the **Bekenstein–Hawking area law** `4π R²` rather than the volume law `(4/3)π R³`, and the defect should leave a non-zero excess entropy. All of this is to be tested without fitted parameters.

### Honest caveats fixed before any run

- The dimensionless horizon radius is a canonical choice `r_H = 1.0` (and `c_eff = 1.0`). The hedgehog fixes the `1 / r` shape of the potential, not an absolute horizon scale; GG4 tests the shape, the scaling and the dimensionless geodesic ratios, not a derivation of the value of `r_H`.
- Because the static metric is spherically symmetric, every plane through the centre is an equivalent equatorial plane. The circularity check therefore re-measures the critical impact parameter independently in 24 azimuthal planes; by construction of the static case this gives `circularity = 1`, which is the baseline against which the Kerr asymmetry of [GG5](../GG5/bridge_gg5_page.md) will be compared.
- The shadow image in the rainbow figure is a simulated intensity map built from the numerically found `b_crit` (dark disk inside `b_crit`, photon-ring glow just outside it); the shadow radius itself comes from the RK4 bisection.
- On the `8 × 8 × 8` lattice the balls at `R = 1.0` and `R = 1.5` contain the same 8 sites (the next shell is at `r ≈ 1.658`), so these two points coincide in the fits.

## 2. Mathematical Formulation

### Block 1 — 3D static Bloch point, emergent monopole flux and effective Schwarzschild metric

- Texture: `n(r) = r̂` on Fibonacci shells at `r ∈ {1.0, 2.0, 3.0, 4.0, 5.0}` (800 points each) and on an `8³` cubic diagnostic lattice with `r = 0` between lattice sites.
- Topological charge: discrete Berg–Lüscher solid-angle sum on closed triangulated lat-lon spheres (`24 × 48`), `Q_BP = (1 / 4π) ∑ Ω(n₁, n₂, n₃)`, with the signed solid angle from the Van Oosterom–Strackee formula.
- Emergent monopole: `B_em,i = n · (∂_j n × ∂_k n)` (cyclic `i, j, k`) by central finite differences (step `10⁻⁴`). Target: `B_em = r̂ / r²`, i.e. `|B_em| r² = 1` (isotropy and inverse-square law) and Gauss flux `Φ_B = ∮ B_em · dS = 4π Q_BP = 4π`.
- Potential and metric: `ψ(r) = ∫_r^∞ B_r(s) ds` (log-grid trapezoid plus tail) should give `ψ(r) · r = 1`; `v_r / c_eff = −√(r_H ψ(r))`, `f(r) = 1 − r_H ψ(r)`; surface gravity `κ = ½ c_eff |f′(r_H)|` from a numeric derivative, target `1 / (2 r_H) = 0.5`; `T_H = κ / (2π)`, target `1 / (4π r_H) ≈ 0.079577`.
- Null control: uniform field `n = +ẑ` → `Q_BP = 0`, `B_em = 0`, `f(r) = 1`, `κ = 0`.

### Block 2 — RK4 null geodesics, photon sphere and apparent shadow (dimensionless EHT pre-check for GG8)

- Orbit equation in `u = 1 / r`: `d²u / dφ² + u = (3/2) r_H u²`, integrated with RK4 (step `Δφ = 2·10⁻³`) from `r_0 = 50 r_H` with impact parameter `b`; `(du/dφ)² = 1/b² − u² + r_H u³`. A ray is captured when `r ≤ r_H`; it escapes when it passes its periapsis and returns to `r_0`. Neither `1.5` nor `2.598` is hard-coded in the search.
- Photon sphere: maximum of `V_eff(r) = f(r) / r²` on a fine grid in `(1.01 r_H, 6 r_H)` plus golden-section refinement. Target `r_ph / r_H = 1.5`.
- Shadow radius: bisection over RK4 ray tracing separating captured from escaping rays. Target `r_sh / r_H = b_crit / r_H = 3√3 / 2 ≈ 2.598076`. Recorded for GG8: `d / r_g = 2 r_sh / (r_H / 2) ≈ 10.3923`.
- Circularity: `circularity = min b_crit(α) / max b_crit(α)` over 24 azimuthal planes. Target `1.0000` (zero asymmetry).
- Deflection: `Δφ(b) = φ_tot(b) − [π − 2 arcsin(b / r_0)]` for `b > b_crit`, recorded as `b → b_crit⁺` (logarithmic divergence, diagnostic).
- Null control: flat metric `r_H = 0` → no capture and `Δφ = 0` for all `b`.

### Block 3 — 3D quantum defect tight-binding model and Bekenstein–Hawking area law

- Lattice `8 × 8 × 8` (512 sites, 1024 spin-orbital states), centred so that `r = 0` lies between sites at `(3.5, 3.5, 3.5)` (minimum site radius `√0.75 ≈ 0.866`).
- `H_3D = −t ∑_⟨i,j⟩ (c_i† c_j + h.c.) + J_H ∑_i c_i† (σ · n(r_i)) c_i`, with `t = 1.0`, `J_H = 2.0`, half filling `μ = 0` (`N_occ = 512`), open boundaries.
- Run for the Bloch-point hedgehog `n = r̂` and the uniform control `n = +ẑ`.
- Ground-state correlation matrix `C = U_occ U_occ†`; Peschel entropy `S_ent(R) = −∑ [ν ln ν + (1 − ν) ln(1 − ν)]` of the reduced `C` for concentric balls `R ∈ {1.0, 1.5, 2.0, 2.5, 3.0, 3.5}`.
- Fits: area law `S_ent(R) ≈ α_A · 4π R² + γ` vs volume law `S_ent(R) ≈ α_V · (4/3)π R³ + c`; defect excess entropy `ΔS_3D(R) = S_ent^(BP)(R) − S_ent^(uniform)(R)`.
- Shell KMS: shell sites `|r − R_ref| ≤ 0.5` with `R_ref = 2.0`; `S_KMS(β)` from the eigenvalues of the shell block of `H_3D` with Fermi–Dirac occupations; unique `β_eff` from bisection of `S_KMS(β_eff) = S_ent(R_ref)`.

## 3. Zero-Fitting Clean Controls and Explicit PASS/FAIL Criteria

Fixed parameters: `r_H = 1.0`, `c_eff = 1.0` (Blocks 1–2); `L_3d = 8`, `t = 1.0`, `J_H = 2.0`, `μ = 0` (Block 3). No parameter is adjusted after seeing results; all thresholds are fixed in the script before any run.

| Block | Check | PASS condition |
| --- | --- | --- |
| 1 | `Q_BP_quantized` | `\|\|Q_BP\| − 1\| < 10⁻⁴` on all five shells |
| 1 | `monopole_flux_4pi` | `\|Φ_B / 4π − 1\| < 10⁻³` on all shells |
| 1 | `inv_r2_scaling` | `max \|\|B_em\| r² − 1\| < 10⁻³` and anisotropy `< 10⁻³` on all shells, and on the cubic lattice |
| 1 | `horizon_and_kappa_exact` | `\|f(r_H)\| < 10⁻⁹`, `\|κ − 0.5\| < 10⁻⁶`, `\|T_H − 1/(4π)\| < 10⁻⁶`, `\|ψ(r) r − 1\| < 10⁻³` on all shells |
| 1 | `null_control_flat` | uniform field: `\|Q_BP\| < 10⁻¹⁰`, `\|B_em\| < 10⁻¹⁰`, `\|Φ_B\| < 10⁻¹⁰`, `\|f − 1\| < 10⁻¹⁰`, `κ < 10⁻¹⁰` |
| 2 | `photon_sphere_1p5` | `\|r_ph / r_H − 1.5\| < 10⁻⁴` |
| 2 | `shadow_radius_3sqrt3_over_2` | `b_crit` finite and `\|r_sh / r_H − 3√3/2\| < 10⁻³` |
| 2 | `shadow_circularity_unity` | `\|circularity − 1\| < 10⁻⁶` |
| 2 | `flat_control_zero_deflection` | flat metric: no captured ray, all rays escape, `max \|Δφ\| < 10⁻⁶` |
| 3 | `half_filling_both` | `N_occ = 512` for both the Bloch point and the uniform control |
| 3 | `area_law_3d_preferred` | `R²_area > R²_vol` on the Bloch-point ground state |
| 3 | `defect_excess_nonzero` | `max \|ΔS_3D(R)\| > 0.05` |
| 3 | `beta_eff_3d_unique` | `β_eff` bracketed, `β_eff > 0`, residual `< 10⁻⁸`, `S_KMS(β)` strictly decreasing |

Block verdict: `PASS` if all checks of the block pass, `FAIL` if none passes, otherwise `PARTIAL`. Overall verdict: `PASS` if all three blocks pass, `FAIL` if all three fail, otherwise `PARTIAL`.

## 4. Outputs (written only on `--run`)

- [k3_bridge_gg4_schwarzschild.py](./k3_bridge_gg4_schwarzschild.py) — autonomous script (numpy, matplotlib with Agg). Without flags it only prints the plan; the numerical blocks run only with `--run`.
- `bridge_gg4_run.txt` — run log (created only on `--run`).
- `bridge_gg4_schwarzschild.png` — 4 panels: (1) `f(r)` and `V_eff(r)` with `r_H` and `r_ph`; (2) RK4 null rays (captured, photon ring, lensed); (3) `S_ent(R)` vs area and volume laws; (4) `ΔS_3D(R)` and shell `β_eff`.
- `bridge_gg4_rainbow.png` — 4 panels: (1) equatorial `|B_em(x, y, 0)|`; (2) simulated static shadow and photon-ring map; (3) `Δφ(b)` near `b_crit`; (4) shell `S_KMS(β)` vs `S_ent(R_ref)`.

## 5. Status

Hypothesis and autonomous skeleton script ready; calculation NOT run yet (awaiting explicit user green light). Only `py_compile` and a dry import were performed; `--run` was not executed.
