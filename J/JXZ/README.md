# JXZ/ — Bridge JXZ [Failed]: Coupling Realistic Magic-Angle Graphene (JX1) with the Riemann Zeta Function

Notion:
- [\[044\] Bridge JXZ \[Failed\] (hypothesis)](https://app.notion.com/p/43f90e851bce81fba360e08f539d1e39)
- [\[044\] Bridge JXZ1 \[Failed\]: Spectral Zeta Function, Connes–Marcolli KMS Measure, and Riemann-Zero Tests](https://app.notion.com/p/43f90e851bce81c8aa41d57c71283534)

**Status: [Failed]** — the connection of realistic magic-angle graphene (JX1) with the zeros of the Riemann zeta function is not confirmed.

Results of JXZ1 (`k3_bridge_jxz1_zeta_graphene.py`, B_ext = 0, zero free parameters, 66.58 s):
- spectral zeta function ζ_BM(s, θ) — computed with high accuracy (YES);
- link to the Connes–Marcolli KMS measure Z_CM(β) = ζ(β)·ζ(β − 1) — YES;
- level-spacing statistics ⟨r⟩ versus GUE/Riemann 0.5996 — NO (honest null result);
- critical line s = 1/2 + i·t: correlation of D_BM with |ζ| = −0.1239 (all bands) and −0.1902 (flat bands) — NO (honest null result).

Dependencies: JXZ1 imports `k3_bridge_i1_defect_configuration` and `k3_bridge_jx1_real_graphene`; both lie locally in `JXZ1/` (the JX1 copy is the same verified version as in `../JX/JX1/`). Only the `sys.path` line in the JXZ1 script was changed.

The scripts were copied unchanged from the source files on disk (these are the same scripts that appear on the Notion pages). Output paths inside the scripts still point to `/workspace/galois_k3`; the logs and PNG files stored here are the results of runs already performed. No calculations were rerun during the transfer.

## Files (in this folder)
- `bridge_jxz_page.md` — Notion page text

## Subfolders

- [`JXZ1/`](JXZ1/) — Bridge JXZ1 [Failed] (+JXZ1 Analysis): Spectral Zeta Function, Connes–Marcolli KMS Measure, and Riemann-Zero Tests.

Structure: each numbered sub-bridge lies in its own subfolder; each subfolder is self-contained (the required helper modules are copied locally).
