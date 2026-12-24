# D/ — Bridge D: Bulk-Edge Correspondence — SL(2, Z) Duality Meets Hofstadter Bulk Zones

Notion:
- [\[044\] Bridge D (hub)](https://app.notion.com/p/43e90e851bce81b7b8d8f4eb5ad37d90) — all three tests completed
- [\[044\] Bridge D1: Cylinder Edge Test](https://app.notion.com/p/43e90e851bce81e2b087f84ba7686d8f)
- [\[044\] Bridge D2: Edge Entropy vs SL(2, Z) KMS](https://app.notion.com/p/43e90e851bce8163b6ebe5d3bf730483)
- [\[044\] Bridge D3: Lee-Haldane Entanglement Spectrum](https://app.notion.com/p/43e90e851bce8199b9f2ce2d2869373b)

Results (zero free parameters):
- **D1** (`k3_bridge_d_cylinder_edge.py`, Experiment 13): open Hofstadter cylinder, Φ = 1/4 and 1/8; edge chirality ±1 = |C₀| (exact bulk–edge correspondence); IR SL(2, ℤ) S-duality of the chiral edge down to ~10⁻¹⁵.
- **D2** (`k3_bridge_d2_edge_entropy_kms.py`, Experiment 14): von Neumann entanglement entropy via Peschel: γ_free ≈ 0 (free U(1)₁), whereas for fractional U(1)₄ one would expect γ = ln 2 — an honest separation.
- **D3** (`k3_bridge_d3_li_haldane_es.py`, Experiment 15): the chiral Lee–Haldane counting 1, 1, 2, 3, 5, 7, 11 matches 100%; the number of topological sectors honestly differs (1 versus 4 for U(1)₄).


The scripts were copied unchanged from the source files on disk (these are the same scripts that appear on the Notion pages). Output paths inside the scripts still point to `/workspace/galois_k3`; the logs and PNG files stored here are the results of runs already performed. No calculations were rerun during the transfer.

## Files (in this folder)
- `bridge_d_page.md` — Notion page text

## Subfolders

- [`D1/`](D1/) — Bridge D1: Cylinder Edge Test (+D1 Analysis).
- [`D2/`](D2/) — Bridge D2: Edge Entropy vs SL(2, Z) KMS.
- [`D3/`](D3/) — Bridge D3: Lee-Haldane Entanglement Spectrum (+D3 Analysis).

Structure: each numbered sub-bridge lies in its own subfolder; each subfolder is self-contained (the required helper modules are copied locally).
