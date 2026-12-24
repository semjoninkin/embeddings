# JX/ — Bridge JX1: realistic TBG and comparison with Jarillo-Herrero (2018)

The second stage of the chain **J/ → JX/ → JXY/**. Full Bistritzer–MacDonald model, B_ext = 0, no fitting.

Files of stage JX1 (now in the subfolder `JX1/`):
- `k3_bridge_jx1_real_graphene.py` — script of stage JX1. Imports from the local folder. Differences from the source: only the repo-relative `sys.path` and output to this folder.
- `bridge_jx1_real_graphene_run.txt` — run log (repeated run 2026-12-24).
- `bridge_jx1_real_graphene.png` — main 4-panel diagnostics.
- `bridge_jx1_rainbow.png` — 4-panel 2D rainbow diagnostics.

Dependence on J1: at κ = 0, JX1 reproduces the Bridge J1 benchmark α₁ = 0.5856635584 → θ₁ = 1.06326° with max |ΔE| = 1.023 × 10⁻¹¹ meV.

Results: κ = 0.75 → θ₁ = 1.07647°, W₀ = 0.5856 meV, Δ₀ = 34.9179 meV, n_s = 2.6940 × 10¹² cm⁻², C = +1.0000.

Run from the repository root:

```bash
python3 J/JX/JX1/k3_bridge_jx1_real_graphene.py
python3 J/JX/JX1/k3_bridge_jx1_real_graphene.py --rainbow-only
```

Next stage: [`../JXY/JXY1/`](../JXY/JXY1/) (Bridge JXY1) uses a local copy of this module.

## Addendum: Notion pages of the JX branch

- [\[044\] Bridge JX: Magic Angles in Real 2D Graphene — Hypothesis (Pablo Jarillo-Herrero)](https://app.notion.com/p/43f90e851bce810ca3aaedfbb42b5de2) — thesis page of the hypothesis: `bridge_jx_page.md`
- [\[044\] Bridge JX1: Realistic Twisted Bilayer Graphene — Comparison with Pablo Jarillo-Herrero (2018)](https://app.notion.com/p/43f90e851bce81998eedcc5bab98617b) — experiment page: `bridge_jx1_page.md`

The previously verified files of this folder were not modified; only these two page texts were added.

## Subfolders

- [`JX1/`](JX1/) — Bridge JX1: Realistic Twisted Bilayer Graphene — Comparison with Jarillo-Herrero (2018).

Structure: each numbered sub-bridge lies in its own subfolder; each subfolder is self-contained (the required helper modules are copied locally).
