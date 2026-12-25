# [044] Bridge GG7.1: Clean Fix for Bridge GG7 — Induced {7, 3, 3} Boundary Closure and Factorial Link-vs-Texture Controls

**Location note:** this folder is `Bridge GGX2` (formerly `G/GG/GG7.1/`), inside the [`GGX/`](../README.md) sub-branch next to [`GGX1_FAIL/`](../GGX1_FAIL/) (formerly `GG7_FAIL/`). The Python script keeps its internal file name; the page file is now `bridge_ggx2_page.md`. The default read-only `GG6` log path in the skeleton is now `../../GG6_PARTIAL/bridge_gg6_run.txt`.

**Status:** Skeleton prepared — **NOT run yet** (only `py_compile`, `--help`, and `--dry-check` verified; `--run` awaits explicit green light).<br>**Format:** Clean Unicode math, no LaTeX.<br>**Parent hypothesis:** [[044] Bridge GG: 3D Bulk Defect Geometry — Chiral Bobber, {7, 3, 3} Honeycomb and Non-Abelian Monodromy](../../bridge_gg_page.md)<br>**Predecessor (preserved untouched):** [[044] Bridge GG7: 3D Lattice of Interacting Chiral Bobbers in {7, 3, 3} Honeycomb — Non-Abelian Monodromy and Emergent KMS State](../GGX1_FAIL/bridge_ggx1_page.md) (commit `9e81e09`, Block 1 geometry gate FAIL)<br>**Next step (preserved untouched):** [[044] Bridge GG8: Synthesis — 3D Chiral Bobber in {7, 3, 3} Incorporating GG2–GG7 — Stub](../../GG8/bridge_gg8_page.md)<br>**Empirical input (read-only):** [[044] Bridge GG6: Empirical Benchmark Against Published EHT Data (M87* and Sgr A*)](../../GG6_PARTIAL/bridge_gg6_page.md) (commit `99a971b`; run log [bridge_gg6_run.txt](../../GG6_PARTIAL/bridge_gg6_run.txt))<br>**Chiral bobber reference:** Zhao–Yan–Dong, `arXiv:2607.04266`.<br>**Skeleton script:** [k3_bridge_gg7_1_bobber_lattice_3d.py](./k3_bridge_gg7_1_bobber_lattice_3d.py) · [README.md](./README.md)

---

## 1. Exact Diagnosis of Bridge GG7 (commit `9e81e09`)

Both `G/GG/GGX/GGX1_FAIL/` (formerly `G/GG/GG7_FAIL/`) and `G/GG/GG8/` remain **completely untouched**. Read-only inspection of [k3_bridge_gg7_bobber_lattice_3d.py](../GGX1_FAIL/k3_bridge_gg7_bobber_lattice_3d.py) and [bridge_gg7_run.txt](../GGX1_FAIL/bridge_gg7_run.txt) identifies three exact, non-parameter causes behind `GG7`'s FAIL verdict and ambiguous controls:

### 1.1 Block 1 — `bfs_vs_dist_edge_mismatch = 6` (pure boundary-closure bug, NOT a geometry error)

- The 3D hyperbolic `{7, 3, 3}` geometry itself passed to machine precision in `GG7`:
  - `53` vertices across shells `[1, 4, 12, 36]` (`17` interior vertices, all exact degree `4`; `interior_degree4_fraction = 1`).
  - `58` hyperbolic-distance edges with mean length `d_edge = 0.9020897726`, spread `1.30 × 10⁻¹⁴`, Poincaré edge spread `1.39 × 10⁻¹⁴`.
  - `gram_factor_err = 1.11 × 10⁻¹⁵`, `max_isometry_err = 3.33 × 10⁻¹⁶`, `v0_orth_err = 2.50 × 10⁻¹⁶`, `stabilizer_order = 24`, `face7_fraction = 1`.
- **Root cause:** `build_honeycomb_733_lattice` expanded the 4 tetrahedral neighbor operators `step_ops` only from vertices in shells `0, 1, 2` and stopped at `shell == 3` without checking neighbor links among the newly added shell-3 vertices.
- In `{7, 3, 3}`, each of the **6** heptagonal faces incident to `v₀` has odd cycle length `7` and shell profile `[0, 1, 2, 3, 3, 2, 1]`. Therefore its closing chord connects two shell-3 vertices:
  - `[0, 1, 5, 17, 26, 8, 2]` — missing from BFS: `(17, 26)`
  - `[0, 1, 6, 20, 35, 11, 3]` — missing from BFS: `(20, 35)`
  - `[0, 2, 9, 29, 38, 12, 3]` — missing from BFS: `(29, 38)`
  - `[0, 1, 7, 23, 44, 14, 4]` — missing from BFS: `(23, 44)`
  - `[0, 2, 10, 32, 47, 15, 4]` — missing from BFS: `(32, 47)`
  - `[0, 3, 13, 41, 50, 16, 4]` — missing from BFS: `(41, 50)`
- All 6 edges lie at exact hyperbolic length `d_edge = 0.902089772599`. Applying `step_ops` on the shell-3 frontier (accepting only already-existing vertices) gives `induced_group_edges = 58`, `dist_edges = 58`, `symmetric_difference = 0`.
- **Why 3D `{7, 3, 3}` instead of 2D `{7, 3}`:** Dropping to 2D `{7, 3}` is unnecessary because the 3D `{7, 3, 3}` geometry is already exact to `~10⁻¹⁴`; moreover, 2D projection collapses the chiral bobber into an ordinary 2D vortex and destroys the third coordinate and Bloch-point singularity (the exact contrast tested in Block 2).

### 1.2 Block 3 (`flat I₂` `param_loop_comm_F = 1.696`) & Block 4 (nearly identical `ΔS_KMS`)

- The Hamiltonian is `H = −t Σ_⟨ij⟩ (|i⟩⟨j| ⊗ U_ij + h.c.) + J Σ_i |i⟩⟨i| ⊗ (n(x_i) · σ)` with `t = J = 1`.
- **Root cause:** In `GG7`, setting `use_spin_connection = False` replaced only the **link** connection `U_ij → I₂`. It left the **non-collinear on-site chiral bobber Zeeman term** `J Σ_i n(x_i) · σ` fully active — and moving along both the `orbit` and `exchange` adiabatic parameter loops!
- Consequences observed in [bridge_gg7_run.txt](../GGX1_FAIL/bridge_gg7_run.txt):
  - For `M = 0` (`uniform_0`, `n = (0, 0, 1)`): `flat I₂` gave exact zero (`bare = 0`, `occ = 0`, `param = 0`, `dS_KMS = 0`).
  - For `M = 1` (`single_1`): non-collinear `n(x_i)` broke `[H, σ_z] = 0`, producing `occ_face_comm_F = 0.0338`, while axial symmetry kept `param_loop_comm_F = 9.70 × 10⁻¹⁶`.
  - For `M ≥ 2` (`pair_2`): moving non-collinear bobber centers drove non-commuting Berry–Wilczek–Zee adiabatic holonomies directly from the on-site texture (`param_loop_comm_F = 1.696`, even larger than `0.225` with `SU(2)` links!).
  - In Block 4 (`β = 4`), `ΔS_KMS` differed by only `~1.7–3.4%` between `SU(2)` and `flat I₂` across `M = 2..17` (e.g., `pair_2`: `−0.02661` vs `−0.02751`; `lattice_interior_17`: `−6.99815` vs `−6.87986`), showing that **~97–98% of `|ΔS_KMS|` came from on-site texture superposition**, not from the `SU(2)` hyperbolic spin connection.
  - Because `non_abelian_flag` only checked `max(face_comm, param_comm) > 10⁻⁶`, `flat I₂` triggered `non_abelian_flag = 1` purely from the on-site texture.

### 1.3 Block 4b figure legend overlap

- Visual inspection of [bridge_gg7_eht_beta2.png](../GGX1_FAIL/bridge_gg7_eht_beta2.png) confirmed legends overlapped data curves/markers in **3 of 4 panels**: top-left (`M = 2–5`), top-right (`M = 1–10`), and bottom-left (`M = 2–5` scatter cluster).

---

## 2. Clean Fixes in Bridge GG7.1 (zero fitting)

All physical constants remain fixed and identical to `GG7`: `schlafli = (7, 3, 3)`, `n_shell = 3`, `t = 1.0`, `J = 1.0`, `bobber_chirality = +1`, `bobber_radius = 0.25`, `holonomy_rank = 2`, `loop_steps = 48`, `β ∈ (0.25, 0.5, 1.0, 2.0, 4.0)`, `tol_edge_spread = 10⁻¹⁰`, `tol_commutator = 10⁻⁶`, `tol_kms_excess = 10⁻⁴`.

1. **Block 1 — Outer-shell induced edge closure:**
   - After BFS builds the `n_shell` vertex ball, `build_honeycomb_733_lattice` applies the 4 tetrahedral `step_ops` to the outer-shell frontier and adds any edge whose target already lies inside the ball (without adding vertices).
   - `dist_edges` (pure hyperbolic distance `|d_H(u, v) − d_edge| < tol_edge`) remains an independent cross-check, and the strict gate `bfs_vs_dist_edge_mismatch == 0` is preserved unchanged.
   - New diagnostic `bfs_boundary_closed_edges` records how many outer-shell chords were closed (expected `6`).
2. **Blocks 3–4 — Clean 5-mode factorial decomposition (link `SU(2)` vs on-site texture):**
   - `flat_collinear` (`U_ij = I₂`, `n = (0, 0, 1)`): **true Abelian null control** — must satisfy `bare = 0`, `occ_face_comm_F < 10⁻⁶`, `param_loop_comm_F < 10⁻⁶`, `rho_comm < 10⁻⁶`, and `|ΔS_KMS| < 10⁻⁶` across all configs (strict `abelian_null_pass` flag).
   - `flat_z_only` (`U_ij = I₂`, `n = (0, 0, n_z(x_i; R))`): **moving collinear Abelian control** — defects move along the exact `orbit` and `exchange` loops while `[H(R), σ_z] = 0` is preserved identically, isolating longitudinal scalar/collinear potential superposition from transverse spin twisting.
   - `su2_collinear` (`U_ij = SU(2)`, `n = (0, 0, 1)`): **pure link-curvature control** — isolates `{7, 3, 3}` hyperbolic spin-connection holonomy with zero bobber texture.
   - `flat_texture` (`U_ij = I₂`, `n = bobber(x_i; R)`): **pure on-site texture ablation** (reproducing `GG7`'s `flat I₂` mode accurately labeled).
   - `su2_texture` (`U_ij = SU(2)`, `n = bobber(x_i; R)`): **full interacting model**.
   - Reports separate `face_non_abelian_flag`, `param_non_abelian_flag`, and `non_abelian_flag`.
   - New `summarize_factorial_isolation` block computes `delta_occ_link`, `occ_interaction`, `delta_param_link`, `delta_dS_link = ΔS_KMS(su2_texture) − ΔS_KMS(flat_texture)`, `link_share_|ΔS|`, `z_only_share_|ΔS|`, and `delta_mi_link` at `β = 4`.
3. **Block 4b — Preserved read-only `GG6` EHT diagnostic & clean legends:**
   - Identical read-only parser for `../../GG6_PARTIAL/bridge_gg6_run.txt` (`γ_EHT = −72.5°`, midpoint of `M87*` window `[−81.5°, −63.5°]`; zero fitting).
   - Widens `bridge_gg7_1_eht_beta2.png` to `(17.2, 10.5)` with `constrained_layout=True` and places **all 4 panel legends outside right** (`bbox_to_anchor=(1.02, 1.0)`, `loc="upper left"`).
4. **Main figure (`bridge_gg7_1_bobber_lattice_3d.png`):**
   - Uses `constrained_layout=True` and updated panels 3–4 displaying the 5-mode factorial holonomy commutators and `ΔS_KMS` link-vs-texture isolation with non-overlapping outside-right legends.

---

## 3. Verification Performed (No `--run`)

- `python3 -m py_compile G/GG/GG7.1/k3_bridge_gg7_1_bobber_lattice_3d.py` — **PASS** (exit 0).
- `python3 G/GG/GG7.1/k3_bridge_gg7_1_bobber_lattice_3d.py --help` — **PASS** (exit 0).
- `python3 G/GG/GG7.1/k3_bridge_gg7_1_bobber_lattice_3d.py --dry-check` — **PASS** (exit 0; plan-only).
- `--run` was **NOT** executed; awaits explicit green light.

---

## 4. Planned Outputs (Created Only Under `--run`)

Once `--run` is approved and completed, the three figures below will be embedded inline using `![alt](./file.png)`:

- Run log (planned): `./bridge_gg7_1_run.txt`
- Main 4-panel figure (planned): `./bridge_gg7_1_bobber_lattice_3d.png`
- Rainbow diagnostic figure (planned): `./bridge_gg7_1_rainbow.png`
- EHT collective `β₂` diagnostic figure (planned): `./bridge_gg7_1_eht_beta2.png`
