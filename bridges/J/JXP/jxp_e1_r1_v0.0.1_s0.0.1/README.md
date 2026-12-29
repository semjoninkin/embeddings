# jxp_e1_r1_v0.0.1_s0.0.1/ — Bridge jxp_e1 (v0.0.1, s0.0.1): 2D Pillowcase T²/ℤ₂ (C₂ Orbifold, 4 TRIM Conical Points)

Pure 2D foundation of the [`Bridge JXP`](../bridge_jxp_page.md) ladder, on the verified flat bands of `J1` / `JX1` / `JXY1`. Zero fitting parameters, `B_ext = 0`.

- **Status:** FAIL. Full `--run` executed. Folder tagged `jxp_e1_r1_v0.0.1_s0.0.1`.

Dependencies: the helper modules `k3_bridge_i1_defect_configuration`, `k3_bridge_jx1_real_graphene` and `k3_bridge_jxy1_topological_insulator` are included locally (see also [`../../JXY/JXY1/`](../../JXY/JXY1/)), so jxp_e1 (v0.0.1, s0.0.1) is self-contained. The stub does not import them during `--dry-check`.

Dry check from the repository root:

```bash
python3 bridges/J/JXP/jxp_e1_r1_v0.0.1_s0.0.1/k3_bridge_jxp1_pillowcase.py --dry-check
```

Parent folder: [`../`](../).

## Files
- [`bridge_jxp1_page.md`](./bridge_jxp1_page.md) — experiment specification (stub)
- [`k3_bridge_jxp1_pillowcase.py`](./k3_bridge_jxp1_pillowcase.py) — stub script (`--help`, `--dry-check`, `--svd-check`, locked `--run`)
- [`bridge_jxp1_svd_check.txt`](./bridge_jxp1_svd_check.txt) — full stdout of the matrix-free Lanczos symmetry check
- `k3_bridge_i1_defect_configuration.py` — local helper module
- `k3_bridge_jx1_real_graphene.py` — local helper module
- `k3_bridge_jxy1_topological_insulator.py` — local helper module

## Dense Kronecker SVD Bottleneck & Matrix-Free Lanczos Resolution

The dense Kronecker SVD of the intertwiner map grows as `O(d⁴)` memory and `O(d⁶)` time, an exponential-like blow-up with the shell cutoff. Measured sizes: `N_shell = 1` (`d = 28`) `2 352 × 784`, 28.1 MiB, seconds; `N_shell = 2` (`d = 76`) `17 328 × 5 776`, 1.53 GB for `M`, peak RSS 3.91 GB, 38 min CPU across 8 cores (663% CPU) for 16 dense SVDs; `N_shell = 3` (`d = 148`) `65 712 × 21 904`, 21.96 GB, out of memory on 15 GiB RAM; `N_shell = 6` (`d = 508`) `774 192 × 258 064`, 3.05 TB, impossible for dense SVD.

`--svd-check` replaces that matrix by a matrix-free Lanczos iteration on `Lᴴ L`, with each Hamiltonian pair normalized by `max(||A||₂, ||B||₂)` and the singular values rescaled afterwards. At `N_shell = 1` the largest dense-versus-Lanczos discrepancy of the five smallest singular values is `2.533e−05`, on the exact `C₂T` zero (dense `3.402741e−13`); non-zero singular values agree to about `1e−11`. `C₂` and `C₂T` act as permutation-with-phase operators. At `Δ_hBN = 0` the relative residuals are `0` for `C₂T` and for two-valley `C₂` with `k → −k`, at `N_shell = 1, 2, 6`. Details and the numerical tables are in [`bridge_jxp1_page.md`](./bridge_jxp1_page.md) and [`bridge_jxp1_svd_check.txt`](./bridge_jxp1_svd_check.txt).

```bash
python3 bridges/J/JXP/jxp_e1_r1_v0.0.1_s0.0.1/k3_bridge_jxp1_pillowcase.py --svd-check
```
- [`bridge_jxp1_run.txt`](./bridge_jxp1_run.txt) — full stdout of `--run`
- [`bridge_jxp1_pillowcase.png`](./bridge_jxp1_pillowcase.png) — main numerical summary plot
- [`bridge_jxp1_rainbow.png`](./bridge_jxp1_rainbow.png) — 2D rainbow diagnostic of Berry curvature and the 4 TRIM nodes
- [`k3_bridge_jxp1_run.py`](./k3_bridge_jxp1_run.py) — full-run implementation
