# [044] Bridge G1 Analysis: Theta One in 2D Bulk vs Theta Three on 1D Edge — Path to B24

Status: Analysis & Unverified Working Hypotheses (based on verified experiment [[044] Bridge G1: Twisted Bilayer Hexagonal Lattice — Flat Zone and Theta One Vortex](https://app.notion.com/p/43e90e851bce814b9770cb48856aa7fa)).<br>Format: Clean Unicode math, no LaTeX.<br>Experiment Page: [[044] Bridge G1: Twisted Bilayer Hexagonal Lattice — Flat Zone and Theta One Vortex](https://app.notion.com/p/43e90e851bce814b9770cb48856aa7fa)

---

## 1. <code>ϑ₁</code> in the 2D flat band of the twisted bilayer (established result of <code>Bridge G1</code>)

In the clean test [[044] Bridge G1: Twisted Bilayer Hexagonal Lattice — Flat Zone and Theta One Vortex](https://app.notion.com/p/43e90e851bce814b9770cb48856aa7fa) (<code>k3_bridge_g_twisted_bilayer.py</code>, zero fitting parameters), at the magic angle <code>θ₁ = 1.06326°</code> (<code>α₁ = 0.58566356</code>, band width <code>max E₀(k) = 2.97 × 10⁻⁸</code>, gap <code>Δ_remote = 0.547143</code>), the odd structure of the type <code>ϑ₁(z | e^{2πi/3})</code> lives directly inside the two-dimensional flat band itself:

- In the Bloch wave function of the flat band, both spinor components vanish simultaneously at the AB-stacking point <code>(u, v) = (1/3, 2/3)</code> (<code>|ψ₁| = 1.69 × 10⁻⁸</code>, <code>|ψ₂| = 2.45 × 10⁻⁸</code>).
- Around this zero, the phase <code>arg ψ₂(r)</code> performs an exact topological winding of <code>+1.000000000000</code> — a point vortex zero that exactly reproduces the behavior of the odd Jacobi theta function <code>ϑ₁</code> on the hexagonal torus <code>τ = e^{2πi/3}</code>.

---

## 2. Why <code>ϑ₃</code> does not emerge from the 2D bulk partition function but lives on the 1D chiral boundary (established boundary)

- When the KMS state <code>ρ_β = e^{−β H} / Z(β)</code> is imposed on the spectrum of the twisted bilayer in the flat band, one obtains the exact entropy <code>S_flat = ln(2) = 0.693147</code> per moiré cell for all <code>β</code>.
- However, the two-dimensional bulk partition function itself, <code>Z_TBG(β) = ∑ 2 cosh(β E_n(k))</code>, at finite <code>β</code> is an entire sum of hyperbolic cosines and does not generate the even modular numerator <code>ϑ₃(0 | 4τ) = (ϑ₃(0 | τ) + ϑ₄(0 | τ)) / 2 = 1 + 2 q² + 2 q⁸ + …</code> from [[044] Bridge F1: Theta Series from Jacobi Identities — Vacuum Character Decomposition](https://app.notion.com/p/43e90e851bce81f686ead2232cd6dc60).
- This exactly repeats the spectral boundary established for the Hofstadter lattice in [[044] Bridge C: KMS Poles vs. Hofstadter Flat Bands — Spectral Boundary](https://app.notion.com/p/43e90e851bce8123ab26d9068d6771c7) and [[044] Bridge D: Bulk-Edge Correspondence — SL(2, Z) Duality Meets Hofstadter Bulk Zones](https://app.notion.com/p/43e90e851bce81b7b8d8f4eb5ad37d90): the even modular series <code>ϑ₃</code> appears only on the one-dimensional chiral boundary (<code>c = 1</code> CFT), whereas the odd <code>ϑ₁</code> lives in the 2D bulk of the flat Chern band.

---

## 3. Working hypothesis: <code>ϑ₁</code> and <code>ϑ₃</code> as two sections of a single modular structure

> Status: unverified working hypothesis.

- <code>ϑ₁</code> (in the 2D bulk of the flat band) and <code>ϑ₃</code> (on the 1D chiral boundary) are not two independent objects, but two different sections of one and the same modular Jacobi structure (in [[044] Bridge F1: Theta Series from Jacobi Identities — Vacuum Character Decomposition](https://app.notion.com/p/43e90e851bce81f686ead2232cd6dc60) it was already verified to <code>10⁻¹⁶</code> that <code>ϑ₃</code> turns into <code>ϑ₁</code> by shifting the argument by the torus half-period <code>(1 + τ)/2</code>, while <code>∂_z ϑ₁(0 | τ) = 2π η(τ)³</code> rigidly connects <code>ϑ₁</code> with the denominator of the character <code>χ₀ = Θ_{⟨v⟩} / η</code>).
- The 2D flat band (with <code>ϑ₁</code> vortex zeros and entropy <code>ln 2</code>) and the 1D chiral boundary (with the vacuum character <code>ϑ₃ / η</code>) may be connected through one and the same KMS state by means of the bulk–boundary correspondence (<code>Bridge D</code> + <code>Bridge F</code>).

---

## 4. Unverified hypothesis of a connection with the elliptic K3 and the braid group <code>B₂₄</code>

> Status: unverified working hypothesis (not proven and not derived from the material).

- The monodromy of the braid group <code>B₂₄</code> from [[041] Pre-Bridge 0: FQH Modular SL(2, Z) Representation and K3 Monodromy](https://app.notion.com/p/43e90e851bce81babc54d77c13df4768) (acting in the 4-dimensional modular representation <code>U(1)₄</code> at <code>SL(2, ℤ)</code> level 4) may turn out to be the geometric action of the same braiding / vortex topology that, in the real space of the material, generates <code>ϑ₁</code>-type vortex zeros (and the non-Abelian braiding of Majoranas in [[044] Bridge E3 Analysis: Non-Abelian Statistics and Ivanov Matrix from Majorana Braiding](https://app.notion.com/p/43e90e851bce8149b5e7db11f4168396)).
- A direct bridge from the 2D twisted bilayer to the 24 singular fibers <code>I₁</code> of the elliptic K3 and the Picard lattice is still absent and requires a separate numerical and algebraic test.

---

## 5. Honest limitation

- The twist angle <code>θ</code> is an external physical control parameter of the material, not a fitting parameter (all graphene constants are fixed in advance, and the magic angle <code>1.06326°</code> is found by itself).
- At the same time, the derivation of the braid group <code>B₂₄</code> and the K3 monodromy from the Hamiltonian of the twisted bilayer is NOT yet proven: the current <code>Bridge G1</code> experiment confirmed only the flat band, the <code>ϑ₁</code>-type vortex zero <code>+1</code>, the entropy <code>ln(2)</code>, and the “2D bulk vs 1D boundary” boundary for KMS.

---

## 6. Related Pages (Full Bridge Spine)

- [[044] Bridge G: Twisted Bilayer Hexagonal Lattices and KMS Theta Structure](https://app.notion.com/p/43e90e851bce817a8137ce1bedfde2c4)
- [[044] Bridge G1: Twisted Bilayer Hexagonal Lattice — Flat Zone and Theta One Vortex](https://app.notion.com/p/43e90e851bce814b9770cb48856aa7fa)
- [[044] Bridge F: KMS States as Generators of Non-Abelian Statistics and Theta Series](https://app.notion.com/p/43e90e851bce815f814ef88d8248021e)
- [[044] Bridge F1: Theta Series from Jacobi Identities — Vacuum Character Decomposition](https://app.notion.com/p/43e90e851bce81f686ead2232cd6dc60)
- [[044] Bridge H: Jacobi Identities and Theta Functions](https://app.notion.com/p/43e90e851bce818d8e62f5655c0d639f)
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
