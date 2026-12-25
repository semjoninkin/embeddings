# [044] Bridge E1: Particle-Hole Symmetry on Hofstadter Cylinder — Zero Mode Search

> Status: Completed — Experiment 16 (Bridge E1, Zero Free Parameters: <code>t_x = t_y = Δ = 1</code>, <code>μ = E_F</code> from Bridge D1)<br>First experimental test under [[044] Bridge E: Majorana Zero Modes from Chern Edge States via Particle-Hole Symmetry](../bridge_e_page.md), built directly on the open-boundary Harper–Hofstadter cylinder of [[044] Bridge D1: Cylinder Edge Test — SL(2, Z) Duality and Chern Edge Modes](../../D/D1/bridge_d1_page.md) and [[044] Bridge D1 Analysis: Wilson Loops and Majorana Modes from Chern Edge States](../../D/D1/bridge_d1_analysis_page.md).

---

## 1. Class D Hofstadter–BdG Spectrum, Finite-Size Scaling & KMS Thermal Robustness

![](bridge_e1_phs_majorana.png)

Left: Open-boundary Class D Hofstadter–BdG cylinder dispersion at <code>Φ = 1/4, μ = −1.85, Δ = 1</code> (<code>t_x = t_y = Δ = 1</code>, zero free parameters) showing isolated red Majorana edge X-crossings pinned at <code>E = 0</code> at both <code>k_y = 0</code> and <code>k_y = ±π</code>. Middle: Exponential finite-size decay of <code>|E_0(L_x)|</code> (<code>10⁻⁵ → 10⁻¹⁰ → 10⁻¹⁴ → 10⁻¹⁵</code>) for topological <code>Φ = 1/4, Δ = 1</code> vs. flat gapped controls (<code>Δ = 0</code> and trivial <code>Φ = 1/8</code>). Right: KMS Fermi–Dirac thermal occupation <code>f_FD(E_0, β) = 1/2</code> (strictly pinned at all <code>β</code>) vs. bulk gap edge <code>f_FD(E_next, β)</code> approaching <code>β_c = 2.0</code>.

---

## 2. Verified Results Tables (Zero Free Parameters)

### A. Exact PHS, Spectral 1D <code>ℤ₂</code> Pfaffian & Edge Majorana Zero-Mode Check (<code>L_x = 80</code>)

\| Configuration (<code>t_x = t_y = 1</code>) \| PHS err <code>‖Ξ H Ξ⁻¹ + H‖</code> \| Spectral <code>ν_1D(0), ν_1D(π)</code> \| <code>E_0</code> (<code>k_y = 0 / π</code>) \| Bulk gap <code>E_next</code> \| Edge weights <code>W_L, W_R</code> \| Self-conjugacy <code>|⟨ψ|Ξ|ψ⟩|</code> \|<br>\|---\|---\|---\|---\|---\|---\|---\|<br>\| Control (<code>Δ = 0, Φ = 1/4, μ = −1.85</code>) \| <code>0.00e+00</code> \| <code>+1, +1</code> (Trivial) \| <code>0.8822 / 0.5995</code> \| <code>0.8834 / 0.8827</code> \| <code>0.9999 / 0.0000</code> \| <code>0.000000</code> (fermionic) \|<br>\| Class D (<code>Δ = 1, Φ = 1/4, μ = −1.85</code>) \| <code>0.00e+00</code> \| <code>−1, −1</code> (Topological) \| <code>1.02×10⁻¹⁵ / 1.30×10⁻¹⁵</code> \| <code>0.4200</code> \| <code>0.999767, 0.999767</code> \| <code>1.000000, 1.000000</code> \|<br>\| Class D (<code>Δ = 1, Φ = 1/8, μ = −2.65</code>) \| <code>0.00e+00</code> \| <code>+1, +1</code> (Trivial) \| <code>0.0635 / 0.0641</code> \| <code>0.0733 / 0.0753</code> \| <code>0.1193, 0.1184</code> (bulk) \| <code>1.000000</code> (no zero mode) \|

### B. Finite-Size Artifact Control (<code>|E_0(L_x)|</code> Across <code>L_x = 20..120</code>, <code>k_y = 0</code>)

| Cylinder width <code>L_x</code> | Class D <code>Φ = 1/4, Δ = 1</code>: <code>E_0</code> | <code>E_next</code> | <code>W_L, W_R</code> | Class D <code>Φ = 1/8, Δ = 1</code> (Trivial): <code>E_0</code> (<code>W_L</code>) |
| --- | --- | --- | --- | --- |
| <code>20</code> | <code>1.477 × 10⁻⁵</code> | <code>0.4335</code> | <code>0.999767, 0.999767</code> | <code>9.075 × 10⁻²</code> (<code>0.99995</code>) |
| <code>40</code> | <code>4.248 × 10⁻¹⁰</code> | <code>0.4227</code> | <code>0.999767, 0.999767</code> | <code>7.030 × 10⁻²</code> (<code>0.45058</code>) |
| <code>60</code> | <code>1.180 × 10⁻¹⁴</code> | <code>0.4207</code> | <code>0.999767, 0.999767</code> | <code>6.619 × 10⁻²</code> (<code>0.24849</code>) |
| <code>80</code> | <code>1.022 × 10⁻¹⁵</code> | <code>0.4200</code> | <code>0.999767, 0.999767</code> | <code>6.350 × 10⁻²</code> (<code>0.11932</code>) |
| <code>120</code> | <code>1.978 × 10⁻¹⁵</code> (machine floor) | <code>0.4195</code> | <code>0.999767, 0.999767</code> | <code>6.170 × 10⁻²</code> (<code>0.04541</code>) |

### C. KMS Thermal Robustness (<code>Φ = 1/4, Δ = 1</code>, <code>E_0 = 1.02 × 10⁻¹⁵</code>, <code>E_next = 0.4200</code>)

| Inverse temp <code>β</code> | Majorana <code>f_FD(E_0, β)</code> | Bulk edge <code>f_FD(E_next, β)</code> | Ratio <code>f_FD(E_next) / f_FD(E_0)</code> | Mode entropy <code>S_0(β)</code> (target <code>ln 2 = 0.693147</code>) |
| --- | --- | --- | --- | --- |
| <code>16.0</code> (cold) | <code>0.500000</code> | <code>0.001205</code> | <code>0.0024</code> | <code>0.693147</code> |
| <code>8.0</code> | <code>0.500000</code> | <code>0.033564</code> | <code>0.0671</code> | <code>0.693147</code> |
| <code>4.0</code> | <code>0.500000</code> | <code>0.157085</code> | <code>0.3142</code> | <code>0.693147</code> |
| <code>2.0</code> (<code>β_c</code>) | <code>0.500000</code> | <code>0.301527</code> | <code>0.6031</code> | <code>0.693147</code> |
| <code>1.0</code> (hot) | <code>0.500000</code> | <code>0.396512</code> | <code>0.7930</code> | <code>0.693147</code> |
| <code>0.5</code> | <code>0.500000</code> | <code>0.447690</code> | <code>0.8954</code> | <code>0.693147</code> |

---

## 3. Verified Physical Conclusions

1. Exact Majorana Zero Modes on Both Edges at <code>Φ = 1/4, Δ = 1</code>: With zero free parameters (<code>t_x = t_y = Δ = 1</code>, <code>μ = −1.85</code> from Bridge D1), imposing exact particle–hole symmetry (<code>‖Ξ H Ξ⁻¹ + H‖ = 0</code>) produces a true self-conjugate Majorana zero mode (<code>E_0 ~ 10⁻¹⁵</code>, <code>W_L = W_R = 99.98%</code>, <code>|⟨ψ|Ξ|ψ⟩| = 1.000000</code>) on BOTH Left and Right edges at <code>k_y = 0</code> and <code>k_y = π</code>.
2. Exact Spectral <code>ℤ₂</code> Pfaffian Match (Zero Hard-Coding): The Parlett–Reid Majorana-basis Pfaffian gives <code>ν_1D(0) = −1, ν_1D(π) = −1</code> strictly where zero modes exist (<code>Φ = 1/4, Δ = 1</code>), and <code>+1, +1</code> in BOTH negative controls (<code>Δ = 0</code> pure Hofstadter doubling and <code>Φ = 1/8, μ = −2.65, Δ = 1</code>), where no zero mode forms.
3. Zero Finite-Size Artifact: As <code>L_x</code> grows <code>20 → 40 → 60 → 80 → 120</code>, <code>|E_0(L_x)|</code> decays exponentially by \~4.5 orders of magnitude per <code>+20</code> sites (<code>1.48×10⁻⁵ → 4.25×10⁻¹⁰ → 1.18×10⁻¹⁴ → 10⁻¹⁵</code>) while <code>W_L = W_R = 0.999767</code> stays rock-solid; in the trivial <code>Φ = 1/8</code> control, <code>W_L</code> collapses from <code>1.00</code> down to <code>0.045</code>, proving the finite-size check cleanly rejects fake zero modes.
4. KMS Thermal Robustness up to <code>β_c = 2.0</code>: Because <code>E_0 = 0</code> is locked by <code>Ξ</code>, the Majorana mode itself NEVER drifts into the bulk spectrum (<code>f_FD(E_0, β) = 1/2</code> and <code>S_0 = ln 2</code> at all <code>β</code>); thermal quasiparticle poisoning enters purely through the bulk gap <code>E_next = 0.4200</code> (<code>0.12%</code> at <code>β = 16</code>, <code>3.4%</code> at <code>β = 8</code>, reaching <code>30.2%</code> at <code>β_c = 2.0</code>).

---

## 4. Script Source Code (<code>k3_bridge_e1_phs_majorana.py</code> — Complete Verbatim Source)

Full source code: [`k3_bridge_e1_phs_majorana.py`](./k3_bridge_e1_phs_majorana.py) · Run log: [`bridge_e1_phs_majorana_run.txt`](./bridge_e1_phs_majorana_run.txt)

---

## 5. Related Pages

- [[044] Bridge E1 Analysis: Majorana Fermion as Spatially Separated Pair](bridge_e1_analysis_page.md)
- [[044] Bridge E2: Right-Edge Majorana Mode — Independent Self-Adjoint Operator](../E2/bridge_e2_page.md)
- [[044] Bridge E2 Analysis: Self-Adjointness and Edge Oscillation Origin](../E2/bridge_e2_analysis_page.md)
- [[044] Bridge E3 (E1 + E2): Majorana Braiding — Non-Abelian Sign from Mode Exchange](../E3/bridge_e3_page.md)
- [[044] Bridge E3 Analysis: Non-Abelian Statistics and Ivanov Matrix from Majorana Braiding](../E3/bridge_e3_analysis_page.md)
- [[044] Bridge E: Majorana Zero Modes from Chern Edge States via Particle-Hole Symmetry](../bridge_e_page.md)
- [[044] Bridge D1: Cylinder Edge Test — SL(2, Z) Duality and Chern Edge Modes](../../D/D1/bridge_d1_page.md)
- [[044] Bridge D1 Analysis: Wilson Loops and Majorana Modes from Chern Edge States](../../D/D1/bridge_d1_analysis_page.md)
- [[044] Bridge D: Bulk-Edge Correspondence — SL(2, Z) Duality Meets Hofstadter Bulk Zones](../../D/bridge_d_page.md)
- [[044] Bridge C: KMS Poles vs. Hofstadter Flat Bands — Spectral Boundary](../../C/bridge_c_page.md)

- [[044] Bridge E1 Analysis: Majorana Fermion as Spatially Separated Pair](bridge_e1_analysis_page.md)
