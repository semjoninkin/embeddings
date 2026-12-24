# [044] Bridge E3 (E1 + E2): Majorana Braiding — Non-Abelian Sign from Mode Exchange

> <b>Status: Completed — Experiment 18 (Bridge E3 = E1 + E2, Zero Free Parameters: </b><b><code>Φ = 1/4, μ = −1.85, t_x = t_y = Δ = 1</code></b><b>)</b><br />Adiabatic braiding of the Left Majorana zero mode <code>γ_L</code> ([[044] Bridge E1: Particle-Hole Symmetry on Hofstadter Cylinder — Zero Mode Search](../E1/bridge_e1_page.md)) and the Right Majorana zero mode <code>γ_R</code> ([[044] Bridge E2: Right-Edge Majorana Mode — Independent Self-Adjoint Operator](../E2/bridge_e2_page.md)) across the gapped Class D Harper–Hofstadter bulk via the canonical 3-step T-junction domain-wall exchange (<code>D_x = +Δ, D_y = +i Δ</code>).

---

## 1. Adiabatic Gap, Zero-Mode Self-Adjointness & Braiding Trajectories

![](./bridge_e3_majorana_braiding.png)

<i>Left (</i><i><code>L_arm = 36, N = 109</code></i><i> sites): Bulk gap </i><i><code>E_next(s)</code></i><i> remains strictly open (</i><i><code>min E_next = 0.3297</code></i><i>, blue) across the entire 3-step exchange </i><i><code>s ∈ [0, 3]</code></i><i>, while Majorana zero energy </i><i><code>|E_0(s)|</code></i><i> stays at </i><i><code>10⁻¹⁵</code></i><i> at the endpoints and below </i><i><code>3.19 × 10⁻⁹</code></i><i> at junction crossings (</i><i><code>s = 0.5, 1.5, 2.5</code></i><i>, red), and self-adjointness </i><i><code>‖Ξ ψ(s) − ψ(s)‖ ≤ 1.21 × 10⁻¹³</code></i><i> (green). Middle: Transported </i><i><code>γ_L(s)</code></i><i> moves </i><i><code>Left arm L → Vertical arm V → Right arm R</code></i><i>. Right: Transported </i><i><code>γ_R(s)</code></i><i> moves </i><i><code>Right arm R → Left arm L</code></i><i>.</i>

---

## 2. Verified Non-Abelian Braiding Results Table (Zero Free Parameters)

| Arm length <code>L_arm</code> (<code>N</code> sites) | Loop <code>‖H(3) − H(0)‖</code> | <code>max \|E_0(s)\|</code> | <code>min E_next(s)</code> | <code>max ‖Ξ ψ − ψ‖</code> | Single exchange <code>U_braid</code> | Double exchange <code>U_braid²</code> | <code>‖U_braid² − (−I)‖</code> |
| --- | --- | --- | --- | --- | --- | --- | --- |
| <code>16</code> (<code>49</code>) | <code>0.00e+00</code> | <code>1.11 × 10⁻⁴</code> | <code>0.3297</code> | <code>2.47 × 10⁻¹⁴</code> | <code>[[+0.0001, +1.0000], [−1.0000, +0.0001]]</code> | <code>[[−1.0000, +0.0003], [−0.0003, −1.0000]]</code> | <code>3.83 × 10⁻⁴</code> |
| <code>24</code> (<code>73</code>) | <code>0.00e+00</code> | <code>1.69 × 10⁻⁶</code> | <code>0.3297</code> | <code>8.86 × 10⁻¹⁴</code> | <code>[[+0.0000, −1.0000], [+1.0000, +0.0000]]</code> | <code>[[−1.0000, −0.0000], [+0.0000, −1.0000]]</code> | <code>5.84 × 10⁻⁶</code> |
| <b><code>36</code></b><b> (</b><b><code>109</code></b><b>)</b> | <b><code>0.00e+00</code></b> | <b><code>3.19 × 10⁻⁹</code></b> | <b><code>0.3297</code></b> | <b><code>1.21 × 10⁻¹³</code></b> | <b><code>[[0.000000, −1.000000], [+1.000000, 0.000000]]</code></b> | <b><code>[[−1.000000, 0.000000], [0.000000, −1.000000]]</code></b> | <b><code>1.10 × 10⁻⁸</code></b> |
| <b>Control </b><b><code>B · B⁻¹</code></b><b> (</b><b><code>20</code></b><b>)</b> | <code>0.00e+00</code> | <code>1.37 × 10⁻⁵</code> | <code>0.3297</code> | <code>2.61 × 10⁻¹⁴</code> | <code>[[+1.000000, 0.000000], [0.000000, +1.000000]]</code> | — | <code>‖U_ctrl − (+I)‖ = 3.31 × 10⁻¹⁴</code> |

---

## 3. Verified Physical Conclusions

1. <b>Exact Non-Abelian Ivanov Braiding Statistics (</b><b><code>B = exp(±(π/4) γ_L γ_R)</code></b><b>):</b> A single adiabatic exchange (<code>s: 0 → 3</code>) maps <b><code>γ_L ↦ +γ_R, γ_R ↦ −γ_L</code></b> (<code>U_braid = [[0, −1], [+1, 0]]</code>, <code>det = +1, Tr = 0</code>, <code>‖Im(U_braid)‖ = 6.04 × 10⁻¹⁴</code>). A full double exchange (<code>s: 0 → 6</code>, returning each mode to its original edge) yields <b><code>U_braid² = −I</code></b><b> (</b><b><code>γ_L ↦ −γ_L, γ_R ↦ −γ_R</code></b><b>)</b> with error collapsing exponentially <b><code>3.83 × 10⁻⁴ → 5.84 × 10⁻⁶ → 1.10 × 10⁻⁸</code></b> as <code>L_arm = 16 → 24 → 36</code>.
2. <b>Negative Control Rules Out Gauge Artifacts:</b> Running the exact same path forward and backward (<code>B · B⁻¹</code>) returns <b><code>+I</code></b> to <b><code>3.31 × 10⁻¹⁴</code></b>, confirming that the <code>−1</code> sign is a pure topological Wilczek–Zee holonomy.
3. <b>Unbroken Self-Adjointness & Open Bulk Gap:</b> Throughout all 360 adiabatic steps, the bulk gap never closes (<code>min E_next(s) = 0.3297</code>), Majorana energy remains exponentially suppressed (<code>3.19 × 10⁻⁹</code> at <code>L_arm = 36</code>, <code>~10⁻¹⁵</code> at endpoints), and exact self-adjointness <code>γ = γ†</code> holds to <code>1.21 × 10⁻¹³</code>.

---

## 4. Script Source Code (<code>k3_bridge_e3_majorana_braiding.py</code> — Complete Verbatim Source)

Full source code: [`k3_bridge_e3_majorana_braiding.py`](./k3_bridge_e3_majorana_braiding.py) · Run log: [`bridge_e3_majorana_braiding_run.txt`](./bridge_e3_majorana_braiding_run.txt)

---

## 5. Related Pages

- [[044] Bridge F: KMS States as Generators of Non-Abelian Statistics and Theta Series](../../F/bridge_f_page.md)
- [[044] Bridge E3 Analysis: Non-Abelian Statistics and Ivanov Matrix from Majorana Braiding](bridge_e3_analysis_page.md)
- [[044] Bridge E: Majorana Zero Modes from Chern Edge States via Particle-Hole Symmetry](../bridge_e_page.md)
- [[044] Bridge E1: Particle-Hole Symmetry on Hofstadter Cylinder — Zero Mode Search](../E1/bridge_e1_page.md)
- [[044] Bridge E1 Analysis: Majorana Fermion as Spatially Separated Pair](../E1/bridge_e1_analysis_page.md)
- [[044] Bridge E2: Right-Edge Majorana Mode — Independent Self-Adjoint Operator](../E2/bridge_e2_page.md)
- [[044] Bridge E2 Analysis: Self-Adjointness and Edge Oscillation Origin](../E2/bridge_e2_analysis_page.md)
- [[044] Bridge D: Bulk-Edge Correspondence — SL(2, Z) Duality Meets Hofstadter Bulk Zones](../../D/bridge_d_page.md)

- [\[044\] Bridge E3 Analysis: Non-Abelian Statistics and Ivanov Matrix from Majorana Braiding](bridge_e3_analysis_page.md)
