# [044] Bridge GGX: 3D Lattice of Interacting Chiral Bobbers in {7, 3, 3} Honeycomb

**Format:** Clean Unicode math, no LaTeX.<br>**Parent hypothesis:** [[044] Bridge GG: 3D Bulk Defect Geometry — Chiral Bobber, {7, 3, 3} Honeycomb and Non-Abelian Monodromy](../bridge_gg_page.md)<br>**GitHub folder:** `G/GG/GGX/`

---

## 1. Purpose of the GGX sub-branch

`Bridge GGX` groups the experiments on the 3D lattice of interacting chiral bobbers in the `{7, 3, 3}` honeycomb with non-Abelian `SU(2)` monodromy and an emergent KMS state. It was split out of the main `GG1–GG8` chain so that the original failed lattice run and its clean fix live together as one sub-branch.

## 2. Sub-bridges

1. [Bridge GGX1](GGX1_FAIL/bridge_gg7_page.md) — formerly `Bridge GG7` (`G/GG/GG7_FAIL/`). Original run, commit `9e81e09`. **FAIL**: Block 1 geometry gate `bfs_vs_dist_edge_mismatch = 6` (while `interior_degree4_fraction = 1`, `face7_fraction = 1`, `edge_length_spread = 1.298960939e−14`). Block 2 PASS (`Q_BP = 1.000000`, `winding_W = 1`). Blocks 3–4 signals are not accepted as evidence because the geometry gate failed. Preserved: script, run log, and figures byte-identical.
2. [Bridge GGX2](GGX2/bridge_gg7_1_page.md) — formerly `Bridge GG7.1` (`G/GG/GG7.1/`). Clean fix skeleton: induced outer-shell closure of the `{7, 3, 3}` boundary, factorial link-vs-texture controls, and non-overlapping Block 4b EHT legends. **NOT run yet**; `--run` awaits an explicit green light. No verdict tag.

## 3. Related

- Empirical input (read-only): [Bridge GG6](../GG6_PARTIAL/bridge_gg6_page.md) (commit `99a971b`)
- Next step: [Bridge GG8](../GG8/bridge_gg8_page.md) — synthesis stub, kept in `G/GG/GG8/`
- Parent index: [Bridge GG chain index](../bridge_gg_page.md)
