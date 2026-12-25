# Bridge GG4 — Topological Defect as a Microscopic Static Schwarzschild Black Hole

**Status:** Run completed after the user's explicit green light (exit code 0, single run, script unchanged; later a plotting-only fix of rainbow panel (1) was approved and the script was rerun once, with the log unchanged). **Overall verdict: PARTIAL** (Block 1 PARTIAL, Block 2 PASS, Block 3 PASS).

**Russian Notion page:** [[044] Bridge GG4](https://app.notion.com/p/44090e851bce81588fc8dd974f5da42b)

## Files

- [k3_bridge_gg4_schwarzschild.py](./k3_bridge_gg4_schwarzschild.py) — autonomous script (numpy, matplotlib with Agg). Without flags it only prints the plan; the numerical blocks run only with `--run`.
- [bridge_gg4_page.md](./bridge_gg4_page.md) — English hypothesis page (clean Unicode math, no LaTeX).
- [README.md](./README.md) — this overview.

- [bridge_gg4_run.txt](./bridge_gg4_run.txt) — full run log.
- [bridge_gg4_schwarzschild.png](./bridge_gg4_schwarzschild.png) — (1) `f(r)` and `V_eff(r)`, (2) RK4 null rays, (3) `S_ent(R)` vs area and volume laws, (4) `ΔS_3D(R)`.
- [bridge_gg4_rainbow.png](./bridge_gg4_rainbow.png) — (1) `|B_em|` on the nearest-to-equator lattice slice `z = +0.62`, (2) simulated static shadow, (3) `Δφ(b)`, (4) shell `S_KMS(β)`.

## Results

Full numbers and interpretation: [bridge_gg4_page.md, section 6](./bridge_gg4_page.md#6-results) · log: [bridge_gg4_run.txt](./bridge_gg4_run.txt).

| Block | Verdict | Key observed numbers |
| --- | --- | --- |
| 1 — Bloch point, monopole, Schwarzschild metric | PARTIAL | `Q_BP = +1.0000000`, `Φ_B / 4π = 1.0000000` on all shells; `max ‖\|B_em\| r² − 1\| ≤ 9.96·10⁻⁹`; null control `Q = B = Φ = 0`; `ψ(r_H) = 1.000002647`, `f(r_H) = −2.647·10⁻⁶` (threshold `10⁻⁹`), `κ = 0.5000016` (exact 0.5, deviation `1.6·10⁻⁶` > threshold `10⁻⁶`), `T_H = 0.0795777` (exact 0.0795775). `horizon_and_kappa_exact = False`; the other four checks `True`. |
| 2 — null geodesics, photon sphere, shadow | PASS | `r_ph / r_H = 1.5000000`; `r_sh / r_H = 2.5980762` (3√3 / 2 = 2.5980762, 44 bisections); `d / r_g = 10.39230`; circularity `1.00000000`, asymmetry `0`; flat control no capture, `\|Δφ\| ≤ 1.00·10⁻⁷`. |
| 3 — 3D `8³` tight-binding, area vs volume law | PASS | `N_occ = 512` for both; area fit `R² = 0.95525` > volume fit `R² = 0.93092`; `max \|ΔS_3D\| = 1.10323`; shell `β_eff = 2.023314` (residual `2.13·10⁻¹⁰`), `T_KMS = 0.494239` vs `T_H = 0.079578`. |

Caveats: the Block 1 metric check fails only on the strict pre-registered tolerances (the metric agrees with Schwarzschild at the `10⁻⁶` level); the Block 1 panel of the rainbow figure, blank in the first run, now plots the nearest-to-equator lattice slice `z = +0.62` after an approved plotting-only fix and rerun (log unchanged); the numeric lattice check `max ‖\|B_em\| r² − 1\| = 1.23·10⁻⁹` is fine; `ΔS_3D` is negative at `R = 1.0` and `1.5` and non-monotonic; `T_KMS` is about 6.2 times `T_H`; the area-law preference is also present in the uniform control.

## Blocks

1. 3D static Bloch point `|Q_BP| = 1`, emergent monopole flux `4π`, inverse-square law, effective Schwarzschild metric, `κ = 0.5`, `T_H = 1 / (4π)`.
2. RK4 null geodesics: photon sphere `r_ph / r_H = 1.5`, shadow `r_sh / r_H = 3√3 / 2 ≈ 2.598`, circularity `1.0` — dimensionless EHT pre-check feeding [Bridge GG6](../GG6_PARTIAL/bridge_gg6_page.md).
3. 3D `8³` tight-binding defect: Bekenstein–Hawking area law `4π R²` vs volume law `(4/3)π R³`, defect excess entropy, shell KMS `β_eff`.

## Related

- Parent: [Bridge GG](../bridge_gg_page.md)
- Earlier experiments: [Bridge GG1](../GG1_PARTIAL/bridge_gg1_page.md) · [Bridge GG2](../GG2_PARTIAL/bridge_gg2_page.md)
- Predecessor: [Bridge GG3](../GG3_PARTIAL/bridge_gg3_page.md)
- Rotating extension: [Bridge GG5](../GG5_PARTIAL/bridge_gg5_page.md)
- Defect lattice: [Bridge GG7](../GGX/GGX1_FAIL/bridge_ggx1_page.md)
- Synthesis: [Bridge GG8](../GG8/bridge_gg8_page.md)
- EHT comparison: [Bridge GG6](../GG6_PARTIAL/bridge_gg6_page.md)
- Root: [Root for Bridges: Flat Bands and Fractional Hall States via KMS](../../../root_for_bridges/root_for_bridges.md)
