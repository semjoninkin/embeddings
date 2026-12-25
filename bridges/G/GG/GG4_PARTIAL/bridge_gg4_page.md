# [044] Bridge GG4: Topological Defect as a Microscopic Static Schwarzschild Black Hole

**Status:** Run completed after the user's explicit green light (exit code 0, single run, script unchanged). **Overall verdict: PARTIAL** (Block 1 PARTIAL, Block 2 PASS, Block 3 PASS); see [Results](#6-results).<br>**Format:** Clean Unicode math, no LaTeX.<br>**Skeleton script:** [k3_bridge_gg4_schwarzschild.py](./k3_bridge_gg4_schwarzschild.py) · [README.md](./README.md)<br>**Parent hypothesis:** [[044] Bridge GG: 3D Bulk Defect Geometry — Chiral Bobber, {7, 3, 3} Honeycomb and Non-Abelian Monodromy](../bridge_gg_page.md)<br>**Predecessor (effective metric, surface gravity, Hawking / KMS temperature):** [[044] Bridge GG3](../GG3_PARTIAL/bridge_gg3_page.md)<br>**Earlier experiments:** [[044] Bridge GG1](../GG1_PARTIAL/bridge_gg1_page.md) · [[044] Bridge GG2](../GG2_PARTIAL/bridge_gg2_page.md)<br>**Rotating extension:** [[044] Bridge GG5: Rotating Topological Defect as a Microscopic Kerr Black Hole — Stub](../GG5_PARTIAL/bridge_gg5_page.md)<br>**Defect lattice:** [[044] Bridge GG7](../GGX/GGX1_FAIL/bridge_ggx1_page.md)<br>**Synthesis:** [[044] Bridge GG8](../GG8/bridge_gg8_page.md)<br>**Comparison with EHT observations:** [[044] Bridge GG6: Empirical Benchmark Against Published EHT Data (M87* and Sgr A*)](../GG6_PARTIAL/bridge_gg6_page.md)<br>**Russian Notion page:** [[044] Bridge GG4](https://app.notion.com/p/44090e851bce81588fc8dd974f5da42b)<br>**Root:** [[043] Root for Bridges: Flat Bands and Fractional Hall States via KMS](https://app.notion.com/p/43e90e851bce81968e14f4faae634187)

---

## 1. Place in the GG Chain and Continuity from GG3

- [Bridge GG1](../GG1_PARTIAL/bridge_gg1_page.md) verified a single 3D chiral bobber whose core ends in a Bloch point.
- [Bridge GG2](../GG2_PARTIAL/bridge_gg2_page.md) treated the 2D slices of the bobber as a 2D horizon and found a holographic boundary law for the entanglement entropy.
- [Bridge GG3](../GG3_PARTIAL/bridge_gg3_page.md) built the effective Painlevé–Gullstrand metric of those 2D slices: the horizon `f(R_H) = 0` sits on the `n_z = 0` ring, the surface gravity scales as `κ ∝ 1 / R_H`, and the first law `ΔE` vs `S_ent(R_H)` is linear (`R² = 0.99570`). The KMS temperature had the same order of magnitude as `κ / (2π)` but did not track it across slices.
- **Bridge GG4** moves from 2D slices to the **full 3D static defect**: the Bloch point itself is treated as a microscopic analogue of a static (non-rotating) Schwarzschild black hole. It also provides the dimensionless photon-sphere and shadow pre-check that feeds the comparison with published EHT data in [Bridge GG6](../GG6_PARTIAL/bridge_gg6_page.md).

**Hypothesis GG4.** A static radial hedgehog / Bloch point `n(r) = r̂ = (x, y, z) / |r|` with quantized topological charge `|Q_BP| = 1` carries an emergent magnetic monopole field `B_em(r) = r̂ / r²`. Its `1 / r` integrated potential fixes a radial free-fall velocity `v_r(r) / c_eff = −√(r_H / r)`, which in Painlevé–Gullstrand form gives the **static Schwarzschild effective metric** `f(r) = 1 − v_r² / c_eff² = 1 − r_H / r`. The null geodesics of this metric must reproduce the Schwarzschild photon sphere `r_ph / r_H = 3/2` and the apparent shadow radius `r_sh / r_H = 3√3 / 2 ≈ 2.598`, with a perfectly circular shadow (static `SO(3)` symmetry). In the 3D quantum tight-binding model the entanglement entropy of concentric 3D balls around the defect should follow the **Bekenstein–Hawking area law** `4π R²` rather than the volume law `(4/3)π R³`, and the defect should leave a non-zero excess entropy. All of this is to be tested without fitted parameters.

### Honest caveats fixed before any run

- The dimensionless horizon radius is a canonical choice `r_H = 1.0` (and `c_eff = 1.0`). The hedgehog fixes the `1 / r` shape of the potential, not an absolute horizon scale; GG4 tests the shape, the scaling and the dimensionless geodesic ratios, not a derivation of the value of `r_H`.
- Because the static metric is spherically symmetric, every plane through the centre is an equivalent equatorial plane. The circularity check therefore re-measures the critical impact parameter independently in 24 azimuthal planes; by construction of the static case this gives `circularity = 1`, which is the baseline against which the Kerr asymmetry of [GG5](../GG5_PARTIAL/bridge_gg5_page.md) will be compared.
- The shadow image in the rainbow figure is a simulated intensity map built from the numerically found `b_crit` (dark disk inside `b_crit`, photon-ring glow just outside it); the shadow radius itself comes from the RK4 bisection.
- On the `8 × 8 × 8` lattice the balls at `R = 1.0` and `R = 1.5` contain the same 8 sites (the next shell is at `r ≈ 1.658`), so these two points coincide in the fits.

## 2. Mathematical Formulation

### Block 1 — 3D static Bloch point, emergent monopole flux and effective Schwarzschild metric

- Texture: `n(r) = r̂` on Fibonacci shells at `r ∈ {1.0, 2.0, 3.0, 4.0, 5.0}` (800 points each) and on an `8³` cubic diagnostic lattice with `r = 0` between lattice sites.
- Topological charge: discrete Berg–Lüscher solid-angle sum on closed triangulated lat-lon spheres (`24 × 48`), `Q_BP = (1 / 4π) ∑ Ω(n₁, n₂, n₃)`, with the signed solid angle from the Van Oosterom–Strackee formula.
- Emergent monopole: `B_em,i = n · (∂_j n × ∂_k n)` (cyclic `i, j, k`) by central finite differences (step `10⁻⁴`). Target: `B_em = r̂ / r²`, i.e. `|B_em| r² = 1` (isotropy and inverse-square law) and Gauss flux `Φ_B = ∮ B_em · dS = 4π Q_BP = 4π`.
- Potential and metric: `ψ(r) = ∫_r^∞ B_r(s) ds` (log-grid trapezoid plus tail) should give `ψ(r) · r = 1`; `v_r / c_eff = −√(r_H ψ(r))`, `f(r) = 1 − r_H ψ(r)`; surface gravity `κ = ½ c_eff |f′(r_H)|` from a numeric derivative, target `1 / (2 r_H) = 0.5`; `T_H = κ / (2π)`, target `1 / (4π r_H) ≈ 0.079577`.
- Null control: uniform field `n = +ẑ` → `Q_BP = 0`, `B_em = 0`, `f(r) = 1`, `κ = 0`.

### Block 2 — RK4 null geodesics, photon sphere and apparent shadow (dimensionless EHT pre-check for GG6)

- Orbit equation in `u = 1 / r`: `d²u / dφ² + u = (3/2) r_H u²`, integrated with RK4 (step `Δφ = 2·10⁻³`) from `r_0 = 50 r_H` with impact parameter `b`; `(du/dφ)² = 1/b² − u² + r_H u³`. A ray is captured when `r ≤ r_H`; it escapes when it passes its periapsis and returns to `r_0`. Neither `1.5` nor `2.598` is hard-coded in the search.
- Photon sphere: maximum of `V_eff(r) = f(r) / r²` on a fine grid in `(1.01 r_H, 6 r_H)` plus golden-section refinement. Target `r_ph / r_H = 1.5`.
- Shadow radius: bisection over RK4 ray tracing separating captured from escaping rays. Target `r_sh / r_H = b_crit / r_H = 3√3 / 2 ≈ 2.598076`. Recorded for GG6: `d / r_g = 2 r_sh / (r_H / 2) ≈ 10.3923`.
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

## 4. Outputs (written on `--run`)

- [k3_bridge_gg4_schwarzschild.py](./k3_bridge_gg4_schwarzschild.py) — autonomous script (numpy, matplotlib with Agg). Without flags it only prints the plan; the numerical blocks run only with `--run`.
- [bridge_gg4_run.txt](./bridge_gg4_run.txt) — full run log.
- [bridge_gg4_schwarzschild.png](./bridge_gg4_schwarzschild.png) — 4 panels: (1) `f(r)` and `V_eff(r)` with `r_H` and `r_ph`; (2) RK4 null rays (captured, photon ring, lensed); (3) `S_ent(R)` vs area and volume laws; (4) `ΔS_3D(R)` and shell `β_eff`.
- [bridge_gg4_rainbow.png](./bridge_gg4_rainbow.png) — 4 panels: (1) `|B_em|` on the nearest-to-equator lattice slice `z = +0.62`; (2) simulated static shadow and photon-ring map; (3) `Δφ(b)` near `b_crit`; (4) shell `S_KMS(β)` vs `S_ent(R_ref)`.

## 5. Status

Run completed after the user's explicit green light (exit code 0, single run, script unchanged). Overall verdict: **PARTIAL** (Block 1 PARTIAL, Block 2 PASS, Block 3 PASS). GG1–GG3 and GG5–GG8 were not modified.


---

## 6. Results

**Run:** `python3 G/GG/GG4_PARTIAL/k3_bridge_gg4_schwarzschild.py --run`, executed once after the user's explicit green light, exit code 0, script not modified (SHA-256 identical before and after the run). Later, with the user's explicit approval, the plotting slice of rainbow panel (1) was fixed (plotting only; no physics, tolerances, parameters or checks changed) and the script was rerun once more: exit code 0, no warnings on stderr, and the log `bridge_gg4_run.txt` is byte-identical to the first run, so all numbers are unchanged. Fixed parameters as in section 3 (`r_H = 1.0`, `c_eff = 1.0`, `L_3d = 8`, `t = 1.0`, `J_H = 2.0`, `μ = 0`). The script writes the log itself.

**Overall verdict: PARTIAL** (Block 1 PARTIAL, Block 2 PASS, Block 3 PASS).

**Artifacts:** [bridge_gg4_run.txt](./bridge_gg4_run.txt) (full log) · [bridge_gg4_schwarzschild.png](./bridge_gg4_schwarzschild.png) · [bridge_gg4_rainbow.png](./bridge_gg4_rainbow.png) · [k3_bridge_gg4_schwarzschild.py](./k3_bridge_gg4_schwarzschild.py)

### 6.1 Block 1 — 3D Bloch point, emergent monopole and effective Schwarzschild metric: PARTIAL

| r | Q_BP | Φ_B / 4π | ⟨\|B_em\| r²⟩ | max ‖\|B_em\| r² − 1\| | anisotropy | ψ(r) · r |
|---|---|---|---|---|---|---|
| 1.00 | +1.0000000 | 1.0000000 | 1.0000000 | 9.96·10⁻⁹ | 2.62·10⁻⁹ | 1.0000026 |
| 2.00 | +1.0000000 | 1.0000000 | 1.0000000 | 2.49·10⁻⁹ | 6.55·10⁻¹⁰ | 1.0000023 |
| 3.00 | +1.0000000 | 1.0000000 | 1.0000000 | 1.11·10⁻⁹ | 2.91·10⁻¹⁰ | 1.0000021 |
| 4.00 | +1.0000000 | 1.0000000 | 1.0000000 | 6.23·10⁻¹⁰ | 1.65·10⁻¹⁰ | 1.0000019 |
| 5.00 | +1.0000000 | 1.0000000 | 1.0000000 | 3.99·10⁻¹⁰ | 1.06·10⁻¹⁰ | 1.0000018 |

- Null control (uniform `n = +ẑ`): `Q_BP = 0`, `max \|B_em\| = 0`, `Φ_B = 0` on all five shells.
- Cubic diagnostic lattice: min r = 1.0825, `max ‖\|B_em\| r² − 1\| = 1.23·10⁻⁹`.
- Metric: `ψ(r_H) = 1.000002647`, `f(r_H) = −2.647·10⁻⁶`, numeric `f′(r_H) = 1.0000032`, `κ = 0.5000016` (exact 0.5000000), `T_H = 0.0795777` (exact 0.0795775).
- Checks: `Q_BP_quantized = True`, `monopole_flux_4pi = True`, `inv_r2_scaling = True`, `horizon_and_kappa_exact = False`, `null_control_flat = True`.
- Interpretation: the hedgehog carries the quantized Berg–Lüscher charge `Q_BP = +1`, the emergent flux is `4π`, and `\|B_em\| ∝ 1 / r²` holds to about `10⁻⁸` or better, isotropically; the uniform control is flat. The integrated potential gives `ψ(r) · r ≈ 1.000002`, so the effective metric is Schwarzschild in shape. The check `horizon_and_kappa_exact` is **False** only against the strict pre-registered tolerances: `\|f(r_H)\| = 2.647·10⁻⁶` exceeds the threshold `10⁻⁹`, and `\|κ − 0.5\| = 1.6·10⁻⁶` exceeds the threshold `10⁻⁶` (by about 1.6 times). `T_H` agrees within `2·10⁻⁷`. This is a `10⁻⁶`-level numerical residual of the potential integration and the finite-difference derivative, not a qualitative deviation; the tolerance was not relaxed after the run.

### 6.2 Block 2 — RK4 null geodesics, photon sphere and shadow: PASS

- Photon sphere: `r_ph / r_H = 1.5000000` (target 1.5), `V_max = 0.1481481`.
- Shadow: `b_crit / r_H = 2.5980762` (target 3√3 / 2 = 2.5980762), 44 bisection iterations, `d / r_g = 10.39230`.
- Circularity = 1.00000000, asymmetry = 0.00·10⁰ (24 azimuthal planes).
- Deflection `Δφ` (b / b_crit → Δφ): 1.0005 → 7.20233, 1.0010 → 6.51065, 1.0020 → 5.82023, 1.0050 → 4.91143, 1.0100 → 4.22966, 1.0200 → 3.55724, 1.0500 → 2.69547, 1.1000 → 2.08053, 1.2000 → 1.51919, 1.5000 → 0.90213, 2.0000 → 0.55692, 3.0000 → 0.32033, 5.0000 → 0.17439; decreasing with b: True (diagnostic).
- Flat control `r_H = 0`: no captured ray; `Δφ` = −3.37·10⁻⁹ (b = 0.5), −6.65·10⁻⁹ (b = 1), −1.36·10⁻⁸ (b = 2), −1.60·10⁻⁸ (b = 2.598), −3.31·10⁻⁸ (b = 4), −6.04·10⁻⁸ (b = 6), −1.00·10⁻⁷ (b = 10).
- Checks: `photon_sphere_1p5 = True`, `shadow_radius_3sqrt3_over_2 = True`, `shadow_circularity_unity = True`, `flat_control_zero_deflection = True`.

**Dimensionless baseline handed to GG6 (and GG5):** `r_ph / r_H = 1.5000000`, `r_sh / r_H = 2.5980762`, `d / r_g = 10.39230`, circularity = 1.00000000. These are the static Schwarzschild reference values; GG6 compares them with published EHT shadow diameters, and GG5 tests whether rotation (Kerr) breaks the circularity.

- Interpretation: all four checks pass to the printed precision. The deflection angle grows as b approaches `b_crit` from above (from 0.17439 at b / b_crit = 5 to 7.20233 at 1.0005), consistent with the logarithmic divergence near the photon sphere.

### 6.3 Block 3 — 3D 8³ tight-binding defect and area vs volume law: PASS

Lattice: min site r = 0.86603; `N_occ` BP = 512, uniform = 512; gap BP = 0.10639, uniform = 0.12836.

| R | sites in ball | S_BP | S_uniform | ΔS_3D |
|---|---|---|---|---|
| 1.0 | 8 | 5.46946 | 5.50979 | −0.04033 |
| 1.5 | 8 | 5.46946 | 5.50979 | −0.04033 |
| 2.0 | 32 | 18.82800 | 18.25014 | +0.57786 |
| 2.5 | 56 | 28.41425 | 27.87515 | +0.53910 |
| 3.0 | 136 | 55.51102 | 54.40778 | +1.10323 |
| 3.5 | 160 | 60.39102 | 60.11452 | +0.27650 |

- BP fits: area `R² = 0.95525` (rms 4.65029, slope 0.439195); volume `R² = 0.93092` (rms 5.77756, slope 0.345164).
- Uniform fits (diagnostic): area `R² = 0.95869`, volume `R² = 0.93734`.
- Shell KMS: 48 shell sites, `S_ent(R_ref) = 18.82800`, `β_eff = 2.023314` (residual 2.13·10⁻¹⁰, bracketed = True, monotone = True), `T_KMS = 0.494239`, `T_H = 0.079578`.
- Checks: `half_filling_both = True`, `area_law_3d_preferred = True`, `defect_excess_nonzero = True`, `beta_eff_3d_unique = True`.
- Interpretation and caveats:
  - Both systems are exactly half filled (`N_occ = 512`).
  - The area law fits the Bloch-point entropy better than the volume law (`R²` 0.95525 vs 0.93092), but the preference is modest, the rms residuals are large (4.65 and 5.78 on entropies up to about 60), and the uniform control shows the same preference (0.95869 vs 0.93734). The area-law preference is therefore not specific to the defect.
  - `ΔS_3D` is non-zero (`max \|ΔS_3D\| = 1.10323`) but not a uniform excess: it is negative at `R = 1.0` and `1.5` (−0.04033) and non-monotonic afterwards (+0.57786, +0.53910, +1.10323, +0.27650).
  - `R = 1.0` and `R = 1.5` contain the same 8 sites, as anticipated before the run.
  - A unique `β_eff = 2.023314` exists, but the corresponding `T_KMS = 0.494239` is about 6.2 times the geometric `T_H = 0.079578`; the check only required uniqueness, not agreement with `T_H`.

### 6.4 Figures

![Bridge GG4: effective Schwarzschild metric, RK4 null rays, 3D ball entanglement entropy, defect excess entropy](./bridge_gg4_schwarzschild.png)

![Bridge GG4: emergent monopole equatorial slice, static shadow, deflection angle, shell KMS entropy](./bridge_gg4_rainbow.png)

- `bridge_gg4_schwarzschild.png`: all four panels rendered cleanly with readable labels and no clipping. Panel (1) shows `f(r)` crossing zero at `r_H` and the `V_eff` maximum at `r_ph = 1.5`; panel (2) shows captured (red), near-critical and lensed (blue) rays around the horizon disk with the photon-sphere and shadow circles; panel (3) shows `S_ent(R)` with the area and volume fits; panel (4) shows `ΔS_3D(R)` negative at `R ≤ 1.5` and peaking at `R = 3.0`.
- `bridge_gg4_rainbow.png`: all four panels rendered cleanly. Panel (1) plots the emergent monopole field `|B_em(x, y, z = +0.62)|` on the nearest-to-equator lattice slice `z = +0.62` of the centred `8³` diagnostic lattice (spacing 1.25, so the planes nearest the equator are `z = ±0.625`; the positive one is chosen). In the first run this panel was blank because the slice filter required `|z| < 10⁻⁹`, which no lattice site satisfies; after the user's approved plotting-only fix it shows the 8 × 8 sites of that slice, coloured by `|B_em|` (strongest on the four sites nearest the centre) with arrows pointing radially outward, as expected for a monopole. The rerun emitted no warnings on stderr, and the numeric cubic-lattice check (`max ‖|B_em| r² − 1| = 1.23·10⁻⁹`) is unchanged. Panels (2)–(4) are clean: the simulated circular shadow with photon-ring glow (`r_sh = 2.59808 r_H`, circularity 1.000000), `Δφ(b)` diverging toward `b_crit` with the flat control at zero, and the shell `S_KMS(β)` curve crossing `S_ent(R_ref)` at `β_eff = 2.02331`.
