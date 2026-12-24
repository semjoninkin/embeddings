# [044] Bridge D: Bulk-Edge Correspondence — SL(2, Z) Duality Meets Hofstadter Bulk Zones

> Status: Index Hub — All Three Tests Completed (Bridge D1, D2, D3 Verified with Zero Free Parameters)<br>This hub tracks Bridge D, deepening [[044] Bridge C: KMS Poles vs. Hofstadter Flat Bands — Spectral Boundary](../C/bridge_c_page.md) into the physical mechanism of bulk–edge correspondence: how <code>SL(2, ℤ)</code> modular KMS duality living strictly on the gapless 1D chiral edge meets the gapped 2D Hofstadter bulk Chern zones.

---

## 1. Working Hypothesis (Bulk–Edge Correspondence)

From Pre-Root, Pre-Bridge 0, Bridge A, and Bridge C, we established a sharp spectral boundary:

- Exact <code>SL(2, ℤ)</code> modular KMS <code>S</code>-duality (<code>χ_a(i β / 2π) = ∑_b S_{ab} χ_b(i · 2π / β)</code>, error <code>1.02 × 10⁻¹⁵</code>) and Kitaev–Preskill topological entanglement entropy <code>γ = ln(2) = (1/2) ln(|A_M|)</code> live strictly on the gapless 1D chiral edge (<code>U(1)₄</code> CFT).
- The 2D bulk Harper–Hofstadter tight-binding partition function <code>Z_Hof(β)</code> is entire and bounded (<code>E ∈ [−4, +4]</code>), with no finite-<code>β</code> KMS poles and no <code>SL(2, ℤ)</code> <code>S</code>-duality.

Working Hypothesis (Unverified as a Whole; Testing in Three Steps):<br>The gapless 1D chiral <code>SL(2, ℤ)</code> KMS edge and the gapped 2D Hofstadter bulk Chern zones meet exclusively through topological bulk–edge correspondence: open-boundary chiral edge modes traverse every bulk Chern gap with net chirality <code>N_R − N_L = ∑ C_n</code>, linearize in the infrared into the <code>c = 1</code> chiral edge CFT carrying <code>SL(2, ℤ)</code> KMS duality, and encounter an honest lattice UV cutoff at <code>T ~ Δ_gap</code>.

---

## 2. Bridge D Test Index (D1 – D3)

1. Bridge D1 — Open-Boundary Hofstadter Cylinder & Chiral Edge Modes (<code>Status: Completed</code>)
   - Page: [[044] Bridge D1: Cylinder Edge Test — SL(2, Z) Duality and Chern Edge Modes](D1/bridge_d1_page.md)
   - Analysis note (unverified hypothesis): [[044] Bridge D1 Analysis: Wilson Loops and Majorana Modes from Chern Edge States](D1/bridge_d1_analysis_page.md)
   - Summary: Exact <code>L_x = 80</code> cylinder spectrum at <code>Φ = 1/4, 1/8</code> (<code>t_x = t_y = 1</code>, zero free parameters): <code>0</code> bulk states inside the 1st Chern gap, localized Left/Right chiral edge modes (<code>W = 99.99%–100.00%</code>), net chirality <code>±1 = |C₀|</code>, and IR chiral edge <code>SL(2, ℤ)</code> <code>S</code>-duality verified to <code>5.57 × 10⁻¹⁶</code> (<code>Φ = 1/4</code>) and <code>1.59 × 10⁻¹⁵</code> (<code>Φ = 1/8</code>), with lattice UV cutoff at <code>Δ_gap ≈ 1.2–1.4</code>.
2. Bridge D2 — Edge Thermal & Peschel von Neumann Entropy vs. Chiral <code>SL(2, ℤ)</code> KMS (<code>Status: Completed</code>)
   - Page: [[044] Bridge D2: Edge Entropy vs SL(2, Z) KMS — Kitaev-Preskill Topological Entropy](D2/bridge_d2_page.md)
   - Summary: Exact Peschel area-law entanglement entropy gives <code>γ_free = 0</code> (<code>−1.43 × 10⁻⁴</code> at <code>Φ = 1/4</code>, <code>−7.23 × 10⁻⁶</code> at <code>Φ = 1/8</code>), and lattice chiral edge thermal entropy matches <code>c = 1</code> <code>U(1)₁</code> (<code>γ = 0</code>) KMS to <code>0.5%</code>, cleanly proving that the <code>−ln(2)</code> Kitaev–Preskill shift belongs strictly to interacting <code>U(1)₄</code> (<code>|A_M| = 4</code>) topological order rather than free hopping.
3. Bridge D3 — Li–Haldane Entanglement Spectrum (<code>Status: Completed</code>)
   - Page: [[044] Bridge D3: Lee-Haldane Entanglement Spectrum — Fractional Quantum Hall Counting](D3/bridge_d3_page.md)
   - Analysis note (unverified hypothesis): [[044] Bridge D3 Analysis: Lee-Haldane Tower and Landau Levels via KMS](D3/bridge_d3_analysis_page.md)
   - Summary: Exact Peschel entanglement spectrum across the half-cylinder cut reproduces a single chiral crossing at <code>ξ = 0</code> (<code>|chirality| = 1 = |C₀|</code>) and the exact <code>c = 1</code> chiral oscillator partition counting <code>1, 1, 2, 3, 5, 7, 11</code> (<code>ΔK = 0..6</code>), while cleanly separating the 1-sector free Chern insulator (<code>U(1)₁</code>) from the 4-sector interacting <code>U(1)₄</code> (<code>|A_M| = 4</code>, <code>h_a = 0, 1/8, 1/2, 1/8</code>) KMS theory.

---

## 3. Related Pages

- [[044] Bridge F3: KMS Lift on Shimura Varieties and K3 — From Odd Sector Theta 1 to 24 Parabolic Matrices and B24](../F/F3/bridge_f3_page.md)
- [[044] Bridge F2: Odd Sector Theta 2 and Theta 1 — Boundary and Defect Behaviour (Unit Defect)](../F/F2/bridge_f2_page.md)
- [[044] Bridge G: Twisted Bilayer Hexagonal Lattices and KMS Theta Structure](../G/bridge_g_page.md)
- [[044] Bridge G1 Analysis: Theta One in 2D Bulk vs Theta Three on 1D Edge — Path to B24](../G/G1/bridge_g1_analysis_page.md)
- [[044] Bridge G1: Twisted Bilayer Hexagonal Lattice — Flat Zone and Theta One Vortex](../G/G1/bridge_g1_page.md)
- [[044] Bridge F1: Theta Series from Jacobi Identities — Vacuum Character Decomposition](../F/F1/bridge_f1_page.md)
- [[044] Bridge H: Jacobi Identities and Theta Functions](../H/bridge_h_page.md)
- [[044] Bridge F: KMS States as Generators of Non-Abelian Statistics and Theta Series](../F/bridge_f_page.md)
- [[044] Bridge E: Majorana Zero Modes from Chern Edge States via Particle-Hole Symmetry](../E/bridge_e_page.md)
- [[044] Bridge E1: Particle-Hole Symmetry on Hofstadter Cylinder — Zero Mode Search](../E/E1/bridge_e1_page.md)
- [[044] Bridge E1 Analysis: Majorana Fermion as Spatially Separated Pair](../E/E1/bridge_e1_analysis_page.md)
- [[044] Bridge E2: Right-Edge Majorana Mode — Independent Self-Adjoint Operator](../E/E2/bridge_e2_page.md)
- [[044] Bridge E2 Analysis: Self-Adjointness and Edge Oscillation Origin](../E/E2/bridge_e2_analysis_page.md)
- [[044] Bridge E3 (E1 + E2): Majorana Braiding — Non-Abelian Sign from Mode Exchange](../E/E3/bridge_e3_page.md)
- [[044] Bridge E3 Analysis: Non-Abelian Statistics and Ivanov Matrix from Majorana Braiding](../E/E3/bridge_e3_analysis_page.md)
- [[044] Bridge D1 Analysis: Wilson Loops and Majorana Modes from Chern Edge States](D1/bridge_d1_analysis_page.md)
- [[044] Bridge D3 Analysis: Lee-Haldane Tower and Landau Levels via KMS](D3/bridge_d3_analysis_page.md)
- [[044] Bridge D3: Lee-Haldane Entanglement Spectrum — Fractional Quantum Hall Counting](D3/bridge_d3_page.md)
- [[044] Bridge D2: Edge Entropy vs SL(2, Z) KMS — Kitaev-Preskill Topological Entropy](D2/bridge_d2_page.md)
- [[044] Bridge D1: Cylinder Edge Test — SL(2, Z) Duality and Chern Edge Modes](D1/bridge_d1_page.md)
- [[044] Bridge C: KMS Poles vs. Hofstadter Flat Bands — Spectral Boundary](../C/bridge_c_page.md)
- [[044] Bridge B: V_odd Galois Motive and Automorphic Form](../B/bridge_b_page.md)
- [[044] Bridge A: Borcherds Products and Kudla-Millson Theta on K3](../A/bridge_a_page.md)
- [[041] Pre-Bridge 0: FQH Modular SL(2, Z) Representation and K3 Monodromy](https://app.notion.com/p/43e90e851bce81babc54d77c13df4768)
- [[043] Root for Bridges: Flat Bands and Fractional Hall States via KMS](https://app.notion.com/p/43e90e851bce81968e14f4faae634187)
- [[042] Pre-Root: Hofstadter Butterfly, Chern Flat Bands, and KMS Comparison](https://app.notion.com/p/43e90e851bce81a28fc8f0f0db1de201)

- [[044] Bridge D1: Cylinder Edge Test — SL(2, Z) Duality and Chern Edge Modes](D1/bridge_d1_page.md)

- [[044] Bridge D2: Edge Entropy vs SL(2, Z) KMS — Kitaev-Preskill Topological Entropy](D2/bridge_d2_page.md)

- [[044] Bridge D3: Lee-Haldane Entanglement Spectrum — Fractional Quantum Hall Counting](D3/bridge_d3_page.md)
