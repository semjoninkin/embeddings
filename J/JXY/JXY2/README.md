# Bridge JXY2 — Spin–Valley Polarization and Net Observable QAHE

- **Notion:** [[044] Bridge JXY2: [Pre-Zeta] Spin–Valley Polarization and Net Observable QAHE — Stub](https://app.notion.com/p/43f90e851bce8178acf0f33a39c8f532)
- **Status:** Executed. Run log: [`bridge_jxy2_run.txt`](./bridge_jxy2_run.txt). Figures: [`bridge_jxy2_spin_valley_qahe.png`](./bridge_jxy2_spin_valley_qahe.png), [`bridge_jxy2_rainbow.png`](./bridge_jxy2_rainbow.png).

## Summary

Extends single-valley [`Bridge JXY1`](../JXY1/bridge_jxy1_page.md) (`κ = 0.75`, `θ₁ = 1.07647°`, `Δ_hBN = 15 meV`, `B_ext = 0`) to a two-valley (`K` + `K'`) 4-flavor (`spin ↑/↓ × valley K/K'`) model with screened Coulomb Hartree–Fock at odd integer fillings (`ν = +3`, `ν = +1`), to test spontaneous time-reversal breaking and a net observable QAHE (`C_total = ±1`, `σ_xy = ±1 · e²/h`) at `B_ext = 0`.

Fixed parameters (from `JX1` / `JXY1`, zero fitting): `a₀ = 2.46 Å`, `ℏv_F = 5.944 eV·Å`, `w₁ = 110 meV`, `κ = 0.75`, `θ₁ = 1.07647°`, `Δ_hBN = 15 meV` (single-sided top-layer hBN), `N_shell = 6`, `B_ext = 0`. Interaction: dual-gate screened Coulomb, `V(q) = (e² / (2 ε₀ ε_r q)) · tanh(q d_g)`, `d_g = 40 nm`; primary `ε_r = 10`, scan `ε_r ∈ [4, 15]`. HF mesh 6×6.

## Corrections made after the first run (no physics parameter changed)

1. **Spin-conserving form factors.** The two spins of one valley carry identical plane-wave Bloch states, so the plane-wave overlap alone produced spurious spin-flip matrix elements `⟨↑| e^{iGr} |↓⟩ = O(1)`. The Coulomb density is spin-diagonal, so form factors are now masked to the same valley **and** the same spin.
2. **Convergence.** `LINEAR_MIX = 0.3` (with `0.5` the constrained symmetric `ν = +3` iteration oscillated and did not converge); `MAX_ITER = 400`.
3. **Third candidate state `svp`.** Besides the constrained symmetric state (`sym`) and the tiny valley-seeded unrestricted state (`pol`), the script converges unrestricted HF from spin–valley-polarized projected Slater determinants (all distinct flavor-occupation patterns) and keeps the lowest-energy converged one.
4. **Topology.** Chern numbers are computed per spin–valley flavor with non-abelian FHS on the occupied flavor bands, using one spin copy of the plane-wave states. A Chern number and a Kubo plateau are reported only when the state is a uniform-filling insulator (same number of occupied states at every `k`, positive gap between the `n`-th and `(n+1)`-th sorted bands); otherwise the state is reported as not gapped (`C_total = nan`) and the Kubo curve is shown without a plateau claim.

## Results (ε_r = 10, Δ_hBN = 15 meV, B_ext = 0)

**Block 1, `V = 0` control:** `C_−(K) = −1`, `C_+(K) = +1`, `C_−(K') = +1`, `C_+(K') = −1`; time-reversal spectrum check `0.0`; lower-band Chern sum over both valleys (×2 spins) `= 0`. The `V = 0` Kubo curve is not identically zero (`max |σ_xy| = 0.540 e²/h`) because the lower and upper flat bands overlap in energy.

| Filling | State | E_HF (meV/cell) | ΔE vs sym | Uniform-filling gap (meV) | Occupied per k | C_total | Plateau σ_xy (e²/h) | P_v | P_s |
|---|---|---|---|---|---|---|---|---|---|
| ν = +3 | sym | +11.913426 | — | −18.545 | 4..8 | n/a (not gapped) | n/a | 0.000 | 0.000 |
| ν = +3 | pol | +6.516183 | −5.397244 | −35.232 | 6..8 | n/a (not gapped) | n/a | +0.143 | 0.000 |
| ν = +3 | svp | +2.723686 | −9.189741 | −19.475 | 6..8 | n/a (not gapped) | n/a | +0.143 | +0.135 |
| ν = +1 | sym | −30.840469 | — | −18.449 | 4..8 | n/a (not gapped) | n/a | 0.000 | 0.000 |
| ν = +1 | pol | −31.203343 | −0.362874 | −18.610 | 4..8 | n/a (not gapped) | n/a | −0.022 | 0.000 |
| ν = +1 | svp | −40.601583 | −9.761114 | +19.098 | 5..5 | **+1.000** | **+1.000** | +0.200 | −0.200 |

- **ν = +3:** the lowest state found is the spin–valley-polarized `svp` state, 9.19 meV/cell below the symmetric state, but it is **not** a uniform-filling insulator (occupied states per `k` range from 6 to 8; uniform-filling gap −19.475 meV). No net Chern number or QAHE plateau is established at `ν = +3` on this mesh.
- **ν = +1:** the lowest state is the spin–valley-polarized insulator with flavor occupations `(K↑, K↓, K'↑, K'↓) = (1, 2, 1, 1)`, gap `19.098 meV`, flavor Chern numbers `(−1, 0, +1, +1)`, **`C_total = +1`**, Kubo plateau **`σ_xy = +1.000 e²/h`**. It lies 9.76 meV/cell below the symmetric state.
- **ε_r scan (4…15, Δ_hBN = 15 meV):** at `ν = +1` the lowest state is `svp`, gapped with `C_total = +1` at every `ε_r`; gap decreases from 35.207 meV (`ε_r = 4`) to 13.144 meV (`ε_r = 15`). At `ν = +3` the lowest state is `svp` but not gapped at any `ε_r`.
- **`(ε_r, Δ_hBN)` phase map, `ν = +3`:** all 30 points (`ε_r` = 4, 6, 8, 10, 12, 15 × `Δ_hBN` = 5, 10, 15, 20, 25 meV) are not uniform-filling insulators (gapped fraction 0/30).

Caveat: HF is restricted to the 8 flat bands on a 6×6 mesh; the `ν = +3` conclusion is "no gapped state among the converged candidates", not a proof that none exists.

## Figures

![Bridge JXY2 main figure](./bridge_jxy2_spin_valley_qahe.png)

![Bridge JXY2 2D rainbow](./bridge_jxy2_rainbow.png)

## Files

- [`k3_bridge_jxy2_spin_valley_qahe.py`](./k3_bridge_jxy2_spin_valley_qahe.py) — experiment script.
- [`bridge_jxy2_run.txt`](./bridge_jxy2_run.txt) — run log.
- [`bridge_jxy2_page.md`](./bridge_jxy2_page.md) — exported text of the Bridge JXY2 page.
- `k3_bridge_i1_defect_configuration.py`, `k3_bridge_jx1_real_graphene.py`, `k3_bridge_jxy1_topological_insulator.py` — local helper copies (stand-alone folder).
