# [044] Bridge JXZ [Failed]: Coupling Realistic Magic-Angle Graphene (JX1) with the Riemann Zeta Function — Hypothesis

Status: working hypothesis (prior to experimental verification in <code>Bridge JXZ1</code>).<br>Format: clean Unicode, no LaTeX.<br>Related pages: [[044] Bridge JX1: Realistic Twisted Bilayer Graphene — Comparison with Pablo Jarillo-Herrero (2018)](https://app.notion.com/p/43f90e851bce81998eedcc5bab98617b) · [[044] Bridge J1: Magic Angle — Emergent α_n Sequence from Zero-Band Collapse](https://app.notion.com/p/43f90e851bce818fa82fc86e96be6b72) · [[044] Bridge JXY: [Pre-Zeta] From Magic-Angle Graphene to Topological Insulators and QAHE — Hypothesis](https://app.notion.com/p/43f90e851bce81e99443c6a085d67ae2) · [[044] Bridge JXY1: [Pre-Zeta] Topological Insulator and Integer QAHE in Realistic TBG (B_ext = 0)](https://app.notion.com/p/43f90e851bce814dbb57f289b30b1c8d) · [[044] Bridge I4 Analysis: Emergent Zeroth Landau Level vs Missing Higher Ladder at B_ext = 0](https://app.notion.com/p/43f90e851bce810b8654ddf6cec96fdf) · [[044] Bridge G3: Direct Hamiltonian Monodromy — Testing B24 and U(1)4 Without Intermediate Theta Series](https://app.notion.com/p/43f90e851bce8189a328d806801abbad)

---

## 1. Statement of the <code>Bridge JXZ</code> hypothesis

In the previous stages, two poles of our model were verified independently:

1. The arithmetic foundation (<code>Bridge C</code> / <code>k3_bridge_c_sl2z_kms.py</code> and <code>k3_hasse_weil_kms.py</code>): the Connes–Marcolli partition function <code>Z_CM(β) = ζ(β) · ζ(β − 1)</code> and the Hasse–Weil zeta function of the K3 surface, with critical poles of the Riemann zeta function <code>ζ(s)</code> at <code>β_c = 1, 2, 3</code>.
2. The physical graphene model (<code>Bridge JX1</code>): the full Bistritzer–MacDonald Hamiltonian of realistic twisted bilayer graphene (<code>a₀ = 2.46 Å</code>, <code>ℏv_F = 5.944 eV·Å</code>, <code>w₁ = 110 meV</code>, relaxed ratio <code>κ = w₀ / w₁ = 0.75</code>, <code>θ₁ = 1.07647°</code>, <code>B_ext = 0</code>, zero fitting), which fell directly into the experimental window of Pablo Jarillo-Herrero (<code>1.05°–1.16°</code>) and, in <code>Bridge JXY1</code>, gave an exact Chern insulator (<code>C = ∓1</code>, <code>σ_xy = −e²/h</code>).

Working hypothesis of <code>Bridge JXZ</code>:<br>If the realistic graphene model from <code>Bridge JX1</code> is coupled directly to the Riemann zeta function <code>ζ(s)</code> and the Connes–Marcolli KMS measure <code>Z_CM(β) = ζ(β) · ζ(β − 1)</code> (with not a single fitting parameter), then the <code>Bridge JXZ1</code> experiment will reveal a reproducible, testable mathematical connection:

- the spectral zeta function <code>ζ_BM(s, θ, κ) = (1 / N_k) ∑_{k, n} |E_n(k) / w₁|⁻ˢ</code> of the realistic Bistritzer–MacDonald Hamiltonian will show a clear critical feature at the magic angle <code>θ₁ = 1.07647°</code>, consistent with the poles of <code>Z_CM(β) = ζ(β) · ζ(β − 1)</code>;
- the level-spacing statistics of the spectrum of <code>H_BM(k)</code> (the parameter <code>⟨r⟩</code>) and/or the spectral correlation with the nontrivial zeros of the Riemann zeta function <code>γ_n</code> (<code>ζ(1/2 + i·γ_n) = 0</code>) will pass an honest test without fitting (with a clear “yes” or “no” answer for each criterion).

---

## 2. Criteria of an honest check (passed on to <code>Bridge JXZ1</code>)

- Zero free parameters: only the verified constants of <code>Bridge JX1</code> and the exact <code>ζ(s)</code> are used.
- Falsifiability: any negative or partial result (for example, if the statistics turn out to be Poissonian, <code>⟨r⟩ ≈ 0.386</code>, rather than GUE <code>0.600</code>, or if there is no direct agreement with the zeros <code>γ_n</code>) is recorded honestly, without fitting.
- Experimental verification: placed on a separate page, <code>Bridge JXZ1</code> (including both 4-panel figures — the quantitative diagnostics and the 2D rainbow).

---

## Results of the experimental verification (<code>Bridge JXZ1</code>)

- Experiment page: [Bridge JXZ1: Spectral Zeta Function, Connes–Marcolli KMS Measure, and Riemann-Zero Tests on Realistic TBG (B\_ext = 0)](https://app.notion.com/p/43f90e851bce81c8aa41d57c71283534) (completed and verified, zero fitting, <code>B_ext = 0</code>).
- Confirmed (YES): the spectral zeta function of realistic graphene <code>ζ_BM(s, θ)</code> gives a sharp resonance at the magic angle <code>θ₁ = 1.07647°</code> (<code>θ_peak = 1.06667°</code>, inside the Jarillo-Herrero window <code>1.05°–1.16°</code>): enhancement <code>8,422.45×</code> at <code>s = 2.0</code>, <code>77,115.62×</code> at <code>s = 2.5</code>, and <code>641,521.60×</code> at <code>s = 3.0</code> (convergence <code>N_shell = 5 → 6</code>: <code>1.72 × 10⁻⁸</code>). The link to the Connes–Marcolli KMS partition function <code>Z_CM(β) = ζ(β)·ζ(β − 1)</code> preserves the vertical magic-angle valley (<code>12,922×</code> at <code>β = 2.05</code> up to <code>1.19 × 10⁸×</code> at <code>β = 4.00</code>), the horizontal K3 pole <code>β_c = 2.0</code>, the Chern number <code>C_+ = +1.000000</code>, and the AB vortices (<code>winding = +1.0000</code>).
- Not confirmed (honest NO): the clean periodic <code>H_BM(k)</code> has near-Poissonian level-spacing statistics (<code>⟨r⟩ = 0.4148 ± 0.0024</code> at <code>Δ_hBN = 0</code> and <code>0.4149 ± 0.0024</code> at <code>Δ_hBN = 15 meV</code>, whereas the control on 100 Riemann zeros gives GUE <code>⟨r⟩ = 0.6098 ± 0.0193</code>), and the direct sum <code>D_BM(t)</code> on the critical line <code>s = 1/2 + i·t</code> does not track the Riemann zeros <code>γ₁…γ₁₃</code> (<code>r_corr = −0.1239</code>, <code>z = −0.42</code>).

- [[044] Bridge JXZ1 [Failed]: Spectral Zeta Function, Connes–Marcolli KMS Measure, and Riemann-Zero Tests on Realistic TBG (B_ext = 0)](https://app.notion.com/p/43f90e851bce81c8aa41d57c71283534)
