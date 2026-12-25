# [044] Bridge E2 Analysis: Self-Adjointness and Edge Oscillation Origin

> **Status: Theoretical & Diagnostic Analysis of Verified Results on Bridge E2**
> This analysis page accompanies [\[044\] Bridge E2: Right-Edge Majorana Mode — Independent Self-Adjoint Operator](https://app.notion.com/p/43e90e851bce81569e0dfd19f1e1ca1b) and [\[044\] Bridge E: Majorana Zero Modes from Chern Edge States via Particle-Hole Symmetry](https://app.notion.com/p/43e90e851bce8130adbbd6bb69a52568), explaining the meaning of independent self-adjointness and the exact physical origin of the Right-edge oscillation observed in the `Bridge E2` plot.
---
## 1. Independent Self-Adjointness (`γ_R = γ_R†`)
- **Operator Equals Its Own Adjoint:** In [\[044\] Bridge E2: Right-Edge Majorana Mode — Independent Self-Adjoint Operator](https://app.notion.com/p/43e90e851bce81569e0dfd19f1e1ca1b), the isolated Right-edge mode satisfies `γ_R = γ_R†` (`‖Ξ ψ_R − ψ_R‖ = 3.42 × 10⁻¹⁵`, `u_R(x) = v_R*(x)` point-for-point with residual `2.42 × 10⁻¹⁵`, and `{γ_R, γ_R†} = 2.000000`) independently of the Left-edge mode `γ_L`.
- **Guaranteed Real Spectrum:** Because the operator is self-adjoint (Hermitian / particle–hole self-conjugate), its eigenvalues are **strictly real** rather than occurring in complex conjugate pairs — and the zero-energy eigenvalue `E_R = 0` (`+1.57 × 10⁻¹⁷` at `L_x = 80`) is topologically pinned without any Left–Right Dirac combination.
---
## 2. Physical Origin of the Right-Edge Oscillation (Not a Bug)
Both panels of the `Bridge E2` plot have the **spatial lattice coordinate** `x` along the cylinder on the horizontal axis (`x = 0..79` on the left; zoomed to the last 12 Right-edge sites `x ∈ [68, 79]` on the right). The pronounced oscillation at the right end of the plot is a **genuine physical lattice–magnetic effect**:
1. **Lattice Friedel-Type Sign Alternation (**`k_F` **Oscillation):** The zero-mode wave function of `H_BdG ψ_R = 0` alternates sign between neighboring lattice sites (`2 Im u_R(x − 1) = −V(x) Im u_R(x)` at `k_y = 0, t_x = Δ = 1`, where `V(x) = 2 cos(π x / 2) + 1.85`). Because the wave-function envelope grows exponentially toward the Right boundary `x = 79` (`ξ_R = 0.8997`), these sign flips are microscopic in the bulk and become visually prominent only right at the edge — jumping from `+0.475` **(**`x = 78`**) to** `−0.514` **(**`x = 79`**)** (approximately `+0.48` to `−0.51`).
2. **Period-4 Hofstadter Magnetic Supercell (**`Φ = 1/4`**):** The magnetic flux `Φ = 1/4` imposes a periodic on-site potential `V(x)` with period `q = 4` sites (`+3.85, +1.85, −0.15, +1.85`), producing the period-4 staircase visible on the left log-scale density plot and the 4-site amplitude modulation on the right spinor plot.
3. **Finite-Size Invariance Check (**`L_x = 80` **vs.** `L_x = 120`**):** Comparing cylinders of width `L_x = 80` and `L_x = 120` shows that on the last 12 sites near the Right boundary, the entire oscillatory wave-function profile matches to `6.77 × 10⁻¹⁵` (`‖u_R(80) − u_R(120)‖ = 6.77 × 10⁻¹⁵`). This confirms stable bulk–edge physics — neither a finite-size artifact, nor Left–Right interference, nor numerical error.
---
## 3. Related Pages (Full Bridge Spine)
- [\[044\] Bridge E2: Right-Edge Majorana Mode — Independent Self-Adjoint Operator](https://app.notion.com/p/43e90e851bce81569e0dfd19f1e1ca1b)
- [\[044\] Bridge E3 (E1 + E2): Majorana Braiding — Non-Abelian Sign from Mode Exchange](https://app.notion.com/p/43e90e851bce815fb871f4e119e20c17)
- [\[044\] Bridge E3 Analysis: Non-Abelian Statistics and Ivanov Matrix from Majorana Braiding](https://app.notion.com/p/43e90e851bce8149b5e7db11f4168396)
- [\[044\] Bridge E1: Particle-Hole Symmetry on Hofstadter Cylinder — Zero Mode Search](https://app.notion.com/p/43e90e851bce819aa781f19da27a8739)
- [\[044\] Bridge E1 Analysis: Majorana Fermion as Spatially Separated Pair](https://app.notion.com/p/43e90e851bce814aaeb4cfe08a221126)
- [\[044\] Bridge E: Majorana Zero Modes from Chern Edge States via Particle-Hole Symmetry](https://app.notion.com/p/43e90e851bce8130adbbd6bb69a52568)
- [\[044\] Bridge D: Bulk-Edge Correspondence — SL(2, Z) Duality Meets Hofstadter Bulk Zones](https://app.notion.com/p/43e90e851bce81b7b8d8f4eb5ad37d90)
- [\[044\] Bridge D1: Cylinder Edge Test — SL(2, Z) Duality and Chern Edge Modes](https://app.notion.com/p/43e90e851bce81e2b087f84ba7686d8f)
- [\[044\] Bridge D1 Analysis: Wilson Loops and Majorana Modes from Chern Edge States](https://app.notion.com/p/43e90e851bce81c38d00d0311cd360f2)
- [\[044\] Bridge D2: Edge Entropy vs SL(2, Z) KMS — Kitaev-Preskill Topological Entropy](https://app.notion.com/p/43e90e851bce8163b6ebe5d3bf730483)
- [\[044\] Bridge D3: Lee-Haldane Entanglement Spectrum — Fractional Quantum Hall Counting](https://app.notion.com/p/43e90e851bce8199b9f2ce2d2869373b)
- [\[044\] Bridge D3 Analysis: Lee-Haldane Tower and Landau Levels via KMS](https://app.notion.com/p/43e90e851bce8190b59acdebd758788c)
- [\[044\] Bridge C: KMS Poles vs. Hofstadter Flat Bands — Spectral Boundary](https://app.notion.com/p/43e90e851bce8123ab26d9068d6771c7)
- [\[044\] Bridge B: V\_odd Galois Motive and Automorphic Form](https://app.notion.com/p/43e90e851bce81bab421d26722dd1cf2)
- [\[044\] Bridge A: Borcherds Products and Kudla-Millson Theta on K3](https://app.notion.com/p/43e90e851bce817384b5dd93f5bb6b1b)
- [\[041\] Pre-Bridge 0: FQH Modular SL(2, Z) Representation and K3 Monodromy](https://app.notion.com/p/43e90e851bce81babc54d77c13df4768)
- [\[043\] Root for Bridges: Flat Bands and Fractional Hall States via KMS](https://app.notion.com/p/43e90e851bce81968e14f4faae634187)
- [\[042\] Pre-Root: Hofstadter Butterfly, Chern Flat Bands, and KMS Comparison](https://app.notion.com/p/43e90e851bce81a28fc8f0f0db1de201)
