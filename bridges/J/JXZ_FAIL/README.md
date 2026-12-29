# JXZ_FAIL/ — Bridge JXZ [Failed]: Coupling Realistic Magic-Angle Graphene (JX1) with the Riemann Zeta Function

Bridge pages:
- [Bridge JXZ \[Failed\] (hypothesis)](bridge_jxz_page.md)
- [Bridge JXZ1 \[Failed\]: Spectral Zeta Function, Connes–Marcolli KMS Measure, and Riemann-Zero Tests](JXZ1_FAIL/bridge_jxz1_page.md)

**Status: [Failed]** — the connection of realistic magic-angle graphene (JX1) with the zeros of the Riemann zeta function is not confirmed.

Results of JXZ1 (`k3_bridge_jxz1_zeta_graphene.py`, B_ext = 0, zero free parameters, 66.58 s):
- spectral zeta function ζ_BM(s, θ) — computed with high accuracy (YES);
- link to the Connes–Marcolli KMS measure Z_CM(β) = ζ(β)·ζ(β − 1) — YES;
- level-spacing statistics ⟨r⟩ versus GUE/Riemann 0.5996 — NO (honest null result);
- critical line s = 1/2 + i·t: correlation of D_BM with |ζ| = −0.1239 (all bands) and −0.1902 (flat bands) — NO (honest null result).

Dependencies: JXZ1 imports `k3_bridge_i1_defect_configuration` and `k3_bridge_jx1_real_graphene`; both lie locally in `JXZ1_FAIL/` (the JX1 copy is the same verified version as in `../JX/JX1/`). Only the `sys.path` line in the JXZ1 script was changed.

The scripts were copied unchanged from the source files on disk (these are the same scripts that appear on the corresponding bridge pages). Output paths inside the scripts are resolved relative to the folder of the script itself, so logs and figures are written next to the script; the logs and PNG files stored here are the results of runs already performed. No calculations were rerun during the transfer.

## Files (in this folder)
- `bridge_jxz_page.md` — page text

## Subfolders

- [`JXZ1_FAIL/`](JXZ1_FAIL/) — Bridge JXZ1 [Failed] (+JXZ1 Analysis): Spectral Zeta Function, Connes–Marcolli KMS Measure, and Riemann-Zero Tests.

Structure: each numbered sub-bridge lies in its own subfolder; each subfolder is self-contained (the required helper modules are copied locally).
