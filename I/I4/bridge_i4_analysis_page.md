# [044] Bridge I4 Analysis: Emergent Zeroth Landau Level vs Missing Higher Ladder at B_ext = 0

Status: completed (analysis of the verified results of <code>Bridge I4</code> at <code>B_ext = 0</code>, zero free parameters).<br>Format: clean Unicode, no LaTeX.<br>Related pages: [Bridge I4: 2D Multi-Defect Configuration — Landau Levels from Vacuum Symmetry Breaking](https://app.notion.com/p/43e90e851bce812ea890f83b8ecaf252) · [[044] Bridge II: Emergent Landau Levels from Vacuum Symmetry Breaking](https://app.notion.com/p/43f90e851bce8158b6d6d0ca86480aad) · [Bridge I](https://app.notion.com/p/43e90e851bce81449c13c5d48a4bd419) · [Bridge I3](https://app.notion.com/p/43e90e851bce81118da1c97c3db37983) · [Bridge G3](https://app.notion.com/p/43e90e851bce8189a328d806801abbad) · [Bridge GG](https://app.notion.com/p/43e90e851bce818b9dbee6f1b7131dc5)

---

## 1. Main conclusion of the analysis (briefly and honestly)

The clean experiment <code>Bridge I4</code> (zero free parameters, <code>B_ext = 0</code>) gives a clear, asymmetric verdict:

1. YES — for the zeroth level (<code>n = 0</code>): in the chiral twisted bilayer (<code>α₁ = 0.58566356</code>, <code>θ₁ = 1.06326°</code>), at zero external magnetic field, an exact analogue of the zeroth Landau level (LLL) does arise through spontaneous breaking of the chiral / sublattice symmetry of the vacuum (<code>⟨σ_z⟩ = ±1</code> → quantized Chern flux <code>C = ±1</code>, strictly positive Berry curvature <code>Ω(k) > 0</code> over <code>100%</code> of the Brillouin zone).
2. NO — for the full uniform ladder of Landau levels (<code>n ≥ 1</code>), as well as for the <code>4 × 4</code> lattice and the cylinder <code>N_y = 24</code>: the remote bands <code>n = 1..5</code> are dispersive, unpolarized, and overlap in energy, so there is no discrete ladder of higher Landau levels in these Hamiltonians at <code>B_ext = 0</code>.

---

## 2. Mechanism of the zeroth level (<code>n = 0</code>) at <code>B_ext = 0</code>

| Quantity | Without moiré (<code>α = 0</code>) | Chiral TBG (<code>α₁ = 0.58566356</code>) | Ideal LLL (uniform <code>B</code>) | Interpretation |
| --- | --- | --- | --- | --- |
| Bandwidth <code>W₀</code> | <code>1.000000</code> | <code>5.7768 × 10⁻⁸</code> | <code>0</code> | Collapse by a factor of <code>1.731 × 10⁷</code> without external <code>B</code> |
| Global gap <code>Δ₀</code> | <code>0</code> | <code>0.547143</code> | <code>ω_c</code> | Clearly isolated flat band |
| Flatness ratio <code>W₀ / Δ₀</code> | <code>∞</code> | <code>1.0558 × 10⁻⁷</code> | <code>0</code> | Practically exact flatness |
| Density-of-states peak <code>DOS(0)</code> | <code>0.0174</code> | <code>2.5000</code> | <code>δ(E)</code> | Sharp peak, as for the LLL |
| Sublattice polarization <code>⟨σ_z⟩</code> | <code>0</code> | <code>+1.000000</code> / <code>−1.000000</code> | <code>±1</code> | Full chiral polarization of the vacuum |
| Chern number <code>C</code> | <code>0</code> | <code>+0.9999999951</code> / <code>−0.9999999951</code> | <code>±1</code> | Quantized effective flux without <code>B_ext</code> |
| Sign of the Berry curvature <code>Ω(k)</code> | — | <code>> 0</code> over <code>100.00%</code> of the Brillouin zone | <code>> 0</code> everywhere | Effective pseudomagnetic field of one sign |
| Non-uniformity \`std(Ω) / | mean(Ω) | \` | — | <code>0.374049</code> (<code>min = 1.506</code>, <code>max = 5.150</code>) |

Why this works physically:

- The exact anticommutation <code>‖{H_TBG(k), σ_z}‖_F = 0.000 × 10⁰</code> protects the zero mode, and the magic angle <code>α₁ = 0.58566356</code> nullifies the dispersion over the entire Brillouin zone.
- As long as the symmetry <code>σ_z ↔ −σ_z</code> is not broken, the two sectors <code>C = +1</code> and <code>C = −1</code> mutually compensate the flux (<code>C_tot = 0</code>).
- The spontaneous choice of one sublattice sector (<code>⟨σ_z⟩ = +1</code>) breaks the time-reversal / sublattice symmetry of the vacuum and singles out a pure sector with flux <code>C = +1</code> — it is in this sector that the interacting <code>ν = 1/4</code> <code>U(1)₄</code> KMS state is realized without an external magnetic field (<code>d_gs = 4</code>, <code>Δ_mb = 0.047285</code>, <code>Z_lowT = 4.000000</code>, <code>S = 1.386294 = ln 4</code>, the error of <code>W₁W₂ = (−i)W₂W₁</code> is <code>6.460 × 10⁻¹⁶</code>).

---

## 3. Why the higher levels (<code>n ≥ 1</code>) and the control lattices do NOT give a Landau ladder

### 3.1. Remote bands of chiral TBG (<code>n = 1..5</code>)

- The polarization vanishes: for <code>n = 1</code> we have <code>⟨σ_z⟩ = −1.475 × 10⁻¹⁶</code> — the chiral protection that made <code>n = 0</code> flat does not extend to the remote bands.
- Widths and overlaps: <code>W₁ = 0.2409</code>, <code>W₂ = 0.3558</code>, <code>W₃ = 0.5831</code>, <code>W₄ = 0.3542</code>, <code>W₅ = 0.0512</code>, while neighboring bands overlap or touch (<code>gap(1,2) = −0.2409</code>, <code>gap(2,3) = −0.0018</code>, <code>gap(3,4) = −0.2879</code>, <code>gap(4,5) = 0.0000</code>, <code>gap(5,6) = −0.0257</code>).
- Scaling of the mean energies <code>E_n / E_1</code>:
  - relative to the linear non-relativistic law <code>n</code>, the mean deviation is <code>48.96%</code> (a clear mismatch);
  - relative to the Dirac <code>√n</code>, the mean deviation is <code>8.71%</code> (<code>n = 2</code>: <code>1.100</code> vs <code>1.414</code>, error <code>22.25%</code>; <code>n = 3</code>: <code>1.608</code> vs <code>1.732</code>, <code>7.15%</code>; <code>n = 4</code>: <code>1.967</code> vs <code>2.000</code>, <code>1.67%</code>; <code>n = 5</code>: <code>2.320</code> vs <code>2.236</code>, <code>3.76%</code>).
  - Even with the mean centers close to <code>√n</code> at <code>n = 3..5</code>, the absence of gaps between the bands and the large dispersion mean that this is a moiré continuum, not discrete Landau levels.

### 3.2. Negative control models (also at <code>B_ext = 0</code>)

- Periodic 2D lattice <code>4 × 4</code> of <code>16</code> vortices <code>+1</code> (Majorana <code>π</code>-flux): <code>4</code> gapless Dirac cones, half-width <code>2√2 = 2.828427</code>, a minimum at zero <code>DOS(0) = 0.0069</code>, and logarithmic van Hove peaks at <code>E = ±2.0</code> (<code>DOS = 0.8417</code>). There are no flat Landau levels.
- Open cylinder <code>N_y = 24</code>: bulk gap <code>2.000000</code>, total spectral width <code>5.989191</code>, <code>2</code> chiral edge zero modes at <code>k_u = 0</code> (<code>E = [−1.247 × 10⁻¹⁸, 0]</code>). The bulk is dispersive — there are no Landau levels in the bulk.

---

## 4. Consequences for <code>Bridge II</code> and open hypotheses (unverified)

- What is refined in the <code>Bridge II</code> hypothesis: the formulation “Landau levels from vacuum symmetry breaking at <code>B_ext = 0</code>” should be strictly narrowed to the generalized zeroth Landau level (<code>n = 0</code>, <code>C = ±1</code>, modulated Berry curvature <code>std/mean = 0.374</code>). One cannot expect a full equally spaced ladder <code>n = 1, 2, 3, ...</code> from the magic angle <code>α₁</code> alone — this is directly ruled out by the clean test <code>Bridge I4</code>.
- Unverified working hypotheses for future steps (not run):
  1. Effect of the modulation of <code>Ω(k)</code> (<code>0.374</code>) on the KMS dynamics: to what extent the non-uniformity of the Berry curvature limits the stability of the <code>ν = 1/4</code> gap and of the KMS response compared with the ideal uniform LLL (<code>std/mean = 0</code>).
  2. Higher magic angles (<code>α₂, α₃, ...</code>) or a spatial twist gradient (pseudomagnetic strain): whether they can generate additional quasi-flat bands with <code>n ≥ 1</code> without external <code>B</code>, or whether in the pure chiral TBG model only <code>n = 0</code> always remains flat.
