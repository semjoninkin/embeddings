# Bridge GG7 — 3D Lattice of Interacting Chiral Bobbers in {7, 3, 3} Honeycomb

**Status:** Reserved, not run yet. Only syntax (`py_compile`) and dry import have been verified. Calculations require the explicit `--run` flag after user green light.

**Russian Notion page:** [[044] Bridge GG7](https://app.notion.com/p/44090e851bce81158296dd78a4bb2eb6)

## Files

- [bridge_gg7_page.md](./bridge_gg7_page.md) — full English hypothesis page (links-not-copies, clean Unicode math, no LaTeX).
- Empirical input: [Bridge GG6 page](../GG6/bridge_gg6_page.md) and [Bridge GG6 run log](../GG6/bridge_gg6_run.txt).
- [k3_bridge_gg7_bobber_lattice_3d.py](./k3_bridge_gg7_bobber_lattice_3d.py) — autonomous, self-contained Python skeleton (stdlib + `numpy`, `scipy`, `matplotlib` only).
- [README.md](./README.md) — this overview.

## Planned Blocks (Not Executed Yet)

1. **Block 1:** Exact Lorentzian `O(3, 1)` Coxeter-reflection `{7, 3, 3}` 3D honeycomb lattice (fixing the 5-vertex BFS/edge/face defect of `Bridge GG1`).
2. **Block 2:** 3D lattice of interacting chiral bobbers (0, 1, 2, 3, 4, tetrahedral star-5, and full interior lattice) plus 1-defect `Q_BP` / 2D-projection control.
3. **Block 3:** Non-Abelian `SU(2)` hyperbolic spin-connection Hamiltonian and gauge-invariant Wilson-loop commutators (with flat `I_2` ablation control).
4. **Block 4:** Emergent KMS diagnostics across `β ∈ {0.25, 0.5, 1.0, 2.0, 4.0}` — excess entropy `ΔS_KMS(β)`, free-fermion Peschel mutual information `I_F(A : B; β)`, and modular-flow non-commutativity.
5. **Block 4b (diagnostic):** EHT-linked collective `β_2` of the multi-bobber lattice, using the completed `Bridge GG6` EHT benchmark (commit `99a971b`, [../GG6/bridge_gg6_run.txt](../GG6/bridge_gg6_run.txt)) as an unfitted external input: `γ_EHT = −72.5°` (midpoint of the `GG6` `M87*` helicity window `[−81.5°, −63.5°]`), controls `γ_hel = 0°` and alternating `±γ_EHT`, compared with the EHT `|β_2|` bands `0.04–0.07` (`M87*`) and `0.14–0.24` (`Sgr A*`) and the EHT `∠β_2` bands. Tests whether lattice interference moves the bare `|β_2| = 1` of `GG6` toward the EHT range.
6. **Block 5:** Planned 4-panel figures [bridge_gg7_bobber_lattice_3d.png](./bridge_gg7_bobber_lattice_3d.png), [bridge_gg7_rainbow.png](./bridge_gg7_rainbow.png) and [bridge_gg7_eht_beta2.png](./bridge_gg7_eht_beta2.png), plus run log [bridge_gg7_run.txt](./bridge_gg7_run.txt) (written only under `--run`).

**Numbering note:** after the cyclic renumbering, `GG6` is the EHT benchmark, `GG7` is this 3D bobber lattice, and `GG8` is the synthesis.

## Usage (Do Not Run `--run` Before Green Light)

- Default / dry check (prints plan only): `python3 k3_bridge_gg7_bobber_lattice_3d.py --dry-check`
- Full experiment (only after approval): `python3 k3_bridge_gg7_bobber_lattice_3d.py --run`
