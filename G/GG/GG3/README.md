# Bridge GG3 — Effective Metric, Surface Gravity, and Hawking Radiation (KMS Temperature T_H)

**Status:** Hypothesis and autonomous skeleton script ready; calculation NOT run yet (awaiting explicit user green light).

**Russian Notion page:** [[044] Bridge GG3](https://app.notion.com/p/44090e851bce81bab5f0f4ca79c03b74)

## Idea

Building on the verified GG2 results (area law `R² = 0.98948`, modular-vs-ring correlation `0.9846`, `S_ent(R_H) = 19.8193` matched by the ring KMS entropy at `β_eff ∈ (2, 4)`), GG3 assigns to the bobber an effective Painlevé–Gullstrand metric with fixed `c_eff = 2 t = 2.0` and flow `v_r = c_eff · θ / (π/2)`, so that its causal horizon is exactly the GG2 ring `n_z = 0`. The surface gravity `κ(z) = 2 c_eff ln 2 / R_H(z)` gives `T_H^(geom) = κ / (2π)`, which is compared with `T_KMS = 1 / β_eff` from the horizon entanglement entropy, and tested through the first law `dE = T_H dS_H` and the ring occupation spectrum. Canonical parameters `L = 20`, `t = 1.0`, `J_H = 2.0`, `λ_SO = 0.5`, `μ = 0`; no fitted parameters.

## Files

- [bridge_gg3_page.md](./bridge_gg3_page.md) — full English hypothesis page (clean Unicode math, no LaTeX).
- [k3_bridge_gg3_hawking_metric.py](./k3_bridge_gg3_hawking_metric.py) — autonomous script (numpy, matplotlib with Agg). Without flags it only prints the plan; the numerical blocks run only with `--run`.
- [README.md](./README.md) — this overview.

## Related

- Parent: [Bridge GG](../bridge_gg_page.md)
- Earlier experiment: [Bridge GG1](../GG1/bridge_gg1_page.md)
- Predecessor (2D horizon and holographic entropy): [Bridge GG2](../GG2/bridge_gg2_page.md)
- Next step (static Schwarzschild analogue): [Bridge GG4](../GG4/bridge_gg4_page.md)
- Rotating Kerr analogue: [Bridge GG5](../GG5/bridge_gg5_page.md)
- 3D defect lattice: [Bridge GG6](../GG6/bridge_gg6_page.md)
- Synthesis: [Bridge GG7](../GG7/bridge_gg7_page.md)
- Root: [[043] Root for Bridges](https://app.notion.com/p/43e90e851bce81968e14f4faae634187)
