**Status:** Completed — Clean Test Executed (Zero Free Parameters; `k3_bridge_f2_odd_sector.py`).  
**Format:** Clean Unicode math, no LaTeX.  
**Parent / Reference:** [Bridge F: KMS States as Generators of Non-Abelian Statistics and Theta Series](../bridge_f_page.md) · [Bridge F1: Theta Series from Jacobi Identities — Vacuum Character Decomposition](../F1/bridge_f1_page.md) · [Reference: Jacobi Identities and Theta Functions](../../H/bridge_h_page.md) · [Pre-Bridge 0: FQH Modular SL(2, Z) Representation and K3 Monodromy](https://app.notion.com/p/43e90e851bce81babc54d77c13df4768)

---

## 1. Working hypothesis and setup of the clean test (zero free parameters)

In [Bridge F1](../F1/bridge_f1_page.md), the vacuum theta series `Θ_{⟨v⟩}(q)` from [Pre-Bridge 0](https://app.notion.com/p/43e90e851bce81babc54d77c13df4768) was decomposed as `θ₀(τ) = (ϑ₃(0 | τ) + ϑ₄(0 | τ)) / 2`, and in [Bridge G1](../../G/G1/bridge_g1_page.md), in the flat band of the twisted bilayer at the verified magic angle `θ₁ = 1.06326°` (`α₁ = 0.58566356`), a vortex zero with phase winding `+1` was found at the AB-stacking point `(1/3, 2/3)`.

In `Bridge F2`, with not a single free parameter, the following were checked:
1. Whether the decompositions of the odd and complementary `U(1)₄` sectors — `θ₂(τ) = (ϑ₃(0 | τ) − ϑ₄(0 | τ)) / 2`, `θ₁(τ) = θ₃(τ) = ϑ₂(0 | τ) / 2`, the half-period shift `ϑ₃(z + (1 + τ)/2 | τ) = i q^{−1/8} e^{−iπ z} ϑ₁(z | τ)`, and the identity `∂_z ϑ₁(0 | τ) = 2π η(τ)³` — hold at all **six points of the upper half-plane** from `Bridge F1` (`0.3i`, `0.5i`, `1.0i`, `2.0i`, `0.25 + 0.3i`, and the hexagonal torus `τ = e^{2πi/3}`).
2. What the behavior of the zeros and the phase winding of `ϑ₁(z | e^{2πi/3})` and `ϑ₂(z | e^{2πi/3})` is on the boundary and at the special points of the hexagonal torus.
3. How the shifted odd function `ϑ₁(z − z_AB | e^{2πi/3})` relates to the Bloch wave function `ψ₂(r)` from `Bridge G1` (`α₁ = 0.58566356`, `θ₁ = 1.06326°`) — on the cell boundary and over the entire 2D bulk — and whether the odd sector gives direct access to the `B₂₄` monodromy.

---

## 2. Verified Numerical Results (Zero Free Parameters)

![](bridge_f2_odd_sector.png)

### A. Comparison of the sectors `θ₂`, `θ₁` and of the shift `ϑ₃ → ϑ₁` at all 6 points of `Bridge F1`

| Modulus `τ` | Rel. error `θ₂ = (ϑ₃ − ϑ₄)/2` | Rel. error `θ₁ = ϑ₂/2` | Rel. error of the shift `ϑ₃ → ϑ₁` | Rel. error `∂_z ϑ₁(0) = 2π η³` |
| --- | --- | --- | --- | --- |
| `0.3i` | `2.848 × 10⁻¹⁶` | `0.000` | `2.409 × 10⁻¹⁶` | `6.368 × 10⁻¹⁶` |
| `0.5i` | `1.335 × 10⁻¹⁶` | `1.576 × 10⁻¹⁶` | `4.118 × 10⁻¹⁶` | `1.443 × 10⁻¹⁵` |
| `1.0i` | `1.606 × 10⁻¹⁵` | `0.000` | `4.518 × 10⁻¹⁶` | `3.118 × 10⁻¹⁶` |
| `2.0i` | `1.881 × 10⁻¹⁴` | `1.335 × 10⁻¹⁶` | `3.652 × 10⁻¹⁶` | `5.100 × 10⁻¹⁶` |
| `0.25 + 0.3i` | `0.000` | `1.390 × 10⁻¹⁶` | `6.048 × 10⁻¹⁶` | `4.852 × 10⁻¹⁶` |
| `e^{2πi/3}` (hexagonal torus) | `7.274 × 10⁻¹⁶` | `0.000` | `3.778 × 10⁻¹⁶` | `8.712 × 10⁻¹⁶` |

- **Maximum relative errors over all 6 points:** `θ₂`: **`1.881 × 10⁻¹⁴`**, `θ₁`: **`1.576 × 10⁻¹⁶`**, shift `ϑ₃ → ϑ₁`: **`6.048 × 10⁻¹⁶`**, `∂_z ϑ₁(0) = 2π η³`: **`1.443 × 10⁻¹⁵`**. All decompositions hold to machine precision without a single correction.
- On the hexagonal torus `τ = e^{2πi/3}`: `|θ₀| = 1.00003756`, `|θ₂| = 0.13165744`, `|θ₁| = |θ₃| = 0.50433342` (ratios `|θ₂ / θ₀| = 0.13165250`, `|θ₁ / θ₀| = 0.50431448`).

### B. Boundary and defect behavior on the hexagonal torus `τ = e^{2πi/3}` and comparison with `Bridge G1` (`θ₁ = 1.06326°`)

- **Exact zeros at the special points of the torus:**
  - `ϑ₁` vanishes at the AA origin `(0, 0)`: `|ϑ₁(0)| = 2.55 × 10⁻¹⁷`, phase winding around `z = 0`: **`+1.000000000000`**.
  - `ϑ₂` vanishes at the half-period `(1/2, 0)`: `|ϑ₂(1/2)| = 9.31 × 10⁻¹⁷`.
  - `ϑ₃` vanishes at the half-period `(1/2, 1/2)`: `|ϑ₃((1+τ)/2)| = 1.36 × 10⁻¹⁶`.
- **Comparison at the AB-stacking point `(1/3, 2/3)` at the magic angle of `Bridge G1` (`θ₁ = 1.06326°`, `α₁ = 0.58566356`):**
  - Both the shifted `ϑ₁(z − z_AB | e^{2πi/3})` and the Bloch wave function `ψ₂(r)` from `Bridge G1` (`|ψ₂(AB)| = 2.452 × 10⁻⁸`) give the identical topological vortex **`+1.000000000000`** at the AB point.
  - **Along the boundary of the moiré cell `v = 0`:** the correlation of the normalized profile `|ψ₂(u, 0)|` with the covariant `|ϑ₁(z − z_AB | e^{2πi/3})| · exp(−π Im(z)² / Im(τ))` is **`+0.993749`** (`99.4%`).
  - **Honest correction in the 2D bulk:** over the entire two-dimensional moiré cell, the correlation of `|ψ₂(u, v)|` with the “bare” covariant `|ϑ₁(z − z_AB)|` is **`+0.550027`**. The reason is physically and mathematically exact: `ϑ₁(z − z_AB)` defines the **exact holomorphic zero and the vortex `+1`**, but the Bloch function `ψ_K(r)` itself also contains a smooth non-vanishing periodic modulation (density localization in the AA-stacking region), which cancels only in the ratio `ψ_k(r) / ψ_K(r)`.

### C. Honest conclusion on the connection with the `B₂₄` monodromy

> **Status: the connection with `B₂₄` is NOT proven and NOT derived from the odd sector.**

- The odd sector (`θ₂`, `θ₁ = θ₃`, `ϑ₁`), to machine precision (`10⁻¹⁴–10⁻¹⁶`), fixes the level-4 structure (`U(1)₄`) and the exact vortex defect `+1` at the AB-stacking point of the `Bridge G1` flat band.
- However, the odd sector by itself **does not generate** the 24 singular fibers `I₁` of the elliptic K3 or the action of the braid group `B₂₄` — this connection remains an unverified working hypothesis (reserved for `Bridge G3`).

---

## 3. Full Source Code (`k3_bridge_f2_odd_sector.py`, exact executed code)

Full source code: [`k3_bridge_f2_odd_sector.py`](./k3_bridge_f2_odd_sector.py) · Run log: [`bridge_f2_odd_sector_run.txt`](./bridge_f2_odd_sector_run.txt)

---

## 4. Related Pages (Full Bridge Spine)

- [Bridge F: KMS States as Generators of Non-Abelian Statistics and Theta Series](../bridge_f_page.md)
- [Bridge F1: Theta Series from Jacobi Identities — Vacuum Character Decomposition](../F1/bridge_f1_page.md)
- [Bridge G: Twisted Bilayer Hexagonal Lattices and KMS Theta Structure](../../G/bridge_g_page.md)
- [Bridge G1: Twisted Bilayer Hexagonal Lattice — Flat Zone and Theta One Vortex](../../G/G1/bridge_g1_page.md)
- [Bridge G1 Analysis: Theta One in 2D Bulk vs Theta Three on 1D Edge — Path to B24](../../G/G1/bridge_g1_analysis_page.md)
- [Reference: Jacobi Identities and Theta Functions](../../H/bridge_h_page.md)
- [Bridge E: Majorana Zero Modes from Chern Edge States via Particle-Hole Symmetry](../../E/bridge_e_page.md)
- [Bridge E1: Particle-Hole Symmetry on Hofstadter Cylinder — Zero Mode Search](../../E/E1/bridge_e1_page.md)
- [Bridge E1 Analysis: Majorana Fermion as Spatially Separated Pair](../../E/E1/bridge_e1_analysis_page.md)
- [Bridge E2: Right-Edge Majorana Mode — Independent Self-Adjoint Operator](../../E/E2/bridge_e2_page.md)
- [Bridge E2 Analysis: Self-Adjointness and Edge Oscillation Origin](../../E/E2/bridge_e2_analysis_page.md)
- [Bridge E3 (E1 + E2): Majorana Braiding — Non-Abelian Sign from Mode Exchange](../../E/E3/bridge_e3_page.md)
- [Bridge E3 Analysis: Non-Abelian Statistics and Ivanov Matrix from Majorana Braiding](../../E/E3/bridge_e3_analysis_page.md)
- [Bridge D: Bulk-Edge Correspondence — SL(2, Z) Duality Meets Hofstadter Bulk Zones](../../D/bridge_d_page.md)
- [Bridge D1: Cylinder Edge Test — SL(2, Z) Duality and Chern Edge Modes](../../D/D1/bridge_d1_page.md)
- [Bridge D1 Analysis: Wilson Loops and Majorana Modes from Chern Edge States](../../D/D1/bridge_d1_analysis_page.md)
- [Bridge D2: Edge Entropy vs SL(2, Z) KMS — Kitaev-Preskill Topological Entropy](../../D/D2/bridge_d2_page.md)
- [Bridge D3: Lee-Haldane Entanglement Spectrum — Fractional Quantum Hall Counting](../../D/D3/bridge_d3_page.md)
- [Bridge D3 Analysis: Lee-Haldane Tower and Landau Levels via KMS](../../D/D3/bridge_d3_analysis_page.md)
- [Bridge C: KMS Poles vs. Hofstadter Flat Bands — Spectral Boundary](../../C/bridge_c_page.md)
- [Bridge B: V_odd Galois Motive and Automorphic Form](../../B/bridge_b_page.md)
- [Bridge A: Borcherds Products and Kudla-Millson Theta on K3](../../A/bridge_a_page.md)
- [Pre-Bridge 0: FQH Modular SL(2, Z) Representation and K3 Monodromy](https://app.notion.com/p/43e90e851bce81babc54d77c13df4768)
- [Root for Bridges: Flat Bands and Fractional Hall States via KMS](https://app.notion.com/p/43e90e851bce81968e14f4faae634187)
- [Pre-Root: Hofstadter Butterfly, Chern Flat Bands, and KMS Comparison](https://app.notion.com/p/43e90e851bce81a28fc8f0f0db1de201)
