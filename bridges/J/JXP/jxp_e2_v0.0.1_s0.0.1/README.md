# jxp_e2_v0.0.1_s0.0.1/ — Bridge jxp_e2 (v0.0.1, s0.0.1): Kummer Surface T⁴/ℤ₂ (16 Conical Nodes) and the JXY2 ν = +3 vs ν = +1 Gap Asymmetry

Second step of the [`Bridge JXP`](../bridge_jxp_page.md) ladder, on the `JXY1` / `JXY2` states. Zero fitting parameters, `B_ext = 0`.

- **Status:** Stub / Not yet run. No numerical calculation has been executed; `--run` is locked until an explicit user green light.

Dependencies: the helper modules `k3_bridge_i1_defect_configuration`, `k3_bridge_jx1_real_graphene`, `k3_bridge_jxy1_topological_insulator` and `k3_bridge_jxy2_spin_valley_qahe` are copied locally from [`../../JXY/JXY2/`](../../JXY/JXY2/), so jxp_e2 (v0.0.1, s0.0.1) is self-contained. The stub does not import them during `--dry-check`.

Dry check from the repository root:

```bash
python3 bridges/J/JXP/jxp_e2_v0.0.1_s0.0.1/k3_bridge_jxp2_kummer.py --dry-check
```

Parent folder: [`../`](../).

## Files
- [`bridge_jxp2_page.md`](./bridge_jxp2_page.md) — experiment specification (stub)
- [`k3_bridge_jxp2_kummer.py`](./k3_bridge_jxp2_kummer.py) — stub script (`--help`, `--dry-check`, locked `--run`)
- `k3_bridge_i1_defect_configuration.py` — local helper copy
- `k3_bridge_jx1_real_graphene.py` — local helper copy
- `k3_bridge_jxy1_topological_insulator.py` — local helper copy
- `k3_bridge_jxy2_spin_valley_qahe.py` — local helper copy
