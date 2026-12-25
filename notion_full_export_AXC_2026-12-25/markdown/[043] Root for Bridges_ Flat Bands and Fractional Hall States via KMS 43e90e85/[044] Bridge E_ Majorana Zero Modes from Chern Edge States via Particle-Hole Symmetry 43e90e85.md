# [044] Bridge E: Majorana Zero Modes from Chern Edge States via Particle-Hole Symmetry

> **Status: Bridge E — Experiment 16 (Bridge E1) Completed; Majorana Zero Modes & Spectral** `ℤ₂ = −1` **Pfaffian Verified at** `Φ = 1/4, Δ = 1` **(Zero Free Parameters)**
> **Source of Hypothesis:** [\[044\] Bridge D1: Cylinder Edge Test — SL(2, Z) Duality and Chern Edge Modes](https://app.notion.com/p/43e90e851bce81e2b087f84ba7686d8f) and [\[044\] Bridge D1 Analysis: Wilson Loops and Majorana Modes from Chern Edge States](https://app.notion.com/p/43e90e851bce81c38d00d0311cd360f2).
> This page opens **Bridge E**: testing whether adding particle–hole symmetry (Altland–Zirnbauer class A → class D) on the open-boundary Harper–Hofstadter cylinder edge together with the KMS state yields genuine **Majorana zero modes**.
---
## 1. Unverified Working Hypothesis (Class A → Class D Majorana Edge Modes via KMS)
> **Core Working Hypothesis (Not Yet Tested or Proved):**
> On the open-boundary Harper–Hofstadter cylinder studied in [\[044\] Bridge D1: Cylinder Edge Test — SL(2, Z) Duality and Chern Edge Modes](https://app.notion.com/p/43e90e851bce81e2b087f84ba7686d8f), the gapless edge modes inside the first Chern gap (`|C₀| = 1`) are **complex fermionic chiral modes** belonging to symmetry **class A**, with the chiral branch wrapping the cylinder circumference acting as an embryonic open Wilson contour along the edge (see [\[044\] Bridge D1 Analysis: Wilson Loops and Majorana Modes from Chern Edge States](https://app.notion.com/p/43e90e851bce81c38d00d0311cd360f2)).
> 
> It is hypothesized that introducing **particle–hole symmetry** (`Ξ H_BdG(k_y) Ξ⁻¹ = −H_BdG(−k_y)`, `Ξ² = +1`) — i.e., transitioning from symmetry **class A** to symmetry **class D** (Bogoliubov–de Gennes pairing on the Hofstadter cylinder) — together with the **KMS state** structure studied across [\[044\] Bridge C: KMS Poles vs. Hofstadter Flat Bands — Spectral Boundary](https://app.notion.com/p/43e90e851bce8123ab26d9068d6771c7) and [\[044\] Bridge D: Bulk-Edge Correspondence — SL(2, Z) Duality Meets Hofstadter Bulk Zones](https://app.notion.com/p/43e90e851bce81b7b8d8f4eb5ad37d90), splits / converts the fermionic chiral edge state into **Majorana zero modes on the edge** (with `c = 1/2` chiral Majorana / Ising CFT edge structure and `ℤ₂` fermion-parity invariant). *(Unverified working hypothesis — awaiting clean parameter-free numerical tests.)*
---
## 2. Experimental Setup (Unverified Working Hypothesis — Pre-Script Specification)
> **Status: Experimental Design Recorded Before Execution (Zero Scripts Run Yet)**
> Grounded in [\[044\] Bridge D1: Cylinder Edge Test — SL(2, Z) Duality and Chern Edge Modes](https://app.notion.com/p/43e90e851bce81e2b087f84ba7686d8f) and [\[044\] Bridge D1 Analysis: Wilson Loops and Majorana Modes from Chern Edge States](https://app.notion.com/p/43e90e851bce81c38d00d0311cd360f2).
### 1. Charge-Conjugation (Particle–Hole) Operation: Class A → Class D
- Define the anti-unitary particle–hole symmetry (PHS) operator `Ξ = τ_x K` (complex conjugation `K` combined with Nambu particle–hole exchange `τ_x` and momentum reversal `k_y ↦ −k_y`):
`Ξ H_BdG(k_y) Ξ⁻¹ = −H_BdG(−k_y)`, with `Ξ² = +1`.
- This exact anti-unitary involution promotes the Harper–Hofstadter cylinder Hamiltonian from Altland–Zirnbauer **symmetry class A** (complex fermionic Chern insulator, `ℤ` invariant) to **symmetry class D** (topological superconductor / BdG class, `ℤ₂` Pfaffian invariant on 1D / chiral `ℤ` in 2D).
### 2. Three Core Verification Checks
1. **Existence of a Zero Mode on Each Edge:** Verify an isolated `E = 0` self-conjugate Majorana state (`Ξ |ψ₀⟩ = ±|ψ₀⟩`) localized on the Left edge (`W_L → 1`) and a paired partner localized on the Right edge (`W_R → 1`), with zero bulk states at `E = 0`.
2. **Topological Protection via** `ℤ₂` **Invariant (Replacing the Chern Number):** Verify that the topological protection of the zero mode is governed by the class D `ℤ₂` **invariant** (`ν_{ℤ₂} ∈ {+1, −1}`), rather than the class A Chern number `C₀`.
3. **Robustness Against KMS Thermal Occupation at Finite Temperature:** Test whether the `E = 0` Majorana edge mode remains spectrally isolated and stable under finite-temperature KMS thermal occupation `f_FD(E, β) = 1 / (e^{β E} + 1)` as temperature increases.
### 3. Weak Point / Risk to Guard Against
- On the standard Harper–Hofstadter lattice, **particle–hole symmetry is NOT automatic** — it must be explicitly built into the hopping / BdG pairing matrix.
- **Finite-size artifact risk:** On a finite-width cylinder (`L_x`), Left and Right edge zero modes hybridize with an exponentially small splitting `δE(L_x) ~ e^{−L_x / ξ}`, which can mimic or mask a true `E = 0` mode unless finite-size scaling is explicitly checked.
### 4. Additional Guardrail Hypotheses / Conditions to Enforce Before Writing the Script
- **a) Explicit Parameter-Free PHS-Symmetric Hopping / BdG Matrix:** Construct `H_BdG(k_y)` explicitly with zero free fitting parameters (e.g., canonical unit hoppings and canonical unit pairing amplitude), and verify numerically `‖Ξ H_BdG(k_y) Ξ⁻¹ + H_BdG(−k_y)‖ < 10⁻¹⁵`.
- **b) Finite-Size Artifact Control Across Cylinder Widths:** Compare cylinders of multiple widths (e.g., `L_x = 20, 40, 80, 120`): the zero mode must remain locked at `E = 0` with hybridization splitting `|E_0(L_x)|` decaying monotonically / exponentially as `L_x` grows.
- **c) Spectral Computation of the** `ℤ₂` **Invariant (Never Hard-Coded):** Compute the `ℤ₂` invariant directly from the antisymmetrized BdG spectrum / Pfaffian at the particle–hole invariant momenta `k_y ∈ {0, π}` (`ν_{ℤ₂} = sgn[Pf(A(0)) · Pf(A(π))]`) — never assigned by hand.
- **d) Dedicated Thermal Robustness Test up to** `β_c`**:** Track the thermal KMS occupation and spectral gap separation as temperature increases toward the critical inverse temperature `β_c`, explicitly checking whether the zero mode remains pinned in the gap or dissolves / creeps into the thermally broadened bulk spectrum.
---
## 3. Related Pages (Full Bridge Spine)
- [\[044\] Bridge E1: Particle-Hole Symmetry on Hofstadter Cylinder — Zero Mode Search](https://app.notion.com/p/43e90e851bce819aa781f19da27a8739)
- [\[044\] Bridge E1 Analysis: Majorana Fermion as Spatially Separated Pair](https://app.notion.com/p/43e90e851bce814aaeb4cfe08a221126)
- [\[044\] Bridge E2: Right-Edge Majorana Mode — Independent Self-Adjoint Operator](https://app.notion.com/p/43e90e851bce81569e0dfd19f1e1ca1b)
- [\[044\] Bridge E2 Analysis: Self-Adjointness and Edge Oscillation Origin](https://app.notion.com/p/43e90e851bce81808e82e6d7823b6fc3)
- [\[044\] Bridge E3 (E1 + E2): Majorana Braiding — Non-Abelian Sign from Mode Exchange](https://app.notion.com/p/43e90e851bce815fb871f4e119e20c17)
- [\[044\] Bridge E3 Analysis: Non-Abelian Statistics and Ivanov Matrix from Majorana Braiding](https://app.notion.com/p/43e90e851bce8149b5e7db11f4168396)
- [\[044\] Bridge F: KMS States as Generators of Non-Abelian Statistics and Theta Series](https://app.notion.com/p/43e90e851bce815f814ef88d8248021e)
- [\[044\] Bridge D1: Cylinder Edge Test — SL(2, Z) Duality and Chern Edge Modes](https://app.notion.com/p/43e90e851bce81e2b087f84ba7686d8f)
- [\[044\] Bridge D1 Analysis: Wilson Loops and Majorana Modes from Chern Edge States](https://app.notion.com/p/43e90e851bce81c38d00d0311cd360f2)
- [\[044\] Bridge D: Bulk-Edge Correspondence — SL(2, Z) Duality Meets Hofstadter Bulk Zones](https://app.notion.com/p/43e90e851bce81b7b8d8f4eb5ad37d90)
- [\[044\] Bridge D2: Edge Entropy vs SL(2, Z) KMS — Kitaev-Preskill Topological Entropy](https://app.notion.com/p/43e90e851bce8163b6ebe5d3bf730483)
- [\[044\] Bridge D3: Lee-Haldane Entanglement Spectrum — Fractional Quantum Hall Counting](https://app.notion.com/p/43e90e851bce8199b9f2ce2d2869373b)
- [\[044\] Bridge D3 Analysis: Lee-Haldane Tower and Landau Levels via KMS](https://app.notion.com/p/43e90e851bce8190b59acdebd758788c)
- [\[044\] Bridge C: KMS Poles vs. Hofstadter Flat Bands — Spectral Boundary](https://app.notion.com/p/43e90e851bce8123ab26d9068d6771c7)
- [\[044\] Bridge B: V\_odd Galois Motive and Automorphic Form](https://app.notion.com/p/43e90e851bce81bab421d26722dd1cf2)
- [\[044\] Bridge A: Borcherds Products and Kudla-Millson Theta on K3](https://app.notion.com/p/43e90e851bce817384b5dd93f5bb6b1b)
- [\[041\] Pre-Bridge 0: FQH Modular SL(2, Z) Representation and K3 Monodromy](https://app.notion.com/p/43e90e851bce81babc54d77c13df4768)
- [\[043\] Root for Bridges: Flat Bands and Fractional Hall States via KMS](https://app.notion.com/p/43e90e851bce81968e14f4faae634187)
- [\[042\] Pre-Root: Hofstadter Butterfly, Chern Flat Bands, and KMS Comparison](https://app.notion.com/p/43e90e851bce81a28fc8f0f0db1de201)
- 📄 [\[044\] Bridge E1: Particle-Hole Symmetry on Hofstadter Cylinder — Zero Mode Search](%5B044%5D%20Bridge%20E_%20Majorana%20Zero%20Modes%20from%20Chern%20Edge%20States%20via%20Particle-Hole%20Symmetry%2043e90e85/%5B044%5D%20Bridge%20E1_%20Particle-Hole%20Symmetry%20on%20Hofstadter%20Cylinder%20%E2%80%94%20Zero%20Mode%20Search%2043e90e85.md)
- 📄 [\[044\] Bridge E2: Right-Edge Majorana Mode — Independent Self-Adjoint Operator](%5B044%5D%20Bridge%20E_%20Majorana%20Zero%20Modes%20from%20Chern%20Edge%20States%20via%20Particle-Hole%20Symmetry%2043e90e85/%5B044%5D%20Bridge%20E2_%20Right-Edge%20Majorana%20Mode%20%E2%80%94%20Independent%20Self-Adjoint%20Operator%2043e90e85.md)
- 📄 [\[044\] Bridge E3 (E1 + E2): Majorana Braiding — Non-Abelian Sign from Mode Exchange](%5B044%5D%20Bridge%20E_%20Majorana%20Zero%20Modes%20from%20Chern%20Edge%20States%20via%20Particle-Hole%20Symmetry%2043e90e85/%5B044%5D%20Bridge%20E3%20%28E1%20+%20E2%29_%20Majorana%20Braiding%20%E2%80%94%20Non-Abelian%20Sign%20from%20Mode%20Exchange%2043e90e85.md)
