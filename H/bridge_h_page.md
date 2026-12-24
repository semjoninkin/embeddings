# [044] Bridge H: Jacobi Identities and Theta Functions

Status: Reference page (Reference section — not a bridge).<br>Format: Clean Unicode math, no LaTeX.<br>Related: [[044] Bridge F: KMS States as Generators of Non-Abelian Statistics and Theta Series](https://app.notion.com/p/43e90e851bce815f814ef88d8248021e) · [[041] Pre-Bridge 0: FQH Modular SL(2, Z) Representation and K3 Monodromy](https://app.notion.com/p/43e90e851bce81babc54d77c13df4768) · [[044] Bridge A: Borcherds Products and Kudla-Millson Theta on K3](https://app.notion.com/p/43e90e851bce817384b5dd93f5bb6b1b) · [[044] Bridge D: Bulk-Edge Correspondence — SL(2, Z) Duality Meets Hofstadter Bulk Zones](https://app.notion.com/p/43e90e851bce81b7b8d8f4eb5ad37d90)

---

## 1. The four classical Jacobi theta functions (<code>ϑ₁, ϑ₂, ϑ₃, ϑ₄</code>)

Let <code>q = e^{2πi τ}</code> (<code>Im(τ) > 0</code>, so that <code>q^{1/2} = e^{πi τ}</code>). The four classical Jacobi theta functions are series over a one-dimensional lattice, differing by a shift of the index (<code>n</code> vs <code>n + 1/2</code>) and by the sign <code>(−1)^n</code>:

- <code>ϑ₁(z | τ) = −i ∑_{n ∈ ℤ} (−1)^n q^{(n + 1/2)² / 2} e^{(2n + 1) πi z} = 2 q^{1/8} sin(π z) ∏_{n ≥ 1} (1 − q^n)(1 − e^{2πi z} q^n)(1 − e^{−2πi z} q^n)</code>
- <code>ϑ₂(z | τ) = ∑_{n ∈ ℤ} q^{(n + 1/2)² / 2} e^{(2n + 1) πi z}</code>
- <code>ϑ₃(z | τ) = ∑_{n ∈ ℤ} q^{n² / 2} e^{2n πi z}</code>
- <code>ϑ₄(z | τ) = ∑_{n ∈ ℤ} (−1)^n q^{n² / 2} e^{2n πi z}</code>

The main structural difference:

- <code>ϑ₂, ϑ₃, ϑ₄</code> are even in <code>z</code> (<code>ϑ_j(−z | τ) = +ϑ_j(z | τ)</code>): at <code>z = 0</code> they do not vanish (giving the “theta constants” <code>ϑ_j(0 | τ)</code>), and under the action of the modular group <code>SL(2, ℤ)</code> they are permuted among themselves (<code>T: ϑ₃ ↔ ϑ₄</code>, <code>S: ϑ₂ ↔ ϑ₄</code>), corresponding to the three spin structures without a zero mode (<code>NS–NS</code>, <code>NS–R</code>, <code>R–NS</code>).
- <code>ϑ₁(z | τ)</code> is the only odd one (<code>ϑ₁(−z | τ) = −ϑ₁(z | τ)</code>): at <code>z = 0</code> (and at every lattice point <code>z ∈ ℤ + τ ℤ</code> on the torus) it has a simple zero with a phase winding of <code>2π</code> around the zero. Under the action of <code>SL(2, ℤ)</code> it does not turn into <code>ϑ₂, ϑ₃, ϑ₄</code>, but remains invariant up to a phase and a factor.

---

## 2. Our vacuum series from <code>Pre-Bridge 0</code> — the even <code>ϑ₃</code>

In [[041] Pre-Bridge 0: FQH Modular SL(2, Z) Representation and K3 Monodromy](https://app.notion.com/p/43e90e851bce81babc54d77c13df4768), the orthogonal vector <code>v = P − S − 2F</code> in the Picard lattice of our K3 has norm <code>|v²| = 4</code>. The theta series of its even rank-1 sublattice <code>Λ = ⟨v⟩</code> is:

- <code>Θ_{⟨v⟩}(q) = ∑_{n ∈ ℤ} q^{2 n²} = 1 + 2 q² + 2 q⁸ + 2 q¹⁸ + … = ϑ₃(0 | 4τ)</code>

That is, the numerator of the vacuum character <code>χ₀(τ) = Θ_{⟨v⟩}(q) / η(τ)</code> of the topological order <code>U(1)₄</code> is precisely the even Jacobi theta function <code>ϑ₃</code> (the vacuum sector without a zero mode).

---

## 3. The role of <code>ϑ₁</code>: point topological defects, Majorana quasiparticles, and K3

- Point topological defects on the torus: any quasi-periodic wave function on the torus that is required to vanish at a defect point <code>z = z₀</code> with a vortex phase winding of <code>2π</code> is built from <code>ϑ₁(z − z₀ | τ)</code>. In the fractional quantum Hall effect on the torus, the flat factor <code>∏_{i < j} (z_i − z_j)</code> is replaced by <code>∏_{i < j} ϑ₁(z_i − z_j | τ)</code> — each zero of <code>ϑ₁</code> defines a localized defect / quasiparticle.
- Majorana zero modes in the Ramond–Ramond sector (<code>R–R</code>): for a free fermion with periodic boundary conditions along both cycles of the torus, <code>Tr_R((−1)^F q^{L₀ − c/24}) = ϑ₁(0 | τ) / η(τ) = 0</code>. The vanishing at <code>z = 0</code> is caused precisely by the Majorana zero mode (<code>E = 0</code>, as in [[044] Bridge E3 (E1 + E2): Majorana Braiding — Non-Abelian Sign from Mode Exchange](https://app.notion.com/p/43e90e851bce815fb871f4e119e20c17)): the paired states <code>+1</code> and <code>−1</code> cancel until a defect/twist <code>z ≠ 0</code> or a derivative with respect to <code>z</code> is added.
- K3 surfaces ([[044] Bridge A: Borcherds Products and Kudla-Millson Theta on K3](https://app.notion.com/p/43e90e851bce817384b5dd93f5bb6b1b)): for K3, it is precisely <code>ϑ₁(z | τ)</code> that enters the basic weak Jacobi form <code>ϕ_{−2,1}(τ, z) = −ϑ₁(z | τ)² / η(τ)⁶</code> (the generator of the elliptic genus of K3 and of the Borcherds denominator), where the zeros of <code>ϑ₁</code> define the divisors of special cycles.

---

## 4. Jacobi identities and the decomposition of the theta series of <code>v</code>

Algebraic relations between the four Jacobi functions:

- The famous Jacobi identity (<code>aequatio identica satis abstrusa</code>):<br><code>ϑ₃(0 | τ)⁴ = ϑ₂(0 | τ)⁴ + ϑ₄(0 | τ)⁴</code>
- The identity for the derivative of <code>ϑ₁</code> at zero (relation to the Dedekind function <code>η(τ)</code>):<br><code>∂_z ϑ₁(0 | τ) = π ϑ₂(0 | τ) ϑ₃(0 | τ) ϑ₄(0 | τ) = 2π η(τ)³</code>
- Doubling identities (decomposition of our theta series <code>Θ_{⟨v⟩}(q)</code> from <code>Pre-Bridge 0</code>):
  - <code>Θ_{⟨v⟩}(q) = ϑ₃(0 | 4τ) = (ϑ₃(0 | τ) + ϑ₄(0 | τ)) / 2</code>  (sum over even <code>n = 2m</code>, giving <code>q^{2 m²}</code>)
  - <code>ϑ₂(0 | 4τ) = (ϑ₃(0 | τ) − ϑ₄(0 | τ)) / 2</code>  (sum over odd <code>n = 2m + 1</code>, corresponding to a coset of the lattice)
  - <code>ϑ₃(0 | 2τ)² = (ϑ₃(0 | τ)² + ϑ₄(0 | τ)²) / 2</code> and <code>ϑ₂(0 | 2τ)² = (ϑ₃(0 | τ)² − ϑ₄(0 | τ)²) / 2</code>

These identities directly express the decomposition of the lattice theta series of <code>v</code> (and of the cosets of the discriminant group <code>A_M ≅ ℤ/4ℤ</code>) in terms of the basic theta constants <code>ϑ₂, ϑ₃, ϑ₄</code>, while the derivative <code>∂_z ϑ₁(0 | τ) = 2π η(τ)³</code> connects them to the denominator <code>η(τ)</code> in the character <code>χ₀(τ) = Θ_{⟨v⟩}(q) / η(τ)</code>.

---

## 5. Verified survey sources

1. [Don Zagier — 1-2-3 of Modular Forms (Utrecht Lectures, MPIM Bonn, PDF)](https://people.mpim-bonn.mpg.de/zagier/files/tex/UtrechtLectures/UtBook.pdf) — the classical Jacobi theta series <code>θ(τ) = ∑_{m ∈ ℤ} q^{m²}</code>, transformations at level <code>Γ₀(4)</code>, sums of squares, and the connection with modular forms.
2. [Noam Elkies — Lattices, Linear Codes, and Invariants (Harvard Math 272, PDF)](https://people.math.harvard.edu/~elkies/M272.19/sep04.pdf) — lattice theta series <code>Θ_L(q) = ∑_{x ∈ L} q^{Q(x)/2}</code> from the simplest even lattices up to <code>E₈</code>, the weight <code>rank(L) / 2</code>, and the level.
3. [Wolfram MathWorld — Jacobi Theta Functions](https://mathworld.wolfram.com/JacobiThetaFunctions.html) — a reference for all four functions <code>ϑ₁, ϑ₂, ϑ₃, ϑ₄</code>, the theta constants at <code>z = 0</code>, identities, and differences in notation between textbooks.
4. [Alexei N. Skorobogatov — Mainz Lectures on K3 Surfaces and the Kuga–Satake Variety (Imperial College, PDF)](https://www.ma.ic.ac.uk/~anskor/mainz1.pdf) — the connection between the lattice <code>H²(X, ℤ)</code> of a K3 surface, the Clifford algebra <code>C⁺(P)</code>, and the Kuga–Satake Abelian variety <code>KS_X</code>.

---

## 6. Related Pages (Full Bridge Spine)

- [[044] Bridge F3: KMS Lift on Shimura Varieties and K3 — From Odd Sector Theta 1 to 24 Parabolic Matrices and B24](https://app.notion.com/p/43f90e851bce818da495df8969cf815a)
- [[044] Bridge F2: Odd Sector Theta 2 and Theta 1 — Boundary and Defect Behaviour (Unit Defect)](https://app.notion.com/p/43f90e851bce815abd8fc84bfee50506)
- [[044] Bridge G: Twisted Bilayer Hexagonal Lattices and KMS Theta Structure](https://app.notion.com/p/43e90e851bce817a8137ce1bedfde2c4)
- [[044] Bridge G1 Analysis: Theta One in 2D Bulk vs Theta Three on 1D Edge — Path to B24](https://app.notion.com/p/43e90e851bce81c88c70feb31daee014)
- [[044] Bridge G1: Twisted Bilayer Hexagonal Lattice — Flat Zone and Theta One Vortex](https://app.notion.com/p/43e90e851bce814b9770cb48856aa7fa)
- [[044] Bridge F1: Theta Series from Jacobi Identities — Vacuum Character Decomposition](https://app.notion.com/p/43e90e851bce81f686ead2232cd6dc60)
- [[044] Bridge F: KMS States as Generators of Non-Abelian Statistics and Theta Series](https://app.notion.com/p/43e90e851bce815f814ef88d8248021e)
- [[041] Pre-Bridge 0: FQH Modular SL(2, Z) Representation and K3 Monodromy](https://app.notion.com/p/43e90e851bce81babc54d77c13df4768)
- [[044] Bridge A: Borcherds Products and Kudla-Millson Theta on K3](https://app.notion.com/p/43e90e851bce817384b5dd93f5bb6b1b)
- [[044] Bridge B: V_odd Galois Motive and Automorphic Form](https://app.notion.com/p/43e90e851bce81bab421d26722dd1cf2)
- [[044] Bridge C: KMS Poles vs. Hofstadter Flat Bands — Spectral Boundary](https://app.notion.com/p/43e90e851bce8123ab26d9068d6771c7)
- [[044] Bridge D: Bulk-Edge Correspondence — SL(2, Z) Duality Meets Hofstadter Bulk Zones](https://app.notion.com/p/43e90e851bce81b7b8d8f4eb5ad37d90)
- [[044] Bridge E: Majorana Zero Modes from Chern Edge States via Particle-Hole Symmetry](https://app.notion.com/p/43e90e851bce8130adbbd6bb69a52568)
- [[044] Bridge E3 (E1 + E2): Majorana Braiding — Non-Abelian Sign from Mode Exchange](https://app.notion.com/p/43e90e851bce815fb871f4e119e20c17)
- [[044] Bridge E3 Analysis: Non-Abelian Statistics and Ivanov Matrix from Majorana Braiding](https://app.notion.com/p/43e90e851bce8149b5e7db11f4168396)
- [[043] Root for Bridges: Flat Bands and Fractional Hall States via KMS](https://app.notion.com/p/43e90e851bce81968e14f4faae634187)
- [[042] Pre-Root: Hofstadter Butterfly, Chern Flat Bands, and KMS Comparison](https://app.notion.com/p/43e90e851bce81a28fc8f0f0db1de201)
