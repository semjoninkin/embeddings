# jxp_e4_v0.0.1_s0.0.1/ — Bridge jxp_e4 (v0.0.1, s0.0.1): Phase-Space Kummer Orbifold (T²_real × T²_BZ) / ℤ₂ (16 Conical Nodes)

Fourth step of the [`Bridge JXP`](../bridge_jxp_page.md) ladder, testing the 4D phase-space Kummer orbifold `(T²_real × T²_BZ) / ℤ₂` on the `J1` / `JX1` / `JXY1` flat-band Bloch states. Zero fitting parameters, `B_ext = 0`.

- **Status:** Stub / Not yet run. No numerical calculation has been executed; `--run` is locked until an explicit user green light.

Dependencies: the helper modules `k3_bridge_i1_defect_configuration`, `k3_bridge_jx1_real_graphene`, and `k3_bridge_jxy1_topological_insulator` are copied locally from [`../../JXY/JXY1/`](../../JXY/JXY1/), so `jxp_e4 (v0.0.1, s0.0.1)` is self-contained. The stub does not import them during `--dry-check`.

Dry check from the repository root:

```bash
python3 bridges/J/JXP/jxp_e4_v0.0.1_s0.0.1/k3_bridge_jxp4_phase_space_kummer.py --dry-check
```

Parent folder: [`../`](../).

## Files
- [`bridge_jxp4_page.md`](./bridge_jxp4_page.md) — experiment specification (stub)
- [`k3_bridge_jxp4_phase_space_kummer.py`](./k3_bridge_jxp4_phase_space_kummer.py) — stub script (`--help`, `--dry-check`, locked `--run`)
- `k3_bridge_i1_defect_configuration.py` — local helper copy
- `k3_bridge_jx1_real_graphene.py` — local helper copy
- `k3_bridge_jxy1_topological_insulator.py` — local helper copy
