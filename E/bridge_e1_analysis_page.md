# [044] Bridge E1 Analysis: Majorana Fermion as Spatially Separated Pair

> Status: Theoretical Remark on Verified Results of Bridge E1<br>This analysis note accompanies [[044] Bridge E1: Particle-Hole Symmetry on Hofstadter Cylinder — Zero Mode Search](https://app.notion.com/p/43e90e851bce819aa781f19da27a8739) and [[044] Bridge E: Majorana Zero Modes from Chern Edge States via Particle-Hole Symmetry](https://app.notion.com/p/43e90e851bce8130adbbd6bb69a52568), clarifying the physical structure of the paired edge Majorana zero modes observed at <code>Φ = 1/4, Δ = 1</code>.

---

## 1. Core Remark: Spatially Separated Majorana Pair & Topological Protection

- Self-Conjugate Edge Mode (<code>γ = γ†</code>) Is Half a Fermion: Each isolated zero mode measured on an edge of the Hofstadter–BdG cylinder in [[044] Bridge E1: Particle-Hole Symmetry on Hofstadter Cylinder — Zero Mode Search](https://app.notion.com/p/43e90e851bce819aa781f19da27a8739) (<code>W_L = 0.999767</code> on the Left edge and <code>W_R = 0.999767</code> on the Right edge, each with exact self-conjugacy <code>|⟨ψ | Ξ | ψ⟩| = 1.000000</code>) is a self-conjugate Majorana operator <code>γ_L = γ_L†</code>, <code>γ_R = γ_R†</code> — i.e., half of a complex fermionic degree of freedom.
- Complete Fermion = Non-Local Left + Right Pair: A full fermionic operator is formed only by pairing the Left zero mode <code>γ_L</code> on one edge with the Right zero mode <code>γ_R</code> on the opposite edge (carrying opposite chirality):<br><code>c = (γ_L + i γ_R) / 2</code>, <code>c† = (γ_L − i γ_R) / 2</code>, <code>{c, c†} = 1</code>.<br>This single non-local Dirac fermion spans a 2-dimensional fermion-parity Hilbert space (<code>n = c† c ∈ {0, 1}</code>), which directly accounts for the exact <code>S_0 = ln(2) = 0.693147</code> zero-mode entropy measured in <code>Bridge E1</code> (<code>(1/2) ln 2</code> per spatially separated Majorana edge).
- Spatial Separation = Topological Protection: Because <code>γ_L</code> and <code>γ_R</code> are localized on opposite boundaries of the cylinder separated by the gapped bulk (<code>E_next = 0.4200</code>), no local perturbation on a single edge can lift or annihilate the zero mode. Destroying the pair requires coupling the two opposite edges across the entire bulk, whose tunneling amplitude decays exponentially with cylinder width <code>L_x</code> — directly matching the <code>Bridge E1</code> finite-size scaling <code>|E_0(L_x)|</code>: <code>1.48×10⁻⁵ (L_x = 20) → 4.25×10⁻¹⁰ (L_x = 40) → 1.18×10⁻¹⁴ (L_x = 60) → 1.02×10⁻¹⁵ (L_x = 80)</code>.

---

## 2. Related Pages (Full Bridge Spine)

- [[044] Bridge E1: Particle-Hole Symmetry on Hofstadter Cylinder — Zero Mode Search](https://app.notion.com/p/43e90e851bce819aa781f19da27a8739)
- [[044] Bridge E2: Right-Edge Majorana Mode — Independent Self-Adjoint Operator](https://app.notion.com/p/43e90e851bce81569e0dfd19f1e1ca1b)
- [[044] Bridge E2 Analysis: Self-Adjointness and Edge Oscillation Origin](https://app.notion.com/p/43e90e851bce81808e82e6d7823b6fc3)
- [[044] Bridge E3 (E1 + E2): Majorana Braiding — Non-Abelian Sign from Mode Exchange](https://app.notion.com/p/43e90e851bce815fb871f4e119e20c17)
- [[044] Bridge E3 Analysis: Non-Abelian Statistics and Ivanov Matrix from Majorana Braiding](https://app.notion.com/p/43e90e851bce8149b5e7db11f4168396)
- [[044] Bridge E: Majorana Zero Modes from Chern Edge States via Particle-Hole Symmetry](https://app.notion.com/p/43e90e851bce8130adbbd6bb69a52568)
- [[044] Bridge D: Bulk-Edge Correspondence — SL(2, Z) Duality Meets Hofstadter Bulk Zones](https://app.notion.com/p/43e90e851bce81b7b8d8f4eb5ad37d90)
- [[044] Bridge D1: Cylinder Edge Test — SL(2, Z) Duality and Chern Edge Modes](https://app.notion.com/p/43e90e851bce81e2b087f84ba7686d8f)
- [[044] Bridge D1 Analysis: Wilson Loops and Majorana Modes from Chern Edge States](https://app.notion.com/p/43e90e851bce81c38d00d0311cd360f2)
- [[044] Bridge D2: Edge Entropy vs SL(2, Z) KMS — Kitaev-Preskill Topological Entropy](https://app.notion.com/p/43e90e851bce8163b6ebe5d3bf730483)
- [[044] Bridge D3: Lee-Haldane Entanglement Spectrum — Fractional Quantum Hall Counting](https://app.notion.com/p/43e90e851bce8199b9f2ce2d2869373b)
- [[044] Bridge D3 Analysis: Lee-Haldane Tower and Landau Levels via KMS](https://app.notion.com/p/43e90e851bce8190b59acdebd758788c)
- [[044] Bridge C: KMS Poles vs. Hofstadter Flat Bands — Spectral Boundary](https://app.notion.com/p/43e90e851bce8123ab26d9068d6771c7)
- [[044] Bridge B: V_odd Galois Motive and Automorphic Form](https://app.notion.com/p/43e90e851bce81bab421d26722dd1cf2)
- [[044] Bridge A: Borcherds Products and Kudla-Millson Theta on K3](https://app.notion.com/p/43e90e851bce817384b5dd93f5bb6b1b)
- [[041] Pre-Bridge 0: FQH Modular SL(2, Z) Representation and K3 Monodromy](https://app.notion.com/p/43e90e851bce81babc54d77c13df4768)
- [[043] Root for Bridges: Flat Bands and Fractional Hall States via KMS](https://app.notion.com/p/43e90e851bce81968e14f4faae634187)
- [[042] Pre-Root: Hofstadter Butterfly, Chern Flat Bands, and KMS Comparison](https://app.notion.com/p/43e90e851bce81a28fc8f0f0db1de201)
