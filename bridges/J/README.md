# J/ — Bridge J1: Magic Angle (α_n sequence in chiral TBG)

The first stage of the chain **J/ → JX/ → JXY/**. Zero fitting parameters, B_ext = 0.

Files of stage J1 (now in the subfolder `J1/`):
- `k3_bridge_j_magic_angle.py` — script of stage J1. Imports the lattice/monodromy helper from the local folder. Differences from the source: only the repo-relative `sys.path` and output to this folder.
- `bridge_j_magic_angle_run.txt` — run log.
- `bridge_j_magic_angle.png` — main 4-panel diagnostics.
- `bridge_j1_rainbow.png` — 4-panel 2D rainbow diagnostics.

Results: α₁ = 0.5856635584 (θ₁ = 1.06326°), α₂ = 2.2211821738 (θ₂ = 0.28035°), α₃ = 3.7514055591 (θ₃ = 0.16599°); at all three angles C(A) = +1 and the AB vortex winding winding(ψ₂) = +1.

Run from the repository root:

```bash
python3 bridges/J/J1/k3_bridge_j_magic_angle.py
python3 bridges/J/J1/k3_bridge_j_magic_angle.py --rainbow-only
```

Next stage: [`JX/JX1/`](JX/JX1/) (Bridge JX1) uses α₁ of this stage as the chiral-limit benchmark.

## Addendum: Notion pages of the J branch

- [\[044\] Bridge J: Magic Angle — Hypothesis on Emergent α_n Sequence](bridge_j_page.md) — thesis page of the hypothesis: `bridge_j_page.md`
- [\[044\] Bridge J1: Magic Angle — Emergent α_n Sequence from Zero-Band Collapse](J1/bridge_j1_page.md) — experiment page: `bridge_j1_page.md`

The previously verified files of this folder were not modified; only these two page texts were added.

## Subfolders

- [`J1/`](J1/) — Bridge J1: Magic Angle — Emergent α_n Sequence.
- [`JX/`](JX/) — Bridge JX (with the subfolder [`JX1/`](JX/JX1/)): Realistic Twisted Bilayer Graphene (Jarillo-Herrero 2018).
- [`JXY/`](JXY/) — Bridge JXY (with the subfolders [`JXY1/`](JXY/JXY1/) and [`JXY2/`](JXY/JXY2/)): Topological Chern Insulator & Integer QAHE.
- [`JXZ_FAIL/`](JXZ_FAIL/) — Bridge JXZ [Failed] (with the subfolder [`JXZ1_FAIL/`](JXZ_FAIL/JXZ1_FAIL/)): Spectral Zeta & Riemann-Zero Tests.
- [`JXP/`](JXP/) — Bridge JXP (hypothesis): Pillowcase (T²/ℤ₂) and Kummer (T⁴/ℤ₂) Orbifolds.

Structure: each numbered sub-bridge lies in its own subfolder; each subfolder is self-contained (the required helper modules are copied locally).
