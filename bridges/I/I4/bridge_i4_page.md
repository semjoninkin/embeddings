**Status:** Completed — Executed with Zero Free Parameters, `B_ext = 0` ([`k3_bridge_i4_landau_levels.py`](./k3_bridge_i4_landau_levels.py)).  
**Format:** Clean Unicode math, no LaTeX.  
**Parent Thesis / Cross-References:** [Bridge I: 2D Multi-Defect Planar Configuration — Braiding, Level-4 and Non-Abelian KMS Statistics](../bridge_i_page.md) · [Bridge I1: 2D Multi-Defect Configuration — Berry Braiding and Direct Level-4 KMS Test](../I1/bridge_i1_page.md) · [Bridge I2: 2D Lattice of Defects — Diffraction Across the Plane](../I2/bridge_i2_page.md) · [Bridge I3: 2D Multi-Defect Configuration — Real-Time KMS Dynamics](../I3/bridge_i3_page.md) · [Bridge II: Emergent Landau Levels from Vacuum Symmetry Breaking](../II/bridge_ii_page.md) · [Bridge G3: Direct Hamiltonian Monodromy — Testing B24 and U(1)4 Without Intermediate Theta Series](../../G/G3/bridge_g3_page.md) · [Bridge GG: 3D Bulk Defect Geometry — Chiral Bobber, {7, 3, 3} Honeycomb and Non-Abelian Monodromy](../../G/GG/bridge_gg_page.md)

---

## 1. Thesis and protocol of the `Bridge I4` experiment

A clean experiment with **zero free parameters**, **zero fitting**, and **zero external magnetic field (`B_ext = 0`)**: we check whether flat bands / Landau levels arise in the spectra of the already existing model Hamiltonians from `Bridge G3 / I1 / I2 / I3` (chiral twisted bilayer `θ₁ = 1.06326°`, `α₁ = 0.58566356`; periodic 2D lattice `4 × 4` of `16` unit vortices `+1`; cylinder `N_y = 24`; interacting sector `ν = 1/4` `U(1)₄` and the KMS state) as a consequence of spontaneous symmetry breaking of the vacuum.

---

## 2. 4-panel diagnostics and honest physical verdict

![](bridge_i4_landau_levels.png)

### Honest verdict (zero fitting)
1. **YES for `n = 0` (an exact analogue of the zeroth Landau level at `B_ext = 0`):**
   - In the chiral twisted bilayer at the magic angle `α₁ = 0.58566356` (`θ₁ = 1.06326°`), without an external field `B_ext = 0`, the Dirac band `n = 0` collapses by a factor of **`1.731 × 10⁷`** — from `W₀(α = 0) = 1.000000` to `W₀(α₁) = 5.7768 × 10⁻⁸`, separating from the upper bands by a global gap `Δ₀ = 0.547143` (flatness ratio `W₀ / Δ₀ = 1.0558 × 10⁻⁷`) and producing a sharp density-of-states peak `DOS(0) = 2.5000` (vs `0.0174` at `α = 0`).
   - Spontaneous breaking of the chiral / sublattice symmetry (`⟨σ_z⟩ = +1` in sector A vs `−1` in sector B, whereas for all remote bands `n ≥ 1` the polarization is strictly zero, `⟨σ_z⟩ = −1.475 × 10⁻¹⁶`) generates a strictly positive Berry curvature `Ω(k) > 0` over **`100.00%`** of the moiré Brillouin zone with an exactly quantized Chern flux **`C = +0.9999999951`** (an emergent pseudomagnetic field at `B_ext = 0`). It is in this polarized sector `C = +1` that the interacting KMS state `ν = 1/4` `U(1)₄` is realized (`d_gs = 4`, `Δ_mb = 0.047285`, `Z_lowT = 4.000000`, `S_lowT = 1.386294 = ln 4`, the error of the algebra `W₁W₂ = (−i)W₂W₁` is `6.460 × 10⁻¹⁶`).
   - **Important difference from an ideal Landau level:** in a constant external field `B_ext` the Berry curvature is strictly uniform (`std(Ω) / |mean(Ω)| = 0`), whereas here it is spatially modulated: **`std(Ω) / |mean(Ω)| = 0.374049`** (`min = 1.506484`, `mean = 2.418399`, `max = 5.150380`).
2. **NO for the full uniform ladder of Landau levels (`n ≥ 1`) and NO for the `4 × 4` lattice / the cylinder `N_y = 24`:**
   - The remote bands of the chiral bilayer `n = 1..5` are **dispersive** (`W_n = 0.051..0.583`) and **overlap / touch in energy** (`gap_above ≤ 0` for all `n ≥ 1`), i.e. they are **not** flat Landau levels.
   - The ratios of the remote-band centers `E_n / E₁` deviate from the linear ladder `n` by **`48.96%`** on average, and from the Dirac ladder `√n` by **`8.71%`** (with `E₂ / E₁ = 1.0995` vs `√2 = 1.4142`, error `22.25%`, since the bands `n = 1, 2` form a degenerate doublet). The approximate following of the `√n` curve by the centers `n = 3..5` is explained by the Weyl law for the folded 2D Dirac cone (`N(E) ∝ E²`), not by Landau quantization.
   - The periodic 2D lattice `4 × 4` of `16` vortices `+1` (`π`-flux Majorana spectrum) has `4` gapless Dirac nodes, a half-bandwidth `2√2 = 2.828427`, `DOS(0) = 0.0069`, and only logarithmic van Hove peaks at `E = ±2.0` (`DOS = 0.8417`) — **there are no flat bands or Landau levels**.
   - The open cylinder `N_y = 24` has dispersive bulk bands (total width `5.989191`, bulk gap at `k_u = 0` equal to `2.000000`) and `2` chiral edge modes at `E = 0` (`−1.247 × 10⁻¹⁸, 0`) — **there is no bulk Landau ladder**.

---

## 3. Verified Numerical Results (zero free parameters)

### Block 1: Scanning of spectra and DOS (`B_ext = 0`)

| Model (`B_ext = 0`) | `DOS(0)` | Main DOS peak | Width / gap | Presence of a flat band / Landau level |
| --- | --- | --- | --- | --- |
| Chiral bilayer (`α₁ = 0.58566356`) | `2.5000` | `E ≈ 0` (`2.5000`) | `W₀ = 5.777 × 10⁻⁸`, `Δ₀ = 0.547143` | **YES for `n = 0`** (LLL analogue); **NO** for `n ≥ 1` |
| Unperturbed Dirac (`α = 0`) | `0.0174` | continuum | `W₀ = 1.000000`, no gap | **NO** |
| 2D lattice `4 × 4` (`16` vortices `+1`, `π`-flux) | `0.0069` | vHs `E = ±2.0` (`0.8417`) | `W/2 = 2.828427`, `4` Dirac nodes | **NO** |
| Open cylinder `N_y = 24` | edge modes | bulk continuum | `Δ_bulk(0) = 2.000000`, `W_tot = 5.989191` | **NO** (only 2 chiral edge modes) |

### Block 2: Spontaneous symmetry breaking of the vacuum and emergent Berry flux (`B_ext = 0`)

- Exact chiral symmetry of the Hamiltonian: `‖{H_TBG(k), σ_z}‖_F = 0.000 × 10⁰`.
- Sublattice polarization `⟨σ_z⟩`:
  - flat band `n = 0`, sector A: `⟨σ_z⟩ = +1.000000000000`, residual `‖H |ψ_A⟩‖ = 3.984 × 10⁻¹⁰`;
  - flat band `n = 0`, sector B: `⟨σ_z⟩ = −1.000000000000`;
  - remote band `n = 1`: `⟨σ_z⟩ = −1.475 × 10⁻¹⁶` (strictly unpolarized).
- Quantized Berry flux (Fukui–Hatsugai–Suzuki method on a `24 × 24` grid of the moiré BZ, BZ area `2.598076`):
  - `Chern(sector A) = +0.9999999951`, `Chern(sector B) = −0.9999999951`;
  - statistics of `Ω(k)` in the `C = +1` sector: `mean = 2.418399`, `std = 0.904601`, `min = 1.506484`, `max = 5.150380`;
  - uniformity: `std(Ω) / |mean(Ω)| = 0.374049` (ideal Landau level: `0.000000`);
  - sign constancy: `Ω(k) > 0` over **`100.00%`** of the Brillouin zone.
- Interacting sector `ν = 1/4` `U(1)₄` / KMS in the polarized flat band `C = +1` (`B_ext = 0`):
  - `d_gs = 4`, `Δ_mb = 0.047285`, `Z_lowT = 4.000000`, `S_lowT = 1.386294 = ln 4`, the error of the algebra `W₁W₂ = (−i)W₂W₁` is `6.460 × 10⁻¹⁶`.

### Block 3: Parameters of the bands `n = 0..5` and the scaling test `n` vs `√n`

| Band `n` | `E_min` | `E_max` | `E_mean` | Width `W_n` | Gap above `Δ_n` | `W_n / Δ_n` | `E_n / E₁` | vs `n` (lin.) | vs `√n` (Dirac) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `0` | `0.000000` | `0.000000` | `0.000000` | `5.7768 × 10⁻⁸` | `+0.547143` | `1.0558 × 10⁻⁷` | — | — | — |
| `1` | `0.547143` | `0.788087` | `0.680639` | `2.4094 × 10⁻¹` | `−0.240944` | overlap | `1.000000` | `1.0000` (`0.00%`) | `1.0000` (`0.00%`) |
| `2` | `0.547143` | `0.902910` | `0.748385` | `3.5577 × 10⁻¹` | `−0.001780` | overlap | `1.099533` | `2.0000` (`45.02%`) | `1.4142` (`22.25%`) |
| `3` | `0.901130` | `1.484256` | `1.094606` | `5.8313 × 10⁻¹` | `−0.287902` | overlap | `1.608204` | `3.0000` (`46.39%`) | `1.7321` (`7.15%`) |
| `4` | `1.196354` | `1.550537` | `1.338501` | `3.5418 × 10⁻¹` | `+0.000000` | touching | `1.966536` | `4.0000` (`50.84%`) | `2.0000` (`1.67%`) |
| `5` | `1.550537` | `1.601755` | `1.579108` | `5.1217 × 10⁻²` | `−0.025716` | overlap | `2.320038` | `5.0000` (`53.60%`) | `2.2361` (`3.76%`) |

Mean relative deviation for `n = 2..5`: against the linear ladder `n` — **`48.96%`**, against the Dirac ladder `√n` — **`8.71%`**.

---

## 4. Full source code ([`k3_bridge_i4_landau_levels.py`](./k3_bridge_i4_landau_levels.py))

Full source code: [`k3_bridge_i4_landau_levels.py`](./k3_bridge_i4_landau_levels.py) · Run log: [`bridge_i4_landau_levels_run.txt`](./bridge_i4_landau_levels_run.txt)
