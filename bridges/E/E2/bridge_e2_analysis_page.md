# [044] Bridge E2 Analysis: Self-Adjointness and Edge Oscillation Origin

> Status: Theoretical & Diagnostic Analysis of Verified Results on Bridge E2<br>This analysis page accompanies [[044] Bridge E2: Right-Edge Majorana Mode — Independent Self-Adjoint Operator](bridge_e2_page.md) and [[044] Bridge E: Majorana Zero Modes from Chern Edge States via Particle-Hole Symmetry](../bridge_e_page.md), explaining the meaning of independent self-adjointness and the exact physical origin of the Right-edge oscillation observed in the <code>Bridge E2</code> plot.

---

## 1. Independent Self-Adjointness (<code>γ_R = γ_R†</code>)

- Operator Equals Its Own Adjoint: In [[044] Bridge E2: Right-Edge Majorana Mode — Independent Self-Adjoint Operator](bridge_e2_page.md), the isolated Right-edge mode satisfies <code>γ_R = γ_R†</code> (<code>‖Ξ ψ_R − ψ_R‖ = 3.42 × 10⁻¹⁵</code>, <code>u_R(x) = v_R*(x)</code> point-for-point with residual <code>2.42 × 10⁻¹⁵</code>, and <code>{γ_R, γ_R†} = 2.000000</code>) independently of the Left-edge mode <code>γ_L</code>.
- Guaranteed Real Spectrum: Because the operator is self-adjoint (Hermitian / particle–hole self-conjugate), its eigenvalues are strictly real rather than occurring in complex conjugate pairs — and the zero-energy eigenvalue <code>E_R = 0</code> (<code>+1.57 × 10⁻¹⁷</code> at <code>L_x = 80</code>) is topologically pinned without any Left–Right Dirac combination.

---

## 2. Physical Origin of the Right-Edge Oscillation (Not a Bug)

Both panels of the <code>Bridge E2</code> plot have the spatial lattice coordinate <code>x</code> along the cylinder on the horizontal axis (<code>x = 0..79</code> on the left; zoomed to the last 12 Right-edge sites <code>x ∈ [68, 79]</code> on the right). The pronounced oscillation at the right end of the plot is a genuine physical lattice–magnetic effect:

1. Lattice Friedel-Type Sign Alternation (<code>k_F</code> Oscillation): The zero-mode wave function of <code>H_BdG ψ_R = 0</code> alternates sign between neighboring lattice sites (<code>2 Im u_R(x − 1) = −V(x) Im u_R(x)</code> at <code>k_y = 0, t_x = Δ = 1</code>, where <code>V(x) = 2 cos(π x / 2) + 1.85</code>). Because the wave-function envelope grows exponentially toward the Right boundary <code>x = 79</code> (<code>ξ_R = 0.8997</code>), these sign flips are microscopic in the bulk and become visually prominent only right at the edge — jumping from <code>+0.475</code> (<code>x = 78</code>) to <code>−0.514</code> (<code>x = 79</code>) (approximately <code>+0.48</code> to <code>−0.51</code>).
2. Period-4 Hofstadter Magnetic Supercell (<code>Φ = 1/4</code>): The magnetic flux <code>Φ = 1/4</code> imposes a periodic on-site potential <code>V(x)</code> with period <code>q = 4</code> sites (<code>+3.85, +1.85, −0.15, +1.85</code>), producing the period-4 staircase visible on the left log-scale density plot and the 4-site amplitude modulation on the right spinor plot.
3. Finite-Size Invariance Check (<code>L_x = 80</code> vs. <code>L_x = 120</code>): Comparing cylinders of width <code>L_x = 80</code> and <code>L_x = 120</code> shows that on the last 12 sites near the Right boundary, the entire oscillatory wave-function profile matches to <code>6.77 × 10⁻¹⁵</code> (<code>‖u_R(80) − u_R(120)‖ = 6.77 × 10⁻¹⁵</code>). This confirms stable bulk–edge physics — neither a finite-size artifact, nor Left–Right interference, nor numerical error.

---

## 3. Related Pages (Full Bridge Spine)

- [[044] Bridge E2: Right-Edge Majorana Mode — Independent Self-Adjoint Operator](bridge_e2_page.md)
- [[044] Bridge E3 (E1 + E2): Majorana Braiding — Non-Abelian Sign from Mode Exchange](../E3/bridge_e3_page.md)
- [[044] Bridge E3 Analysis: Non-Abelian Statistics and Ivanov Matrix from Majorana Braiding](../E3/bridge_e3_analysis_page.md)
- [[044] Bridge E1: Particle-Hole Symmetry on Hofstadter Cylinder — Zero Mode Search](../E1/bridge_e1_page.md)
- [[044] Bridge E1 Analysis: Majorana Fermion as Spatially Separated Pair](../E1/bridge_e1_analysis_page.md)
- [[044] Bridge E: Majorana Zero Modes from Chern Edge States via Particle-Hole Symmetry](../bridge_e_page.md)
- [[044] Bridge D: Bulk-Edge Correspondence — SL(2, Z) Duality Meets Hofstadter Bulk Zones](../../D/bridge_d_page.md)
- [[044] Bridge D1: Cylinder Edge Test — SL(2, Z) Duality and Chern Edge Modes](../../D/D1/bridge_d1_page.md)
- [[044] Bridge D1 Analysis: Wilson Loops and Majorana Modes from Chern Edge States](../../D/D1/bridge_d1_analysis_page.md)
- [[044] Bridge D2: Edge Entropy vs SL(2, Z) KMS — Kitaev-Preskill Topological Entropy](../../D/D2/bridge_d2_page.md)
- [[044] Bridge D3: Lee-Haldane Entanglement Spectrum — Fractional Quantum Hall Counting](../../D/D3/bridge_d3_page.md)
- [[044] Bridge D3 Analysis: Lee-Haldane Tower and Landau Levels via KMS](../../D/D3/bridge_d3_analysis_page.md)
- [[044] Bridge C: KMS Poles vs. Hofstadter Flat Bands — Spectral Boundary](../../C/bridge_c_page.md)
- [[044] Bridge B: V_odd Galois Motive and Automorphic Form](../../B/bridge_b_page.md)
- [[044] Bridge A: Borcherds Products and Kudla-Millson Theta on K3](../../A/bridge_a_page.md)
- [[041] Pre-Bridge 0: FQH Modular SL(2, Z) Representation and K3 Monodromy](https://app.notion.com/p/43e90e851bce81babc54d77c13df4768)
- [[043] Root for Bridges: Flat Bands and Fractional Hall States via KMS](https://app.notion.com/p/43e90e851bce81968e14f4faae634187)
- [[042] Pre-Root: Hofstadter Butterfly, Chern Flat Bands, and KMS Comparison](https://app.notion.com/p/43e90e851bce81a28fc8f0f0db1de201)
