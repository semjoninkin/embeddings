# Bridge GG6 — Empirical Benchmark Against Published EHT Data (M87* and Sgr A*)

**Status:** Hypothesis and autonomous skeleton script ready; calculation NOT run yet (awaiting explicit user green light). Only `py_compile` and a dry import were verified.

**Russian Notion page:** [[044] Bridge GG6](https://app.notion.com/p/44090e851bce8199802acffdb2aac8a4)

**Numbering note:** formerly `GG8`; renumbered to `GG6` so that the EHT benchmark follows the Kerr analogue `GG5`.

## Files

- [bridge_gg6_page.md](./bridge_gg6_page.md) — full English hypothesis page with the verified EHT citations and values (links-not-copies, clean Unicode math, no LaTeX).
- [k3_bridge_gg6_eht_benchmark.py](./k3_bridge_gg6_eht_benchmark.py) — autonomous skeleton (stdlib + `numpy`, `matplotlib` only); reads [../GG4/bridge_gg4_run.txt](../GG4/bridge_gg4_run.txt) and [../GG5/bridge_gg5_run.txt](../GG5/bridge_gg5_run.txt).
- [README.md](./README.md) — this overview.

## Planned Blocks (Not Executed Yet)

1. **Block 1:** `d / r_g` and `δ` of `GG4` / `GG5` vs EHT `M87*` and `Sgr A*` (VLTI, Keck) `δ` bounds; `z`-scores, `χ²`; Newtonian null `d / r_g = 4`.
2. **Block 2:** circularity / axis ratio / asymmetry at `i = 17°` vs `90°` against the EHT `M87*` bounds (axial ratio `< 4:3`, deviation `≲ 10%`).
3. **Block 3:** `∠β_2` and `\|β_2\|` of static `GG4` and helical `GG5` vs EHT `M87*` and `Sgr A*` polarization ranges.
4. Planned outputs on `--run`: `bridge_gg6_run.txt`, `bridge_gg6_eht.png`, `bridge_gg6_rainbow.png`.

## Usage (Do Not Run `--run` Before Green Light)

- Default / dry check (prints plan only): `python3 k3_bridge_gg6_eht_benchmark.py`
- Full benchmark (only after approval): `python3 k3_bridge_gg6_eht_benchmark.py --run`

## Related

- Parent: [Bridge GG](../bridge_gg_page.md)
- Static Schwarzschild analogue: [Bridge GG4](../GG4/bridge_gg4_page.md)
- Rotating Kerr analogue: [Bridge GG5](../GG5/bridge_gg5_page.md)
- 3D defect lattice: [Bridge GG7](../GG7/bridge_gg7_page.md)
- Synthesis: [Bridge GG8](../GG8/bridge_gg8_page.md)
