# [044] Bridge JXY2: [Pre-Zeta] Spin–Valley Polarization and Net Observable QAHE — Stub

Status: stub / reserved, not run (postponed for later — we move on to the branch linking to the Riemann zeta function).<br>Format: clean Unicode, no LaTeX.<br>Backlinks: [[044] Bridge JXY: [Pre-Zeta] From Magic-Angle Graphene to Topological Insulators and QAHE — Hypothesis](../bridge_jxy_page.md) · [[044] Bridge JXY1: [Pre-Zeta] Topological Insulator and Integer QAHE in Realistic TBG (B_ext = 0)](../JXY1/bridge_jxy1_page.md) · [[044] Bridge JX1: Realistic Twisted Bilayer Graphene — Comparison with Pablo Jarillo-Herrero (2018)](../../JX/JX1/bridge_jx1_page.md)

---

## 1. Purpose of the <code>Bridge JXY2</code> stub

In <code>Bridge JXY1</code> it was shown that in a single valley <code>K</code> of realistic twisted graphene (<code>κ = 0.75</code>, <code>θ₁ = 1.07647°</code>, <code>B_ext = 0</code>) the sublattice mass <code>Δ_hBN · σ_z</code> opens a clean topological gap (<code>E_gap = 4.2976 meV</code> at <code>Δ_hBN = 15 meV</code>), yields exact Chern numbers <code>C_− = −1</code>, <code>C_+ = +1</code>, and a quantized plateau <code>σ_xy = −1 · (e² / h)</code>.

However, if time-reversal symmetry <code>T</code> is preserved and both valleys <code>K</code> and <code>K'</code> are equally filled, the opposite Chern numbers <code>C(K) = −C(K')</code> cancel each other (<code>C_total = 0</code>), giving a Valley Hall Insulator rather than a net quantum anomalous Hall effect (QAHE).

The goal of the future experiment <code>Bridge JXY2</code> is to test the mechanism of spontaneous spin-valley polarization (flat-band ferromagnetism / Stoner–Hartree–Fock instability) at odd integer filling <code>ν = +3</code> or <code>ν = +1</code>, which lifts the degeneracy between <code>K</code> and <code>K'</code> and turns the single-valley Chern insulator of <code>Bridge JXY1</code> into an observable net integer QAHE (<code>σ_xy = ±1 · e² / h</code> at <code>B_ext = 0</code>), as in the experiments of Sharpe et al. (Science 2019) and Serlin et al. (Science 2020).

---

## 2. Plan of the future check (before launch)

1. A two-valley (<code>K</code> + <code>K'</code>) 4-flavor model (<code>spin ↑/↓ × valley K/K'</code>) based on the isolated flat bands of <code>Bridge JXY1</code> (<code>C = ±1</code>, <code>B_ext = 0</code>).
2. Adding a screened Coulomb interaction (Hartree–Fock in the flat-band basis at <code>ν = +3</code> and <code>ν = +1</code>) without fitting.
3. Checking spontaneous breaking of time-reversal symmetry <code>T</code>: splitting of the valleys <code>K</code> and <code>K'</code>, a nonzero orbital magnetic moment, and a total Chern number <code>C_total = ±1</code>.
4. Checking the robustness of the net plateau <code>σ_xy(E_F) = ±1 · (e² / h)</code> at <code>B_ext = 0</code> and adding a 4-panel 2D rainbow.

---

## 3. Status

- Status: stub / reserved, not run. No scripts have been created yet.
- Update: the experiment script [`k3_bridge_jxy2_spin_valley_qahe.py`](./k3_bridge_jxy2_spin_valley_qahe.py) is written and awaiting execution (calculations not run yet; no run logs or PNG diagrams yet).

---

## 4. Results (run completed, B_ext = 0, zero parameter fitting)

Script: [`k3_bridge_jxy2_spin_valley_qahe.py`](./k3_bridge_jxy2_spin_valley_qahe.py) · Run log: [`bridge_jxy2_run.txt`](./bridge_jxy2_run.txt) · Summary: [`README.md`](./README.md)

After the first run two code issues were fixed without changing any physics parameter: spin-flip form factors (the two spins of a valley share identical plane-wave states, so the plane-wave overlap alone gave spurious `⟨↑| e^{iGr} |↓⟩` elements) were masked to the same spin, and the Chern number is now computed per spin–valley flavor with non-abelian FHS and reported only for uniform-filling insulators. `LINEAR_MIX = 0.3` was set for convergence, and a third candidate, the spin–valley-polarized state `svp`, was added next to `sym` and the valley-seeded `pol`.

**Block 1 (`V = 0` control):** `C_−(K) = −1`, `C_+(K) = +1`, `C_−(K') = +1`, `C_+(K') = −1`; sum over both valleys = 0.

**Blocks 2–3 (`ε_r = 10`, `Δ_hBN = 15 meV`):**

- `ν = +3`: `E_sym = +11.913426`, `E_pol = +6.516183`, `E_svp = +2.723686` meV/cell; `E_svp − E_sym = −9.189741` meV/cell. The lowest state is not a uniform-filling insulator (occupied states per `k`: 6..8; uniform-filling gap `−19.475 meV`), so `C_total` is not defined and no QAHE plateau is found.
- `ν = +1`: `E_sym = −30.840469`, `E_pol = −31.203343`, `E_svp = −40.601583` meV/cell; `E_svp − E_sym = −9.761114` meV/cell. The `svp` state is a gapped insulator (gap `19.098 meV`, 5 occupied states at every `k`) with `C_total = +1.000` and Kubo plateau `σ_xy = +1.000 e²/h`; `P_v = +0.200`, `P_s = −0.200`.
- `ε_r` scan 4…15: at `ν = +1`, `C_total = +1` and a gap of 35.207 → 13.144 meV for all `ε_r`. `(ε_r, Δ_hBN)` map at `ν = +3`: 0 of 30 points gapped.

![Bridge JXY2 main figure](./bridge_jxy2_spin_valley_qahe.png)

![Bridge JXY2 2D rainbow](./bridge_jxy2_rainbow.png)
