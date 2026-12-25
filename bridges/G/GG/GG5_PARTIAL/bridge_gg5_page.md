# [044] Bridge GG5: Topological Defect as a Rotating Kerr Black Hole

**Status:** Run completed after the user's explicit green light (exit code 0, single run, script unchanged). **Overall verdict: PASS** (Block 1 PASS, Block 2 PASS, Block 3 PASS); see [Results](#6-results).<br>**Format:** Clean Unicode math, no LaTeX.<br>**Skeleton script:** [k3_bridge_gg5_kerr.py](./k3_bridge_gg5_kerr.py) · [README.md](./README.md)<br>**Parent hypothesis:** [[044] Bridge GG: 3D Bulk Defect Geometry — Chiral Bobber, {7, 3, 3} Honeycomb and Non-Abelian Monodromy](../bridge_gg_page.md)<br>**Static counterpart:** [[044] Bridge GG4](../GG4_PARTIAL/bridge_gg4_page.md)<br>**Earlier experiments:** [[044] Bridge GG1](../GG1_PARTIAL/bridge_gg1_page.md) · [[044] Bridge GG2](../GG2_PARTIAL/bridge_gg2_page.md) · [[044] Bridge GG3](../GG3_PARTIAL/bridge_gg3_page.md)<br>**Defect lattice:** [[044] Bridge GG7](../GGX/GGX1_FAIL/bridge_ggx1_page.md)<br>**Synthesis:** [[044] Bridge GG8](../GG8/bridge_gg8_page.md)<br>**Comparison with EHT observations:** [[044] Bridge GG6](../GG6_PARTIAL/bridge_gg6_page.md)<br>**Russian Notion page:** [[044] Bridge GG5](https://app.notion.com/p/44090e851bce810192c7e1d7a35444c9)<br>**Root:** [[043] Root for Bridges: Flat Bands and Fractional Hall States via KMS](https://app.notion.com/p/43e90e851bce81968e14f4faae634187)

---

## 1. Place in the GG Chain and Continuity from GG4

- [Bridge GG4](../GG4_PARTIAL/bridge_gg4_page.md) treated the static 3D Bloch point as a microscopic static Schwarzschild black hole: `|Q_BP| = 1`, emergent monopole `B_em = r̂ / r²`, `f(r) = 1 − r_H / r`, photon sphere `r_ph / r_H = 1.5`, shadow `r_sh / r_H = 3√3 / 2 ≈ 2.598076`, `d / r_g = 6√3 ≈ 10.39230`, and a perfectly circular shadow (circularity `1.00000000`).
- **Bridge GG5** adds **rotation**: an azimuthal helicity `γ_hel` of the Bloch point and a frame-dragging flow. The rotating defect is treated as a microscopic analogue of a **Kerr black hole** with dimensionless spin `a_* = a / M`: two horizons `r_±`, an ergosphere, frame dragging `ω(r, θ)`, and a surface gravity that decreases toward the extremal limit.
- It prepares the **dimensionless EHT pre-checks** that [Bridge GG6](../GG6_PARTIAL/bridge_gg6_page.md) will compare with published EHT data for `M87*` and `Sgr A*`: the prograde / retrograde photon-orbit splitting `r_ph^±`, the D-shaped Bardeen shadow asymmetry, the effective diameter `d / r_g`, and the spiral azimuthal polarization mode `β_2`.

**Hypothesis GG5.** A helical 3D Bloch point `n = (sin θ cos(φ + γ_hel), sin θ sin(φ + γ_hel), cos θ)` keeps the quantized monopole charge `|Q_BP| = 1` for any helicity (topological invariance under twist / rotation) and, together with an azimuthal frame-dragging flow, behaves as a microscopic rotating Kerr black hole. Its dimensionless geometry must reproduce the Kerr horizons, ergosphere, frame dragging and surface gravity, with `a_* = 0` recovering the static GG4 Schwarzschild results exactly. The null structure must split the photon orbit into prograde `r_ph^− < 3M` and retrograde `r_ph^+ > 3M`, produce a D-shaped shadow whose asymmetry grows with spin at edge-on inclination while `d / r_g` stays inside the EHT window `9.5 ≤ d / r_g ≤ 10.5`, and rotate the polarization pattern from radial (`arg β_2 = 0`) to spiral (`arg β_2 ≠ 0`). In the 3D quantum tight-binding model the rotating defect must carry a non-zero azimuthal probability current `J_φ` (a quantum frame-dragging signature) that vanishes for the static GG4 and uniform controls, while the ball entanglement entropy keeps preferring the area law `4π R²`. All of this is to be tested without fitted parameters.

### Honest caveats fixed before any run

- Units: `M = 1.0`, so `r_g = M = 1` and the Schwarzschild horizon is `r_+ = 2M = 2`. GG4 used `r_H = 1.0 = 2M` with `M = 0.5`, hence `κ = 0.5`; in GG5 units the same limit is `κ = 1 / (4M) = 0.25`, `T_H = 1 / (8π) ≈ 0.039789`. The dimensionless ratios (`r_ph / r_+ = 1.5`, `d / r_g = 6√3`) are directly comparable.
- The helicity `γ_hel` and the dimensionless spin `a_*` are independent fixed inputs; the skeleton does not derive a map `γ_hel → a_*`. The Kerr quantities are properties of the canonical Kerr geometry at the listed spins; the defect enters through the topological charge, the helical texture (polarization) and the lattice model.
- The Bardeen contour at `a_* = 0` is the Schwarzschild circle whose radius `b = r_ph / √(1 − 2M / r_ph)` is computed from the numerically found photon orbit.
- The effective shadow diameter is the area-equivalent diameter `d = 2 √(Area / π)`; the horizontal width / `r_g` is logged as a diagnostic.
- The Doppler-beamed ring and the polarization ticks in rainbow panel (2) are a simulated visualization built from the Bardeen contour; the shadow metrics themselves come from the contour geometry.
- On the centred `8³` lattice the balls at `R = 1.0` and `R = 1.5` contain the same 8 sites (as in GG4). The lattice planes nearest the equator are `z = ±0.5`; the positive one is chosen dynamically for rainbow panel (1), and the equatorial band of in-plane bonds has `|z_mid| = 0.5` (bonds along `z` have `z_mid = 0` but no azimuthal component and are excluded).
- The static GG4 Bloch point already breaks time reversal through the spin texture; whether its charge current `J_φ` vanishes to `10⁻¹⁰` is a genuine test, not assumed.
- The half filling `N_occ = 512` of the three Hamiltonians is checked at run time.

## 2. Mathematical Formulation

### Block 1 — helical 3D Bloch point, Kerr horizons, ergosphere, frame dragging, surface gravity

- Topology: discrete Berg–Lüscher charge `Q_BP = (1 / 4π) ∑ Ω(n₁, n₂, n₃)` on closed triangulated lat-lon spheres (`24 × 48`) at `r ∈ {1.0, 2.0, 3.0, 4.0, 5.0}`, for `γ_hel ∈ {0, π/6, π/3, π/2}`. Target `|Q_BP| = 1` and `Q_BP(γ_hel) = Q_BP(0)`.
- Kerr functions (`G = c = 1`): `Δ(r) = r² − 2Mr + a²`, `Σ(r, θ) = r² + a² cos²θ`, `r_± = M ± √(M² − a²)`, `r_erg(θ) = M + √(M² − a² cos²θ)`, `ω(r, θ) = 2Mar / [(r² + a²)² − a² Δ sin²θ]`, `Ω_H = a / (r_+² + a²)`, `κ(a_*) = (r_+ − r_−) / (2 (r_+² + a²))`, `T_H(a_*) = κ / (2π)`, for `a_* ∈ {0.0, 0.3, 0.6, 0.9, 0.95}`.
- Schwarzschild limit `a_* = 0`: `r_+ = 2M`, `r_− = 0`, `r_erg = r_+`, `ω = 0`, `κ = 0.25`, `T_H = 1 / (8π)`.
- For `a_* > 0`: `r_erg(π/2) = 2M > r_+`, `r_erg(0) = r_+`, `Ω_H > 0`, `ω > 0`; `r_+(a_*)` and `T_H(a_*)` strictly decrease toward the extremal limit `a_* → 1` where `κ → 0`.
- Null control: uniform field `n = +ẑ` → `Q_BP = 0`, `B_em = 0`.

### Block 2 — photon orbits, 2D Bardeen shadow, spiral polarization `β_2` (dimensionless EHT pre-check for GG6)

- Equatorial circular null orbits: prograde `r² − 3Mr + 2a √(Mr) = 0`, retrograde `r² − 3Mr − 2a √(Mr) = 0`, solved by bisection (200 iterations), roots not hard-coded. Targets: `r_ph^− = r_ph^+ = 3M` at `a_* = 0` (GG4: `1.5 r_H`), and `r_ph^− < 3M < r_ph^+` for `a_* > 0`.
- Bardeen shadow: `ξ(r) = [M(r² − a²) − r Δ] / [a (r − M)]`, `η(r) = r³ [4a²M − r (r − 3M)²] / [a² (r − M)²]`, `α = ξ / sin i`, `β = ±√(η + a² cos²i − ξ² cot²i)`, with `r` running from `r_ph^−` to `r_ph^+`, at inclinations `i = 90°` (edge-on) and `i = 17°` (M87*-like).
- Metrics: centroid shift `Δα_shift = (α_min + α_max) / 2`, D-shape asymmetry `|Δα_shift| / (width / 2)`, axis ratio `min(width, height) / max(width, height)`, effective diameter `d / r_g = 2 √(Area / π) / M`.
- Polarization: `β_2 = (1 / N) ∑_k P(φ_k) e^(−2i φ_k)` with `N = 720` points on the photon ring; the linear polarization follows the in-plane texture direction `χ = φ + γ_hel`, `P = e^(2iχ)`. Static GG4 radial monopole (`γ_hel = 0`): `β_2` real, `arg β_2 = 0`; helical textures: `arg β_2 = 2 γ_hel ≠ 0`, `|β_2| > 0`.

### Block 3 — 3D quantum rotating / helical defect tight-binding (`8³`, 1024 states)

- Centred `8³` lattice (512 sites, 1024 spin-orbital states), `t = 1.0`, `J_H = 2.0`, `μ = 0`, open boundaries.
- `H = −t ∑_⟨i,j⟩ (e^(i θ_ij) c_i† c_j + h.c.) + J_H ∑_i c_i† (σ · n_i) c_i`, Peierls phase `θ_ij = A(mid) · (r_i − r_j)` with `A_φ(r) = Φ_drag (x ŷ − y x̂) / (r² + r_0²)`, `Φ_drag = 0.25`, `r_0 = 1.0`.
- Three Hamiltonians: (1) Kerr: helical Bloch point `γ_hel = π/3` + frame-dragging phase; (2) static GG4 Bloch point (`γ_hel = 0`, `Φ_drag = 0`); (3) uniform `n = +ẑ` (`Φ_drag = 0`).
- Azimuthal current: bond current `J_(j→i) = −2 Im(H_ji C_ij)` from `C = U_occ U_occ†`, projected on `φ̂` and averaged over the in-plane bonds of the equatorial band.
- Ball entropies `S_ent(R)` for `R ∈ {1.0, 1.5, 2.0, 2.5, 3.0, 3.5}`; area law `4π R²` vs volume law `(4/3)π R³`; spin-induced shift `ΔS_Kerr(R) = S_Kerr(R) − S_static(R)`; shell KMS `β_eff` at `R_ref = 2.0` (`|r − R_ref| ≤ 0.5`) for all three.

## 3. Zero-Fitting Clean Controls and Explicit PASS/FAIL Criteria

Fixed parameters: `M = 1.0`, `a_* ∈ {0.0, 0.3, 0.6, 0.9, 0.95}`, `i ∈ {90°, 17°}`, `γ_hel ∈ {0, π/6, π/3, π/2}`; `L_3d = 8`, `t = 1.0`, `J_H = 2.0`, `μ = 0`, `γ_hel = π/3`, `Φ_drag = 0.25`, `r_0 = 1.0`. No parameter is adjusted after seeing results; all thresholds are fixed in the script before any run. Exact analytic identities use `10⁻⁹`; discrete topological charges use `10⁻⁴` / `10⁻⁶`.

| Block | Check | PASS condition |
| --- | --- | --- |
| 1 | `Q_BP_invariant_under_helicity` | `\|\|Q_BP\| − 1\| < 10⁻⁴` for all helicities and shells, and `\|Q_BP(γ_hel) − Q_BP(0)\| < 10⁻⁶` |
| 1 | `schwarzschild_limit_exact` | at `a_* = 0`: `\|r_+ − 2M\| < 10⁻⁹`, `\|r_−\| < 10⁻⁹`, `r_erg = r_+`, `ω = Ω_H = 0`, `\|κ − 0.25\| < 10⁻⁹`, `\|T_H − 1/(8π)\| < 10⁻⁹` |
| 1 | `ergosphere_and_dragging_positive` | for all `a_* > 0`: `r_erg(π/2) − r_+ > 10⁻⁶`, `Ω_H > 10⁻⁹`, `ω > 10⁻⁹` at the probe points, `r_erg(0) = r_+`, `r_erg(π/2) = 2M` |
| 1 | `T_H_monotone_to_extremal` | `r_+(a_*)` and `T_H(a_*)` strictly decreasing over the spin sweep, `T_H(0.95) > 0` |
| 1 | `uniform_null_control_zero` | uniform field: `\|Q_BP\| < 10⁻¹⁰`, `\|B_em\| < 10⁻¹⁰` |
| 2 | `photon_orbit_splitting` | `\|r_ph^± / M − 3\| < 10⁻⁶` at `a_* = 0`; `3M − r_ph^− > 10⁻³` and `r_ph^+ − 3M > 10⁻³` for `a_* > 0`; `r_ph^−` decreasing and `r_ph^+` increasing with spin |
| 2 | `shadow_gg4_limit_and_eht_window` | `\|d / r_g − 6√3\| < 10⁻⁴` at `a_* = 0` for both inclinations; `9.5 ≤ d / r_g ≤ 10.5` for all spins and both inclinations |
| 2 | `shadow_asymmetry_grows_with_spin` | at `i = 90°`: asymmetry and `\|Δα_shift\| < 10⁻⁶` at `a_* = 0`, asymmetry strictly increasing by more than `10⁻⁴` at each spin step |
| 2 | `beta2_spiral_chirality_and_null` | `γ_hel = 0`: `\|Im β_2\| < 10⁻⁹`, `\|arg β_2\| < 10⁻⁹`; all helicities `\|β_2\| > 0.1`; `γ_hel > 0`: `\|arg β_2\| > 10⁻³`; `arg β_2` strictly increasing with `γ_hel` |
| 3 | `half_filling_all_three` | `N_occ = 512` for Kerr, static GG4 and uniform |
| 3 | `frame_dragging_current_nonzero_and_null_zero` | `\|J_φ(Kerr)\| > 10⁻³`, `\|J_φ(static GG4)\| < 10⁻¹⁰`, `\|J_φ(uniform)\| < 10⁻¹⁰` |
| 3 | `area_law_3d_kerr_preferred` | `R²_area > R²_vol` for the Kerr ground state |
| 3 | `beta_eff_kerr_unique` | Kerr shell `β_eff` bracketed, `β_eff > 0`, residual `< 10⁻⁸`, `S_KMS(β)` strictly decreasing |

Block verdict: `PASS` if all checks of the block pass, `FAIL` if none passes, otherwise `PARTIAL`. Overall verdict: `PASS` if all three blocks pass, `FAIL` if all three fail, otherwise `PARTIAL`.

## 4. Outputs (written on `--run`)

- [k3_bridge_gg5_kerr.py](./k3_bridge_gg5_kerr.py) — autonomous script (numpy, matplotlib with Agg). Without flags it only prints the plan; the numerical blocks run only with `--run`.
- [bridge_gg5_run.txt](./bridge_gg5_run.txt) — full run log (created on `--run`).
- [bridge_gg5_kerr.png](./bridge_gg5_kerr.png) — 4 panels: (1) `r_±(a_*)`, `r_erg(π/2)`, `r_ph^±(a_*)`; (2) `κ(a_*)` and `T_H(a_*)`; (3) Bardeen shadow contours at `i = 90°` for all spins vs the GG4 circle; (4) `S_ent(R)` for Kerr, static GG4 and uniform, with an inset of `J_φ`.
- [bridge_gg5_rainbow.png](./bridge_gg5_rainbow.png) — 4 panels: (1) helical Bloch-point field and frame-dragging arrows on the nearest positive equatorial slice `z = z_eq` (dynamically chosen, `+0.5`); (2) simulated Kerr shadow with Doppler-beamed ring at `a_* = 0.9`, `i = 90°`, with spiral polarization ticks; (3) asymmetry and `d / r_g` vs `a_*` at `i = 90°` and `17°`; (4) `\|β_2\|` and `arg β_2` vs `γ_hel`.

## 5. Status

Run completed after the user's explicit green light (exit code 0, single run, script unchanged, stderr empty). Overall verdict: **PASS** (Block 1 PASS, Block 2 PASS, Block 3 PASS). GG1–GG4 and GG6–GG8 were not modified.

---

## 6. Results

**Run:** `python3 G/GG/GG5_PARTIAL/k3_bridge_gg5_kerr.py --run`, executed once after the user's explicit green light, exit code 0, stderr empty, script not modified (SHA-256 identical before and after the run). Fixed parameters as in section 3 (`M = 1.0`, `a_* ∈ {0.0, 0.3, 0.6, 0.9, 0.95}`, `i ∈ {90°, 17°}`, `γ_hel ∈ {0, π/6, π/3, π/2}`; `L_3d = 8`, `t = 1.0`, `J_H = 2.0`, `μ = 0`, `γ_hel = π/3`, `Φ_drag = 0.25`, `r_0 = 1.0`). The script writes the log itself.

**Overall verdict: PASS** (Block 1 PASS, Block 2 PASS, Block 3 PASS); all 13 pre-registered checks are `True`.

**Artifacts:** [bridge_gg5_run.txt](./bridge_gg5_run.txt) (full log) · [bridge_gg5_kerr.png](./bridge_gg5_kerr.png) · [bridge_gg5_rainbow.png](./bridge_gg5_rainbow.png) · [k3_bridge_gg5_kerr.py](./k3_bridge_gg5_kerr.py)

### 6.1 Block 1 — helical 3D Bloch point and Kerr geometry: PASS

- `Q_BP` for `γ_hel / π = 0, 1/6, 1/3, 1/2`: `+1.0000000` on all five shells (`r = 1 … 5`). `max ‖|Q_BP| − 1| = 1.04·10⁻¹⁴`, `max |Q(γ) − Q(0)| = 9.99·10⁻¹⁶`; diagnostic `max ‖|B| r² − 1| = 1.00·10⁻⁸` (helical).
- Uniform null control: `Q = 0` and `max|B| = 0` on all five shells.

| a_* | r_+ | r_− | r_erg(π/2) | r_erg(0) | erg gap | Ω_H | ω_eq(r_+) | κ | T_H |
|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 2.0000000 | 0.0000000 | 2.0000000 | 2.0000000 | 0.0000000 | 0.0000000 | 0.0000000 | 0.2500000 | 0.0397887 |
| 0.30 | 1.9539392 | 0.0460608 | 2.0000000 | 1.9539392 | 0.0460608 | 0.0767680 | 0.0767680 | 0.2441067 | 0.0388508 |
| 0.60 | 1.8000000 | 0.2000000 | 2.0000000 | 1.8000000 | 0.2000000 | 0.1666667 | 0.1666667 | 0.2222222 | 0.0353678 |
| 0.90 | 1.4358899 | 0.5641101 | 2.0000000 | 1.4358899 | 0.5641101 | 0.3133945 | 0.3133945 | 0.1517839 | 0.0241572 |
| 0.95 | 1.3122499 | 0.6877501 | 2.0000000 | 1.3122499 | 0.6877501 | 0.3619737 | 0.3619737 | 0.1189750 | 0.0189355 |

- Checks: `Q_BP_invariant_under_helicity = True`, `schwarzschild_limit_exact = True`, `ergosphere_and_dragging_positive = True`, `T_H_monotone_to_extremal = True`, `uniform_null_control_zero = True`.
- Interpretation: the helical twist leaves the quantized charge exactly `+1`. At `a_* = 0` the Kerr quantities reproduce the Schwarzschild limit exactly (`r_+ = 2M`, `κ = 0.25`, `T_H = 1 / (8π) ≈ 0.0397887`, the GG4 value in GG5 units). With spin the ergosphere opens (`r_erg(π/2) = 2M > r_+`), frame dragging appears (`Ω_H` grows to `0.3619737` at `a_* = 0.95`), and `κ`, `T_H` fall monotonically toward the extremal limit.

### 6.2 Block 2 — photon orbits, Bardeen shadow and spiral `β_2` (EHT pre-check for GG6): PASS

| a_* | r_ph^− | r_ph^+ |
|---|---|---|
| 0.00 | 3.0000000 | 3.0000000 |
| 0.30 | 2.6300260 | 3.3288545 |
| 0.60 | 2.1889140 | 3.6298497 |
| 0.90 | 1.5578546 | 3.9102679 |
| 0.95 | 1.3862805 | 3.9553473 |

| i | a_* | shift | width | height | asymmetry | axis ratio | d / r_g (area) | width / r_g |
|---|---|---|---|---|---|---|---|---|
| 90° | 0.00 | +0.000000 | 10.392305 | 10.392302 | 0.000000 | 1.000000 | 10.39230 | 10.39230 |
| 90° | 0.30 | −0.606467 | 10.334156 | 10.392305 | 0.117371 | 0.994405 | 10.36556 | 10.33416 |
| 90° | 0.60 | −1.237281 | 10.143663 | 10.392305 | 0.243951 | 0.976074 | 10.27612 | 10.14366 |
| 90° | 0.90 | −1.993949 | 9.676741 | 10.392305 | 0.412112 | 0.931145 | 10.06638 | 9.67674 |
| 90° | 0.95 | −2.163092 | 9.490608 | 10.392304 | 0.455838 | 0.913234 | 9.99784 | 9.49061 |
| 17° | 0.00 | +0.000000 | 10.392305 | 10.392302 | 0.000000 | 1.000000 | 10.39230 | 10.39230 |
| 17° | 0.30 | −0.180954 | 10.316423 | 10.344064 | 0.035081 | 0.997328 | 10.34096 | 10.31642 |
| 17° | 0.60 | −0.364850 | 10.140343 | 10.189886 | 0.071960 | 0.995138 | 10.17756 | 10.14034 |
| 17° | 0.90 | −0.600487 | 9.803615 | 9.890001 | 0.122503 | 0.991265 | 9.84880 | 9.80362 |
| 17° | 0.95 | −0.652234 | 9.694488 | 9.818908 | 0.134558 | 0.987329 | 9.76589 | 9.69449 |

GG4 reference: `d / r_g = 6√3 = 10.39230`, recovered exactly at `a_* = 0`.

| γ_hel / π | β_2 | \|β_2\| | arg β_2 | 2 γ_hel |
|---|---|---|---|---|
| 0.0000 | +1.0000000 + 0.0000000 i | 1.0000000 | +0.0000000 | +0.0000000 |
| 0.1667 | +0.5000000 + 0.8660254 i | 1.0000000 | +1.0471976 | +1.0471976 |
| 0.3333 | −0.5000000 + 0.8660254 i | 1.0000000 | +2.0943951 | +2.0943951 |
| 0.5000 | −1.0000000 + 0.0000000 i | 1.0000000 | +3.1415927 | +3.1415927 |

- Checks: `photon_orbit_splitting = True`, `shadow_gg4_limit_and_eht_window = True`, `shadow_asymmetry_grows_with_spin = True`, `beta2_spiral_chirality_and_null = True`.

**Dimensionless Kerr baseline handed to GG6:** photon-orbit splitting `r_ph^− < 3M < r_ph^+` (e.g. `1.5578546` / `3.9102679` at `a_* = 0.9`); at `i = 90°` the D-shape asymmetry grows `0 → 0.117371 → 0.243951 → 0.412112 → 0.455838` and `d / r_g` falls `10.39230 → 9.99784` over `a_* = 0 … 0.95`; at `i = 17°` (M87*-like) the asymmetry is much smaller, `0 → 0.134558`, and `d / r_g` falls to `9.76589`. All values lie inside `9.5 ≤ d / r_g ≤ 10.5`. The spiral mode has `|β_2| = 1` with `arg β_2 = 2 γ_hel` exactly.

### 6.3 Block 3 — 3D `8³` tight-binding rotating defect: PASS

Lattice: min site r = 0.86603, nearest positive site plane `z_eq = +0.500`, 224 band bonds at `|z_mid| = 0.500`.

| phase | N_occ | gap | J_φ | max bond \|J\| | S_ent(R_ref) | β_eff | residual |
|---|---|---|---|---|---|---|---|
| Kerr | 512 | 0.01644 | +3.501194·10⁻³ | 1.385·10⁻² | 18.85242 | 2.020646 | 4.37·10⁻¹⁰ |
| static GG4 | 512 | 0.10639 | −1.160562·10⁻¹⁷ | 5.274·10⁻¹⁶ | 18.82800 | 2.023314 | 2.13·10⁻¹⁰ |
| uniform | 512 | 0.12836 | +0.000000·10⁰ | 0.000·10⁰ | 18.25014 | 2.105276 | 9.82·10⁻¹¹ |

| R | sites | S_Kerr | S_static | S_uniform | ΔS_Kerr |
|---|---|---|---|---|---|
| 1.0 | 8 | 5.50492 | 5.46946 | 5.50979 | +0.03546 |
| 1.5 | 8 | 5.50492 | 5.46946 | 5.50979 | +0.03546 |
| 2.0 | 32 | 18.85242 | 18.82800 | 18.25014 | +0.02441 |
| 2.5 | 56 | 28.39121 | 28.41425 | 27.87515 | −0.02303 |
| 3.0 | 136 | 56.05937 | 55.51102 | 54.40778 | +0.54835 |
| 3.5 | 160 | 61.01466 | 60.39102 | 60.11452 | +0.62363 |

- Fits: Kerr area `R² = 0.95472`, volume `R² = 0.93140`; static area `R² = 0.95525`, volume `R² = 0.93092`; uniform area `R² = 0.95869`, volume `R² = 0.93734`.
- Checks: `half_filling_all_three = True`, `frame_dragging_current_nonzero_and_null_zero = True`, `area_law_3d_kerr_preferred = True`, `beta_eff_kerr_unique = True`.
- Interpretation and caveats:
  - The rotating defect carries a non-zero azimuthal current `J_φ = +3.501194·10⁻³`. The pre-run caveat resolved favourably: the static GG4 Bloch point has `J_φ = −1.16·10⁻¹⁷`, below the `10⁻¹⁰` threshold, so its T-breaking spin texture does not produce a net azimuthal charge current; the uniform control is exactly zero.
  - The Kerr gap `0.01644` is much smaller than the static (`0.10639`) and uniform (`0.12836`) gaps.
  - The area law fits better than the volume law (`0.95472` vs `0.93140`), but the preference is modest and is also present in the static and uniform controls, so it is not specific to the rotating defect.
  - `ΔS_Kerr(R)` is small and non-monotonic: `+0.03546`, `+0.03546`, `+0.02441`, `−0.02303`, `+0.54835`, `+0.62363`. `R = 1.0` and `R = 1.5` contain the same 8 sites, as anticipated.
  - The Kerr shell `β_eff = 2.020646` is close to the static GG4 value `2.023314`; as in GG4, the corresponding KMS temperature is in lattice energy units and is not directly comparable with the geometric `T_H`.

### 6.4 Figures

![Bridge GG5: Kerr horizons, ergosphere, photon orbits, surface gravity, Bardeen shadows, 3D ball entanglement and azimuthal current](./bridge_gg5_kerr.png)

![Bridge GG5: helical Bloch point slice, Kerr shadow with Doppler ring, shadow asymmetry and d / r_g vs spin, beta_2 vs helicity](./bridge_gg5_rainbow.png)

- `bridge_gg5_kerr.png`: all four panels rendered cleanly, with readable titles, labels and legends and no clipping or overlap.
- `bridge_gg5_rainbow.png`: all four panels contain data (no blank panels), and panels (3) and (4) are clean. Two panel titles are clipped at the figure edge: panel (1) loses the leading "Block" (it reads "3: helical Bloch point (gamma = pi/3), slice z = +0.50; …"), and panel (2) is cut off on the right after "spiral ticks (G". This is a plotting-only cosmetic issue; the slice itself is correctly `z = +0.50`, and no numbers are affected. The script was left unchanged.

