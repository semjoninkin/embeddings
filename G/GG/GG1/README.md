# Bridge GG1 — 3D Chiral Bobber in {7, 3, 3} Honeycomb (2D Vortex Projection and Multi-Defect Non-Abelian Monodromy)

- **Notion (Russian):** [[044] Bridge GG1: 3D Chiral Bobber in {7, 3, 3} Honeycomb — 2D Vortex Projection and Multi-Defect Non-Abelian Monodromy](https://app.notion.com/p/44090e851bce816ab2f0d2dbadcee19c)
- **Parent:** [Bridge GG](../bridge_gg_page.md)
- **Status:** Reserved, not run yet. The script skeleton is prepared; only syntax (`py_compile`) and a dry import were checked. No calculations have been run; a run requires a green light.
- **Reference:** Zhao–Yan–Dong, `arXiv:2607.04266` (chiral bobber).

## Files

- [`bridge_gg1_page.md`](./bridge_gg1_page.md) — English version of the Bridge GG1 hypothesis page.
- [`k3_bridge_gg1_bobber_3d.py`](./k3_bridge_gg1_bobber_3d.py) — autonomous skeleton script (standard library + `numpy`, `scipy`, `matplotlib`; no cross-folder imports). Running it without flags, or with `--dry-check`, only prints the plan and fixed parameters; computations run only with `--run`.

## Planned blocks

1. **Block 1:** finite patch of the 3D hyperbolic honeycomb `{7, 3, 3}` in the Poincaré ball (vertices, edges, heptagonal faces, geodesic distances; no fitting parameters).
2. **Block 2:** single 3D chiral bobber with internal Bloch point (`Q_BP = ±1`), layer-resolved skyrmion number `Q_sk(z)`, and the null control of the 2D projection (vortex with winding `W = +1`, `360°`, strictly Abelian `U(1)` holonomy).
3. **Block 3:** 2- and 3-defect configurations in a common 3D `{7, 3, 3}` patch, minimal spin-coupled Hamiltonian, holonomy / Wilson loops `U_1, U_2`, non-Abelian test `‖[U_1, U_2]‖_F`, and the emergent KMS state `ρ(β) = exp(−β H) / Z`.
4. **Block 4:** honest confirmation and falsification criteria (including Abelian / null outcomes) and planned four-panel diagnostic PNG figures.
