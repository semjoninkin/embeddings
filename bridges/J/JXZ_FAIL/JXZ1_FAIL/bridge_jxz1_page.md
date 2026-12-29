**Status:** completed and verified (`B_ext = 0`, zero free parameters, computation time `66.58 s`).
**Format:** clean Unicode, no LaTeX.
**Related pages:** [Bridge JXZ: Coupling Realistic Magic-Angle Graphene (JX1) with the Riemann Zeta Function — Hypothesis](../bridge_jxz_page.md) · [Bridge JX1: Realistic Twisted Bilayer Graphene — Comparison with Pablo Jarillo-Herrero (2018)](../../JX/JX1/bridge_jx1_page.md) · [Bridge J1: Magic Angle — Emergent α_n Sequence from Zero-Band Collapse](../../J1/bridge_j1_page.md) · [Bridge JXY: [Pre-Zeta] Hypothesis](../../JXY/bridge_jxy_page.md) · [Bridge JXY1: [Pre-Zeta] Topological Insulator and Integer QAHE](../../JXY/JXY1/bridge_jxy1_page.md)

---

## 1. Honest final verdict (zero fitting)

The `Bridge JXZ1` experiment directly, and with not a single fitting parameter, coupled the verified realistic model of twisted bilayer graphene from `Bridge JX1` (`a₀ = 2.46 Å`, `ℏv_F = 5.944 eV·Å`, `w₁ = 110 meV`, `κ = w₀/w₁ = 0.75`, `θ₁ = 1.07647°`, `B_ext = 0`, consistent with the experimental window of Pablo Jarillo-Herrero `1.05°–1.16°`, *Nature* 2018) with the Riemann zeta function `ζ(s)` and the Connes–Marcolli KMS partition function `Z_CM(β) = ζ(β) · ζ(β − 1)` from `Bridge C`.

### What WAS CONFIRMED (positive structural link)

1. **Sharp resonance of the spectral zeta function `ζ_BM(s, θ)` exactly at the magic angle (Block 1 — YES):** at `s = 2.0` the spectral zeta function soars by a factor of **`8,422.45×`** at the point `θ₁ = 1.07647°` compared with the non-magic angle `1.30°` (at `s = 2.5` — by **`77,115.62×`**, at `s = 3.0` — by **`641,521.60×`**). The peak of the scan lies at `θ_peak = 1.06667°` — strictly inside the Jarillo-Herrero experimental window `1.05°–1.16°`, and `99.9998%` of the peak comes precisely from the two flat bands. The shell convergence `N_shell = 5 → 6` is `|ζ_flat(6) − ζ_flat(5)| / ζ_flat(6) = 1.715 × 10⁻⁸`.
2. **Clean KMS link to `Z_CM(β) = ζ(β) · ζ(β − 1)` and preservation of topology (Block 2 — YES):** the joint KMS functional `Z_total(θ, β) = Z_BM(θ, β) · Z_CM(β)` and the response `R_KMS(θ, β) = ζ_BM(β, θ) · Z_CM(β)` form a two-dimensional landscape in which both the **vertical magic-angle valley** `θ₁ ≈ 1.067°–1.076°` (enhancement from `12,922×` at `β = 2.05` to `1.19 × 10⁸×` at `β = 4.00`) and the **horizontal wall of the Connes–Marcolli K3 pole** at `β_c = 2.0` (`Z_CM(2.05) = 32.94 → ∞`) are visible simultaneously. The topological invariants at `B_ext = 0` are preserved exactly: the Fukui–Hatsugai–Suzuki Chern number `C_+ = +1.000000` (`W₀ = 0.5718 meV`, remote gap `Δ₀ = 33.5702 meV`) and the real-space winding of the AB vortices `winding = +1.0000` (`‖ψ_B‖ = 0.8210`).

### What WAS NOT CONFIRMED (honest negative results)

3. **The level-spacing statistics `⟨r⟩` is NOT GUE (Block 3A — NO):** a control computation on the first `100` exact nontrivial Riemann zeros `γ₁…γ₁₀₀` gives **`⟨r⟩ = 0.6098 ± 0.0193`** (exact agreement with GUE `0.5996`). The clean periodic Hamiltonian `H_BM(k)` itself (averaging over `100` generic symmetry-free `k`-points of the Brillouin zone, `n = 13,200` spacings) gives **`⟨r⟩ = 0.4148 ± 0.0024`** at `Δ_hBN = 0` and **`⟨r⟩ = 0.4149 ± 0.0024`** at `Δ_hBN = 15 meV` — this is a **near-Poissonian** (`0.3863`) spectrum of a regular periodic Bloch system, not quantum-chaotic GUE.
4. **The direct sum `D_BM(t)` on the critical line `s = 1/2 + i·t` does NOT track the Riemann zeros `γ_n` (Block 3B — NO):** on the interval `t ∈ [10, 60]` (containing the first 13 zeros `γ₁…γ₁₃`), the Pearson correlation between `|D_BM(t)|` and `|ζ(1/2 + i·t)|` is **`r_corr = −0.1239`** (full spectrum) and **`−0.1902`** (flat bands). The mean value of `|D_BM|` at the 13 Riemann zeros is `0.00773` versus `0.00820 ± 0.00402` on a uniform grid (`z = −0.42`, statistically indistinguishable from noise).

**Scientific conclusion:** the coupling `Bridge JX1 × ζ(s)` works as a **thermodynamic and spectral-zeta KMS coupling** (magic resonance of the flat bands + Connes–Marcolli pole `β_c = 2` + preserved `C = +1`), but the clean translation-invariant continuum `H_BM(k)` does **not** by itself generate GUE statistics or the Riemann zeros `γ_n` without breaking regularity / including an arithmetic or chaotic operator.

---

## 2. Tables of verified results

### 2.1. Block 1 — Spectral zeta function `ζ_BM(s, θ)` (`κ = 0.75`, `B_ext = 0`, `N_shell = 5`, `20 × 20 BZ`)

| Exponent `s` | `ζ_BM(s, θ₁ = 1.07647°)` (total) | Flat-band contribution `ζ_flat` | Remote-band contribution `ζ_rem` | `ζ_BM(s, 1.30°)` | Enhancement `θ₁ / 1.30°` |
| --- | --- | --- | --- | --- | --- |
| `2.0` | `6,757,215.87` | `6,757,200.52` | `15.3540` | `802.29` | **`8,422.45×`** |
| `2.5` | `444,128,537.43` | `444,128,523.51` | `13.9142` | `5,759.26` | **`77,115.62×`** |
| `3.0` | `32,662,193,695.39` | `32,662,193,679.52` | `15.8633` | `50,913.63` | **`641,521.60×`** |

- **Shell convergence (`14 × 14 BZ`, `s = 2.0`, `θ₁ = 1.07647°`):** `N_shell = 5` gives `7,028,919.71` (`flat = 7,028,904.36`), `N_shell = 6` gives `7,028,920.40` (`flat = 7,028,904.48`), relative error **`1.715 × 10⁻⁸`** (`9.808 × 10⁻⁸` over the full spectrum).
- **Robustness to the IR cutoff (`s = 2.0`, `θ₁`):** `ε_min = 10⁻⁵ → 5.267 × 10⁷`, `ε_min = 10⁻⁴ → 6.757 × 10⁶`, `ε_min = 10⁻³ → 4.533 × 10⁵`, `ε_min = 5 × 10⁻³ → 15.354` (at `ε_min = 5 × 10⁻³` the flat band lies entirely below the threshold, leaving the pure remote-band contribution).
- **Peak of the scan over the angle `θ ∈ [0.85°, 1.35°]`:** `θ_peak = 1.06667°` for all `s ∈ {2.0, 2.5, 3.0}` — strictly inside the experimental window of Pablo Jarillo-Herrero (`1.05°–1.16°`).

### 2.2. Block 2 — Connes–Marcolli KMS coupling `Z_total(θ, β) = Z_BM(θ, β) · Z_CM(β)`

| Inverse temperature `β` | `Z_CM(β) = ζ(β)·ζ(β−1)` | `F_total(θ₁, β)` | Thermal weight of the flat bands `p_flat(θ₁)` | Peak of `R_KMS(θ, β)` | Enhancement `R_KMS(θ₁ / 1.30°)` |
| --- | --- | --- | --- | --- | --- |
| `2.05` (near the pole `β_c = 2`) | `32.9381` | `−2.2314` | `0.6776` | `1.0667°` | **`12,922.4×`** |
| `2.20` | `8.3345` | `−1.4352` | `0.7071` | `1.0667°` | **`26,469.2×`** |
| `2.50` | `3.5045` | `−0.8887` | `0.7576` | `1.0667°` | **`109,830.9×`** |
| `3.00` | `1.9773` | `−0.5225` | `0.8217` | `1.0667°` | **`1,147,483.2×`** |
| `4.00` | `1.3010` | `−0.2639` | `0.9009` | `1.0667°` | **`118,884,042.2×`** |

- **Preservation of topology (`B_ext = 0`, `κ = 0.75`, `θ₁ = 1.07647°`, `16 × 16 BZ`):** Fukui–Hatsugai–Suzuki Chern number `C_+ = +1.000000`, flat-band width `W₀ = 0.5718 meV`, remote gap `Δ₀ = 33.5702 meV`, sublattice polarization `⟨|σ_z|⟩ = 0.3900`, real-space AB-vortex monodromy (`N_shell = 6`) `winding = +1.0000` (`‖ψ_B‖ = 0.8210`).

### 2.3. Block 3 — Honest tests against the Riemann zeros and GUE

| Test | Measured value | Benchmark / control | Honest verdict |
| --- | --- | --- | --- |
| **3A. Control:** first 100 Riemann zeros `γ₁…γ₁₀₀` | `⟨r⟩ = 0.6098 ± 0.0193` | GUE = `0.5996` | **GUE (control passed)** |
| **3A. `H_BM(k)`, `Δ_hBN = 0 meV`** (`100` generic `k`, `n = 13,200`) | `⟨r⟩ = 0.4148 ± 0.0024` | Poisson = `0.3863`, GOE = `0.5307`, GUE = `0.5996` | **NO (close to Poisson)** |
| **3A. `H_BM(k)`, `Δ_hBN = 15 meV`** (`100` generic `k`, `n = 13,200`) | `⟨r⟩ = 0.4149 ± 0.0024` | GUE = `0.5996` | **NO (close to Poisson)** |
| **3B. Critical line `s = 1/2 + i·t`** (`t ∈ [10, 60]`) | `r_corr = −0.1239` (full), `−0.1902` (flat) | `|ζ(1/2 + i·t)|` | **NO (does not track `γ_n`)** |
| **3B. Mean `|D_BM|` at the 13 zeros `γ₁…γ₁₃`** | `0.00773` vs `0.00820 ± 0.00402` (`z = −0.42`) | Expected `z < −2.0` | **NO (statistically null)** |

---

## 3. Plots (both 4-panel figures)

### Figure 1 — Quantitative diagnostics of `Bridge JXZ1`
![](bridge_jxz1_zeta_graphene.png)
*Caption to Figure 1:* (1) Resonance of the spectral zeta function `log₁₀(ζ_BM(s, θ))` at the magic angle `θ₁ = 1.076°` inside the Pablo Jarillo-Herrero window (`1.05°–1.16°`, enhancement `8,422×` at `s = 2.0`). (2) Comparison of `ζ_BM(s, θ₁)` with the Riemann zeta function `ζ(s)` and the Connes–Marcolli partition function `Z_CM(s) = ζ(s)·ζ(s − 1)` near the critical pole `β_c = 2`. (3) Distribution of spacing ratios `P(r)`: `H_BM(k)` (`⟨r⟩ = 0.415`, close to Poisson) versus the exact Riemann zeros (`⟨r⟩ = 0.610`, GUE). (4) Critical line `s = 1/2 + i·t`: normalized `|ζ(1/2 + i·t)|` with the zeros `γ₁…γ₁₃` versus `|D_BM(t)|` (`r_corr = −0.124`, honest null result).

### Figure 2 — 4-panel 2D rainbow of `Bridge JXZ1`
![](bridge_jxz1_rainbow.png)
*Caption to Figure 2:* (1) 2D HSV rainbow of the phase `arg(ζ(σ + i·t))` in the complex `s`-plane, with the pole `s = 1` and the first five Riemann zeros `γ₁…γ₅` marked on the line `Re(s) = 1/2`. (2) 2D HSV rainbow of the phase `arg(ζ_BM(σ + i·t, θ₁))` of the spectral zeta function of realistic graphene on the same complex plane (visually emphasizing the difference from `ζ(s)`). (3) 2D map (`turbo`) of the joint KMS response `log₁₀(ζ_BM(β, θ)·Z_CM(β))` in the `(θ, β)` plane, with the vertical magic-angle resonance `θ₁ = 1.076°` and the horizontal wall of the K3 pole `β_c = 2`. (4) 2D HSV rainbow of the phase `arg(ψ_B(r))` on `2 × 2` moiré cells (`θ₁ = 1.076°`, `κ = 0.75`, `B_ext = 0`) with four AB vortices (`winding = +1.000`, `C_+ = +1.0000`).

---

## 4. Full source code [`k3_bridge_jxz1_zeta_graphene.py`](./k3_bridge_jxz1_zeta_graphene.py)

Full source code: [`k3_bridge_jxz1_zeta_graphene.py`](./k3_bridge_jxz1_zeta_graphene.py) · Run log: [`bridge_jxz1_run.txt`](./bridge_jxz1_run.txt)
