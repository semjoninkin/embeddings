# Bridge GG6 — Empirical Benchmark Against Published EHT Data (M87* and Sgr A*)

**Status:** Completed — run once, unedited (exit code 0, empty stderr). **Overall verdict: PARTIAL** — Block 1 PASS, Block 2 PASS, Block 3 PARTIAL (expected bare `\|β_2\|` magnitude gap).

**Russian Notion page:** [[044] Bridge GG6](https://app.notion.com/p/44090e851bce8199802acffdb2aac8a4)

**Numbering note:** formerly `GG8`; renumbered to `GG6` so that the EHT benchmark follows the Kerr analogue `GG5`.

## Files

- [bridge_gg6_page.md](./bridge_gg6_page.md) — full English hypothesis page with the verified EHT citations and values (links-not-copies, clean Unicode math, no LaTeX).
- [k3_bridge_gg6_eht_benchmark.py](./k3_bridge_gg6_eht_benchmark.py) — autonomous benchmark script (stdlib + `numpy`, `matplotlib` only); reads [../GG4_PARTIAL/bridge_gg4_run.txt](../GG4_PARTIAL/bridge_gg4_run.txt) and [../GG5_PARTIAL/bridge_gg5_run.txt](../GG5_PARTIAL/bridge_gg5_run.txt).
- [bridge_gg6_run.txt](./bridge_gg6_run.txt) — run log.
- [bridge_gg6_eht.png](./bridge_gg6_eht.png) — block summary figure.
- [bridge_gg6_rainbow.png](./bridge_gg6_rainbow.png) — heatmap, sky-plane and polarization figure.
- [README.md](./README.md) — this overview.

## Results

1. **Block 1 — PASS:** GG4 `δ = −0.00000`, `z` = 0.059 (M87\*), 0.889 (Sgr A\* VLTI), 0.444 (Sgr A\* Keck); GG5 `δ ∈ [−0.06028, −0.00000]`, all entries inside all three EHT 1σ intervals; Newtonian null `δ = −0.61510` rejected with `z` = 3.559, 5.946, 5.751.
2. **Block 2 — PASS:** all axis ratios `≥ 0.913` (bound `> 0.75`); at `i = 17°` `1 − axis ratio ≤ 0.012671`; max D-shape asymmetry `0.134558` (`i = 17°`) vs `0.455838` (`i = 90°`), ratio `3.3877`.
3. **Block 3 — PARTIAL:** static GG4 `∠β_2 = 0°` is outside all EHT angle bands (distances 127.0°, 125.0°, 85.0°); helical GG5 covers them; implied `γ_hel`: M87\* −81.5° … −63.5°, Sgr A\* observed 62.5° … 79.5°, Sgr A\* RM-derotated −84.0° … −42.5°; bare `\|β_2\| = 1.0000000` vs M87\* 0.04–0.07 and Sgr A\* 0.14–0.24 (ratios 14.29 and 4.17).

Details: [bridge_gg6_page.md](./bridge_gg6_page.md), Section 5.

## Usage

- Default / dry check (prints plan only): `python3 k3_bridge_gg6_eht_benchmark.py`
- Full benchmark (already executed once after the user's green light): `python3 k3_bridge_gg6_eht_benchmark.py --run`

## Related

- Parent: [Bridge GG](../bridge_gg_page.md)
- Static Schwarzschild analogue: [Bridge GG4](../GG4_PARTIAL/bridge_gg4_page.md)
- Rotating Kerr analogue: [Bridge GG5](../GG5_PARTIAL/bridge_gg5_page.md)
- 3D defect lattice: [Bridge GG7](../GGX/GGX1_FAIL/bridge_ggx1_page.md)
- Synthesis: [Bridge GG8](../GG8/bridge_gg8_page.md)
