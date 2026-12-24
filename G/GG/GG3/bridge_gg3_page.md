# [044] Bridge GG3: Effective Metric, Surface Gravity, and Hawking Radiation (KMS Temperature T_H)

**Status:** Hypothesis and autonomous skeleton script ready; calculation NOT run yet (awaiting explicit user green light).<br>**Format:** Clean Unicode math, no LaTeX.<br>**Skeleton script:** [k3_bridge_gg3_hawking_metric.py](./k3_bridge_gg3_hawking_metric.py) · [README.md](./README.md)<br>**Parent hypothesis:** [[044] Bridge GG: 3D Bulk Defect Geometry — Chiral Bobber, {7, 3, 3} Honeycomb and Non-Abelian Monodromy](../bridge_gg_page.md)<br>**Predecessor (2D horizon and holographic entropy, run `f9d42f2`):** [[044] Bridge GG2: Topological Defect as a 2D Horizon and Holographic Entropy](../GG2/bridge_gg2_page.md)<br>**Earlier experiment:** [[044] Bridge GG1: 3D Chiral Bobber in {7, 3, 3} Honeycomb — 2D Vortex Projection and Multi-Defect Non-Abelian Monodromy](../GG1/bridge_gg1_page.md)<br>**Next step (static Schwarzschild analogue):** [[044] Bridge GG4: Topological Defect as a Microscopic Static Schwarzschild Black Hole — Stub](../GG4/bridge_gg4_page.md)<br>**Rotating extension:** [[044] Bridge GG5: Rotating Topological Defect as a Microscopic Kerr Black Hole — Stub](../GG5/bridge_gg5_page.md)<br>**Defect lattice:** [[044] Bridge GG6: 3D Lattice of Interacting Chiral Bobbers in {7, 3, 3} Honeycomb — Non-Abelian Monodromy and Emergent KMS State](../GG6/bridge_gg6_page.md)<br>**Synthesis:** [[044] Bridge GG7: Synthesis — 3D Chiral Bobber in {7, 3, 3} Incorporating GG2–GG6 — Stub](../GG7/bridge_gg7_page.md)<br>**Russian Notion page:** [[044] Bridge GG3](https://app.notion.com/p/44090e851bce81bab5f0f4ca79c03b74)<br>**Root:** [[043] Root for Bridges: Flat Bands and Fractional Hall States via KMS](https://app.notion.com/p/43e90e851bce81968e14f4faae634187)

---

## 1. Place in the GG1–GG7 Chain and Continuity from GG2

- [Bridge GG1](../GG1/bridge_gg1_page.md) verified a single 3D chiral bobber with a Bloch point.
- [Bridge GG2](../GG2/bridge_gg2_page.md) (commit `f9d42f2`) treated the Bloch point as the tip of a 2D horizon, the surface `n_z = 0`, cut by every slice `z < z_BP` in a ring of radius `R_H(z)`. Its verified findings, which GG3 builds on directly:
  - the holographic area (boundary) law passed on the skyrmion slice `z = −6.0`: `R² = 0.98948` for the boundary law `2π R` against `0.97048` for the volume law `π R²`; null controls `z ≥ z_BP` gave `ΔS_H = 0`;
  - the modular entanglement spectrum and the 1D horizon-ring spectrum agreed in shape with correlation `0.9846`;
  - the horizon entanglement entropy `S_ent(R_H) = 19.8193` did **not** match the ring KMS entropy at `β = 1` (`S_KMS(β = 1) = 63.73`), but matched it at a non-trivial effective inverse temperature `β_eff ∈ (2, 4)` (between `S_KMS(β = 2) = 33.92` and `S_KMS(β = 4) = 16.98`).
- **Bridge GG3** is the bridging step to [GG4](../GG4/bridge_gg4_page.md) (static Schwarzschild analogue): it asks whether that `β_eff` is a **Hawking temperature** set by the surface gravity of an effective metric whose horizon is the same `n_z = 0` ring.

**Hypothesis GG3.** The polar-angle profile `θ(r; z)` of the bobber defines a radial "flow velocity" of low-energy excitations of the 2D-material slice. In Painlevé–Gullstrand form this gives an **effective (emergent / acoustic) metric** whose causal horizon `f(R_H) = 0` is exactly the GG2 ring `θ = π/2` (`n_z = 0`). The surface gravity `κ(z)` of that horizon defines a geometric Hawking temperature `T_H^(geom)(z) = κ(z) / (2π)`, which should track the KMS temperature `T_KMS(z) = 1 / β_eff(z)` extracted from the horizon entanglement entropy, and should enter the first law of horizon thermodynamics `dE = T_H dS_H`. All of this is to be tested without fitted parameters.

### Honest caveat fixed before any run

As in GG2, the verified GG1 parametrization is a skyrmion only for `z < z_BP` and is uniform `n = +ẑ` at and above `z_BP`. The slices `z = 0.0` and `z = +6.0` are therefore built-in **null controls**: `θ = 0`, `v_r = 0`, `f = 1`, no horizon, `κ = 0`, `T_H^(geom) = 0`. For `z ≤ −6.0` the bobber scale is clipped, `s(z) = R_b = 6.0`, so `z = −7.0` and `z = −6.0` have the same `R_H` and the same `κ`; the shrinking of `R_H` toward `z_BP` is tested on `z = −5.0 → −1.0`. The effective velocity `v_r = c_eff · θ / (π/2)` is an **ansatz** fixed in advance (it equals `c_eff` exactly where `θ = π/2`); it is not fitted, but it is a modelling choice, so the absolute ratio `T_KMS / T_H^(geom)` tests this ansatz, while the tracking (correlation) test is independent of an overall constant.

---

## 2. Mathematical Formulation

### 2.1 Block 1 — effective metric and surface gravity `κ(z)`

Bobber profile (GG1, reproduced verbatim): for `z < z_BP`, `θ(r; z) = π · exp(−(r / s(z))²)`, `s(z) = R_b · clip((z_BP − z) / R_b, 0, 1)`, `R_b = 6.0`; horizon `R_H(z) = s(z) · √(ln 2)`.

Effective radial metric (Painlevé–Gullstrand form), with fixed `c_eff = 2 t = 2.0`:

- `ds²_eff = −(c_eff² − v_r(r)²) dt² + 2 v_r(r) dr dt + dr² + r² dφ²`
- `v_r(r; z) = c_eff · θ(r; z) / (π/2)`
- lapse / redshift factor `f(r; z) = 1 − (v_r(r; z) / c_eff)² = 1 − (θ(r; z) / (π/2))²`

Because `f = 0 ⇔ θ = π/2 ⇔ n_z = 0`, the causal horizon coincides **identically** with the GG2 horizon ring (zero fitted parameters).

Surface gravity:

- `κ(z) = ½ c_eff |∂_r f(r; z)|_(r = R_H(z)) = c_eff |∂_r θ(r; z)|_(r = R_H(z)) / (π/2)`
- analytic: `∂_r θ = −(2r / s²) θ`, so `κ(z) = 2 c_eff ln 2 / R_H(z)` — a Schwarzschild-like `κ ∝ 1 / R_H` law;
- numeric: central finite differences of `f(r)` on a dense radial grid (20 001 points), evaluated at `R_H`;
- geometric Hawking temperature `T_H^(geom)(z) = κ(z) / (2π)`, inverse temperature `β_H^(geom)(z) = 2π / κ(z)`.

Slices: `z ∈ {−7.0, −6.0, −5.0, −4.0, −3.0, −2.0, −1.0}` plus null controls `z = 0.0, +6.0`.

### 2.2 Block 2 — exact KMS inverse temperature `β_eff(z)` and `T_KMS(z)` vs `T_H^(geom)(z)`

On the canonical `20 × 20` 2D-material slice (same GG2 Hamiltonian, `t = 1.0`, `J_H = 2.0`, `λ_SO = 0.5`, `μ = 0`), for `z ∈ {−7.0, −6.0, −5.0, −4.0, −3.0, −2.0}` plus null control `z = +6.0`:

- exact ground-state correlation matrix `C` and horizon entanglement entropy `S_ent(R_H(z))` of the disk `r ≤ R_H(z)` (Peschel);
- 1D horizon-ring Hamiltonian `H_ring(z)` (principal submatrix of `H_2D` on ring sites `|r − R_H| ≤ 1.5`, as in GG2) with levels `ε_k`;
- thermal ring KMS entropy `S_KMS(β; z) = Σ_k h(f_FD(ε_k − μ; β))`, with `h(f) = −f ln f − (1 − f) ln(1 − f)`;
- `β_eff(z)` solved uniquely by bisection from `S_KMS(β_eff(z); z) = S_ent(R_H(z))` on the bracket `β ∈ [10⁻³, 10³]` (`S_KMS` is strictly decreasing in `β`); `T_KMS(z) = 1 / β_eff(z)`.

Output table: `z, R_H, κ, T_H^(geom), S_ent(R_H), β_eff, T_KMS, T_KMS / T_H^(geom), β_H^(geom)`, plus the Pearson correlation `corr(T_KMS, T_H^(geom))` across the skyrmion slices.

### 2.3 Block 3 — first law of horizon thermodynamics and ring occupation spectrum

- Across the skyrmion slices `z < z_BP`: defect excess ground-state energy `ΔE(z) = E_0^(defect)(z) − E_0^(uniform)` and `S_ent(R_H(z))`; linear first-law slope `T_1st = d(ΔE) / dS_ent` and `R²` of `ΔE` vs `S_ent`; comparison of `T_1st` with the medians of `T_KMS` and `T_H^(geom)`.
- On the main skyrmion slice `z = −6.0`: the ring eigenbasis `H_ring |φ_k⟩ = E_k |φ_k⟩` and the exact occupations `n_k = ⟨φ_k| C |φ_k⟩`; comparison with `f_FD(E_k; β) = 1 / (1 + exp(β (E_k − μ)))`. A single `β_FD` is extracted by a one-parameter least-squares fit — **diagnostic fit only, not a model parameter** — and compared with `β_eff` and `β_H^(geom)`.

---

## 3. Zero-Fitting Clean Controls and Explicit PASS/FAIL Criteria

Fixed in advance: `L = 20`, `t = 1.0`, `J_H = 2.0`, `λ_SO = 0.5`, `μ = 0`, `c_eff = 2.0`, bobber radius `6.0`, chirality `+1`, seed `20261224`. No parameter is adjusted to the outcome.

| Block | Check | PASS condition (sign verified) |
| --- | --- | --- |
| 1 | `horizon_matches_nz0` | `abs(f(R_H)) < 10⁻⁶` on all skyrmion slices |
| 1 | `null_control_zero_kappa` | `κ ≤ 10⁻¹²` and `T_H^(geom) ≤ 10⁻¹²` on `z = 0.0, +6.0` |
| 1 | `kappa_increases_as_RH_shrinks` | `R_H` decreases over `z = −5.0 → −1.0` (`diff(R_H) < 0`) **and** `κ` increases (`diff(κ) > 0`) |
| 1 | `kappa_scales_with_inv_RH` | `corr(κ, 1 / R_H) > 0.95` (positive) |
| 1 | `analytic_numeric_kappa_agree` | analytic and finite-difference `κ` agree within `0.1 %` |
| 2 | `beta_eff_unique_positive` | bisection bracketed, `β_eff > 0`, residual `abs(S_KMS(β_eff) − S_ent) < 10⁻⁸` on all skyrmion slices |
| 2 | `T_KMS_tracks_T_H` | `corr(T_KMS, T_H^(geom)) > 0.70` |
| 2 | `ratio_order_unity` | `0.1 ≤ median(T_KMS / T_H^(geom)) ≤ 10.0` |
| 2 | `null_control_no_horizon` | `R_H = 0`, `κ = 0` on `z = +6.0` |
| 3 | `first_law_linear` | `R²(ΔE vs S_ent) ≥ 0.8` |
| 3 | `first_law_slope_positive` | `T_1st > 0` |
| 3 | `ring_occupation_thermal_like` | RMS deviation of `n_k` from the diagnostic FD fit `≤ 0.15` |

Block verdict: PASS if all checks of the block hold, FAIL if none holds, otherwise PARTIAL. Overall: PASS if all blocks pass, FAIL if all fail, otherwise PARTIAL.

---

## 4. Outputs (written only on `--run`)

- [k3_bridge_gg3_hawking_metric.py](./k3_bridge_gg3_hawking_metric.py) — autonomous script (numpy, matplotlib with Agg). Without flags it only prints the plan and fixed parameters.
- `bridge_gg3_run.txt` — run log (created only on `--run`).
- `bridge_gg3_hawking_metric.png` — (1) redshift `f(r; z)` for several slices with `f(R_H) = 0` marked, (2) `κ(z)` vs `1 / R_H(z)`, (3) `T_KMS(z)` vs `T_H^(geom)(z)`, (4) ring occupations `n_k` vs `E_k` with FD/KMS curves.
- `bridge_gg3_rainbow.png` — (1) 2D redshift map `f(x, y)` on `z = −6.0` with the `f = 0` ring, (2) gradient energy density `½ |∇n|²`, (3) `S_KMS(β; z)` curves intersecting `S_ent(R_H(z))`, (4) first-law plot `ΔE(z)` vs `S_ent(R_H(z))`.

---

## 5. Status

Hypothesis and autonomous skeleton script ready; calculation NOT run yet (awaiting explicit user green light). Only `py_compile` and a dry import were performed. GG1, GG2 and GG4–GG7 were not modified.
