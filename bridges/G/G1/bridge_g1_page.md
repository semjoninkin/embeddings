**Status:** Completed — First Clean Test (Zero Free Parameters Except External Twist Angle `θ`; `k3_bridge_g_twisted_bilayer.py`).  
**Format:** Clean Unicode math, no LaTeX.  
**Parent / Reference:** [Bridge F](../../F/bridge_f_page.md) · [Bridge F1](../../F/F1/bridge_f1_page.md) · [Reference: Jacobi Identities and Theta Functions](../../H/bridge_h_page.md) · [FQH Modular SL(2, Z) Representation and K3 Monodromy](../../../bootstrap/seed/monodromy/fqh_modular_monodromy.md)

---

## 1. Experiment Setup (Zero Free Parameters)

A minimal chiral Hamiltonian of two twisted layers of a hexagonal lattice was constructed (the Bistritzer–MacDonald / Tarnopolsky–Kruchkov–Vishwanath model on the hexagonal moiré torus `τ = e^{2πi/3}`):
- `H_chiral(k) = [[0, D†(k)], [D(k), 0]]` on 61 reciprocal moiré lattice vectors (shell `R = 4`, dimension of `D`: `122 × 122`, dimension of `H`: `244 × 244`).
- The only external physical parameter is the twist angle `θ` (entering through the dimensionless interlayer coupling `α(θ) = w₁ / (ℏ v_F k_θ)`, `k_θ = 2 k_D sin(θ / 2)`, standard graphene constants `a = 2.46 Å`, `ℏ v_F = 5.944 eV·Å`, `w₁ = 110 meV`, **zero fitting parameters**).
- Three questions were checked:
  1. Does an exact flat band appear when scanning `θ` (magic angle `α₁`)?
  2. Does the Bloch wave function of the flat band `ψ_K(r)` carry a zero and a vortex phase winding of the type of the odd Jacobi function `ϑ₁(z | e^{2πi/3})`?
  3. What happens when the thermal KMS state `ρ_β = e^{−β H} / Z(β)` is imposed on the spectrum of the twisted bilayer, in comparison with `Θ_{⟨v⟩}(τ) = (ϑ₃(0 | τ) + ϑ₄(0 | τ)) / 2` from [Bridge F1](../../F/F1/bridge_f1_page.md)?

---

## 2. Verified Numerical Results (Zero Parameter Fitting)

![](bridge_g_twisted_bilayer.png)

### A. Extraction of the flat band at the magic angle and the `ϑ₁`-type vortex zero

- First magic coupling: **`α₁ = 0.58566356`** (physical twist angle **`θ₁ = 1.06326°`**).
- Maximum energy of the flat band over the entire `12 × 12` Brillouin-zone grid: **`max E₀(k) = 2.968 × 10⁻⁸`**.
- Gap to the first remote band: **`Δ_remote = 0.547143`** (in units of `ℏ v_F k_θ`), flatness ratio **`Δ_remote / max E₀ = 1.843 × 10⁷`**.
- Residual of the null vector `‖D(K₁) v₀‖ = 6.051 × 10⁻¹³`.
- Simultaneous zero of both spinor components at the AB-stacking point `(u, v) = (1/3, 2/3)`: **`|ψ₁| = 1.690 × 10⁻⁸`**, **`|ψ₂| = 2.452 × 10⁻⁸`**, ratio **`min |ψ| / max |ψ| = 1.837 × 10⁻⁸`**.
- Topological winding number of the phase `arg ψ₂(r)` around the zero at `(1/3, 2/3)`: **`+1.000000000000`** (an exact `+1` vortex, coinciding with the structure of the odd `ϑ₁(z | e^{2πi/3})` from `Bridge F1`).

### B. Honest comparison of the KMS state `Z(β)` with `Θ_{⟨v⟩}(i β / 2π) = (ϑ₃ + ϑ₄)/2` from `Bridge F1`

| `β` | `Z_flat(β)` per cell | `S_flat(β)` per cell | `Z_12band(β)` per cell | `Bridge F1`: `Θ_{⟨v⟩}(i β / 2π)` | `Z_flat / (2 · Θ_{⟨v⟩})` |
| --- | --- | --- | --- | --- | --- |
| `0.50` | `2.000000` | `0.693147` (`= ln 2`) | `13.6993` | `1.7726372048` | `0.56413123` |
| `1.00` | `2.000000` | `0.693147` (`= ln 2`) | `19.5935` | `1.2713415222` | `0.78657071` |
| `2.00` | `2.000000` | `0.693147` (`= ln 2`) | `58.8494` | `1.0366315028` | `0.96466295` |
| `4.00` | `2.000000` | `0.693147` (`= ln 2`) | `915.4057` | `1.0006709253` | `0.99932952` |
| `6.00` | `2.000000` | `0.693147` (`= ln 2`) | `17897.9875` | `1.0000122884` | `0.99998771` |
| `10.00` | `2.000000` | `0.693147` (`= ln 2`) | `8449432.4086` | `1.0000000041` | `1.00000000` |

### Honest outcome of the check (the boundary between what emerged and what did not)

1. **What exactly emerged without fitting:**
   - An exact flat band (`max E₀ = 2.97 × 10⁻⁸`) at the magic angle `α₁ = 0.58566` (`θ₁ = 1.063°`).
   - In the flat band itself, the KMS state gives the exact degenerate entropy **`S_flat = ln(2) = 0.693147`** per moiré cell for all `β` (a direct echo of `ln(2)` from `Bridge D2` and `Bridge E`).
   - In the Bloch wave function of the flat band on the hexagonal torus `τ = e^{2πi/3}`, an **exact vortex zero of the odd `ϑ₁` type** emerges (phase winding **`+1.000000000000`** at the AB-stacking point `(1/3, 2/3)`).
2. **Honest boundary (what does NOT emerge by itself in the 2D bulk):**
   - The bulk 2D partition function `Z_TBG(β) = ∑ 2 cosh(β E_n(k))` is an entire sum of hyperbolic cosines (like the 2D Hofstadter bulk in [Bridge C](../../C/bridge_c_page.md)), so **by itself it does not generate** the modular numerator `ϑ₃(0 | 4τ) = (ϑ₃ + ϑ₄)/2 = 1 + 2 q² + 2 q⁸ + …` at finite `β` (as `β → ∞` both tend to the vacuum constant `1`, but at small `β` they behave differently).
   - The picture exactly repeats the separation from `Bridge C` and `Bridge D`: **the odd `ϑ₁(z | τ)` lives directly in the 2D Bloch wave function of the flat Chern band (`C = ±1`)**, while **the even series `ϑ₃` (`Θ_{⟨v⟩} = (ϑ₃ + ϑ₄)/2`) belongs to the 1D chiral boundary**, if an edge of this topological material is cut out.

---

## 3. Unverified working hypothesis: connection with the elliptic K3 and the braid group `B₂₄`

> **Status: unverified working hypothesis. The monodromy of the elliptic K3 and the braid group `B₂₄` are NOT derived from the Hamiltonian of the twisted bilayer in this experiment.**

- In the current test, the twisted bilayer gave the hexagonal torus `τ = e^{2πi/3}`, a flat band `C = ±1` with a `ϑ₁`-type zero, and the entropy `ln(2)` — but by itself it does not yet generate the 24 singular fibers `I₁`, the braid group `B₂₄`, and the Picard lattice `H²(K3, ℤ)` from [FQH Modular SL(2, Z) Representation and K3 Monodromy](../../../bootstrap/seed/monodromy/fqh_modular_monodromy.md).
- The question of whether a multilayer / interacting (fractional-Chern) realization of level `m = 4` (`U(1)₄`) can be obtained and its modular structure connected with the `B₂₄` monodromy of the elliptic K3 remains an open, unverified hypothesis for the next tests.

---

## 4. Full Source Code (`k3_bridge_g_twisted_bilayer.py`)

Full source code: [`k3_bridge_g_twisted_bilayer.py`](./k3_bridge_g_twisted_bilayer.py) · Run log: [`bridge_g_twisted_bilayer_run.txt`](./bridge_g_twisted_bilayer_run.txt)

---

## 5. Related Pages (Full Bridge Spine)

- [Bridge F: KMS States as Generators of Non-Abelian Statistics and Theta Series](../../F/bridge_f_page.md)
- [Bridge F1: Theta Series from Jacobi Identities — Vacuum Character Decomposition](../../F/F1/bridge_f1_page.md)
- [Reference: Jacobi Identities and Theta Functions](../../H/bridge_h_page.md)
- [FQH Modular SL(2, Z) Representation and K3 Monodromy](../../../bootstrap/seed/monodromy/fqh_modular_monodromy.md)
- [Bridge A: Borcherds Products and Kudla-Millson Theta on K3](../../A/bridge_a_page.md)
- [Bridge B: V_odd Galois Motive and Automorphic Form](../../B/bridge_b_page.md)
- [Bridge C: KMS Poles vs. Hofstadter Flat Bands — Spectral Boundary](../../C/bridge_c_page.md)
- [Bridge D: Bulk-Edge Correspondence — SL(2, Z) Duality Meets Hofstadter Bulk Zones](../../D/bridge_d_page.md)
- [Bridge E: Majorana Zero Modes from Chern Edge States via Particle-Hole Symmetry](../../E/bridge_e_page.md)
- [Bridge E3 (E1 + E2): Majorana Braiding — Non-Abelian Sign from Mode Exchange](../../E/E3/bridge_e3_page.md)
- [Bridge E3 Analysis: Non-Abelian Statistics and Ivanov Matrix from Majorana Braiding](../../E/E3/bridge_e3_analysis_page.md)
- [Root for Bridges: Flat Bands and Fractional Hall States via KMS](../../../bootstrap/seed/seed.md)
- [Hofstadter Butterfly, Chern Flat Bands, and KMS Comparison](../../../bootstrap/seed/hofstadter/pre_root_hofstadter_kms.md)
