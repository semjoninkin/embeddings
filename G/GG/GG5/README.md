# Bridge GG5 — 3D Lattice of Interacting Chiral Bobbers in {7, 3, 3} Honeycomb

**Status:** Reserved, not run yet. Only syntax (`py_compile`) and dry import have been verified. Calculations require the explicit `--run` flag after user green light.

**Russian Notion page:** [[044] Bridge GG5](https://app.notion.com/p/44090e851bce81158296dd78a4bb2eb6)

## Files

- [bridge_gg5_page.md](./bridge_gg5_page.md) — full English hypothesis page (links-not-copies, clean Unicode math, no LaTeX).
- [k3_bridge_gg5_bobber_lattice_3d.py](./k3_bridge_gg5_bobber_lattice_3d.py) — autonomous, self-contained Python skeleton (stdlib + `numpy`, `scipy`, `matplotlib` only).
- [README.md](./README.md) — this overview.

## Planned Blocks (Not Executed Yet)

1. **Block 1:** Exact Lorentzian `O(3, 1)` Coxeter-reflection `{7, 3, 3}` 3D honeycomb lattice (fixing the 5-vertex BFS/edge/face defect of `Bridge GG1`).
2. **Block 2:** 3D lattice of interacting chiral bobbers (0, 1, 2, 3, 4, tetrahedral star-5, and full interior lattice) plus 1-defect `Q_BP` / 2D-projection control.
3. **Block 3:** Non-Abelian `SU(2)` hyperbolic spin-connection Hamiltonian and gauge-invariant Wilson-loop commutators (with flat `I_2` ablation control).
4. **Block 4:** Emergent KMS diagnostics across `β ∈ {0.25, 0.5, 1.0, 2.0, 4.0}` — excess entropy `ΔS_KMS(β)`, free-fermion Peschel mutual information `I_F(A : B; β)`, and modular-flow non-commutativity.
5. **Block 5:** Planned 4-panel figures `bridge_gg5_bobber_lattice_3d.png` and `bridge_gg5_rainbow.png`, plus run log `bridge_gg5_run.txt`.

## Usage (Do Not Run `--run` Before Green Light)

- Default / dry check (prints plan only): `python3 k3_bridge_gg5_bobber_lattice_3d.py --dry-check`
- Full experiment (only after approval): `python3 k3_bridge_gg5_bobber_lattice_3d.py --run`
