**Status:** completed and verified (`B_ext = 0`, zero free parameters / zero fitting).
**Format:** clean Unicode, no LaTeX.
**Related pages:** [Bridge JXY: From Magic-Angle Graphene to Topological Insulators and Quantum Anomalous Hall Effect — Hypothesis](../bridge_jxy_page.md) · [Bridge JX1: Realistic Twisted Bilayer Graphene — Comparison with Pablo Jarillo-Herrero (2018)](../../JX/JX1/bridge_jx1_page.md) · [Bridge JX: Magic Angles in Real 2D Graphene — Hypothesis](../../JX/bridge_jx_page.md) · [Bridge J1: Magic Angle — Emergent α_n Sequence from Zero-Band Collapse](../../J1/bridge_j1_page.md) · [Bridge I4 Analysis: Emergent Zeroth Landau Level vs Missing Higher Ladder at B_ext = 0](../../../I/I4/bridge_i4_analysis_page.md) · [Bridge G3](../../../G/G3/bridge_g3_page.md)

---

## 1. Final verdict (honest, without parameter fitting)

The `Bridge JXY` hypothesis is **numerically confirmed** on our full realistic model of twisted bilayer graphene from `Bridge JX1` (`a₀ = 2.46 Å`, `ℏv_F = 5.944 eV·Å`, `w₁ = 110 meV`, `κ = w₀ / w₁ = 0.75`, `θ₁ = 1.07647°`, **`B_ext = 0`**):

1. **Opening of a topological gap (`Δ_hBN · σ_z`):** breaking of the sublattice symmetry `C_2z` (and thereby `C_2T`) by the hBN substrate opens a clean global (indirect = direct) gap between the lower `E_−(k)` and upper `E_+(k)` flat bands at `B_ext = 0`:
   - **Realistic one-sided hBN substrate** (`Δ_hBN · σ_z ⊗ P_top`, alignment with the top graphene layer, benchmark `Δ_hBN = 15 meV`, `N_shell = 6`, `24×24 BZ` grid):
     - `E_gap = 4.2976 meV` (gap interval `[−2.149, +2.149] meV`), gap to remote bands `Δ₀ = 28.4416 meV`, flat-band widths `W_− = W_+ = 3.6152 meV`;
     - shell convergence: `|E_gap(N=6) − E_gap(N=5)| = 0.00000 meV` (full convergence `< 10⁻⁵ meV`).
   - **Symmetric hBN mass on both layers** (`Δ_hBN · σ_z ⊗ I_layer`, `Δ_hBN = 15 meV`, `N_shell = 6`, `24×24 BZ`):
     - `E_gap = 10.2771 meV`, `Δ₀ = 22.8407 meV`.
2. **Exact Chern insulator (`C = ∓1`) and quantized integer-QAHE plateau (`B_ext = 0`):**
   - The gauge-invariant Fukui–Hatsugai–Suzuki (FHS) method on a `24×24 BZ` grid gives **`C_− = −1.000000`**, **`C_+ = +1.000000`** (sum `C_− + C_+ = −2.22 × 10⁻¹⁶`, mean sublattice polarizations `⟨σ_z⟩_− = −0.3905`, `⟨σ_z⟩_+ = +0.3905`).
   - A direct calculation of the anomalous Hall conductivity by the Kubo formula `σ_xy(E_F)` gives an **absolutely flat quantized plateau `σ_xy = −1.000000 · (e² / h)`** over the entire width of the topological gap at `B_ext = 0` (maximum deviation from the exact integer: `1.83 × 10⁻¹³` for one-sided hBN and `1.81 × 10⁻¹³` for symmetric hBN).
3. **Bulk–boundary correspondence (Wannier charge center flow / Wilson loop):**
   - On a `36×36` grid along `k_y ∈ [0, 2π)`, the Wannier charge center `x̄(k_y) / a_m` of the isolated lower flat band winds by exactly **`W_WCC(E_−) = +1.000000`**, that of the upper flat band by **`W_WCC(E_+) = −1.000000`**, and the combined two-band Wilson loop gives **`W_WCC(E_− + E_+) = +0.000000`**.
   - This strictly proves the topological obstruction (Wannier obstruction) and guarantees **exactly `|C| = 1` chiral edge mode** crossing the topological gap at any open boundary of the sample at `B_ext = 0`.
4. **Phase diagram `(κ, Δ_hBN)`:** of the `132` grid cells with `Δ_hBN > 0` (`κ ∈ [0.00, 1.00]`, `Δ_hBN ∈ [2.5, 30] meV`), exactly **`120 / 132`** are in the Chern-insulator phase (`E_gap > 0`, `|C| = 1`, maximum gap `27.719 meV` in the chiral limit `κ = 0`).

### Honest physical caveat: a single valley `K` vs the valley Hall effect and experiment

- In a **single valley `K`**, breaking of the `C_2T` symmetry by the mass `Δ_hBN · σ_z` gives isolated Chern bands `C_− = −1, C_+ = +1` and a quantized contribution `σ_xy = −1 · (e² / h)` at `B_ext = 0`.
- If time-reversal symmetry `T` is preserved in the system and **both valleys `K` and `K'` are equally populated**, the valley contributions cancel each other: `C(K) + C(K') = (−1) + (+1) = 0`. In this case a **valley Hall insulator (Valley Hall Insulator)** is realized, with zero net `σ_xy` but nonzero valley Hall conductivity.
- To pass from the valley insulator to an **observable net integer QAHE (`σ_xy = ±1 · e² / h` at `B_ext = 0`)**, spontaneous spin-valley polarization at odd integer filling is required (for example, `ν = +3` or `ν = +1`), when one valley remains uncompensated — precisely this mechanism is realized experimentally in TBG/hBN in the works of **Sharpe et al., *Science* 365, 605 (2019)** (orbital ferromagnetism at `ν = +3`) and **Serlin et al., *Science* 367, 900 (2020)** (exact quantization `R_xy = h / e²` at `B_ext = 0`, `ν = +3`).
- At `Δ_hBN = 0` the flat bands touch at the Dirac points (`E_gap = 0`), so the Chern number of an individual energy band `E_−` or `E_+` is undefined (in `Bridge JX1` at `Δ_hBN = 0` the sublattice basis `σ_z` was applied). For any `Δ_hBN > 0`, the energy eigenstates themselves become isolated with exact `C = ∓1`.

---

## 2. Tables of verified results (`κ = 0.75`, `θ₁ = 1.07647°`, `B_ext = 0`)

### Block 1A: One-sided hBN substrate (`Δ_hBN · σ_z ⊗ P_top`, `N_shell = 5`, `18×18 BZ`)

| Δ_hBN [meV] | E_gap_direct [meV] | E_gap_global [meV] | Δ₀ [meV] | W_− [meV] | W_+ [meV] | C_− | C_+ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0.0 | 0.000 | 0.000 | 33.538 | 0.293 | 0.293 | n/a (Dirac touching) | n/a (Dirac touching) |
| 2.0 | 0.574 | 0.574 | 33.018 | 0.535 | 0.535 | −1.0000 | +1.0000 |
| 5.0 | 1.435 | 1.435 | 31.949 | 1.224 | 1.224 | −1.0000 | +1.0000 |
| 10.0 | 2.868 | 2.868 | 30.223 | 2.416 | 2.416 | −1.0000 | +1.0000 |
| **15.0** | **4.298** | **4.298** | **28.608** | **3.615** | **3.615** | **−1.0000** | **+1.0000** |
| 20.0 | 5.722 | 5.722 | 27.107 | 4.818 | 4.818 | −1.0000 | +1.0000 |
| 25.0 | 7.140 | 7.140 | 25.714 | 6.022 | 6.022 | −1.0000 | +1.0000 |
| 30.0 | 8.549 | 8.549 | 24.194 | 7.228 | 7.228 | −1.0000 | +1.0000 |

### Block 1B: Symmetric hBN mass (`Δ_hBN · σ_z ⊗ I_layer`, `N_shell = 5`, `18×18 BZ`)

| Δ_hBN [meV] | E_gap_direct [meV] | E_gap_global [meV] | Δ₀ [meV] | W_− [meV] | W_+ [meV] | C_− | C_+ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0.0 | 0.000 | 0.000 | 33.538 | 0.293 | 0.293 | n/a | n/a |
| 2.0 | 1.392 | 1.392 | 32.281 | 0.869 | 0.869 | — | — |
| 5.0 | 3.451 | 3.451 | 30.075 | 2.128 | 2.128 | −1.0000 | +1.0000 |
| 10.0 | 6.841 | 6.841 | 26.534 | 4.270 | 4.270 | −1.0000 | +1.0000 |
| **15.0** | **10.277** | **10.277** | **22.962** | **6.394** | **6.394** | **−1.0000** | **+1.0000** |
| 20.0 | 13.759 | 13.759 | 19.211 | 8.497 | 8.497 | −1.0000 | +1.0000 |
| 25.0 | 17.298 | 17.298 | 15.704 | 10.573 | 10.573 | — | — |
| 30.0 | 20.904 | 20.904 | 12.422 | 12.618 | 12.618 | −1.0000 | +1.0000 |

### Blocks 2–3: High-precision benchmark (`Δ_hBN = 15.0 meV`, `24×24 BZ`), convergence `N_shell = 5 vs 6`, and Wilson loop (`36×36`)

| Configuration | E_gap [meV] | Δ₀ [meV] | C_− / C_+ | Kubo plateau σ_xy [e²/h] | Dev. from integer | Wilson loop winding W_WCC |
| --- | --- | --- | --- | --- | --- | --- |
| Top-layer hBN (`N_shell = 5`) | 4.2976 | 28.4416 | −1.000000 / +1.000000 | −1.000000 | — | `W(E_−) = +1.000000`, `W(E_+) = −1.000000`, sum `0.000000` |
| **Top-layer hBN (`N_shell = 6`)** | **4.2976** | **28.4416** | **−1.000000 / +1.000000** | **−1.000000** | **1.83 × 10⁻¹³** | `|C| = 1` chiral edge mode |
| **Symmetric hBN (`N_shell = 6`)** | **10.2771** | **22.8407** | **−1.000000 / +1.000000** | **−1.000000** | **1.81 × 10⁻¹³** | `|C| = 1` chiral edge mode |

---

## 3. Plots and 2D rainbow diagnostics (`B_ext = 0`)

### Figure 1: 4-panel diagnostics of the topological insulator and QAHE

![](./bridge_jxy1_topological_insulator.png)

*Caption to Figure 1 (`bridge_jxy1_topological_insulator.png`):*
1. **Panel 1:** band structure `E(k)` along `Γ_m → K_m → M_m → Γ_m` at `κ = 0.75, θ₁ = 1.076°`: dashed line — `Δ_hBN = 0` (Dirac touching), solid lines — `Δ_hBN = 15 meV` (opened topological gap `E_gap = 4.30 meV`, `C_− = −1`, `C_+ = +1`).
2. **Panel 2:** direct quantized integer-QAHE plateau `σ_xy(E_F) = −1.0000 · (e² / h)` at `B_ext = 0` (`24×24 BZ` grid) for one-sided and symmetric hBN.
3. **Panel 3:** bulk–boundary correspondence — the flow of Wannier charge centers `x̄(k_y) / a_m` from the Wilson loop along `k_y ∈ [0, 2π)` with winding `+1.0000` (lower band), `−1.0000` (upper band), and `0.0000` (sum of the two bands), proving the existence of exactly `1` chiral edge mode.
4. **Panel 4:** growth of the global and direct topological gap `E_gap(Δ_hBN)` and the behavior of the remote gap `Δ₀(Δ_hBN)` for `Δ_hBN ∈ [0, 30] meV`.

### Figure 2: 4-panel 2D rainbow diagnostics (vortex, Berry curvature, phase map, QAHE fan)

![](./bridge_jxy1_rainbow.png)

*Caption to Figure 2 (`bridge_jxy1_rainbow.png`):*
1. **Panel 1:** 2D HSV rainbow of the phase `arg(ψ_B(r))` in real moiré space (`2 × 2` cells) for the isolated Chern band `C_− = −1` at `κ = 0.75, Δ_hBN = 15 meV` — clear AB vortices with winding `w_AB = +1.00`.
2. **Panel 2:** 2D rainbow (`turbo`) of the Berry curvature `Ω_−(k)` over the Brillouin zone (`24×24 BZ`, `C_− = −1.0000`, `B_ext = 0`).
3. **Panel 3:** 2D rainbow phase diagram of the global topological gap `E_gap(κ, Δ_hBN)` in the `(κ = w₀ / w₁, Δ_hBN)` plane, with the boundary `E_gap = 0` and a marker of our realistic benchmark (`κ = 0.75, Δ_hBN = 15 meV`).
4. **Panel 4:** 2D map of `σ_xy(E_F, Δ_hBN)` in units of `e² / h` at `κ = 0.75, B_ext = 0`, clearly showing the linear opening of the quantized QAHE plateau (`−1 · e² / h`) within the gap boundaries `E_−^max, E_+^min`.

---

## 4. Full source code ([`k3_bridge_jxy1_topological_insulator.py`](./k3_bridge_jxy1_topological_insulator.py))

Full source code: [`k3_bridge_jxy1_topological_insulator.py`](./k3_bridge_jxy1_topological_insulator.py) · Run log: [`bridge_jxy1_run.txt`](./bridge_jxy1_run.txt)
