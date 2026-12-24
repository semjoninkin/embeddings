# [044] Bridge D3: Lee-Haldane Entanglement Spectrum — Fractional Quantum Hall Counting

> Status: Completed — Experiment 15 (Bridge D3, Zero Free Parameters; Exact <code>1, 1, 2, 3, 5, 7, 11</code> Chiral Li–Haldane Counting & Honest 1-Sector vs. 4-Sector <code>U(1)₄</code> Distinction)<br>This page records Bridge D3 under [[044] Bridge D: Bulk-Edge Correspondence — SL(2, Z) Duality Meets Hofstadter Bulk Zones](../bridge_d_page.md), computing the exact Peschel single-particle entanglement spectrum <code>ξ(k_y)</code> and many-body reduced density matrix entanglement tower on the half-cylinder cut of the Harper–Hofstadter cylinder (<code>Φ = 1/4</code> and <code>Φ = 1/8</code>) and comparing directly against the 4-sector <code>U(1)₄</code> (<code>ν = 1/4</code>) KMS characters <code>χ_a(q) = θ_a(q) / η(q)</code>.

---

## 1. Li–Haldane Entanglement Spectrum Diagram

![](bridge_d3_li_haldane_es.png)

Left: Exact Peschel single-particle entanglement spectrum <code>ξ(k_y) = ln((1 − λ)/λ)</code> across the virtual half-cylinder cut (<code>L_x = 40</code>, <code>t_x = t_y = 1</code>) at <code>Φ = 1/4</code> (red, crossing <code>ξ = 0</code> at <code>k_y = 5π/4</code>) and <code>Φ = 1/8</code> (blue, crossing <code>ξ = 0</code> at <code>k_y = π/8</code>), each with exact net chirality <code>−1</code> (<code>|C₀| = 1</code>). Right: Many-body entanglement tower at <code>Φ = 1/4</code> showing the exact chiral partition degeneracy <code>1, 1, 2, 3, 5, 7, 11</code> across momentum sectors <code>ΔK = 0..6</code>.

---

## 2. Verified Entanglement Level-Counting Table (Zero Free Parameters)

### Single-Particle Virtual Cut Crossings (<code>ξ = 0</code>, <code>λ = 1/2</code>)

\| Flux <code>Φ</code> (<code>E_F</code>, <code>L_x = 40</code>) \| Crossing momentum <code>k_y</code> \| Slope <code>dξ / dk_y</code> \| Net entanglement chirality \| Bulk Chern <code>|C₀|</code> \|<br>\|---\|---\|---\|---\|---\|<br>\| <code>1/4</code> (<code>E_F = −1.85</code>) \| <code>3.92699 rad</code> (<code>5π / 4</code>) \| <code>−3.11791</code> \| <code>−1</code> \| <code>1</code> (exact match) \|<br>\| <code>1/8</code> (<code>E_F = −2.65</code>) \| <code>0.39270 rad</code> (<code>π / 8</code>) \| <code>−2.92544</code> \| <code>−1</code> \| <code>1</code> (exact match) \|

### Many-Body Degeneracy Counting (<code>ΔK = 0..6</code>) vs. <code>U(1)₄</code> (<code>ν = 1/4</code>) KMS

| Momentum <code>ΔK</code> | Hofstadter <code>Φ = 1/4</code> | Hofstadter <code>Φ = 1/8</code> | <code>U(1)</code> bosonic <code>p(ΔK)</code> (<code>1 / η(q)</code>) | <code>U(1)₄</code> <code>a = 0</code> (<code>h₀ = 0</code>) | <code>U(1)₄</code> <code>a = 1, 3</code> (<code>h = 1/8</code>) | <code>U(1)₄</code> <code>a = 2</code> (<code>h₂ = 1/2</code>) |
| --- | --- | --- | --- | --- | --- | --- |
| <code>0</code> | <code>1</code> | <code>1</code> | <code>1</code> | <code>1</code> | <code>1</code> | <code>2</code> |
| <code>1</code> | <code>1</code> | <code>1</code> | <code>1</code> | <code>1</code> | <code>2</code> | <code>2</code> |
| <code>2</code> | <code>2</code> | <code>2</code> | <code>2</code> | <code>4</code> (+2 from <code>2 q²</code> in <code>Θ_{⟨v⟩}</code>) | <code>3</code> | <code>4</code> |
| <code>3</code> | <code>3</code> | <code>3</code> | <code>3</code> | <code>5</code> | <code>6</code> | <code>6</code> |
| <code>4</code> | <code>5</code> | <code>5</code> | <code>5</code> | <code>9</code> | <code>9</code> | <code>12</code> |
| <code>5</code> | <code>7</code> | <code>7</code> | <code>7</code> | <code>13</code> | <code>14</code> | <code>16</code> |
| <code>6</code> | <code>11</code> | <code>11</code> | <code>11</code> | <code>21</code> | <code>22</code> | <code>26</code> |

---

## 3. Honest Physical Conclusion (Completing Bridge D)

1. Exact Intra-Sector Li–Haldane Chiral Counting (<code>1, 1, 2, 3, 5, 7, 11</code>): Across the virtual bulk cut of the Hofstadter cylinder (<code>Φ = 1/4</code> and <code>Φ = 1/8</code>), the entanglement spectrum reproduces a single chiral mode crossing <code>ξ = 0</code> (<code>|chirality| = 1 = |C₀|</code>), and its many-body reduced density matrix reproduces the exact <code>c = 1</code> chiral oscillator partition sequence <code>1, 1, 2, 3, 5, 7, 11</code> (<code>1/η(q)</code>) for <code>ΔK = 0..6</code> — identical to the chiral descendant tower inside any single fixed-charge sector of <code>U(1)₄</code> (<code>ν = 1/4</code>).
2. Honest 1-Sector vs. 4-Sector Distinction (Consistent with Bridge D2): The non-interacting Hofstadter cylinder has 1 topological ground-state sector (<code>U(1)₁</code>, <code>D = 1</code>, <code>γ = 0</code>), whereas the interacting <code>ν = 1/4</code> <code>U(1)₄</code> KMS theory (<code>|A_M| = 4</code>, <code>D = 2</code>, <code>γ = ln 2</code>) has 4 distinct topological ground-state sectors <code>a ∈ ℤ/4ℤ</code> (<code>h_a = 0, 1/8, 1/2, 1/8</code>), and in the vacuum sector <code>χ_0(q) = Θ_{⟨v⟩}(q) / η(q)</code> the jump from <code>2</code> to <code>4</code> at <code>ΔK = 2</code> comes directly from the <code>2 q²</code> charge-shift primaries of our K3 lattice theta series <code>Θ_{⟨v⟩}(q) = 1 + 2 q² + 2 q⁸ + …</code> (<code>v² = −4</code>).

> Open-question analysis (unverified working hypothesis on passing from this lattice entanglement tower to continuum Landau levels via <code>U(1)₄</code> KMS) has been moved to: [[044] Bridge D3 Analysis: Lee-Haldane Tower and Landau Levels via KMS](bridge_d3_analysis_page.md).

---

## 4. Script Source Code (<code>k3_bridge_d3_li_haldane_es.py</code> — Complete Verbatim Source)

Full source code: [`k3_bridge_d3_li_haldane_es.py`](./k3_bridge_d3_li_haldane_es.py) · Run log: [`bridge_d3_li_haldane_es_run.txt`](./bridge_d3_li_haldane_es_run.txt)

---

## 5. Related Pages

- [[044] Bridge D3 Analysis: Lee-Haldane Tower and Landau Levels via KMS](bridge_d3_analysis_page.md)
- [[044] Bridge D: Bulk-Edge Correspondence — SL(2, Z) Duality Meets Hofstadter Bulk Zones](../bridge_d_page.md)
- [[044] Bridge D1: Cylinder Edge Test — SL(2, Z) Duality and Chern Edge Modes](../D1/bridge_d1_page.md)
- [[044] Bridge D2: Edge Entropy vs SL(2, Z) KMS — Kitaev-Preskill Topological Entropy](../D2/bridge_d2_page.md)
- [[044] Bridge C: KMS Poles vs. Hofstadter Flat Bands — Spectral Boundary](../../C/bridge_c_page.md)

- [[044] Bridge D3 Analysis: Lee-Haldane Tower and Landau Levels via KMS](bridge_d3_analysis_page.md)
