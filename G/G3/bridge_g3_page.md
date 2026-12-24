**Status:** Completed — Clean Falsification Test Executed (Zero Free Parameters; `k3_bridge_g3_monodromy_hamiltonian.py`).  
**Format:** Clean Unicode math, no LaTeX.  
**Parent / Reference:** [Bridge G: Twisted Bilayer Hexagonal Lattices and KMS Theta Structure](../bridge_g_page.md) · [Bridge G1: Twisted Bilayer Hexagonal Lattice — Flat Zone and Theta One Vortex](../G1/bridge_g1_page.md) · [Bridge G2: Theta 3 on 1D Boundary of Twisted Bilayer — Bulk-Edge KMS Correspondence](../G2/bridge_g2_page.md) · [Bridge F2: Odd Sector Theta 2 and Theta 1 — Boundary and Defect Behaviour (Unit Defect)](../../F/F2/bridge_f2_page.md) · [Bridge F3: KMS Lift on Shimura Varieties and K3 — From Odd Sector Theta 1 to 24 Parabolic Matrices and B24](../../F/F3/bridge_f3_page.md) · [Pre-Bridge 0: FQH Modular SL(2, Z) Representation and K3 Monodromy](https://app.notion.com/p/43e90e851bce81babc54d77c13df4768)

---

## 1. Thesis of `Bridge G3` (direct falsification check without intermediate theta series and without K3)

The main open question of the `G` series was checked: does **the dynamics of a single model Hamiltonian itself**, that of the chiral twisted bilayer `H_TBG` (`θ₁ = 1.06326°`, `α₁ = 0.58566356`, flat 2D Euclidean hexagonal lattice, moiré torus `τ = e^{2πi/3}`, cylinder `N_y = 24`), directly generate **the monodromy of the braid group `B₂₄`, the 24 Picard–Lefschetz parabolic matrices, and the level `U(1)₄`** — without inserting intermediate theta series and without an external K3 surface?

---

## 2. Verified Numerical Results (Zero Free Parameters)

![](bridge_g3_monodromy_hamiltonian.png)

> **Note to Panel 4 (`2D Phase Portrait of psi_2 Around AB`):** the cyclic color map of the phase `arg(ψ₂)` (`−π…+π`), the contour lines of the amplitude `|ψ₂|` around the zero at the point `AB = (1/3, 2/3)` (white star), and the normalized arrows of the field `(Re ψ₂, Im ψ₂) / |ψ₂|` clearly show one full turn (`360°`, `winding = +1`) of all colors and arrows around the AB point.

### 1) Direct monodromy around the AB point `(1/3, 2/3)` from `H_TBG` (`dim D = 122`, `dim H_TBG = 244`)

- Number of zero modes of the operator `D` at the `K` point: `1` (in the full `H_TBG`: `2`), `E₀(K) = 6.052 × 10⁻¹³`, gap to remote bands `Δ_remote = 0.788087`.

| Loop radius `r` (fraction of the moiré cell) | Winding `winding(ψ₁)` | Winding `winding(ψ₂)` | `min |ψ₂|` on the contour |
| --- | --- | --- | --- |
| `0.02` | `0.000000000000` | `+1.000000000000` | `3.015 × 10⁻²` |
| `0.05` | `0.000000000000` | `+1.000000000000` | `7.537 × 10⁻²` |
| `0.10` | `0.000000000000` | `+1.000000000000` | `1.507 × 10⁻¹` |
| `0.15` | `0.000000000000` | `+1.000000000000` | `2.256 × 10⁻¹` |

The linear growth `min |ψ₂| ∝ r` and the stable winding `+1.000000000000` at all four radii confirm a simple unit vortex (`unit defect` `+1`) on layer 2 directly from `H_TBG`.

### 2) Direct Wilson loops `W(γ₁)`, `W(γ₂)` and their commutator on the Brillouin torus `T²`

- Chern number (Fukui–Hatsugai–Suzuki plaquettes): **`C = +1.000000`**.
- Spectral flow of the Wilson loop `d(W₁)/dk₂`: **`−1.000000`** (`|flow| = 1`, coincides with `|C| = 1`).
- Rank of the flat-band bundle in a single valley: **`1`** (strictly Abelian `U(1)` holonomy).
- Commutator `|W₁ W₂ W₁⁻¹ W₂⁻¹ − 1|`: **`4.441 × 10⁻¹⁶`** (zero within machine precision).

### 3) Direct count of the number of edge branches on the cylinder `N_y = 24`

- Zero modes inside the gap at `k_u = 0` (on both edges combined): **`2`** (that is, exactly **`1`** chiral branch per edge → `c = 1`, level `k = 1`, sector `U(1)₁`).
- For the level `U(1)₄`, **4** independent topological sectors are required (4-fold ground-state degeneracy on `T²`), and for the K3 / `B₂₄` monodromy — **24** singular fibers `I₁` (23 Hurwitz generators `σ₁…σ₂₃`).

### 4) Direct KMS state `Z_H(β) = Tr(e^{−β H})` without intermediate theta series

| Modulus `τ` | `β = 2π Im(τ)` | `Z_TBG(β)` | `Z_rib(|E|, β)` |
| --- | --- | --- | --- |
| `0.3i` | `1.8850` | `4.045578` | `12.611662` |
| `0.5i` | `3.1416` | `2.505525` | `6.557988` |
| `1.0i` | `6.2832` | `2.029378` | `2.763627` |
| `2.0i` | `12.5664` | `2.000149` | `2.038416` |
| `0.25 + 0.3i` | `1.8850` | `4.045578` | `12.611662` |
| `e^{2πi/3}` | `5.4414` | `2.061112` | `3.192146` |

The direct partition function `Z_H(β)` depends only on `Im(τ)` (the points `0.3i` and `0.25 + 0.3i` give identical values), converges monotonically to `2.0` as `β → ∞`, and by itself does not generate the modular action of `SL(2, ℤ)` or `U(1)₄`.

### 5) Honest falsification verdict of `Bridge G3`

- **Confirmed directly from the dynamics of `H_TBG`:** `C = +1.000000`, the unit defect `+1` around AB (`winding = +1.000000000000`), the Wilson spectral flow `|dW₁/dk₂| = 1`, and exactly `1` chiral branch per edge of the cylinder (`c = 1`, `U(1)₁`).
- **Ruled out for a single non-interacting bilayer:** the dynamics of the single Hamiltonian `H_TBG` by itself (without intermediate theta series and without an external K3 surface) gives a **strictly Abelian rank-1 `U(1)` holonomy** (`|W₁ W₂ W₁⁻¹ W₂⁻¹ − 1| = 4.441 × 10⁻¹⁶`) and **does NOT generate** the non-Abelian braid group `B₂₄`, the 24 Picard–Lefschetz parabolic matrices, or the 4-sector level `U(1)₄`.
- **What is physically required to reach `U(1)₄` and `B₂₄`:** additional structure beyond a single non-interacting layer — electron–electron interactions / fractional filling `ν = 1/4` (fractional Chern insulator, reserved in `G5`) and/or a family of 24 independent defects (as in the algebraic construction of [Bridge F3](../../F/F3/bridge_f3_page.md)).

### 6) Unverified hypotheses (remark)

> **Status: unverified working hypothesis (not derived and not verified numerically in `Bridge G3`).**
>
> - **Transition to the 3D bulk, the chiral bobber, and `{7, 3, 3}`:** the chiral bobber (`chiral bobber`, Zhao–Yan–Dong, `arXiv:2607.04266`) and the Schläfli symbol `{7, 3, 3}` (three-dimensional hyperbolic honeycomb) may be connected with the unit vortex `+1` from `Bridge G3` through a transition to the 3D bulk. In 2D, the bobber collapses into an ordinary vortex (the phase makes one full turn of `360°` around the axis), but the third coordinate and the Bloch point, which make the defect a bobber, disappear. The `{7, 3, 3}` geometry is considered as a candidate for the geometry of the 3D bulk in which the bobber could exist in its entirety, rather than as a two-dimensional projection.
> - **Interaction of several defects and non-Abelian monodromy:** a configuration of several defects embedded in a geometric structure may generate a unitary variable that defines a non-Abelian monodromy of the next level; a single isolated defect is insufficient for judging unitarity.
> - **Direction of causality:** the KMS state and non-Abelian statistics should arise from the interaction of defects, and not the other way around.

---

## 3. Full Source Code (`k3_bridge_g3_monodromy_hamiltonian.py`, exact executed code)

Full source code: [`k3_bridge_g3_monodromy_hamiltonian.py`](./k3_bridge_g3_monodromy_hamiltonian.py) · Run log: [`bridge_g3_monodromy_run.txt`](./bridge_g3_monodromy_run.txt)

---

## 4. Related Pages (Full Bridge Spine)

- [Bridge G: Twisted Bilayer Hexagonal Lattices and KMS Theta Structure](../bridge_g_page.md)
- [Bridge G1: Twisted Bilayer Hexagonal Lattice — Flat Zone and Theta One Vortex](../G1/bridge_g1_page.md)
- [Bridge G2: Theta 3 on 1D Boundary of Twisted Bilayer — Bulk-Edge KMS Correspondence](../G2/bridge_g2_page.md)
- [Bridge F2: Odd Sector Theta 2 and Theta 1 — Boundary and Defect Behaviour (Unit Defect)](../../F/F2/bridge_f2_page.md)
- [Bridge F3: KMS Lift on Shimura Varieties and K3 — From Odd Sector Theta 1 to 24 Parabolic Matrices and B24](../../F/F3/bridge_f3_page.md)
- [Reference: Jacobi Identities and Theta Functions](../../H/bridge_h_page.md)
- [Pre-Bridge 0: FQH Modular SL(2, Z) Representation and K3 Monodromy](https://app.notion.com/p/43e90e851bce81babc54d77c13df4768)
- [Root for Bridges: Flat Bands and Fractional Hall States via KMS](https://app.notion.com/p/43e90e851bce81968e14f4faae634187)
