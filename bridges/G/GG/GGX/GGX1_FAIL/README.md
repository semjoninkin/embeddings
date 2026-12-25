# Bridge GG7 — 3D Lattice of Interacting Chiral Bobbers in {7, 3, 3} Honeycomb

**Location note:** this folder is `Bridge GGX1` (formerly `G/GG/GG7_FAIL/`), inside the [`GGX/`](../README.md) sub-branch. The `FAIL` flag is kept. The original run (commit `9e81e09`) is preserved: the Python script, run log, and PNG figures are byte-identical; only relative Markdown links were adjusted for the new depth.

**Status:** Completed — run once, unedited after the user's green light (`--run`, exit code 0, empty stderr). **Overall verdict: FAIL on the Block 1 geometry gate** (`geometry_pass = 0`; `bfs_vs_dist_edge_mismatch = 6`, while `interior_degree4_fraction = 1`, `face7_fraction = 1`, `edge_length_spread = 1.298960939e-14`). Block 2 PASS (`Q_BP = 1.000000`, `winding_W = 1`). Blocks 3–4: numerical signals present but not accepted as evidence because the geometry gate failed. Block 4b DIAGNOSTIC: `lattice rows inside an EHT |beta_2| band: 4 of 24 defined`; isolated reference `|beta_2| = 1.00000`.

**Russian Notion page:** [[044] Bridge GG7](https://app.notion.com/p/44090e851bce81158296dd78a4bb2eb6)

## Files

- [bridge_ggx1_page.md](./bridge_ggx1_page.md) — full English hypothesis page (links-not-copies, clean Unicode math, no LaTeX).
- Empirical input: [Bridge GG6 page](../../GG6_PARTIAL/bridge_gg6_page.md) and [Bridge GG6 run log](../../GG6_PARTIAL/bridge_gg6_run.txt).
- [k3_bridge_gg7_bobber_lattice_3d.py](./k3_bridge_gg7_bobber_lattice_3d.py) — autonomous, self-contained Python skeleton (stdlib + `numpy`, `scipy`, `matplotlib` only).
- [bridge_gg7_run.txt](./bridge_gg7_run.txt) — run log.
- [bridge_gg7_bobber_lattice_3d.png](./bridge_gg7_bobber_lattice_3d.png), [bridge_gg7_rainbow.png](./bridge_gg7_rainbow.png), [bridge_gg7_eht_beta2.png](./bridge_gg7_eht_beta2.png) — figures (embedded inline below).
- [README.md](./README.md) — this overview.

## Blocks (Executed)

1. **Block 1:** Exact Lorentzian `O(3, 1)` Coxeter-reflection `{7, 3, 3}` 3D honeycomb lattice (fixing the 5-vertex BFS/edge/face defect of `Bridge GG1`).
2. **Block 2:** 3D lattice of interacting chiral bobbers (0, 1, 2, 3, 4, tetrahedral star-5, and full interior lattice) plus 1-defect `Q_BP` / 2D-projection control.
3. **Block 3:** Non-Abelian `SU(2)` hyperbolic spin-connection Hamiltonian and gauge-invariant Wilson-loop commutators (with flat `I_2` ablation control).
4. **Block 4:** Emergent KMS diagnostics across `β ∈ {0.25, 0.5, 1.0, 2.0, 4.0}` — excess entropy `ΔS_KMS(β)`, free-fermion Peschel mutual information `I_F(A : B; β)`, and modular-flow non-commutativity.
5. **Block 4b (diagnostic):** EHT-linked collective `β_2` of the multi-bobber lattice, using the completed `Bridge GG6` EHT benchmark (commit `99a971b`, [../GG6_PARTIAL/bridge_gg6_run.txt](../../GG6_PARTIAL/bridge_gg6_run.txt)) as an unfitted external input: `γ_EHT = −72.5°` (midpoint of the `GG6` `M87*` helicity window `[−81.5°, −63.5°]`), controls `γ_hel = 0°` and alternating `±γ_EHT`, compared with the EHT `|β_2|` bands `0.04–0.07` (`M87*`) and `0.14–0.24` (`Sgr A*`) and the EHT `∠β_2` bands. Tests whether lattice interference moves the bare `|β_2| = 1` of `GG6` toward the EHT range.
6. **Block 5:** Planned 4-panel figures [bridge_gg7_bobber_lattice_3d.png](./bridge_gg7_bobber_lattice_3d.png), [bridge_gg7_rainbow.png](./bridge_gg7_rainbow.png) and [bridge_gg7_eht_beta2.png](./bridge_gg7_eht_beta2.png), plus run log [bridge_gg7_run.txt](./bridge_gg7_run.txt) (written only under `--run`).

**Numbering note:** after the cyclic renumbering, `GG6` is the EHT benchmark, `GG7` is this 3D bobber lattice, and `GG8` is the synthesis.

## Usage

- Default / dry check (prints plan only): `python3 k3_bridge_gg7_bobber_lattice_3d.py --dry-check`
- Full experiment (only after approval): `python3 k3_bridge_gg7_bobber_lattice_3d.py --run`

## Figures

![Bridge GG7: {7,3,3} lattice in the Poincaré ball, degree check, non-Abelian holonomy commutators, and KMS excess entropy with mutual information](./bridge_gg7_bobber_lattice_3d.png)

![Bridge GG7 rainbow: 2D slice at z = -0.05 of lattice_interior_17, 1-defect Q_sk(z) control, SU(2) energy spectra, and thermal correlation rainbow](./bridge_gg7_rainbow.png)

![Bridge GG7 Block 4b: collective beta_2 amplitude and angle vs bobber count, depth dependence, and coherent vs incoherent averages against EHT bands](./bridge_gg7_eht_beta2.png)

Full results: [bridge_ggx1_page.md, Section 6](./bridge_ggx1_page.md).
