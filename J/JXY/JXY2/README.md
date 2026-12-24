# Bridge JXY2 — Spin–Valley Polarization and Net Observable QAHE

- **Notion:** [[044] Bridge JXY2: [Pre-Zeta] Spin–Valley Polarization and Net Observable QAHE — Stub](https://app.notion.com/p/43f90e851bce8178acf0f33a39c8f532)
- **Status:** Experimental hypothesis. The experiment script [`k3_bridge_jxy2_spin_valley_qahe.py`](./k3_bridge_jxy2_spin_valley_qahe.py) is written and ready to run, but it has **not been executed yet**: there are no run logs or PNG diagrams so far. Only a syntax check (`py_compile`) and a dry import check were performed.

## Summary

Extends single-valley [`Bridge JXY1`](../JXY1/bridge_jxy1_page.md) (`κ = 0.75`, `θ₁ = 1.07647°`, `Δ_hBN = 15 meV`, `B_ext = 0`) to a two-valley (`K` + `K'`) 4-flavor (`spin ↑/↓ × valley K/K'`) model with screened Coulomb Hartree–Fock interaction at odd integer fillings (`ν = +3`, `ν = +1`) to test spontaneous time-reversal symmetry breaking, valley splitting, net Chern number `C_total = ±1`, net observable QAHE plateau `σ_xy = ±1 · e²/h` at `B_ext = 0`, and 4-panel 2D Rainbow diagnostics.

## Script: `k3_bridge_jxy2_spin_valley_qahe.py`

Run (when approved): `python3 J/JXY/JXY2/k3_bridge_jxy2_spin_valley_qahe.py`

The folder is stand-alone: the script imports only local copies of `k3_bridge_i1_defect_configuration.py`, `k3_bridge_jx1_real_graphene.py` and `k3_bridge_jxy1_topological_insulator.py`.

Fixed parameters (carried over from `JX1` / `JXY1`, zero fitting): `a₀ = 2.46 Å`, `ℏv_F = 5.944 eV·Å`, `w₁ = 110 meV`, `κ = 0.75`, `θ₁ = 1.07647°`, `Δ_hBN = 15 meV` (single-sided top-layer hBN), `N_shell = 6`, `B_ext = 0`.

Interaction: dual-gate screened Coulomb in hBN, `V(q) = (e² / (2 ε₀ ε_r q)) · tanh(q d_g)`, with `d_g = 40 nm` and the smooth limit `V(0) = e² d_g / (2 ε₀ ε_r)`; primary point `ε_r = 10.0`, clean scan `ε_r ∈ [4.0, 15.0]`.

Blocks:
1. **Non-interacting two-valley control (`V = 0`).** Valley `K'` is built by exact time reversal, `H_K'(k) = H_K(−k)*`. Checks `C_−(K) = −1`, `C_+(K) = +1`, `C_−(K') = +1`, `C_+(K') = −1`, so at equal valley occupation `C_total = 0` and net `σ_xy = 0` (Valley Hall Insulator).
2. **Self-consistent Hartree–Fock** in the 8 isolated flat bands (`2 valleys × 2 spins × 2 flat bands`) at `ν = +3` (7 of 8 states filled per moiré cell) and `ν = +1` (5 of 8 filled), on a 6×6 Monkhorst–Pack mesh with exact plane-wave form factors including reciprocal-lattice terms. Hartree and Fock are measured relative to the reference `P₀ = (1/2) I` (charge neutrality). Solutions are converged from a valley-symmetric, time-reversal-preserving start and from a polarized start with a `10⁻⁴ meV` valley seed removed after iteration 1 (linear / DIIS mixing). Reports `ΔE_HF = E_pol − E_sym` per moiré cell as the honest test of spontaneous `T` breaking.
3. **Net observable QAHE at `B_ext = 0`.** From the converged HF quasiparticles: `E_gap^HF`, valley exchange splitting, spin–valley polarization `P_v`, intervalley-coherence weight, orbital-moment indicator, FHS Chern numbers of the HF bands (valley-resolved embedding) and `C_total`, Kubo `σ_xy(E_F)` in units of `e²/h`, an `ε_r` scan and an `(ε_r, Δ_hBN)` phase map.
4. **Figures:** `bridge_jxy2_spin_valley_qahe.png` (energy comparison, HF bands at `ν = +3`, Kubo `σ_xy(E_F)` vs the `V = 0` control, convergence and `ν = +3` vs `ν = +1` summary) and `bridge_jxy2_rainbow.png` (net Berry curvature `Ω_total(k)`, valley polarization `P_v(k)`, `(ε_r, Δ_hBN)` phase map, `σ_xy(E_F, ε_r)` plateau fan). The script also writes the log `bridge_jxy2_run.txt`. All outputs go next to the script.

## Files

- `bridge_jxy2_page.md` — full exported text of the Bridge JXY2 page from Notion.
- `k3_bridge_jxy2_spin_valley_qahe.py` — experiment script (written, not executed yet).
- `k3_bridge_i1_defect_configuration.py`, `k3_bridge_jx1_real_graphene.py`, `k3_bridge_jxy1_topological_insulator.py` — local helper copies from `JXY1` (stand-alone folder).
