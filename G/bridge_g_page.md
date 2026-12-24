# [044] Bridge G: Twisted Bilayer Hexagonal Lattices and KMS Theta Structure

Status: Thesis Hub (Bridge G — Active; G1, G1 Analysis, G2 & G3 completed; G4–G5 reserved for concrete 2D materials & experimental verification merged from former H).<br>Format: Clean Unicode math, no LaTeX.<br>Parent / Reference: [[044] Bridge F: KMS States as Generators of Non-Abelian Statistics and Theta Series](../F/bridge_f_page.md) · [[044] Bridge F1: Theta Series from Jacobi Identities — Vacuum Character Decomposition](../F/F1/bridge_f1_page.md) · [[044] Bridge H: Jacobi Identities and Theta Functions](../H/bridge_h_page.md) · [[041] Pre-Bridge 0: FQH Modular SL(2, Z) Representation and K3 Monodromy](https://app.notion.com/p/43e90e851bce81babc54d77c13df4768)

---

## 1. Thesis of bridge G

Two twisted layers of the hexagonal lattice of a topological two-dimensional material (at an external physical twist angle <code>θ</code>, without fitting parameters), through the KMS state <code>ρ_β = e^{−β H} / Z(β)</code>, generate a structure of theta functions and Jacobi products:

- In the two-dimensional flat band at the magic angle — the odd structure <code>ϑ₁(z | τ)</code> with a point vortex zero (phase winding <code>+1</code>) and the degenerate entropy <code>ln(2)</code>.
- On the one-dimensional chiral boundary — the even modular series <code>ϑ₃</code> (vacuum character <code>Θ_{⟨v⟩} / η = (ϑ₃ + ϑ₄) / (2η)</code> from [[044] Bridge F1: Theta Series from Jacobi Identities — Vacuum Character Decomposition](../F/F1/bridge_f1_page.md)).

> Unverified working hypothesis: the connection with the elliptic K3 surface (<code>y² = x³ + (t⁸ − 1)x + t¹²</code>, 24 singular fibers <code>I₁</code>) and the monodromy of the braid group <code>B₂₄</code> from [[041] Pre-Bridge 0: FQH Modular SL(2, Z) Representation and K3 Monodromy](https://app.notion.com/p/43e90e851bce81babc54d77c13df4768) remains an unverified hypothesis and has not yet been derived from the Hamiltonian of the material.

---

## 2. Experiments and analyses of bridge G

### Completed

- G1 (experiment, completed): [[044] Bridge G1: Twisted Bilayer Hexagonal Lattice — Flat Zone and Theta One Vortex](G1/bridge_g1_page.md) — chiral twisted bilayer (<code>dim H = 244</code>, zero free parameters apart from the angle <code>θ</code>): magic angle <code>α₁ = 0.58566356</code> (<code>θ₁ = 1.06326°</code>), exact flat band (<code>max E₀ = 2.97 × 10⁻⁸</code>), a <code>ϑ₁</code>-type vortex <code>+1</code> at the AB-stacking point <code>(1/3, 2/3)</code>, entropy <code>S_flat = ln(2)</code>, and an honest check that the 2D bulk partition function <code>Z_TBG(β)</code> does not generate <code>ϑ₃</code> at finite <code>β</code>.
- G1 Analysis (analysis, completed): [[044] Bridge G1 Analysis: Theta One in 2D Bulk vs Theta Three on 1D Edge — Path to B24](G1/bridge_g1_analysis_page.md) — analysis of the separation “<code>ϑ₁</code> in the 2D bulk vs <code>ϑ₃</code> on the 1D chiral boundary”, the working hypothesis of two sections of a single modular structure via the KMS state, the unverified hypothesis of a path to <code>B₂₄</code>, and honest limitations.
- G2 (experiment, completed): [[044] Bridge G2: Theta 3 on 1D Boundary of Twisted Bilayer — Bulk-Edge KMS Correspondence](G2/bridge_g2_page.md) — check of the even series <code>ϑ₃</code> (<code>χ₀ = (ϑ₃ + ϑ₄)/(2η)</code>) on the 1D chiral boundary of the twisted bilayer at <code>θ₁ = 1.06326°</code> without free parameters: bulk <code>C = +1.000000</code>, exponential localization <code>ξ_edge = 1.442695</code> moiré periods (<code>R² = 1.0</code>, <code>75%</code> at <code>y = 0</code>), agreement of <code>Z_edge</code> with <code>χ₀</code> at all 6 points of <code>F1/F2/F3</code> to <code>3.238 × 10⁻¹⁶</code>, and a correlation on the 1D boundary with the unit defect <code>+1</code> equal to <code>+0.993745</code> (<code>99.37%</code>).
- G3 (experiment, completed — clean falsification): [[044] Bridge G3: Direct Hamiltonian Monodromy — Testing B24 and U(1)4 Without Intermediate Theta Series](G3/bridge_g3_page.md) — direct test of <code>H_TBG</code> (<code>θ₁ = 1.06326°</code>, <code>N_y = 24</code>, zero free parameters): confirmed <code>C = +1.000000</code>, the unit defect <code>+1</code> around AB (<code>winding = +1.000000000000</code>), the Wilson spectral flow <code>|dW₁/dk₂| = 1</code>, and 1 chiral branch per edge (<code>c = 1</code>, <code>U(1)₁</code>); ruled out the emergence of <code>B₂₄</code> / <code>U(1)₄</code> from a single non-interacting layer (<code>rank = 1</code>, commutator <code>|W₁ W₂ W₁⁻¹ W₂⁻¹ − 1| = 4.441 × 10⁻¹⁶</code>, the direct <code>Z_H(β)</code> depends only on <code>Im(τ)</code>).

### Reserved future experiments

- Thesis on concrete 2D materials and laboratory verification (moved from the former hub <code>H</code> as reserved future experiments): transfer of the KMS / Jacobi theta function structure, verified with zero free parameters, from the ideal chiral bilayer to real two-dimensional materials and signatures measurable in the laboratory:
  - G4 (reserved — former reserve <code>H2</code>): non-chiral twisted bilayer graphene (TBG, <code>w₀ > 0</code>, <code>w₀ / w₁ ≈ 0.7–0.8</code>) — check of the topological robustness of the unit defect (<code>unit defect</code>, vortex <code>+1</code> at the AB-stacking point) when real AA tunneling is switched on, and simulation of an STM map of the zero at the AB point.
  - G5 (reserved — former reserve <code>H3</code>): twisted molybdenum ditelluride (<code>tMoTe₂</code>) with fractional Chern insulators (FCI) without an external magnetic field and the thermal Hall effect (<code>κ_xy</code>) on the 1D chiral boundary (check of the central charge <code>c = 1</code>, responsible for the factor <code>e^{−2πi/24}</code> in the KMS character <code>χ_a = θ_a / η</code>).

---

## 3. Related Pages (Full Bridge Spine)

- [[044] Bridge G1: Twisted Bilayer Hexagonal Lattice — Flat Zone and Theta One Vortex](G1/bridge_g1_page.md)
- [[044] Bridge G1 Analysis: Theta One in 2D Bulk vs Theta Three on 1D Edge — Path to B24](G1/bridge_g1_analysis_page.md)
- [[044] Bridge G2: Theta 3 on 1D Boundary of Twisted Bilayer — Bulk-Edge KMS Correspondence](G2/bridge_g2_page.md)
- [[044] Bridge F: KMS States as Generators of Non-Abelian Statistics and Theta Series](../F/bridge_f_page.md)
- [[044] Bridge F1: Theta Series from Jacobi Identities — Vacuum Character Decomposition](../F/F1/bridge_f1_page.md)
- [[044] Bridge F2: Odd Sector Theta 2 and Theta 1 — Boundary and Defect Behaviour (Unit Defect)](../F/F2/bridge_f2_page.md)
- [[044] Bridge F3: KMS Lift on Shimura Varieties and K3 — From Odd Sector Theta 1 to 24 Parabolic Matrices and B24](../F/F3/bridge_f3_page.md)
- [[044] Bridge H: Jacobi Identities and Theta Functions](../H/bridge_h_page.md)
- [[044] Bridge E: Majorana Zero Modes from Chern Edge States via Particle-Hole Symmetry](../E/bridge_e_page.md)
- [[044] Bridge E1: Particle-Hole Symmetry on Hofstadter Cylinder — Zero Mode Search](../E/E1/bridge_e1_page.md)
- [[044] Bridge E1 Analysis: Majorana Fermion as Spatially Separated Pair](../E/E1/bridge_e1_analysis_page.md)
- [[044] Bridge E2: Right-Edge Majorana Mode — Independent Self-Adjoint Operator](../E/E2/bridge_e2_page.md)
- [[044] Bridge E2 Analysis: Self-Adjointness and Edge Oscillation Origin](../E/E2/bridge_e2_analysis_page.md)
- [[044] Bridge E3 (E1 + E2): Majorana Braiding — Non-Abelian Sign from Mode Exchange](../E/E3/bridge_e3_page.md)
- [[044] Bridge E3 Analysis: Non-Abelian Statistics and Ivanov Matrix from Majorana Braiding](../E/E3/bridge_e3_analysis_page.md)
- [[044] Bridge D: Bulk-Edge Correspondence — SL(2, Z) Duality Meets Hofstadter Bulk Zones](../D/bridge_d_page.md)
- [[044] Bridge D1: Cylinder Edge Test — SL(2, Z) Duality and Chern Edge Modes](../D/D1/bridge_d1_page.md)
- [[044] Bridge D1 Analysis: Wilson Loops and Majorana Modes from Chern Edge States](../D/D1/bridge_d1_analysis_page.md)
- [[044] Bridge D2: Edge Entropy vs SL(2, Z) KMS — Kitaev-Preskill Topological Entropy](../D/D2/bridge_d2_page.md)
- [[044] Bridge D3: Lee-Haldane Entanglement Spectrum — Fractional Quantum Hall Counting](../D/D3/bridge_d3_page.md)
- [[044] Bridge D3 Analysis: Lee-Haldane Tower and Landau Levels via KMS](../D/D3/bridge_d3_analysis_page.md)
- [[044] Bridge C: KMS Poles vs. Hofstadter Flat Bands — Spectral Boundary](../C/bridge_c_page.md)
- [[044] Bridge B: V_odd Galois Motive and Automorphic Form](../B/bridge_b_page.md)
- [[044] Bridge A: Borcherds Products and Kudla-Millson Theta on K3](../A/bridge_a_page.md)
- [[041] Pre-Bridge 0: FQH Modular SL(2, Z) Representation and K3 Monodromy](https://app.notion.com/p/43e90e851bce81babc54d77c13df4768)
- [[043] Root for Bridges: Flat Bands and Fractional Hall States via KMS](https://app.notion.com/p/43e90e851bce81968e14f4faae634187)
- [[042] Pre-Root: Hofstadter Butterfly, Chern Flat Bands, and KMS Comparison](https://app.notion.com/p/43e90e851bce81a28fc8f0f0db1de201)

- [[044] Bridge G1: Twisted Bilayer Hexagonal Lattice — Flat Zone and Theta One Vortex](G1/bridge_g1_page.md)

- [[044] Bridge G2: Theta 3 on 1D Boundary of Twisted Bilayer — Bulk-Edge KMS Correspondence](G2/bridge_g2_page.md)

- [[044] Bridge G3: Direct Hamiltonian Monodromy — Testing B24 and U(1)4 Without Intermediate Theta Series](G3/bridge_g3_page.md)

- [[044] Bridge GG: 3D Bulk Defect Geometry — Chiral Bobber, {7, 3, 3} Honeycomb and Non-Abelian Monodromy](GG/bridge_gg_page.md)
