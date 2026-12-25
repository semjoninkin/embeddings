# [044] Bridge E1: Particle-Hole Symmetry on Hofstadter Cylinder — Zero Mode Search

> **Status: Completed — Experiment 16 (Bridge E1, Zero Free Parameters:** `t_x = t_y = Δ = 1`**,** `μ = E_F` **from Bridge D1)**
> First experimental test under [\[044\] Bridge E: Majorana Zero Modes from Chern Edge States via Particle-Hole Symmetry](https://app.notion.com/p/43e90e851bce8130adbbd6bb69a52568), built directly on the open-boundary Harper–Hofstadter cylinder of [\[044\] Bridge D1: Cylinder Edge Test — SL(2, Z) Duality and Chern Edge Modes](https://app.notion.com/p/43e90e851bce81e2b087f84ba7686d8f) and [\[044\] Bridge D1 Analysis: Wilson Loops and Majorana Modes from Chern Edge States](https://app.notion.com/p/43e90e851bce81c38d00d0311cd360f2).
---
## 1. Class D Hofstadter–BdG Spectrum, Finite-Size Scaling & KMS Thermal Robustness
![bridge_e1_phs_majorana.png](https://raw.githubusercontent.com/semjoninkin/embeddings/52ef8d786c3257753d3d1bf6e29a26819befa89f/E/E1/bridge_e1_phs_majorana.png)
*Left: Open-boundary Class D Hofstadter–BdG cylinder dispersion at* `Φ = 1/4, μ = −1.85, Δ = 1` *(*`t_x = t_y = Δ = 1`*, zero free parameters) showing isolated red Majorana edge X-crossings pinned at* `E = 0` *at both* `k_y = 0` *and* `k_y = ±π`*. Middle: Exponential finite-size decay of* `|E_0(L_x)|` *(*`10⁻⁵ → 10⁻¹⁰ → 10⁻¹⁴ → 10⁻¹⁵`*) for topological* `Φ = 1/4, Δ = 1` *vs. flat gapped controls (*`Δ = 0` *and trivial* `Φ = 1/8`*). Right: KMS Fermi–Dirac thermal occupation* `f_FD(E_0, β) = 1/2` *(strictly pinned at all* `β`*) vs. bulk gap edge* `f_FD(E_next, β)` *approaching* `β_c = 2.0`*.*
---
## 2. Verified Results Tables (Zero Free Parameters)
### A. Exact PHS, Spectral 1D `ℤ₂` Pfaffian & Edge Majorana Zero-Mode Check (`L_x = 80`)
| Configuration (`t_x = t_y = 1`) | PHS err `‖Ξ H Ξ⁻¹ + H‖` | Spectral `ν_1D(0), ν_1D(π)` | `E_0` (`k_y = 0 / π`) | Bulk gap `E_next` | Edge weights `W_L, W_R` | Self-conjugacy `|⟨ψ|Ξ|ψ⟩|` |
|---|---|---|---|---|---|---|
| **Control (**`Δ = 0, Φ = 1/4, μ = −1.85`**)** | `0.00e+00` | `+1, +1` *(Trivial)* | `0.8822 / 0.5995` | `0.8834 / 0.8827` | `0.9999 / 0.0000` | `0.000000` (fermionic) |
| **Class D (**`Δ = 1, Φ = 1/4, μ = −1.85`**)** | `0.00e+00` | `−1, −1` ***(Topological)*** | `1.02×10⁻¹⁵ / 1.30×10⁻¹⁵` | `0.4200` | `0.999767, 0.999767` | `1.000000, 1.000000` |
| **Class D (**`Δ = 1, Φ = 1/8, μ = −2.65`**)** | `0.00e+00` | `+1, +1` *(Trivial)* | `0.0635 / 0.0641` | `0.0733 / 0.0753` | `0.1193, 0.1184` *(bulk)* | `1.000000` *(no zero mode)* |
### B. Finite-Size Artifact Control (`|E_0(L_x)|` Across `L_x = 20..120`, `k_y = 0`)
| Cylinder width `L_x` | Class D `Φ = 1/4, Δ = 1`: `E_0` | `E_next` | `W_L, W_R` | Class D `Φ = 1/8, Δ = 1` *(Trivial)*: `E_0` (`W_L`) |
| --- | --- | --- | --- | --- |
| `20` | `1.477 × 10⁻⁵` | `0.4335` | `0.999767, 0.999767` | `9.075 × 10⁻²` (`0.99995`) |
| `40` | `4.248 × 10⁻¹⁰` | `0.4227` | `0.999767, 0.999767` | `7.030 × 10⁻²` (`0.45058`) |
| `60` | `1.180 × 10⁻¹⁴` | `0.4207` | `0.999767, 0.999767` | `6.619 × 10⁻²` (`0.24849`) |
| `80` | `1.022 × 10⁻¹⁵` | `0.4200` | `0.999767, 0.999767` | `6.350 × 10⁻²` (`0.11932`) |
| `120` | `1.978 × 10⁻¹⁵` *(machine floor)* | `0.4195` | `0.999767, 0.999767` | `6.170 × 10⁻²` (`0.04541`) |
### C. KMS Thermal Robustness (`Φ = 1/4, Δ = 1`, `E_0 = 1.02 × 10⁻¹⁵`, `E_next = 0.4200`)
| Inverse temp `β` | Majorana `f_FD(E_0, β)` | Bulk edge `f_FD(E_next, β)` | Ratio `f_FD(E_next) / f_FD(E_0)` | Mode entropy `S_0(β)` (target `ln 2 = 0.693147`) |
| --- | --- | --- | --- | --- |
| `16.0` *(cold)* | `0.500000` | `0.001205` | `0.0024` | `0.693147` |
| `8.0` | `0.500000` | `0.033564` | `0.0671` | `0.693147` |
| `4.0` | `0.500000` | `0.157085` | `0.3142` | `0.693147` |
| `2.0` **(**`β_c`**)** | `0.500000` | `0.301527` | `0.6031` | `0.693147` |
| `1.0` *(hot)* | `0.500000` | `0.396512` | `0.7930` | `0.693147` |
| `0.5` | `0.500000` | `0.447690` | `0.8954` | `0.693147` |
---
## 3. Verified Physical Conclusions
1. **Exact Majorana Zero Modes on Both Edges at** `Φ = 1/4, Δ = 1`**:** With zero free parameters (`t_x = t_y = Δ = 1`, `μ = −1.85` from Bridge D1), imposing exact particle–hole symmetry (`‖Ξ H Ξ⁻¹ + H‖ = 0`) produces a true self-conjugate Majorana zero mode (`E_0 ~ 10⁻¹⁵`, `W_L = W_R = 99.98%`, `|⟨ψ|Ξ|ψ⟩| = 1.000000`) on BOTH Left and Right edges at `k_y = 0` and `k_y = π`.
2. **Exact Spectral** `ℤ₂` **Pfaffian Match (Zero Hard-Coding):** The Parlett–Reid Majorana-basis Pfaffian gives `ν_1D(0) = −1, ν_1D(π) = −1` strictly where zero modes exist (`Φ = 1/4, Δ = 1`), and `+1, +1` in BOTH negative controls (`Δ = 0` pure Hofstadter doubling and `Φ = 1/8, μ = −2.65, Δ = 1`), where no zero mode forms.
3. **Zero Finite-Size Artifact:** As `L_x` grows `20 → 40 → 60 → 80 → 120`, `|E_0(L_x)|` decays exponentially by \~4.5 orders of magnitude per `+20` sites (`1.48×10⁻⁵ → 4.25×10⁻¹⁰ → 1.18×10⁻¹⁴ → 10⁻¹⁵`) while `W_L = W_R = 0.999767` stays rock-solid; in the trivial `Φ = 1/8` control, `W_L` collapses from `1.00` down to `0.045`, proving the finite-size check cleanly rejects fake zero modes.
4. **KMS Thermal Robustness up to** `β_c = 2.0`**:** Because `E_0 = 0` is locked by `Ξ`, the Majorana mode itself NEVER drifts into the bulk spectrum (`f_FD(E_0, β) = 1/2` and `S_0 = ln 2` at all `β`); thermal quasiparticle poisoning enters purely through the bulk gap `E_next = 0.4200` (`0.12%` at `β = 16`, `3.4%` at `β = 8`, reaching `30.2%` at `β_c = 2.0`).
---
## 4. Script Source Code (`k3_bridge_e1_phs_majorana.py` — Complete Verbatim Source)
Полный код скрипта вынесен в GitHub: [`k3_bridge_e1_phs_majorana.py`](https://github.com/semjoninkin/embeddings/blob/main/E/E1/k3_bridge_e1_phs_majorana.py)
---
## 5. Related Pages
- [\[044\] Bridge E1 Analysis: Majorana Fermion as Spatially Separated Pair](https://app.notion.com/p/43e90e851bce814aaeb4cfe08a221126)
- [\[044\] Bridge E2: Right-Edge Majorana Mode — Independent Self-Adjoint Operator](https://app.notion.com/p/43e90e851bce81569e0dfd19f1e1ca1b)
- [\[044\] Bridge E2 Analysis: Self-Adjointness and Edge Oscillation Origin](https://app.notion.com/p/43e90e851bce81808e82e6d7823b6fc3)
- [\[044\] Bridge E3 (E1 + E2): Majorana Braiding — Non-Abelian Sign from Mode Exchange](https://app.notion.com/p/43e90e851bce815fb871f4e119e20c17)
- [\[044\] Bridge E3 Analysis: Non-Abelian Statistics and Ivanov Matrix from Majorana Braiding](https://app.notion.com/p/43e90e851bce8149b5e7db11f4168396)
- [\[044\] Bridge E: Majorana Zero Modes from Chern Edge States via Particle-Hole Symmetry](https://app.notion.com/p/43e90e851bce8130adbbd6bb69a52568)
- [\[044\] Bridge D1: Cylinder Edge Test — SL(2, Z) Duality and Chern Edge Modes](https://app.notion.com/p/43e90e851bce81e2b087f84ba7686d8f)
- [\[044\] Bridge D1 Analysis: Wilson Loops and Majorana Modes from Chern Edge States](https://app.notion.com/p/43e90e851bce81c38d00d0311cd360f2)
- [\[044\] Bridge D: Bulk-Edge Correspondence — SL(2, Z) Duality Meets Hofstadter Bulk Zones](https://app.notion.com/p/43e90e851bce81b7b8d8f4eb5ad37d90)
- [\[044\] Bridge C: KMS Poles vs. Hofstadter Flat Bands — Spectral Boundary](https://app.notion.com/p/43e90e851bce8123ab26d9068d6771c7)
- 📄 [\[044\] Bridge E1 Analysis: Majorana Fermion as Spatially Separated Pair](%5B044%5D%20Bridge%20E1_%20Particle-Hole%20Symmetry%20on%20Hofstadter%20Cylinder%20%E2%80%94%20Zero%20Mode%20Search%2043e90e85/%5B044%5D%20Bridge%20E1%20Analysis_%20Majorana%20Fermion%20as%20Spatially%20Separated%20Pair%2043e90e85.md)
