# [044] Bridge E2: Right-Edge Majorana Mode — Independent Self-Adjoint Operator

> Status: Completed — Experiment 17 (Bridge E2, Zero Free Parameters: <code>Φ = 1/4, μ = −1.85, t_x = t_y = Δ = 1</code>)<br>Independent experimental isolation of the Right-edge Majorana zero mode <code>γ_R = γ_R†</code> on the Class D Harper–Hofstadter cylinder of [[044] Bridge E1: Particle-Hole Symmetry on Hofstadter Cylinder — Zero Mode Search](../E1/bridge_e1_page.md), without combining <code>γ_L</code> and <code>γ_R</code> into a Dirac operator.

---

## 1. Isolated Right-Edge Profile & Independent Self-Adjointness Plot

![](bridge_e2_right_majorana.png)

Left: Exponential localization of the isolated Right-edge Majorana zero mode <code>|ψ_R(x)|²</code> (<code>L_x = 80</code>, Right edge at <code>x = 79</code>) at <code>k_y = 0</code> (blue) and <code>k_y = π</code> (red), dropping below <code>10⁻¹⁷</code> already at the cylinder midpoint <code>x = 40</code> with period-4 magnetic modulation (<code>Φ = 1/4</code>) and zero Left-half contamination. Right: Direct spinor verification of <code>γ_R = γ_R†</code> (<code>u_R(x) = v_R*(x)</code> point-for-point on sites <code>x ∈ [68, 79]</code>, residual <code>2.42 × 10⁻¹⁵</code>).

Analysis of independent self-adjointness and the physical origin of the Right-edge oscillation is recorded on [[044] Bridge E2 Analysis: Self-Adjointness and Edge Oscillation Origin](bridge_e2_analysis_page.md).

---

## 2. Verified Independent Right-Edge Table (<code>γ_R = γ_R†</code>, Zero Free Parameters)

| Momentum <code>k_y</code> & Width <code>L_x</code> | Self-adjoint <code>‖Ξ ψ_R − ψ_R‖</code> | Spinor <code>‖u_R − v_R*‖</code> | Energy <code>E_R</code> (<code>‖H ψ_R‖</code>) | Right weight <code>W_R(8)</code> | Left-half leak <code>W_L_leak</code> | Decay <code>ξ_R</code> | Majorana real <code>‖Im(r_R)‖</code> | Right Pfaffian <code>σ_min(A_R)</code> (<code>σ_gap</code>) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <code>k_y = 0</code>, <code>L_x = 40</code> | <code>3.70 × 10⁻¹⁵</code> | <code>2.61 × 10⁻¹⁵</code> | <code>−1.01 × 10⁻¹⁷</code> (<code>4.25 × 10⁻¹⁰</code>) | <code>0.999767</code> | <code>8.27 × 10⁻¹⁰</code> | <code>0.8997</code> | <code>1.86 × 10⁻¹⁵</code> | <code>1.48 × 10⁻⁵</code> (<code>0.4335</code>) |
| <code>k_y = 0</code>, <code>L_x = 80</code> | <code>3.42 × 10⁻¹⁵</code> | <code>2.42 × 10⁻¹⁵</code> | <code>+1.57 × 10⁻¹⁷</code> (<code>3.30 × 10⁻¹⁵</code>) | <code>0.999767</code> | <code>6.85 × 10⁻¹⁹</code> | <code>0.8997</code> | <code>1.71 × 10⁻¹⁵</code> | <code>4.25 × 10⁻¹⁰</code> (<code>0.4227</code>) |
| <code>k_y = 0</code>, <code>L_x = 120</code> | <code>4.74 × 10⁻¹⁵</code> | <code>3.35 × 10⁻¹⁵</code> | <code>+2.08 × 10⁻¹⁷</code> (<code>4.14 × 10⁻¹⁵</code>) | <code>0.999767</code> | <code>5.37 × 10⁻²⁸</code> | <code>0.8997</code> | <code>2.37 × 10⁻¹⁵</code> | <code>1.21 × 10⁻¹⁴</code> (<code>0.4207</code>) |
| <code>k_y = π</code>, <code>L_x = 40</code> | <code>5.10 × 10⁻¹⁵</code> | <code>3.61 × 10⁻¹⁵</code> | <code>+3.59 × 10⁻¹⁵</code> (<code>5.78 × 10⁻¹⁰</code>) | <code>0.999767</code> | <code>8.27 × 10⁻¹⁰</code> | <code>1.0430</code> | <code>2.56 × 10⁻¹⁵</code> | <code>2.01 × 10⁻⁵</code> (<code>0.4342</code>) |
| <code>k_y = π</code>, <code>L_x = 80</code> | <code>5.36 × 10⁻¹⁵</code> | <code>3.79 × 10⁻¹⁵</code> | <code>+1.86 × 10⁻¹⁵</code> (<code>4.01 × 10⁻¹⁵</code>) | <code>0.999767</code> | <code>6.85 × 10⁻¹⁹</code> | <code>1.0430</code> | <code>2.68 × 10⁻¹⁵</code> | <code>5.78 × 10⁻¹⁰</code> (<code>0.4228</code>) |
| <code>k_y = π</code>, <code>L_x = 120</code> | <code>2.13 × 10⁻¹⁴</code> | <code>1.50 × 10⁻¹⁴</code> | <code>−6.06 × 10⁻¹⁵</code> (<code>8.32 × 10⁻¹⁵</code>) | <code>0.999767</code> | <code>7.06 × 10⁻²⁸</code> | <code>1.0430</code> | <code>1.06 × 10⁻¹⁴</code> | <code>1.65 × 10⁻¹⁴</code> (<code>0.4207</code>) |

In every case, the independent Majorana Clifford anticommutator <code>{γ_R, γ_R†} = 2.000000</code> is exact, and NO Left–Right Dirac combination is formed.

---

## 3. Verified Conclusion

The Right-edge zero mode <code>γ_R</code> stands on its own as an independent self-adjoint Majorana operator (<code>γ_R = γ_R†</code>, <code>‖Ξ ψ_R − ψ_R‖ ~ 10⁻¹⁵</code>, <code>u_R(x) = v_R*(x)</code>, <code>{γ_R, γ_R†} = 2</code>), strictly pinned at <code>E_R ~ 10⁻¹⁷</code>, localized <code>99.98%</code> within 8 sites of the Right boundary (<code>ξ_R = 0.90–1.04</code> sites) with Left-half leakage collapsing to <code>5.37 × 10⁻²⁸</code> at <code>L_x = 120</code>, and appearing as an exact real zero vector (<code>‖Im(r_R)‖ ~ 10⁻¹⁵</code>, <code>σ_min(A_R) = 1.21 × 10⁻¹⁴</code> vs. bulk gap <code>0.4207</code>) of the Right-half skew-symmetric Majorana Pfaffian matrix <code>A_R</code>.

---

## 4. Script Source Code (<code>k3_bridge_e2_right_majorana.py</code> — Complete Verbatim Source)

Full source code: [`k3_bridge_e2_right_majorana.py`](./k3_bridge_e2_right_majorana.py) · Run log: [`bridge_e2_right_majorana_run.txt`](./bridge_e2_right_majorana_run.txt)

---

## 5. Related Pages

- [[044] Bridge E2 Analysis: Self-Adjointness and Edge Oscillation Origin](bridge_e2_analysis_page.md)
- [[044] Bridge E3 (E1 + E2): Majorana Braiding — Non-Abelian Sign from Mode Exchange](../E3/bridge_e3_page.md)
- [[044] Bridge E3 Analysis: Non-Abelian Statistics and Ivanov Matrix from Majorana Braiding](../E3/bridge_e3_analysis_page.md)
- [[044] Bridge E: Majorana Zero Modes from Chern Edge States via Particle-Hole Symmetry](../bridge_e_page.md)
- [[044] Bridge E1: Particle-Hole Symmetry on Hofstadter Cylinder — Zero Mode Search](../E1/bridge_e1_page.md)
- [[044] Bridge E1 Analysis: Majorana Fermion as Spatially Separated Pair](../E1/bridge_e1_analysis_page.md)
- [[044] Bridge D1: Cylinder Edge Test — SL(2, Z) Duality and Chern Edge Modes](../../D/D1/bridge_d1_page.md)
- [[044] Bridge D: Bulk-Edge Correspondence — SL(2, Z) Duality Meets Hofstadter Bulk Zones](../../D/bridge_d_page.md)

- [[044] Bridge E2 Analysis: Self-Adjointness and Edge Oscillation Origin](bridge_e2_analysis_page.md)
