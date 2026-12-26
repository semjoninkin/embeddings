# JXP1/ — Bridge JXP1: 2D Pillowcase T²/ℤ₂ (C₂ Orbifold, 4 TRIM Conical Points)

Pure 2D foundation of the [`Bridge JXP`](../bridge_jxp_page.md) ladder, on the verified flat bands of `J1` / `JX1` / `JXY1`. Zero fitting parameters, `B_ext = 0`.

- **Status:** Stub / Not yet run. No numerical calculation has been executed; `--run` is locked until an explicit user green light.

Dependencies: the helper modules `k3_bridge_i1_defect_configuration`, `k3_bridge_jx1_real_graphene` and `k3_bridge_jxy1_topological_insulator` are copied locally from [`../../JXY/JXY1/`](../../JXY/JXY1/), so JXP1 is self-contained. The stub does not import them during `--dry-check`.

Dry check from the repository root:

```bash
python3 bridges/J/JXP/JXP1/k3_bridge_jxp1_pillowcase.py --dry-check
```

Parent folder: [`../`](../).

## Files
- [`bridge_jxp1_page.md`](./bridge_jxp1_page.md) — experiment specification (stub)
- [`k3_bridge_jxp1_pillowcase.py`](./k3_bridge_jxp1_pillowcase.py) — stub script (`--help`, `--dry-check`, locked `--run`)
- `k3_bridge_i1_defect_configuration.py` — local helper copy
- `k3_bridge_jx1_real_graphene.py` — local helper copy
- `k3_bridge_jxy1_topological_insulator.py` — local helper copy
