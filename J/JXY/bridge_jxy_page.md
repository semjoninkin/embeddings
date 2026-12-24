# [044] Bridge JXY: [Pre-Zeta] From Magic-Angle Graphene to Topological Insulators and QAHE — Hypothesis

Status: the hypothesis was confirmed in the experiment [Bridge JXY1: Topological Insulator and Integer Quantum Anomalous Hall Effect in Realistic TBG (B\_ext = 0)](https://app.notion.com/p/43f90e851bce814dbb57f289b30b1c8d) (<code>B_ext = 0</code>, zero fitting).<br>Format: clean Unicode, no LaTeX.<br>Related pages: [[044] Bridge JX1: Realistic Twisted Bilayer Graphene — Comparison with Pablo Jarillo-Herrero (2018)](https://app.notion.com/p/43f90e851bce81998eedcc5bab98617b) · [[044] Bridge JX: Magic Angles in Real 2D Graphene — Hypothesis (Pablo Jarillo-Herrero)](https://app.notion.com/p/43f90e851bce810ca3aaedfbb42b5de2) · [[044] Bridge J1: Magic Angle — Emergent α_n Sequence from Zero-Band Collapse](https://app.notion.com/p/43f90e851bce818fa82fc86e96be6b72) · [[044] Bridge J: Magic Angle — Hypothesis on Emergent α_n Sequence](https://app.notion.com/p/43f90e851bce819984dbf8a9a07c9277) · [[044] Bridge I4 Analysis: Emergent Zeroth Landau Level vs Missing Higher Ladder at B_ext = 0](https://app.notion.com/p/43f90e851bce810b8654ddf6cec96fdf) · [Bridge G3](https://app.notion.com/p/43e90e851bce8189a328d806801abbad)

---

## 1. Hypothesis of <code>Bridge JXY</code> (from magic angles of graphene to topological insulators and the Hall effect)

The entire preceding chain (<code>Bridge G3 → I1–I4 → J/J1 → JX/JX1</code>) built and verified, without fitting, a realistic model of twisted bilayer graphene (<code>κ = w₀ / w₁ = 0.75</code>, <code>θ₁ = 1.076°</code>, <code>Δ₀ = 34.9 meV</code>, <code>n_s = 2.694 × 10¹² cm⁻²</code>) in which, at zero external magnetic field (<code>B_ext = 0</code>), the quantized Chern number <code>C = +1</code> survives in the sublattice-polarized basis.

Hypothesis of <code>Bridge JXY</code>: using the whole model already built, without new free parameters, we can pass from the magic angles of real graphene directly to:

1. A topological (Chern) insulator (Chern / Topological Insulator): a weak breaking of the sublattice symmetry <code>C_2z</code> (physically realizable, for example, by alignment with a hexagonal boron nitride <code>hBN</code> substrate, which adds a mass <code>Δ_hBN · σ_z</code>) should open a topological gap <code>E_gap > 0</code> inside the flat band and isolate a band with an exact nonzero Chern number <code>C = ±1</code> at <code>B_ext = 0</code>.
2. The Integer Quantum Anomalous Hall Effect (QAHE): in the opened topological gap, the Hall conductivity by the Kubo formula should quantize on an exact plateau <code>σ_xy = C · (e² / h) = ±1 · (e² / h)</code> without an external magnetic field (<code>B_ext = 0</code>), accompanied by a chiral edge mode at the boundary of the sample (the bulk–boundary correspondence from <code>Bridge G2 / G3</code>).
3. (Further horizon, not in <code>JXY1</code>): after confirmation of the integer Hall effect (<code>C = ±1</code>, <code>σ_xy = ±e²/h</code>), a path opens to the fractional quantum anomalous Hall effect (FQAH) with interactions in the same isolated <code>C = +1</code> band.

---

## 2. Status and verification summary (<code>Bridge JXY1</code>)

- Status: the hypothesis is numerically confirmed (completed and verified, <code>B_ext = 0</code>, zero free parameters).
- Completed experiment: [Bridge JXY1: Topological Insulator and Integer Quantum Anomalous Hall Effect in Realistic TBG (B\_ext = 0)](https://app.notion.com/p/43f90e851bce814dbb57f289b30b1c8d) (script <code>/workspace/k3_bridge_jxy1_topological_insulator.py</code>).
- Key verified numbers (<code>κ = 0.75</code>, <code>θ₁ = 1.07647°</code>, <code>Δ_hBN = 15 meV</code>, <code>B_ext = 0</code>, <code>N_shell = 6</code>, <code>24×24 BZ</code>):
  - One-sided hBN substrate (<code>Δ_hBN · σ_z ⊗ P_top</code>): topological gap <code>E_gap = 4.2976 meV</code> (<code>Δ₀ = 28.4416 meV</code>, convergence <code>|E_gap(N=6) − E_gap(N=5)| = 0.00000 meV</code>); symmetric hBN: <code>E_gap = 10.2771 meV</code>.
  - Exact Chern numbers (FHS): <code>C_− = −1.000000</code>, <code>C_+ = +1.000000</code> (<code>C_− + C_+ = −2.22 × 10⁻¹⁶</code>).
  - Quantized Kubo plateau inside the gap at <code>B_ext = 0</code>: <code>σ_xy = −1.000000 · (e² / h)</code> (max. deviation from an integer <code>1.83 × 10⁻¹³</code>).
  - Wilson loop / Wannier charge center flow (<code>36×36</code>): <code>W_WCC(E_−) = +1.000000</code>, <code>W_WCC(E_+) = −1.000000</code>, sum <code>0.000000</code> ⇒ strictly <code>|C| = 1</code> chiral edge mode.
  - Physical caveat: the quantized net QAHE (<code>σ_xy = ±e²/h</code>) is realized under spontaneous valley-spin polarization (odd fillings <code>ν = +3, +1</code>, as in Sharpe et al. Science 2019 and Serlin et al. Science 2020); with equal population of both valleys <code>K</code> and <code>K'</code>, the system is a valley Hall insulator (<code>C(K) + C(K') = 0</code>).

- [[044] Bridge JXY1: [Pre-Zeta] Topological Insulator and Integer QAHE in Realistic TBG (B_ext = 0)](https://app.notion.com/p/43f90e851bce814dbb57f289b30b1c8d)
