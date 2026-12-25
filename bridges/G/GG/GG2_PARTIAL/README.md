# Bridge GG2 — Topological Defect as a 2D Horizon and Holographic Entropy

**Status:** Run completed after the user's explicit green light (exit code 0, single run). **Overall verdict: PARTIAL** — Block 1 PARTIAL, Block 2 PASS, Block 3 PARTIAL.

**Russian Notion page:** [[044] Bridge GG2](https://app.notion.com/p/44090e851bce8114818ff3c6de7a8b53)

## Idea

The Bloch point of the verified GG1 3D chiral bobber is the tip of a 2D horizon, the surface `n_z = 0`. On slices `z < z_BP` it appears as a ring of radius `R_H(z)`. A 2D-material slice (square tight-binding lattice, `t = 1.0`, `J_H = 2.0`, `λ_SO = 0.5`, `μ = 0`) coupled to the texture is tested for a defect excess entanglement entropy at the ring, an area (boundary) law `S_ent(R) ≈ α_L · 2π R + γ`, and a modular KMS correspondence with the 1D horizon-ring spectrum. No fitted parameters.

## Files

- [bridge_gg2_page.md](./bridge_gg2_page.md) — full English hypothesis page (clean Unicode math, no LaTeX).
- [k3_bridge_gg2_2d_horizon.py](./k3_bridge_gg2_2d_horizon.py) — autonomous script (numpy, matplotlib with Agg). Without flags it only prints the plan; the numerical blocks run only with `--run`.
- [bridge_gg2_run.txt](./bridge_gg2_run.txt) — full run log.
- [bridge_gg2_horizon_2d.png](./bridge_gg2_horizon_2d.png) — skyrmion slice with horizon ring, `S_ent(R)` vs perimeter, `ΔS_H(R)`, modular vs ring spectrum.
- [bridge_gg2_rainbow.png](./bridge_gg2_rainbow.png) — charge density, mid-gap LDOS, z-profile, `S_KMS(β)` vs `S_ent(R_H)`.
- [README.md](./README.md) — this overview.

## Results (summary)

- **Block 1 — PARTIAL:** `Q_BP = −0.999910`, `A_H = 184.444101`; `R_H` from `4.9953` (`z ≤ −6`) shrinks to `0.4163` (`z = −0.5`) and `0` for `z ≥ 0`; the recorded check `R_H_shrinks_to_BP = False` fails because the implemented monotonicity test has the opposite direction to the shrinkage, while the data themselves shrink toward `z_BP`.
- **Block 2 — PASS:** skyrmion slice area-law fit `R² = 0.98948` vs volume-law `R² = 0.97048`; `max |ΔS_H| = 0.4755` on the skyrmion slice vs `0.0` on the trivial slice; half filling in all regimes.
- **Block 3 — PARTIAL:** spectrum correlation `0.9846`; mid-gap LDOS ring/bulk `0.20000 / 0.20649` (no ring localisation); `S_ent(R_H) = 19.819296` vs `S_KMS(β = 1) = 63.727812`.

Full numbers and interpretation: [Results in bridge_gg2_page.md](./bridge_gg2_page.md#6-results).

## Related

- Parent: [Bridge GG](../bridge_gg_page.md)
- Predecessor: [Bridge GG1](../GG1_PARTIAL/bridge_gg1_page.md)
- Next: [Bridge GG3](../GG3_PARTIAL/bridge_gg3_page.md)
- Black-hole analogues: [Bridge GG4](../GG4_PARTIAL/bridge_gg4_page.md) · [Bridge GG5](../GG5_PARTIAL/bridge_gg5_page.md)
- Defect lattice: [Bridge GG7](../GGX/GGX1_FAIL/bridge_ggx1_page.md)
- Synthesis: [Bridge GG8](../GG8/bridge_gg8_page.md)
- Root: [Root for Bridges: Flat Bands and Fractional Hall States via KMS](../../../root_for_bridges/root_for_bridges.md)
