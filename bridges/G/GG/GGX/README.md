# GGX/ — Bridge GGX: 3D Lattice of Interacting Chiral Bobbers in {7, 3, 3} Honeycomb

Sub-branch of [`Bridge GG`](../README.md) that groups the 3D bobber-lattice experiments.

- **Bridge page:** [\[044\] Bridge GGX: 3D Lattice of Interacting Chiral Bobbers in {7, 3, 3} Honeycomb](bridge_ggx_page.md)
- **Thesis page:** [`bridge_ggx_page.md`](bridge_ggx_page.md)
- **Parent:** [`../`](../README.md) (Bridge GG hub) · [`../bridge_gg_page.md`](../bridge_gg_page.md)

## Subfolders

- [`GGX1_FAIL/`](GGX1_FAIL/) — Bridge GGX1, formerly `G/GG/GG7_FAIL/`: the original `GG7` run (commit `9e81e09`). **FAIL** on the Block 1 geometry gate (`bfs_vs_dist_edge_mismatch = 6`). The `FAIL` flag is kept. The Python script, run log, and PNG figures were moved byte-identical; only relative Markdown links were adjusted for the new folder depth. The Python script, run log, and PNG figures keep their internal file names; the page file is now `bridge_ggx1_page.md`.
- [`GGX2/`](GGX2/) — Bridge GGX2, formerly `G/GG/GG7.1/`: clean fix skeleton for the `GGX1` failure (outer-shell induced edge closure, factorial link-vs-texture controls, non-overlapping Block 4b EHT legends). **NOT run yet**; `--run` awaits an explicit green light. The Python script keeps its internal file name (`k3_bridge_gg7_1_bobber_lattice_3d.py`); the page file is now `bridge_ggx2_page.md`. Its default read-only `GG6` log path is now `../../GG6_PARTIAL/bridge_gg6_run.txt`.

Structure follows the hub convention of [`J/JX/`](../../../J/JX/README.md): each numbered sub-bridge lies in its own subfolder.

## Related

- Empirical input (read-only): [`../GG6_PARTIAL/`](../GG6_PARTIAL/bridge_gg6_page.md)
- Next step: [`../GG8/`](../GG8/) (synthesis stub, kept in `G/GG/GG8/`)
