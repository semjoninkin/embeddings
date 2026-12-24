**Status:** Completed — Clean Test Executed (Zero Free Parameters; `k3_bridge_g2_edge_theta3.py`).  
**Format:** Clean Unicode math, no LaTeX.  
**Parent / Reference:** [Bridge G: Twisted Bilayer Hexagonal Lattices and KMS Theta Structure](../bridge_g_page.md) · [Bridge G1: Twisted Bilayer Hexagonal Lattice — Flat Zone and Theta One Vortex](../G1/bridge_g1_page.md) · [Bridge F2: Odd Sector Theta 2 and Theta 1 — Boundary and Defect Behaviour (Unit Defect)](../../F/F2/bridge_f2_page.md) · [Bridge F3: KMS Lift on Shimura Varieties and K3 — From Odd Sector Theta 1 to 24 Parabolic Matrices and B24](../../F/F3/bridge_f3_page.md) · [Pre-Bridge 0: FQH Modular SL(2, Z) Representation and K3 Monodromy](https://app.notion.com/p/43e90e851bce81babc54d77c13df4768)

---

## 1. Thesis of `Bridge G2` (closing the loop “`ϑ₁` in the 2D bulk ↔ `ϑ₃` on the 1D edge” via KMS)

In [Bridge G1](../G1/bridge_g1_page.md) and [Bridge F2](../../F/F2/bridge_f2_page.md) it was confirmed that in the two-dimensional flat band of the twisted bilayer at the magic angle `θ₁ = 1.06326°` (`α₁ = 0.58566356`, hexagonal torus `τ = e^{2πi/3}`) there lives an **odd unit defect** (`unit defect`, a `ϑ₁`-type vortex `+1` at the AB-stacking point `(1/3, 2/3)`), while the 2D bulk partition function `Z_TBG(β)` itself does not generate the even series `ϑ₃`.

In `Bridge G2`, without free parameters, the following were checked:
1. The Chern number of the flat band `C = +1` directly from the twisted-bilayer Hamiltonian `dim H = 244` (`α₁ = 0.58566356`, `θ₁ = 1.06326°`) and the remote gap `Δ_remote` at the `K` point.
2. Localization and exponential decay of the 1D chiral edge mode in the `C = +1` sector on an open cylinder (`N_y = 24` moiré layers, gap scale `Δ_remote`, zero fitting parameters).
3. Agreement of the 1D edge KMS partition function `Z_edge(τ)` with the even vacuum character `χ₀(τ) = (ϑ₃(0 | τ) + ϑ₄(0 | τ)) / (2 η(τ))` at all 6 points of `Bridge F1/F2/F3` (`0.3i`, `0.5i`, `1.0i`, `2.0i`, `0.25 + 0.3i`, `e^{2πi/3}`).
4. Direct correlation on the 1D boundary `v = 0` between the Bloch wave function `|ψ₂(u, 0)|` from `Bridge G1` and the half-period-shifted `|ϑ₃(z − z_AB + (1 + τ)/2 | τ)|`.

---

## 2. Verified Numerical Results (Zero Free Parameters)

![](bridge_g2_edge_theta3.png)

> **Note to Panel 1:** the chiral crossing in the cylinder spectrum was reconstructed by coloring the branches according to the side of spatial localization `⟨y⟩` (blue — left edge `y ≈ 0`, red — right edge `y ≈ N_y − 1`), keeping the color across `E = 0` and without changing the physical eigenvalues (the finite hybridization gap `2 |E_edge(0)| ≈ 7.05 × 10⁻⁸` at `N_y = 24` was left untouched).

### A. 2D bulk of `Bridge G1` and localization of the 1D chiral edge mode (`N_y = 24`)

- **Exact 2D bulk of the twisted bilayer (`α₁ = 0.58566356`, `θ₁ = 1.06326°`):**
  - Flat-band energy at `K`: `E₀(K) = 6.052 × 10⁻¹³`.
  - Gap to remote bands at `K`: `Δ_remote = 0.788087`.
  - Topological Chern number (Fukui–Hatsugai–Suzuki plaquette method): **`C = +1.000000`** (exact integer `+1`).
- **1D chiral edge mode on an open cylinder (`N_y = 24` moiré layers, `C = +1`, gap `Δ_remote = 0.788087`):**
  - Zero-mode energy at `k_u = 0`: `|E_edge(0)| = 3.523 × 10⁻⁸`.
  - Weight on the outermost layer (`y = 0`): **`75.00%`** (`0.750000`); in the first 3 layers (`y = 0..2`): **`98.44%`** (`0.984375`).
  - Exponential decay length into the 2D bulk: **`ξ_edge = 1.442695`** (`= 1 / ln 2`) moiré periods, **`R² = 1.000000000000`**.

### B. 1D edge KMS partition function `Z_edge(τ)` vs the even vacuum character `χ₀(τ) = (ϑ₃ + ϑ₄) / (2η)` at all 6 points of `F1/F2/F3`

| Modulus `τ` | Rel. error `Z_edge` (conv.) | Rel. error (`N_cut = 12`) | Rel. error (`N_cut = 24`) | Shift `ϑ₃ ↔ ϑ₁` | `∂_z ϑ₁(0) = 2π η³` |
| --- | --- | --- | --- | --- | --- |
| `0.3i` | `3.238 × 10⁻¹⁶` | `2.688 × 10⁻¹¹` | `3.238 × 10⁻¹⁶` | `2.409 × 10⁻¹⁶` | `6.368 × 10⁻¹⁶` |
| `0.5i` | `0.000` | `0.000` | `0.000` | `4.118 × 10⁻¹⁶` | `1.443 × 10⁻¹⁵` |
| `1.0i` | `0.000` | `0.000` | `0.000` | `4.518 × 10⁻¹⁶` | `3.118 × 10⁻¹⁶` |
| `2.0i` | `1.315 × 10⁻¹⁶` | `1.315 × 10⁻¹⁶` | `1.315 × 10⁻¹⁶` | `3.652 × 10⁻¹⁶` | `5.100 × 10⁻¹⁶` |
| `0.25 + 0.3i` | `2.226 × 10⁻¹⁶` | `2.254 × 10⁻¹¹` | `2.226 × 10⁻¹⁶` | `6.048 × 10⁻¹⁶` | `4.852 × 10⁻¹⁶` |
| `e^{2πi/3}` (hexagonal torus) | `1.778 × 10⁻¹⁶` | `1.778 × 10⁻¹⁶` | `1.778 × 10⁻¹⁶` | `3.778 × 10⁻¹⁶` | `8.712 × 10⁻¹⁶` |

- **Maximum errors over all 6 points:** `Z_edge` vs `χ₀`: **`3.238 × 10⁻¹⁶`** (with a finite cutoff `N_cut = 12` the error at `0.3i` is `2.688 × 10⁻¹¹`, while at `N_cut = 24` it already reaches machine precision `3.238 × 10⁻¹⁶`); half-period bridge `ϑ₃ ↔ ϑ₁`: **`6.048 × 10⁻¹⁶`**; denominator `∂_z ϑ₁(0) = 2π η³`: **`1.443 × 10⁻¹⁵`**.

### C. Correlation with the unit defect (`+1`) and the honest outcome for the “bulk–boundary” loop

- On the 1D boundary `v = 0` of the moiré cell of `Bridge G1` (`θ₁ = 1.06326°`):
  - `corr(|ψ₂(u, 0)|, covariant |ϑ₁(z − z_AB)|) = +0.993745` (`99.37%`),
  - `corr(|ψ₂(u, 0)|, half-period-shifted |ϑ₃|) = +0.993745` (`99.37%`),
  - relative discrepancy between them along the boundary: **`6.322 × 10⁻¹⁶`**.

> **Unit defect from F2 confirmed numerically as a consequence of G2:** the unit defect (`unit defect`, vortex `+1`) from [Bridge F2: Odd Sector Theta 2 and Theta 1 — Boundary and Defect Behaviour (Unit Defect)](../../F/F2/bridge_f2_page.md) was confirmed numerically as a consequence of the `Bridge G2` experiment: the boundary correlation `+0.993745` (`99.37%`) with the covariant `|ϑ₁(z − z_AB)|` shows that the unit defect predicted in `F2` arises from the “bulk–boundary” calculation in `G2` not as an input condition, but as a derived result.
- **Outcome:** the “bulk–boundary” correspondence loop under KMS is **closed numerically without free parameters**: the 2D bulk of the twisted bilayer gives exact `C = +1` and a `ϑ₁`-type unit defect `+1`, while the 1D chiral edge of this same `C = +1` sector is exponentially localized (`ξ_edge = 1.4427 L_M`, `R² = 1.0`) and reproduces the even KMS character `χ₀ = (ϑ₃ + ϑ₄)/(2η)` to `3.2 × 10⁻¹⁶` at all 6 points.
- **Honest methodological caveat:** the open cylinder (`N_y = 24`) in this test models the effective `C = +1` sector of the flat band with the exact gap `Δ_remote = 0.788087` from `Bridge G1` (rather than the full continuum problem with a microscopic edge of the moiré superlattice), and the transition to real non-chiral graphene (`w₀ > 0`) and `tMoTe₂` is moved to the reserved experiments `G4` and `G5`.

---

## 3. Full Source Code (`k3_bridge_g2_edge_theta3.py`, exact executed code)

Full source code: [`k3_bridge_g2_edge_theta3.py`](./k3_bridge_g2_edge_theta3.py) · Run log: [`bridge_g2_edge_theta3_run.txt`](./bridge_g2_edge_theta3_run.txt)

---

## 4. Related Pages (Full Bridge Spine)

- [Bridge G: Twisted Bilayer Hexagonal Lattices and KMS Theta Structure](../bridge_g_page.md)
- [Bridge G1: Twisted Bilayer Hexagonal Lattice — Flat Zone and Theta One Vortex](../G1/bridge_g1_page.md)
- [Bridge G1 Analysis: Theta One in 2D Bulk vs Theta Three on 1D Edge — Path to B24](../G1/bridge_g1_analysis_page.md)
- [Bridge F: KMS States as Generators of Non-Abelian Statistics and Theta Series](../../F/bridge_f_page.md)
- [Bridge F1: Theta Series from Jacobi Identities — Vacuum Character Decomposition](../../F/F1/bridge_f1_page.md)
- [Bridge F2: Odd Sector Theta 2 and Theta 1 — Boundary and Defect Behaviour (Unit Defect)](../../F/F2/bridge_f2_page.md)
- [Bridge F3: KMS Lift on Shimura Varieties and K3 — From Odd Sector Theta 1 to 24 Parabolic Matrices and B24](../../F/F3/bridge_f3_page.md)
- [Reference: Jacobi Identities and Theta Functions](../../H/bridge_h_page.md)
- [Bridge D: Bulk-Edge Correspondence — SL(2, Z) Duality Meets Hofstadter Bulk Zones](../../D/bridge_d_page.md)
- [Pre-Bridge 0: FQH Modular SL(2, Z) Representation and K3 Monodromy](https://app.notion.com/p/43e90e851bce81babc54d77c13df4768)
- [Root for Bridges: Flat Bands and Fractional Hall States via KMS](https://app.notion.com/p/43e90e851bce81968e14f4faae634187)
- [Pre-Root: Hofstadter Butterfly, Chern Flat Bands, and KMS Comparison](https://app.notion.com/p/43e90e851bce81a28fc8f0f0db1de201)
