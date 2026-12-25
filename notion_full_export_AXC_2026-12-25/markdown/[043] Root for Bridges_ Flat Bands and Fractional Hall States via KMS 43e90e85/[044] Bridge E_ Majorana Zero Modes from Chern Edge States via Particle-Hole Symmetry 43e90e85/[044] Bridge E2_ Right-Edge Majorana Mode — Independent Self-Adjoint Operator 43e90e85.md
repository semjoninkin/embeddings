# [044] Bridge E2: Right-Edge Majorana Mode — Independent Self-Adjoint Operator

> **Status: Completed — Experiment 17 (Bridge E2, Zero Free Parameters:** `Φ = 1/4, μ = −1.85, t_x = t_y = Δ = 1`**)**
> Independent experimental isolation of the **Right-edge Majorana zero mode** `γ_R = γ_R†` on the Class D Harper–Hofstadter cylinder of [\[044\] Bridge E1: Particle-Hole Symmetry on Hofstadter Cylinder — Zero Mode Search](https://app.notion.com/p/43e90e851bce819aa781f19da27a8739), without combining `γ_L` and `γ_R` into a Dirac operator.
---
## 1. Isolated Right-Edge Profile & Independent Self-Adjointness Plot
![bridge_e2_right_majorana.png](https://raw.githubusercontent.com/semjoninkin/embeddings/52ef8d786c3257753d3d1bf6e29a26819befa89f/E/E2/bridge_e2_right_majorana.png)
*Left: Exponential localization of the isolated Right-edge Majorana zero mode* `|ψ_R(x)|²` *(*`L_x = 80`*, Right edge at* `x = 79`*) at* `k_y = 0` *(blue) and* `k_y = π` *(red), dropping below* `10⁻¹⁷` *already at the cylinder midpoint* `x = 40` *with period-4 magnetic modulation (*`Φ = 1/4`*) and zero Left-half contamination. Right: Direct spinor verification of* `γ_R = γ_R†` *(*`u_R(x) = v_R*(x)` *point-for-point on sites* `x ∈ [68, 79]`*, residual* `2.42 × 10⁻¹⁵`*).*
*Analysis of independent self-adjointness and the physical origin of the Right-edge oscillation is recorded on* [*\[044\] Bridge E2 Analysis: Self-Adjointness and Edge Oscillation Origin*](https://app.notion.com/p/43e90e851bce81808e82e6d7823b6fc3)*.*
---
## 2. Verified Independent Right-Edge Table (`γ_R = γ_R†`, Zero Free Parameters)
| Momentum `k_y` & Width `L_x` | Self-adjoint `‖Ξ ψ_R − ψ_R‖` | Spinor `‖u_R − v_R*‖` | Energy `E_R` (`‖H ψ_R‖`) | Right weight `W_R(8)` | Left-half leak `W_L_leak` | Decay `ξ_R` | Majorana real `‖Im(r_R)‖` | Right Pfaffian `σ_min(A_R)` (`σ_gap`) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `k_y = 0`, `L_x = 40` | `3.70 × 10⁻¹⁵` | `2.61 × 10⁻¹⁵` | `−1.01 × 10⁻¹⁷` (`4.25 × 10⁻¹⁰`) | `0.999767` | `8.27 × 10⁻¹⁰` | `0.8997` | `1.86 × 10⁻¹⁵` | `1.48 × 10⁻⁵` (`0.4335`) |
| `k_y = 0`, `L_x = 80` | `3.42 × 10⁻¹⁵` | `2.42 × 10⁻¹⁵` | `+1.57 × 10⁻¹⁷` (`3.30 × 10⁻¹⁵`) | `0.999767` | `6.85 × 10⁻¹⁹` | `0.8997` | `1.71 × 10⁻¹⁵` | `4.25 × 10⁻¹⁰` (`0.4227`) |
| `k_y = 0`, `L_x = 120` | `4.74 × 10⁻¹⁵` | `3.35 × 10⁻¹⁵` | `+2.08 × 10⁻¹⁷` (`4.14 × 10⁻¹⁵`) | `0.999767` | `5.37 × 10⁻²⁸` | `0.8997` | `2.37 × 10⁻¹⁵` | `1.21 × 10⁻¹⁴` (`0.4207`) |
| `k_y = π`, `L_x = 40` | `5.10 × 10⁻¹⁵` | `3.61 × 10⁻¹⁵` | `+3.59 × 10⁻¹⁵` (`5.78 × 10⁻¹⁰`) | `0.999767` | `8.27 × 10⁻¹⁰` | `1.0430` | `2.56 × 10⁻¹⁵` | `2.01 × 10⁻⁵` (`0.4342`) |
| `k_y = π`, `L_x = 80` | `5.36 × 10⁻¹⁵` | `3.79 × 10⁻¹⁵` | `+1.86 × 10⁻¹⁵` (`4.01 × 10⁻¹⁵`) | `0.999767` | `6.85 × 10⁻¹⁹` | `1.0430` | `2.68 × 10⁻¹⁵` | `5.78 × 10⁻¹⁰` (`0.4228`) |
| `k_y = π`, `L_x = 120` | `2.13 × 10⁻¹⁴` | `1.50 × 10⁻¹⁴` | `−6.06 × 10⁻¹⁵` (`8.32 × 10⁻¹⁵`) | `0.999767` | `7.06 × 10⁻²⁸` | `1.0430` | `1.06 × 10⁻¹⁴` | `1.65 × 10⁻¹⁴` (`0.4207`) |
*In every case, the independent Majorana Clifford anticommutator* `{γ_R, γ_R†} = 2.000000` *is exact, and NO Left–Right Dirac combination is formed.*
---
## 3. Verified Conclusion
The Right-edge zero mode `γ_R` stands on its own as an independent self-adjoint Majorana operator (`γ_R = γ_R†`, `‖Ξ ψ_R − ψ_R‖ ~ 10⁻¹⁵`, `u_R(x) = v_R*(x)`, `{γ_R, γ_R†} = 2`), strictly pinned at `E_R ~ 10⁻¹⁷`, localized `99.98%` within 8 sites of the Right boundary (`ξ_R = 0.90–1.04` sites) with Left-half leakage collapsing to `5.37 × 10⁻²⁸` at `L_x = 120`, and appearing as an exact real zero vector (`‖Im(r_R)‖ ~ 10⁻¹⁵`, `σ_min(A_R) = 1.21 × 10⁻¹⁴` vs. bulk gap `0.4207`) of the Right-half skew-symmetric Majorana Pfaffian matrix `A_R`.
---
## 4. Script Source Code (`k3_bridge_e2_right_majorana.py` — Complete Verbatim Source)
Полный код скрипта вынесен в GitHub: [`k3_bridge_e2_right_majorana.py`](https://github.com/semjoninkin/embeddings/blob/main/E/E2/k3_bridge_e2_right_majorana.py)
---
## 5. Related Pages
- [\[044\] Bridge E2 Analysis: Self-Adjointness and Edge Oscillation Origin](https://app.notion.com/p/43e90e851bce81808e82e6d7823b6fc3)
- [\[044\] Bridge E3 (E1 + E2): Majorana Braiding — Non-Abelian Sign from Mode Exchange](https://app.notion.com/p/43e90e851bce815fb871f4e119e20c17)
- [\[044\] Bridge E3 Analysis: Non-Abelian Statistics and Ivanov Matrix from Majorana Braiding](https://app.notion.com/p/43e90e851bce8149b5e7db11f4168396)
- [\[044\] Bridge E: Majorana Zero Modes from Chern Edge States via Particle-Hole Symmetry](https://app.notion.com/p/43e90e851bce8130adbbd6bb69a52568)
- [\[044\] Bridge E1: Particle-Hole Symmetry on Hofstadter Cylinder — Zero Mode Search](https://app.notion.com/p/43e90e851bce819aa781f19da27a8739)
- [\[044\] Bridge E1 Analysis: Majorana Fermion as Spatially Separated Pair](https://app.notion.com/p/43e90e851bce814aaeb4cfe08a221126)
- [\[044\] Bridge D1: Cylinder Edge Test — SL(2, Z) Duality and Chern Edge Modes](https://app.notion.com/p/43e90e851bce81e2b087f84ba7686d8f)
- [\[044\] Bridge D: Bulk-Edge Correspondence — SL(2, Z) Duality Meets Hofstadter Bulk Zones](https://app.notion.com/p/43e90e851bce81b7b8d8f4eb5ad37d90)
- 📄 [\[044\] Bridge E2 Analysis: Self-Adjointness and Edge Oscillation Origin](%5B044%5D%20Bridge%20E2_%20Right-Edge%20Majorana%20Mode%20%E2%80%94%20Independent%20Self-Adjoint%20Operator%2043e90e85/%5B044%5D%20Bridge%20E2%20Analysis_%20Self-Adjointness%20and%20Edge%20Oscillation%20Origin%2043e90e85.md)
