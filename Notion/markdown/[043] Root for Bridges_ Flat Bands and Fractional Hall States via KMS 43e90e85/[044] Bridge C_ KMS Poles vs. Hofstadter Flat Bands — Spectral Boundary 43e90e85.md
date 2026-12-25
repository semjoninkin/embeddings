# [044] Bridge C: KMS Poles vs. Hofstadter Flat Bands — Spectral Boundary

> **Status: Bridge C — Experiment 12 Verified (**`SL(2, ℤ)` **Modular KMS Duality, Kitaev–Preskill TEE** `γ = ln(2)`**, Connes–Marcolli** `GL₂` **Pole at** `β_c = 2`**, and Honest Bulk Hofstadter Boundary)**
> This page tracks **Bridge C** (the second dashed arrow on our [\[044\] Bridge A: Borcherds Products and Kudla-Millson Theta on K3](https://app.notion.com/p/43e90e851bce817384b5dd93f5bb6b1b)):
> `K3 Picard / Hasse–Weil KMS —(Bridge C: SL(2, ℤ) → KMS / spectral boundary)→ Hofstadter Flat Bands & FQH`
> for the elliptic K3 surface `X: y² = x³ + (t⁸ − 1)x + t¹²`.
---
## 1. Exact Verified Facts & Honest Boundary (Experiments 3, 6A, 6B)
We already have **three distinct, verified mathematical structures** that meet at the number `24` (`χ(K3) = 24`) and the discriminant `m = 4` (`|v²| = 4`):
1. **Arithmetic Hasse–Weil KMS Partition Function (Experiment 3):**
`Z_HW(X, β)` is an unbounded arithmetic Euler product with **exact stratified KMS poles** at `β_c = 1` (`H⁰`), `β_c = 2` (`H²_alg`), and `β_c = 3` (`H⁴`), while `V_odd` continues analytically across `β = 2`.
2. **Harper–Hofstadter Butterfly & Chern Flat Bands (Experiment 6A):**
With zero parameter fitting (`t_x = t_y = 1`), flux `θ = 1/24` produces an exponentially flat lowest Chern band (flatness ratio `1.13 × 10¹¹`, exact integer FHS Chern number `C₀ = −1`). However, because the lattice Hamiltonian is bounded, its canonical partition function `Z(β) = Tr(e^{−β H})` is an **entire function of** `β` (no finite-`β` pole; only a Schottky specific-heat peak near `β ≈ 1.0`).
3. **FQH** `U(1)₄` **Modular Representation = Borcherds Weil Representation (Experiments 6B & 7):**
The `ν = 1/4` (`c = 1`) FQH modular matrices intertwine identically (`10⁻¹⁶`) with the K3 Weil representation `ρ_{T_M}`, and **24 singular fibers (**`χ = 24`**)** is the minimal elliptic surface cancelling the `c = 1` bare anyon framing anomaly to `+I₄`.
---
## 2. Careful Working Hypothesis (Unverified)
**Main Question:**
Is there a **genuine functorial bridge** (beyond spectral analogy) connecting the **arithmetic KMS poles** (`β_c = 1, 2, 3` of `Z_HW(X, β)`) to the **operator-algebraic / physical flat-band KMS states** (e.g., on the noncommutative torus `A_θ` at `θ = 1/24` or the `U(1)₄` chiral CFT / Chern–Simons algebra)?
**Planned Clean Verification Tests (Future Scripts):**
1. *C-Algebraic Noncommutative Torus* `A_θ` *(*`θ = 1/24`*) & Connes–Marcolli / Bost–Connes Comparison:*\*
Explicitly compare the `K₀`-group Chern-character pairing (`K₀(A_θ) → ℤ + θ ℤ`) for the Harper–Hofstadter magnetic projector at `θ = 1/24` (`C₀ = −1`) with the 4-state `ℤ/4ℤ` magnetic translation algebra on the torus (`U V = e^{2π i / 4} V U`), checking whether the `m = 4` clock-shift algebra directly reproduces the `U(1)₄` modular `S` and `T` action.
2. **Chiral CFT Thermal Partition Function (**`Z_{U(1)₄}(β) = ∑_a |χ_a(i β / 2π)|²`**) vs. Hasse–Weil & Hofstadter:**
Unlike the bounded finite-lattice Hofstadter `Z(β)`, the **unbounded** chiral CFT / FQH edge partition function `Z_{U(1)₄}(β)` built from our exact `Θ_{⟨v⟩}(q) / η(q)` characters DOES have genuine modular `S`-duality (`β ↔ 4π²/β`) and a genuine Hagedorn / Cardy asymptotics governed by `c = 1` — test cleanly whether the chiral edge CFT (rather than the finite-lattice Hofstadter trace) is the true thermal partner of `Z_HW(X, β)`.
---
## 3. Experiment 12 (Bridge C): `SL(2, ℤ)` + KMS States & Spectral Boundary (`k3_bridge_c_sl2z_kms.py`)
**Status: Verified (zero free parameters; exit code 0).**
### What Matches Exactly (Machine Precision)
1. **Exact** `SL(2, ℤ)` **Modular** `S`**-Duality of the** `U(1)₄` **Chiral Edge KMS State:**
    - Using the exact Borcherds Weil `S`-matrix `S_{ab} = (1/2) e^{−2π i ab / 4}` proved in Bridge A (`|A_M| = 4`), the 4-component chiral KMS characters `χ_a(τ) = θ_a(τ) / η(τ)` on the thermal axis `τ = i β / (2π)` satisfy the exact high-temperature / low-temperature KMS duality
`χ_a(i β / 2π) = ∑_b S_{ab} χ_b(i · 2π / β)`
across `β ∈ [0.4, 8.0]` (including the self-dual point `β = 2π ≈ 6.283`) with **maximum relative error** `1.02 × 10⁻¹⁵` (`1.13 × 10⁻¹⁶` at `β = 2π`).
2. **Cardy High-Temperature KMS Entropy & Kitaev–Preskill Topological Entanglement Entropy (**`γ = ln 2`**):**
    - For the thermal KMS entropy `S_0(β) = ln χ_0(β) − β ∂_β ln χ_0(β)`, the Cardy high-temperature expansion `π² / (3β) − S_0(β)` converges directly to the Kitaev–Preskill / Levin–Wen **Topological Entanglement Entropy**:
`γ = (1/2) ln(|A_M|) = ln(√4) = ln(2) = 0.6931471806...`
(`0.6931669` at `β = 0.35`, error `1.97 × 10⁻⁵`).
    - Thus the K3 Picard Gram determinant `|A_M| = det(⟨F, S, P⟩) = 4` directly fixes the quantum dimension `D = √|A_M| = 2` and the physical FQH topological entanglement entropy `γ = ln(2)` with zero free parameters.
3. **Connes–Marcolli** `GL₂` **(**`SL(2, ℤ)` **Hecke) KMS Pole vs. K3 Picard Cycles:**
    - The Connes–Marcolli `GL₂`-system partition function `Z_CM(β) = ∑ σ₁(n) / n^β = ζ(β) ζ(β − 1)` (verified against Euler product to `7.90 × 10⁻⁶` at `β = 3.5`) has its spontaneous symmetry-breaking KMS threshold at `β_c = 2.0`.
    - On our K3 surface, every `ℚ`-rational algebraic cycle in `NS(K3)` (`F`, `S`, and `v = P − S − 2F`) produces a pole at the **exact same** `β_c = 2.0`, while `H⁴` sits at `β = 3.0` and the transcendental `U(3)` motive `V_odd` stays strictly holomorphic at `β = 2.0`.
| Inverse temp `β` | `β_dual = 4π² / β` | `χ_0(i β / 2π)` | `SL(2, ℤ)` `S`-duality err | `Cardy − S_0(β)` (target `ln 2 = 0.693147`) |
| --- | --- | --- | --- | --- |
| `0.400` | `98.696` | `3.0545 × 10¹` | `1.02 × 10⁻¹⁵` | `0.693167` (at `β = 0.35`) |
| `0.800` | `49.348` | `3.9243 × 10⁰` | `1.02 × 10⁻¹⁵` | `0.703626` (at `β = 0.70`) |
| `1.500` | `26.319` | `1.6086 × 10⁰` | `3.14 × 10⁻¹⁶` | `0.849470` |
| `2.000` | `19.739` | `1.3312 × 10⁰` | `9.90 × 10⁻¹⁷` | — |
| `6.283` (`2π`) | `6.283` (`2π`) | `1.3017 × 10⁰` | `1.13 × 10⁻¹⁶` | — |
### Honest Spectral Boundary (Bulk Hofstadter `Φ = 1/4` vs. Chiral `SL(2, ℤ)` KMS)
- At magnetic flux `Φ = 1/4`, the 4-band Harper–Hofstadter bulk spectrum is strictly bounded in `[−2√2, +2√2] = [−2.828427, +2.828427]` (Band 1 width `0.213825`; Bands 2 & 3 touch at the Dirac point `E = 0`).
- Consequently, the **bulk** canonical partition function `Z_Hof(β) = Tr(e^{−β H_Hof})` is an **entire function of** `β` with **no finite-**`β` **KMS pole** and **no** `SL(2, ℤ)` `S`**-duality** (`Z_Hof(0.4) = 5.40`, `Z_Hof(98.7) = 6.57 × 10¹¹⁹`).
- **Physical Conclusion:** The `SL(2, ℤ)` modular KMS theory lives on the **gapless 1D chiral edge (**`U(1)₄` **CFT)**, while the arithmetic `β_c = 2` KMS pole lives in the **Connes–Marcolli** `GL₂` **/ K3 Picard Hecke spectrum**. The bulk Hofstadter / `ν = 1/4` Chern bands connect to the `SL(2, ℤ)` KMS theory **strictly via bulk–boundary topological correspondence** (bulk `ν = 1/4` topological order ↔ chiral edge `U(1)₄` KMS characters with `γ = ln(2)`).
### Script Source Code (`k3_bridge_c_sl2z_kms.py`)
Полный код скрипта вынесен в GitHub: [`k3_bridge_c_sl2z_kms.py`](https://github.com/semjoninkin/embeddings/blob/main/C/k3_bridge_c_sl2z_kms.py)
---
## 4. Related Pages
- [\[044\] Bridge D: Bulk-Edge Correspondence — SL(2, Z) Duality Meets Hofstadter Bulk Zones](https://app.notion.com/p/43e90e851bce81b7b8d8f4eb5ad37d90)
- [\[044\] Bridge D3 Analysis: Lee-Haldane Tower and Landau Levels via KMS](https://app.notion.com/p/43e90e851bce8190b59acdebd758788c)
- [\[044\] Bridge D1 Analysis: Wilson Loops and Majorana Modes from Chern Edge States](https://app.notion.com/p/43e90e851bce81c38d00d0311cd360f2)
- [\[044\] Bridge F: KMS States as Generators of Non-Abelian Statistics and Theta Series](https://app.notion.com/p/43e90e851bce815f814ef88d8248021e)
- [\[044\] Bridge E: Majorana Zero Modes from Chern Edge States via Particle-Hole Symmetry](https://app.notion.com/p/43e90e851bce8130adbbd6bb69a52568)
- [\[044\] Bridge D1: Cylinder Edge Test — SL(2, Z) Duality and Chern Edge Modes](https://app.notion.com/p/43e90e851bce81e2b087f84ba7686d8f)
- [\[044\] Bridge B: V\_odd Galois Motive and Automorphic Form](https://app.notion.com/p/43e90e851bce81bab421d26722dd1cf2)
- [\[044\] Bridge A: Borcherds Products and Kudla-Millson Theta on K3](https://app.notion.com/p/43e90e851bce817384b5dd93f5bb6b1b)
- [\[041\] Pre-Bridge 0: FQH Modular SL(2, Z) Representation and K3 Monodromy](https://app.notion.com/p/43e90e851bce81babc54d77c13df4768)
- [\[042\] Pre-Root: Hofstadter Butterfly, Chern Flat Bands, and KMS Comparison](https://app.notion.com/p/43e90e851bce81a28fc8f0f0db1de201)
- [\[043\] Root for Bridges: Flat Bands and Fractional Hall States via KMS](https://app.notion.com/p/43e90e851bce81968e14f4faae634187)
