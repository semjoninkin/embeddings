# JXY/ — Bridge JXY1: topological / Chern insulator and integer QAHE

The third stage of the chain **J/ → JX/ → JXY/**. B_ext = 0, no fitting.

Files of stage JXY1 (now in the subfolder `JXY1/`):
- `k3_bridge_jxy1_topological_insulator.py` — script of stage JXY1. Imports the realistic JX1 model and the I1 helper from local copies in `JXY1/` (the folder is self-contained). Differences from the source: only `sys.path` and output to this folder.
- `bridge_jxy1_run.txt` — run log (repeated run 2026-12-24).
- `bridge_jxy1_topological_insulator.png` — Figure 1, main 4-panel diagnostics.
- `bridge_jxy1_rainbow.png` — Figure 2, 4-panel 2D rainbow diagnostics.

Dependence on JX1: fixed κ = 0.75, θ₁ = 1.07647°.

Results (one-sided hBN Δ_hBN = 15.0 meV): E_gap = 4.2976 meV (symmetric hBN 10.2771 meV), Δ₀ = 28.4416 meV, C₋ = −1.000000, C₊ = +1.000000, Kubo plateau σ_xy = −1.000000 · e²/h (dev. 1.83 × 10⁻¹³), W_WCC = ±1.000000, phase map 120 / 132.

Caveat: the result holds strictly in a single valley K; with equal population of K and K′ the contributions cancel.

Run from the repository root:

```bash
python3 J/JXY/JXY1/k3_bridge_jxy1_topological_insulator.py
```

## Addendum: Notion pages of the JXY branch

- [\[044\] Bridge JXY: \[Pre-Zeta\] From Magic-Angle Graphene to Topological Insulators and QAHE — Hypothesis](https://app.notion.com/p/43f90e851bce81e99443c6a085d67ae2) — thesis page of the hypothesis: `bridge_jxy_page.md`

The previously verified files of this folder were not modified; only the page texts were added. Outdated mentions of the former name of this branch (with “X” instead of “Y”) in the copied texts were replaced with JXY.
- `bridge_jxy1_page.md` — exported Notion page text (hypothesis and results).

## Subfolders

- [`JXY1/`](JXY1/) — Bridge JXY1: Topological Chern Insulator & Integer QAHE.
- [`JXY2/`](JXY2/) — Bridge JXY2: Spin–Valley Polarization and Net Observable QAHE (experimental hypothesis / stub).

Structure: each numbered sub-bridge lies in its own subfolder; each subfolder is self-contained (the required helper modules are copied locally).
