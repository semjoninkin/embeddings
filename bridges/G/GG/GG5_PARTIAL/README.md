# Bridge GG5 — Topological Defect as a Rotating Kerr Black Hole

**Status:** Run completed after the user's explicit green light (exit code 0, single run, script unchanged). **Overall verdict: PASS** (Block 1 PASS, Block 2 PASS, Block 3 PASS).

**Russian Notion page:** [[044] Bridge GG5](https://app.notion.com/p/44090e851bce810192c7e1d7a35444c9)

## Files

- [k3_bridge_gg5_kerr.py](./k3_bridge_gg5_kerr.py) — autonomous script (numpy, matplotlib with Agg). Without flags it only prints the plan; the numerical blocks run only with `--run`.
- [bridge_gg5_page.md](./bridge_gg5_page.md) — English hypothesis page (clean Unicode math, no LaTeX).
- [README.md](./README.md) — this overview.
- [bridge_gg5_run.txt](./bridge_gg5_run.txt) — full run log.
- [bridge_gg5_kerr.png](./bridge_gg5_kerr.png) — (1) `r_±`, `r_erg`, `r_ph^±` vs `a_*`, (2) `κ` and `T_H`, (3) Bardeen shadows at `i = 90°`, (4) `S_ent(R)` with `J_φ` inset.
- [bridge_gg5_rainbow.png](./bridge_gg5_rainbow.png) — (1) helical Bloch point and drag arrows on slice `z = +0.50`, (2) Kerr shadow with Doppler ring, (3) asymmetry and `d / r_g` vs spin, (4) `β_2` vs helicity.

## Results

Full numbers and interpretation: [bridge_gg5_page.md, section 6](./bridge_gg5_page.md#6-results) · log: [bridge_gg5_run.txt](./bridge_gg5_run.txt).

| Block | Verdict | Key observed numbers |
| --- | --- | --- |
| 1 — helical Bloch point, Kerr geometry | PASS (5/5) | `Q_BP = +1.0000000` for all helicities and shells; `max ‖\|Q_BP\| − 1\| = 1.04·10⁻¹⁴`; null control `Q = B = 0`; `a_* = 0`: `r_+ = 2`, `κ = 0.25`, `T_H = 0.0397887`; `a_* = 0.95`: `r_+ = 1.3122499`, `Ω_H = 0.3619737`, `κ = 0.1189750`, `T_H = 0.0189355`. |
| 2 — photon orbits, shadow, `β_2` | PASS (4/4) | `a_* = 0`: `r_ph^± = 3`, `d / r_g = 10.39230`; `a_* = 0.9`: `r_ph^− = 1.5578546`, `r_ph^+ = 3.9102679`; `i = 90°` asymmetry `0 → 0.455838`, `d / r_g → 9.99784`; `i = 17°` asymmetry `0 → 0.134558`, `d / r_g → 9.76589`; `\|β_2\| = 1`, `arg β_2 = 2 γ_hel`. |
| 3 — 3D `8³` rotating defect | PASS (4/4) | `N_occ = 512` (all three); `J_φ` Kerr `+3.501194·10⁻³`, static `−1.16·10⁻¹⁷`, uniform `0`; area `R² = 0.95472` > volume `R² = 0.93140`; `β_eff = 2.020646` (residual `4.37·10⁻¹⁰`). |

Caveats: the area-law preference is also present in the static and uniform controls; `ΔS_Kerr(R)` is small and non-monotonic (`−0.02303` at `R = 2.5`); the helicity `γ_hel` and the spin `a_*` are independent inputs (no map between them is derived); in `bridge_gg5_rainbow.png` the titles of panels (1) and (2) are clipped at the figure edge (plotting only, script unchanged).

## Blocks

1. Helical 3D Bloch point: `|Q_BP| = 1` invariant under helicity; Kerr horizons `r_±`, ergosphere `r_erg(θ)`, frame dragging `ω`, `Ω_H`, surface gravity `κ(a_*)` and `T_H(a_*)`; exact Schwarzschild limit at `a_* = 0`; uniform null control.
2. Prograde / retrograde photon orbits `r_ph^±`, 2D Bardeen D-shaped shadow at `i = 90°` and `17°`, asymmetry, `d / r_g`, spiral polarization mode `β_2` — dimensionless EHT pre-checks feeding [Bridge GG6](../GG6_PARTIAL/bridge_gg6_page.md).
3. 3D `8³` tight-binding rotating defect vs static GG4 and uniform controls: azimuthal frame-dragging current `J_φ`, ball entanglement, area vs volume law, `ΔS_Kerr`, shell `β_eff`.

## Related

- Parent: [Bridge GG](../bridge_gg_page.md)
- Earlier experiments: [Bridge GG1](../GG1_PARTIAL/bridge_gg1_page.md) · [Bridge GG2](../GG2_PARTIAL/bridge_gg2_page.md) · [Bridge GG3](../GG3_PARTIAL/bridge_gg3_page.md)
- Static counterpart: [Bridge GG4](../GG4_PARTIAL/bridge_gg4_page.md)
- Defect lattice: [Bridge GG7](../GGX/GGX1_FAIL/bridge_ggx1_page.md)
- Synthesis: [Bridge GG8](../GG8/bridge_gg8_page.md)
- EHT comparison: [Bridge GG6](../GG6_PARTIAL/bridge_gg6_page.md)
- Root: [Root for Bridges: Flat Bands and Fractional Hall States via KMS](../../../root_for_bridges/root_for_bridges.md)
