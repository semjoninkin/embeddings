# Bridge GG1 — 3D Chiral Bobber in {7, 3, 3} Honeycomb (2D Vortex Projection and Multi-Defect Non-Abelian Monodromy)

- **Notion (Russian):** [[044] Bridge GG1: 3D Chiral Bobber in {7, 3, 3} Honeycomb — 2D Vortex Projection and Multi-Defect Non-Abelian Monodromy](https://app.notion.com/p/44090e851bce816ab2f0d2dbadcee19c)
- **Parent:** [Bridge GG](../bridge_gg_page.md)
- **Status:** Run completed (exit code 0) after the green light. Verdict: **partial / null**. The single-bobber Bloch point and the 2D projection control pass, but the `{7, 3, 3}` patch was not built correctly (only 5 vertices, 2 edges, 1 face), the 3-defect configuration was not computed, and the holonomy commutator is at round-off level (≈ 10⁻¹⁶) for 1 and 2 defects — **Abelian / null**. Results in [`bridge_gg1_run.txt`](./bridge_gg1_run.txt).
- **Reference:** Zhao–Yan–Dong, `arXiv:2607.04266` (chiral bobber).

## Files

- [`bridge_gg1_page.md`](./bridge_gg1_page.md) — English version of the Bridge GG1 hypothesis page.
- [`bridge_gg1_run.txt`](./bridge_gg1_run.txt) — full run log.
- [`bridge_gg1_bobber_3d.png`](./bridge_gg1_bobber_3d.png) — main four-panel figure.
- [`bridge_gg1_rainbow.png`](./bridge_gg1_rainbow.png) — rainbow diagnostic of slices around the Bloch point.
- [`k3_bridge_gg1_bobber_3d.py`](./k3_bridge_gg1_bobber_3d.py) — autonomous script (standard library + `numpy`, `scipy`, `matplotlib`; no cross-folder imports). Running it without flags, or with `--dry-check`, only prints the plan and fixed parameters; computations run only with `--run`.

## Planned blocks

1. **Block 1:** finite patch of the 3D hyperbolic honeycomb `{7, 3, 3}` in the Poincaré ball (vertices, edges, heptagonal faces, geodesic distances; no fitting parameters).
2. **Block 2:** single 3D chiral bobber with internal Bloch point (`Q_BP = ±1`), layer-resolved skyrmion number `Q_sk(z)`, and the null control of the 2D projection (vortex with winding `W = +1`, `360°`, strictly Abelian `U(1)` holonomy).
3. **Block 3:** 2- and 3-defect configurations in a common 3D `{7, 3, 3}` patch, minimal spin-coupled Hamiltonian, holonomy / Wilson loops `U_1, U_2`, non-Abelian test `‖[U_1, U_2]‖_F`, and the emergent KMS state `ρ(β) = exp(−β H) / Z`.
4. **Block 4:** honest confirmation and falsification criteria (including Abelian / null outcomes) and planned four-panel diagnostic PNG figures.

## Run results (honest summary)

Log: [`bridge_gg1_run.txt`](./bridge_gg1_run.txt). Figures: [`bridge_gg1_bobber_3d.png`](./bridge_gg1_bobber_3d.png), [`bridge_gg1_rainbow.png`](./bridge_gg1_rainbow.png).

- **Block 1 — failed.** `n_vertices = 5`, `n_edges = 2`, `n_faces = 1`, `interior_degree4_fraction = 0`, `face7_fraction = 1`, `edge_length_mean = 1.3661`, `edge_length_spread = 0.928014`. With `N_shell = 3` the orbit construction produced only 5 vertices and 2 edges; no interior vertex has degree 4 and the edge lengths are not equal. The patch is not a faithful `{7, 3, 3}` fragment, so Blocks 2–3 that use the patch graph rest on this defective geometry.
- **Block 2 — bobber passes.** `Q_BP = −0.999910` (`|Q_BP| = 1` within tolerance; the sign is negative for chirality `+1`). `Q_sk(z) = −1.000` on the four slices below `z_BP` (`z = −0.266 … −0.007`) and `0.000` on the five slices above (`z = 0.080 … 0.426`): the expected jump is present. Additional control without a Bloch point was not part of this run's output.
- **Block 2 — 2D projection passes.** `winding_W = 1`, `u1_holonomy_phase_over_pi = 1`, `holonomy_rank = 1`, `abelian_commutator_norm = 0`. Note: rank and commutator of the projection are fixed constants in the script (a rank-1 phase is Abelian by construction), not independently measured quantities.
- **Block 3 — Abelian / null, incomplete.** 1 defect: `‖[U_1, U_2]‖_F = 5.20232e-16`, `non_abelian = 0`. 2 defects: `‖[U_1, U_2]‖_F = 3.5846e-16`, `non_abelian = 0`. The 3-defect configuration was **not computed**, because the central vertex has only one edge neighbour in the defective patch. KMS von Neumann entropies `S(ρ(β))`: 1 defect `2.24802, 2.10237, 1.7007, 1.10211, 0.747416` and 2 defects `2.24852, 2.10884, 1.75281, 1.2332, 0.660881` for `β = 0.25, 0.5, 1, 2, 4`. The planned comparison with decoupled single defects (factorization / mutual information) and the decoupled control are not in the output, so emergence of a KMS state from the interaction is not tested.
- **Verdict.** The bobber texture and its collapse into a 2D vortex with `W = +1` are reproduced. Non-Abelian monodromy is **not** found; with the broken patch and the missing 3-defect case, this null result is not yet a conclusive test of the `Bridge GG` thesis.
