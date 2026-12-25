# Bridge GG3 — Effective Metric, Surface Gravity, and Hawking Radiation (KMS Temperature T_H)

**Status:** Run completed after the user's explicit green light (exit code 0, single run). **Overall verdict: PARTIAL** — Block 1 PASS, Block 2 PARTIAL, Block 3 PASS.

**Russian Notion page:** [[044] Bridge GG3](https://app.notion.com/p/44090e851bce81bab5f0f4ca79c03b74)

## Idea

Building on the verified GG2 results (area law `R² = 0.98948`, modular-vs-ring correlation `0.9846`, `S_ent(R_H) = 19.8193` matched by the ring KMS entropy at `β_eff ∈ (2, 4)`), GG3 assigns to the bobber an effective Painlevé–Gullstrand metric with fixed `c_eff = 2 t = 2.0` and flow `v_r = c_eff · θ / (π/2)`, so that its causal horizon is exactly the GG2 ring `n_z = 0`. The surface gravity `κ(z) = 2 c_eff ln 2 / R_H(z)` gives `T_H^(geom) = κ / (2π)`, which is compared with `T_KMS = 1 / β_eff` from the horizon entanglement entropy, and tested through the first law `dE = T_H dS_H` and the ring occupation spectrum. Canonical parameters `L = 20`, `t = 1.0`, `J_H = 2.0`, `λ_SO = 0.5`, `μ = 0`; no fitted parameters.

## Files

- [bridge_gg3_page.md](./bridge_gg3_page.md) — full English hypothesis page (clean Unicode math, no LaTeX).
- [k3_bridge_gg3_hawking_metric.py](./k3_bridge_gg3_hawking_metric.py) — autonomous script (numpy, matplotlib with Agg). Without flags it only prints the plan; the numerical blocks run only with `--run`.
- [bridge_gg3_run.txt](./bridge_gg3_run.txt) — full run log.
- [bridge_gg3_hawking_metric.png](./bridge_gg3_hawking_metric.png) — redshift `f(r; z)`, `κ` vs `1 / R_H`, `T_KMS` vs `T_H^(geom)`, ring occupations.
- [bridge_gg3_rainbow.png](./bridge_gg3_rainbow.png) — redshift map, gradient energy density, `S_KMS(β; z)` vs `S_ent(R_H(z))`, first law.
- [README.md](./README.md) — this overview.

## Results (summary)

- **Block 1 — PASS:** `f(R_H) ≈ −4·10⁻¹⁶` on all skyrmion slices; analytic and numeric `κ` agree (from `0.555036` at `R_H = 4.9953` to `3.330218` at `R_H = 0.8326`); `corr(κ, 1 / R_H) = 1.0000`; null controls `κ = 0`.
- **Block 2 — PARTIAL:** unique `β_eff` from `3.247374` to `4.943601`; `corr(T_KMS, T_H^(geom)) = −0.5317` (tracking fails), median ratio `T_KMS / T_H^(geom) = 2.3717` (order unity).
- **Block 3 — PASS:** first-law slope `T_1st = 0.173410`, `R² = 0.99570`; median `T_KMS = 0.275737`, median `T_H^(geom) = 0.119255`; ring FD diagnostic `β_FD = 2.055582`, rms `0.02220`, vs `β_eff = 3.421040`, `β_H^(geom) = 11.320312`.

Full numbers and interpretation: [Results in bridge_gg3_page.md](./bridge_gg3_page.md#6-results).

## Related

- Parent: [Bridge GG](../bridge_gg_page.md)
- Earlier experiment: [Bridge GG1](../GG1_PARTIAL/bridge_gg1_page.md)
- Predecessor (2D horizon and holographic entropy): [Bridge GG2](../GG2_PARTIAL/bridge_gg2_page.md)
- Next step (static Schwarzschild analogue): [Bridge GG4](../GG4_PARTIAL/bridge_gg4_page.md)
- Rotating Kerr analogue: [Bridge GG5](../GG5_PARTIAL/bridge_gg5_page.md)
- 3D defect lattice: [Bridge GG7](../GGX/GGX1_FAIL/bridge_ggx1_page.md)
- Synthesis: [Bridge GG8](../GG8/bridge_gg8_page.md)
- Root: [Root for Bridges: Flat Bands and Fractional Hall States via KMS](../../../root_for_bridges/root_for_bridges.md)
