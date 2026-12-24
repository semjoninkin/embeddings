# [044] Bridge JXZ1 Analysis [Failed]: Accuracy, Artifacts Check, and Honest Verdict on JX1 × Riemann Zeta

Status: verified analytical examination of the results of the <code>Bridge JXZ1</code> experiment (zero free parameters, <code>B_ext = 0</code>).<br>Format: clean Unicode, no LaTeX.<br>Related pages: [[044] Bridge JXZ1 [Failed]: Spectral Zeta Function, Connes–Marcolli KMS Measure, and Riemann-Zero Tests on Realistic TBG (B_ext = 0)](https://app.notion.com/p/43f90e851bce81c8aa41d57c71283534) · [[044] Bridge JXZ [Failed]: Coupling Realistic Magic-Angle Graphene (JX1) with the Riemann Zeta Function — Hypothesis](https://app.notion.com/p/43f90e851bce81fba360e08f539d1e39) · [[044] Bridge JX1: Realistic Twisted Bilayer Graphene — Comparison with Pablo Jarillo-Herrero (2018)](https://app.notion.com/p/43f90e851bce81998eedcc5bab98617b) · [[044] Bridge J1: Magic Angle — Emergent α_n Sequence from Zero-Band Collapse](https://app.notion.com/p/43f90e851bce818fa82fc86e96be6b72) · [[044] Bridge JXY: [Pre-Zeta] From Magic-Angle Graphene to Topological Insulators and QAHE — Hypothesis](https://app.notion.com/p/43f90e851bce81e99443c6a085d67ae2) · [[044] Bridge JXY1: [Pre-Zeta] Topological Insulator and Integer QAHE in Realistic TBG (B_ext = 0)](https://app.notion.com/p/43f90e851bce814dbb57f289b30b1c8d)

---

## 1. Main conclusion: artifact or honest physics?

The unevenness of the curve on the critical line <code>s = 1/2 + i·t</code> and the peaks in the spectrum are NOT an artifact and NOT a computational error.<br>The numerical accuracy of the computation was confirmed directly: the convergence of the spectral zeta function with respect to the number of shells between <code>N_shell = 5</code> and <code>N_shell = 6</code> is <code>1.715 × 10⁻⁸</code> (<code>9.808 × 10⁻⁸</code> over the full spectrum).

The <code>Bridge JXZ1</code> experiment gave a clear, falsifiable separation into two parts:

1. What worked exactly and without fitting (YES): the spectral zeta function <code>ζ_BM(s, θ)</code> and the thermodynamic KMS link to <code>Z_CM(β) = ζ(β)·ζ(β − 1)</code>.
2. What honestly did not match (NO): GUE level statistics and direct hitting of the nontrivial zeros of the Riemann zeta function <code>γ_n</code> on the critical line.

---

## 2. Detailed examination of the four tests

### 2.1. Spectral zeta function <code>ζ_BM(s, θ)</code> — YES (high accuracy)

- At the magic angle <code>θ₁ = 1.07647°</code> (<code>κ = 0.75</code>, <code>B_ext = 0</code>), the collapse of the two flat bands causes a sharp resonant peak in <code>ζ_BM(s, θ)</code>:
  - <code>s = 2.0</code>: enhancement <code>8,422.45×</code> relative to <code>θ = 1.30°</code> (<code>99.9998%</code> of the contribution comes precisely from the flat bands).
  - <code>s = 2.5</code>: enhancement <code>77,115.62×</code>.
  - <code>s = 3.0</code>: enhancement <code>641,521.60×</code>.
- Position of the maximum in twist angle: <code>θ_peak = 1.06667°</code> — strictly inside the experimental window of Pablo Jarillo-Herrero (<code>1.05°–1.16°</code>).

### 2.2. Link to the Connes–Marcolli KMS measure <code>Z_CM(β) = ζ(β)·ζ(β − 1)</code> — YES

- The joint KMS response <code>R_KMS(θ, β) = ζ_BM(β, θ) · Z_CM(β)</code> preserves the vertical magic-angle valley at <code>1.0667°</code> over the entire range <code>β ∈ [2.05, 4.00]</code>, next to the horizontal wall of the K3 pole at <code>β_c = 2.0</code> (<code>Z_CM(2.05) = 32.9381 → ∞</code>).
- The topological invariants are fully preserved in the process: Chern number <code>C_+ = +1.000000</code>, winding of the real moiré AB vortices <code>winding = +1.0000</code> (<code>B_ext = 0</code>).

### 2.3. Level-spacing statistics <code>⟨r⟩</code> — NO (honest null result)

- A control check on the first 100 exact Riemann zeros <code>γ₁…γ₁₀₀</code> gave <code>⟨r⟩ = 0.6098 ± 0.0193</code> — the exact GUE class (benchmark <code>0.5996</code>).
- The realistic Hamiltonian <code>H_BM(k)</code> (100 generic <code>k</code>-points, <code>13,200</code> spacings) gave:
  - at <code>Δ_hBN = 0 meV</code>: <code>⟨r⟩ = 0.4148 ± 0.0024</code>;
  - at <code>Δ_hBN = 15 meV</code>: <code>⟨r⟩ = 0.4149 ± 0.0024</code>.
- This is near-Poissonian statistics (benchmark <code>0.3863</code>), not GUE. The reason is physically transparent: a clean periodic continuum Bistritzer–MacDonald Hamiltonian without disorder and without chaotic geometry does not possess quantum chaos with broken <code>T</code>-symmetry, so its levels do not experience GUE repulsion.

### 2.4. Critical line <code>s = 1/2 + i·t</code> — NO (honest null result)

- The uneven oscillating curve <code>|D_BM(t)|</code> in panel 4 consists of natural interference beats of a finite sum of phases <code>|E_n(k) / w₁|^(−i·t)</code>, not code noise.
- Pearson correlation with <code>|ζ(1/2 + i·t)|</code> on <code>t ∈ [10, 60]</code>: <code>r_corr = −0.1239</code> (full spectrum) and <code>−0.1902</code> (flat bands only).
- The mean <code>|D_BM|</code> at the points of the first 13 Riemann zeros <code>γ₁…γ₁₃</code> is <code>0.00773</code> versus <code>0.00820 ± 0.00402</code> on a uniform grid (<code>z = −0.42</code>, statistically indistinguishable from a random background).

---

## 3. Final summary for the next step

- What can confidently be carried forward: the spectral-zeta and KMS link <code>Bridge JX1 × Z_CM(β)</code> — it is numerically flawless (<code>10⁻⁸</code>), without free parameters, falls exactly into the Pablo Jarillo-Herrero window (<code>1.067°</code>), and preserves <code>C = +1</code> and the vortices.
- What should not be attributed to the current model: direct reproduction of the nontrivial Riemann zeros <code>γ_n</code> or of GUE statistics from the clean periodic <code>H_BM(k)</code> (for GUE chaos, future work would require breaking translational invariance / a finite chaotic billiard, or external breaking of <code>T</code>-symmetry).
