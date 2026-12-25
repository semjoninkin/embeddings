# [044] Bridge E3 (E1 + E2): Majorana Braiding — Non-Abelian Sign from Mode Exchange

> **Status: Completed — Experiment 18 (Bridge E3 = E1 + E2, Zero Free Parameters:** `Φ = 1/4, μ = −1.85, t_x = t_y = Δ = 1`**)**
> Adiabatic braiding of the Left Majorana zero mode `γ_L` ([\[044\] Bridge E1: Particle-Hole Symmetry on Hofstadter Cylinder — Zero Mode Search](https://app.notion.com/p/43e90e851bce819aa781f19da27a8739)) and the Right Majorana zero mode `γ_R` ([\[044\] Bridge E2: Right-Edge Majorana Mode — Independent Self-Adjoint Operator](https://app.notion.com/p/43e90e851bce81569e0dfd19f1e1ca1b)) across the gapped Class D Harper–Hofstadter bulk via the canonical 3-step T-junction domain-wall exchange (`D_x = +Δ, D_y = +i Δ`).
---
## 1. Adiabatic Gap, Zero-Mode Self-Adjointness & Braiding Trajectories
![bridge_e3_majorana_braiding.png](https://raw.githubusercontent.com/semjoninkin/embeddings/52ef8d786c3257753d3d1bf6e29a26819befa89f/E/E3/bridge_e3_majorana_braiding.png)
*Left (*`L_arm = 36, N = 109` *sites): Bulk gap* `E_next(s)` *remains strictly open (*`min E_next = 0.3297`*, blue) across the entire 3-step exchange* `s ∈ [0, 3]`*, while Majorana zero energy* `|E_0(s)|` *stays at* `10⁻¹⁵` *at the endpoints and below* `3.19 × 10⁻⁹` *at junction crossings (*`s = 0.5, 1.5, 2.5`*, red), and self-adjointness* `‖Ξ ψ(s) − ψ(s)‖ ≤ 1.21 × 10⁻¹³` *(green). Middle: Transported* `γ_L(s)` *moves* `Left arm L → Vertical arm V → Right arm R`*. Right: Transported* `γ_R(s)` *moves* `Right arm R → Left arm L`*.*
---
## 2. Verified Non-Abelian Braiding Results Table (Zero Free Parameters)
| Arm length `L_arm` (`N` sites) | Loop `‖H(3) − H(0)‖` | `max \|E_0(s)\|` | `min E_next(s)` | `max ‖Ξ ψ − ψ‖` | Single exchange `U_braid` | Double exchange `U_braid²` | `‖U_braid² − (−I)‖` |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `16` (`49`) | `0.00e+00` | `1.11 × 10⁻⁴` | `0.3297` | `2.47 × 10⁻¹⁴` | `[[+0.0001, +1.0000], [−1.0000, +0.0001]]` | `[[−1.0000, +0.0003], [−0.0003, −1.0000]]` | `3.83 × 10⁻⁴` |
| `24` (`73`) | `0.00e+00` | `1.69 × 10⁻⁶` | `0.3297` | `8.86 × 10⁻¹⁴` | `[[+0.0000, −1.0000], [+1.0000, +0.0000]]` | `[[−1.0000, −0.0000], [+0.0000, −1.0000]]` | `5.84 × 10⁻⁶` |
| `36` **(**`109`**)** | `0.00e+00` | `3.19 × 10⁻⁹` | `0.3297` | `1.21 × 10⁻¹³` | `[[0.000000, −1.000000], [+1.000000, 0.000000]]` | `[[−1.000000, 0.000000], [0.000000, −1.000000]]` | `1.10 × 10⁻⁸` |
| **Control** `B · B⁻¹` **(**`20`**)** | `0.00e+00` | `1.37 × 10⁻⁵` | `0.3297` | `2.61 × 10⁻¹⁴` | `[[+1.000000, 0.000000], [0.000000, +1.000000]]` | — | `‖U_ctrl − (+I)‖ = 3.31 × 10⁻¹⁴` |
---
## 3. Verified Physical Conclusions
1. **Exact Non-Abelian Ivanov Braiding Statistics (**`B = exp(±(π/4) γ_L γ_R)`**):** A single adiabatic exchange (`s: 0 → 3`) maps `γ_L ↦ +γ_R, γ_R ↦ −γ_L` (`U_braid = [[0, −1], [+1, 0]]`, `det = +1, Tr = 0`, `‖Im(U_braid)‖ = 6.04 × 10⁻¹⁴`). A full double exchange (`s: 0 → 6`, returning each mode to its original edge) yields `U_braid² = −I` **(**`γ_L ↦ −γ_L, γ_R ↦ −γ_R`**)** with error collapsing exponentially `3.83 × 10⁻⁴ → 5.84 × 10⁻⁶ → 1.10 × 10⁻⁸` as `L_arm = 16 → 24 → 36`.
2. **Negative Control Rules Out Gauge Artifacts:** Running the exact same path forward and backward (`B · B⁻¹`) returns `+I` to `3.31 × 10⁻¹⁴`, confirming that the `−1` sign is a pure topological Wilczek–Zee holonomy.
3. **Unbroken Self-Adjointness & Open Bulk Gap:** Throughout all 360 adiabatic steps, the bulk gap never closes (`min E_next(s) = 0.3297`), Majorana energy remains exponentially suppressed (`3.19 × 10⁻⁹` at `L_arm = 36`, `~10⁻¹⁵` at endpoints), and exact self-adjointness `γ = γ†` holds to `1.21 × 10⁻¹³`.
---
## 4. Script Source Code (`k3_bridge_e3_majorana_braiding.py` — Complete Verbatim Source)
Полный код скрипта вынесен в GitHub: [`k3_bridge_e3_majorana_braiding.py`](https://github.com/semjoninkin/embeddings/blob/main/E/E3/k3_bridge_e3_majorana_braiding.py)
---
## 5. Related Pages
- [\[044\] Bridge F: KMS States as Generators of Non-Abelian Statistics and Theta Series](https://app.notion.com/p/43e90e851bce815f814ef88d8248021e)
- [\[044\] Bridge E3 Analysis: Non-Abelian Statistics and Ivanov Matrix from Majorana Braiding](https://app.notion.com/p/43e90e851bce8149b5e7db11f4168396)
- [\[044\] Bridge E: Majorana Zero Modes from Chern Edge States via Particle-Hole Symmetry](https://app.notion.com/p/43e90e851bce8130adbbd6bb69a52568)
- [\[044\] Bridge E1: Particle-Hole Symmetry on Hofstadter Cylinder — Zero Mode Search](https://app.notion.com/p/43e90e851bce819aa781f19da27a8739)
- [\[044\] Bridge E1 Analysis: Majorana Fermion as Spatially Separated Pair](https://app.notion.com/p/43e90e851bce814aaeb4cfe08a221126)
- [\[044\] Bridge E2: Right-Edge Majorana Mode — Independent Self-Adjoint Operator](https://app.notion.com/p/43e90e851bce81569e0dfd19f1e1ca1b)
- [\[044\] Bridge E2 Analysis: Self-Adjointness and Edge Oscillation Origin](https://app.notion.com/p/43e90e851bce81808e82e6d7823b6fc3)
- [\[044\] Bridge D: Bulk-Edge Correspondence — SL(2, Z) Duality Meets Hofstadter Bulk Zones](https://app.notion.com/p/43e90e851bce81b7b8d8f4eb5ad37d90)
- 📄 [\[044\] Bridge E3 Analysis: Non-Abelian Statistics and Ivanov Matrix from Majorana Braiding](%5B044%5D%20Bridge%20E3%20%28E1%20+%20E2%29_%20Majorana%20Braiding%20%E2%80%94%20Non-Abelian%20Sign%20from%20Mode%20Exchange%2043e90e85/%5B044%5D%20Bridge%20E3%20Analysis_%20Non-Abelian%20Statistics%20and%20Ivanov%20Matrix%20from%20Majorana%20Braiding%2043e90e85.md)
