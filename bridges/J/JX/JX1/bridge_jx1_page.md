**Status:** Completed — executed with zero free parameters, `B_ext = 0` ([`k3_bridge_jx1_real_graphene.py`](./k3_bridge_jx1_real_graphene.py)).  
**Format:** clean Unicode, no LaTeX.  
**Related pages:** [Bridge JX: Magic Angles in Real 2D Graphene — Hypothesis (Pablo Jarillo-Herrero)](../bridge_jx_page.md) · [Bridge J: Magic Angle — Hypothesis on Emergent α_n Sequence](../../bridge_j_page.md) · [Bridge J1: Magic Angle — Emergent α_n Sequence from Zero-Band Collapse](../../J1/bridge_j1_page.md) · [Bridge I4: 2D Multi-Defect Configuration — Landau Levels from Vacuum Symmetry Breaking](../../../I/I4/bridge_i4_page.md) · [Bridge G3: Direct Hamiltonian Monodromy — Testing B24 and U(1)4 Without Intermediate Theta Series](../../../G/G3/bridge_g3_page.md)

---

## 1. Setup of the `Bridge JX1` experiment (zero fitting, `B_ext = 0`)

The **`Bridge JX1`** experiment tests the **`Bridge JX`** hypothesis by passing from the ideal chiral limit (`κ = w₀ / w₁ = 0`, `Bridge J1`) to the **full continuum Bistritzer–MacDonald model (PNAS 2011)** for real twisted bilayer graphene (**TBG**) with nonzero AA tunneling `w₀ > 0` and lattice relaxation (Koshino et al., PRX 2018), and directly compares the extracted physical observables with the experiments of **Pablo Jarillo-Herrero (MIT; Cao et al., *Nature* 556, 43 & 80, 2018)**.

**Standard literature constants of graphene (zero free parameters, identical to `Bridge G1 / J1`):**
- Graphene lattice constant: `a₀ = 2.46 Å` (`k_D = 4π / (3 a₀) = 1.7027602 Å⁻¹`)
- Dirac velocity parameter: `ℏv_F = 5.944 eV·Å`
- AB interlayer tunneling: `w₁ = 110.00 meV`
- Corrugation / lattice relaxation ratio: `κ = w₀ / w₁ ∈ {0.00, 0.50, 0.70, 0.75, 0.80, 1.00}`
- Interlayer tunneling matrices: `T_j = w₀ · I₂ + w₁ · (cos(2π(j−1)/3) σ_x + sin(2π(j−1)/3) σ_y)` for `j = 1, 2, 3`
- External magnetic field: `B_ext = 0`

**Continuity check with `Bridge J1` (`κ = 0.00`, `N_shell = 6`, dimension of `H_BM` = `508 × 508`):**
- At `α₁ = 0.5856635584` (`θ₁ = 1.063264°`), the maximum discrepancy between the spectrum of the full Hamiltonian `H_BM(k)` and the chiral operator `build_chiral_D` from `Bridge J1` over the points `K, Γ, M` and an interior point of the Brillouin zone was **`1.091 × 10⁻¹¹ meV`** (relative error **`4.901 × 10⁻¹⁵ < 10⁻¹³`**) — an exact machine reproduction.

---

## 2. Verified numerical results and 4-panel diagnostics

![](bridge_jx1_real_graphene.png)

### 2.0. 2D “Rainbow” of `Bridge JX1`: vortex phase portraits, the magic-angle valley `(θ, κ)`, and Berry curvature (`B_ext = 0`)

![](bridge_jx1_rainbow.png)

*2D rainbow ([`bridge_jx1_rainbow.png`](./bridge_jx1_rainbow.png)):* **(1)** HSV phase portrait `arg(ψ_B(r))` at the point `K_m` (`2 × 2` moiré cells) in the chiral limit `κ = 0.00` (`θ₁ = 1.063°`): 4 vortex zeros at the `AB` points with exact winding `+1.000` (`‖ψ_B‖ = 1.000`). **(2)** The same HSV phase portrait for realistic relaxed graphene `κ = 0.75` (`θ₁ = 1.076°`): the rainbow phase structure and the exact winding `AB = +1.000` survive despite AA tunneling (`‖ψ_B‖ = 0.821`). **(3)** 2D map (`turbo`) of the flat-band width `log₁₀(W₀ [meV])` in the `(θ, κ = w₀ / w₁)` plane (`25 × 15`, `N_shell = 4`): the glowing magic-angle valley passes exactly through `1.07°–1.08°` inside the experimental window of Pablo Jarillo-Herrero 2018 (`1.05°–1.16°`, white dashed lines) and crosses the relaxed-graphene line `κ = 0.75` at `1.076°`. **(4)** 2D map (`turbo`) of the Berry curvature `Ω(k)` on an `18 × 18` Brillouin-zone grid at `κ = 0.75` and `B_ext = 0`: quantized flux `C = +1.0000` (`std/|mean| = 2.124`, `Ω > 0` over `87.7%` of the BZ, `⟨|σ_z|⟩ = 0.390`) — a direct bridge to `Bridge JXY / JXY1`.

### 2.1. Dependence of the magic angle, band width, gap, and topology on the corrugation `κ = w₀ / w₁` (`N_shell = 6`, `12 × 12` BZ grid)

| `κ = w₀ / w₁` | `θ_v*` (deg) | `θ_minW` (deg) | `W₀` (meV) | `Δ₀` (meV) | `L_m` (nm) | `n_s` (`10¹² cm⁻²`) | `⟨|σ_z|⟩` | `min |σ_z|` | `C(A)` | `std(Ω)/|mean(Ω)|` |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `0.00` (chiral limit) | `1.06326` | `1.06328` | `0.0053` | `102.7654` | `13.256` | `2.6284` | `1.0000` | `1.0000` | `+1.0000` | `0.3740` |
| `0.50` | `1.06750` | `1.06905` | `0.1934` | `65.5347` | `13.185` | `2.6570` | `0.7015` | `0.6495` | `+1.0000` | `0.8786` |
| `0.70` | `1.06880` | `1.07475` | `0.4769` | `40.9443` | `13.115` | `2.6854` | `0.4556` | `0.4009` | `+1.0000` | `1.7055` |
| **`0.75` (relaxed TBG, Koshino)** | **`1.06808`** | **`1.07647`** | **`0.5856`** | **`34.9179`** | **`13.094`** | **`2.6940`** | **`0.3900`** | **`0.3400`** | **`+1.0000`** | **`2.0996`** |
| **`0.80` (relaxed TBG)** | **`1.06637`** | **`1.07836`** | **`0.7126`** | **`28.4711`** | **`13.071`** | **`2.7035`** | **`0.3249`** | **`0.2824`** | **`+1.0000`** | **`2.6654`** |
| `1.00` (no relaxation, BM 2011) | `1.02911` | `1.07833` | `1.0908` | `−0.0035` | `13.071` | `2.7034` | `0.1050` | `0.0917` | `0.0000` | `nan` |

**Splitting of `θ_v*` and `θ_minW` at `κ > 0`:** in the chiral limit (`κ = 0`), the angle at which the Dirac velocity vanishes (`v* = 0`) and the angle of the band-width minimum (`min W₀`) coincide (`1.06326°`). In real graphene (`κ > 0`) they diverge slightly: at `κ = 0.75` the band-width minimum lies at `θ_minW = 1.0765°` (`W₀ = 0.586 meV`, `Δ₀ = 34.92 meV`), while the exact zero of the Dirac velocity lies at `θ_v* = 1.0681°` (`W₀ = 2.634 meV`, `Δ₀ = 33.29 meV`). At `κ = 1.00` the discrepancy reaches `0.049°` (`θ_v* = 1.0291°`, `W₀ = 13.23 meV`, gap closed `Δ₀ = 0`).

### 2.2. Direct comparison with the experiments of Pablo Jarillo-Herrero (Cao et al., *Nature* 556, 43 & 80, 2018)

| Observable | Chiral (`κ = 0.00`) | Relaxed (`κ = 0.75`) | Relaxed (`κ = 0.80`) | Unrelaxed (`κ = 1.00`) | Jarillo-Herrero experiment (2018) |
|---|---:|---:|---:|---:|---|
| Magic angle `θ₁` (`min W₀`, deg) | `1.0633°` | **`1.0765°`** | **`1.0784°`** | `1.0783°` | **`1.05°–1.16°`** (`D1: 1.08°`, `M2: 1.05°`, `M1: 1.16°`) |
| Zero-velocity angle `θ_v*` (deg) | `1.0633°` | **`1.0681°`** | **`1.0664°`** | `1.0291°` | **`1.05°–1.16°`** |
| Flat-band width `W₀` (meV) | `0.0053` | **`0.586`** (`2.63` at `θ_v*`) | **`0.713`** (`3.58` at `θ_v*`) | `1.091` (`13.23` at `θ_v*`) | `~ 5–15 meV` (including broadening/interactions) |
| Gap to remote bands `Δ₀` (meV) | `102.77` | **`34.92`** | **`28.47`** | **`−0.003` (closed!)** | **`~ 30–40 meV`** (thermal activation at `n = ±n_s`) |
| Moiré wavelength `L_m` (nm) | `13.256` | **`13.094`** | **`13.071`** | `13.071` | `~ 12.2–13.4 nm` |
| Full density `n_s = 4/A_m` (`10¹² cm⁻²`) | `2.628` | **`2.694`** | **`2.704`** | `2.703` | **`2.56–3.13`** (`D1` at `1.08°`: **`2.70`**) |
| Sublattice polarization `⟨|σ_z|⟩` | `1.0000` | `0.3900` | `0.3249` | `0.1050` | Broken (`w₀ > 0`) |
| Chern number `C` (sublattice basis) | `+1.0000` | **`+1.0000`** | **`+1.0000`** | `0.0000` | `±1` (valley-polarized sector) |

**Sample-by-sample check of the filling density `n_s = 4 / A_m` against the samples of Cao et al. (2018) with not a single fitting parameter:**
- **Sample M2 (superconducting, `θ = 1.05°`):** `L_m = 13.42 nm`, model `n_s = 2.563` versus experiment `2.56 × 10¹² cm⁻²` (discrepancy **`+0.12%`**).
- **Sample D1 (correlated insulator, `θ = 1.08°`):** `L_m = 13.05 nm`, model `n_s = 2.712` versus experiment `2.70 × 10¹² cm⁻²` (discrepancy **`+0.43%`**).
- **Sample M1 (superconducting, `θ = 1.16°`):** `L_m = 12.15 nm`, model `n_s = 3.128` versus experiment `3.13 × 10¹² cm⁻²` (discrepancy **`−0.05%`**).

### 2.3. Fate of the second magic angle `θ₂` upon transition to real graphene (`N_shell = 7`)

- **Chiral limit (`κ = 0.00`):** `θ₂(v* = 0) = 0.28036°`, `W₀ = 0.0032 meV`, gap open (`Δ₀ = +12.046 meV`) — an isolated flat band.
- **Relaxed real graphene (`κ = 0.75`):** `θ₂(v* = 0)` shifts to **`0.44026°`**, the band width grows to `W₀ = 13.759 meV`, and the global gap closes (**`Δ₀ = −2.967 meV < 0`**, the band overlaps with the remote bands). This honestly explains why, in real 2D experiments, correlated insulators and superconductivity are robustly observed precisely near the first magic angle `θ₁ ≈ 1.05°–1.16°`.

---

## 3. Honest verdict of `Bridge JX1`

1. **Direct quantitative confirmation of `Bridge JX` without fitting:** under realistic relaxation of the graphene lattice (`κ = w₀ / w₁ ≈ 0.75–0.80`), the full Bistritzer–MacDonald Hamiltonian simultaneously predicts the first magic angle **`θ₁ = 1.076°–1.078°`** (exactly inside the Pablo Jarillo-Herrero window `1.05°–1.16°` and almost coinciding with `D1 = 1.08°`), the superlattice density **`n_s = 2.69–2.70 × 10¹² cm⁻²`** (versus `2.70 × 10¹² cm⁻²` in `D1`), and the global gap to the remote bands **`Δ₀ = 28.5–34.9 meV`** (right in the experimental range `30–40 meV`).
2. **Key physical role of relaxation (`κ < 1`):** the model without relaxation (`κ = 1.00`, original BM 2011) gives gap closure (`Δ₀ = −0.003 meV`) and loss of topology (`C = 0`). It is precisely lattice relaxation (`κ ≈ 0.75–0.80`) that opens the observed gap of `~35 meV` and preserves the isolated flat band.
3. **What honestly changes at `w₀ > 0`:** the exact chiral symmetry is broken (`⟨|σ_z|⟩` drops from `1.0000` to `0.3900` at `κ = 0.75`), the Berry curvature becomes noticeably less uniform (`std(Ω)/|mean(Ω)|` grows from `0.3740` to `2.100`), the single-particle band width `W₀ ≈ 0.6–2.6 meV` is smaller than the experimental effective width `5–15 meV` (where Hartree–Fock Coulomb renormalization and spatial angle inhomogeneity are added), and the second magic angle `θ₂ ≈ 0.44°` loses its isolation (`Δ₀ = −2.97 meV`). Nevertheless, in the sublattice basis the gap `min |σ_z| = 0.340 > 0` remains open, and the quantized Chern flux **`C = +1.0000`** is preserved up to the realistic `κ = 0.80`.

---

## 4. Full source code ([`k3_bridge_jx1_real_graphene.py`](./k3_bridge_jx1_real_graphene.py))

Full source code: [`k3_bridge_jx1_real_graphene.py`](./k3_bridge_jx1_real_graphene.py) · Run log: [`bridge_jx1_real_graphene_run.txt`](./bridge_jx1_real_graphene_run.txt)
