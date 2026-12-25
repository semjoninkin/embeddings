# [044] Bridge D3: Lee-Haldane Entanglement Spectrum — Fractional Quantum Hall Counting

> **Status: Completed — Experiment 15 (Bridge D3, Zero Free Parameters; Exact** `1, 1, 2, 3, 5, 7, 11` **Chiral Li–Haldane Counting & Honest 1-Sector vs. 4-Sector** `U(1)₄` **Distinction)**
> This page records **Bridge D3** under [\[044\] Bridge D: Bulk-Edge Correspondence — SL(2, Z) Duality Meets Hofstadter Bulk Zones](https://app.notion.com/p/43e90e851bce81b7b8d8f4eb5ad37d90), computing the exact Peschel single-particle entanglement spectrum `ξ(k_y)` and many-body reduced density matrix entanglement tower on the half-cylinder cut of the Harper–Hofstadter cylinder (`Φ = 1/4` and `Φ = 1/8`) and comparing directly against the 4-sector `U(1)₄` (`ν = 1/4`) KMS characters `χ_a(q) = θ_a(q) / η(q)`.
---
## 1. Li–Haldane Entanglement Spectrum Diagram
![bridge_d3_li_haldane_es.png](https://raw.githubusercontent.com/semjoninkin/embeddings/52ef8d786c3257753d3d1bf6e29a26819befa89f/D/D3/bridge_d3_li_haldane_es.png)
*Left: Exact Peschel single-particle entanglement spectrum* `ξ(k_y) = ln((1 − λ)/λ)` *across the virtual half-cylinder cut (*`L_x = 40`*,* `t_x = t_y = 1`*) at* `Φ = 1/4` *(red, crossing* `ξ = 0` *at* `k_y = 5π/4`*) and* `Φ = 1/8` *(blue, crossing* `ξ = 0` *at* `k_y = π/8`*), each with exact net chirality* `−1` *(*`|C₀| = 1`*). Right: Many-body entanglement tower at* `Φ = 1/4` *showing the exact chiral partition degeneracy* `1, 1, 2, 3, 5, 7, 11` *across momentum sectors* `ΔK = 0..6`*.*
---
## 2. Verified Entanglement Level-Counting Table (Zero Free Parameters)
### Single-Particle Virtual Cut Crossings (`ξ = 0`, `λ = 1/2`)
| Flux `Φ` (`E_F`, `L_x = 40`) | Crossing momentum `k_y` | Slope `dξ / dk_y` | Net entanglement chirality | Bulk Chern `|C₀|` |
|---|---|---|---|---|
| `1/4` (`E_F = −1.85`) | `3.92699 rad` (`5π / 4`) | `−3.11791` | `−1` | `1` **(exact match)** |
| `1/8` (`E_F = −2.65`) | `0.39270 rad` (`π / 8`) | `−2.92544` | `−1` | `1` **(exact match)** |
### Many-Body Degeneracy Counting (`ΔK = 0..6`) vs. `U(1)₄` (`ν = 1/4`) KMS
| Momentum `ΔK` | Hofstadter `Φ = 1/4` | Hofstadter `Φ = 1/8` | `U(1)` bosonic `p(ΔK)` (`1 / η(q)`) | `U(1)₄` `a = 0` (`h₀ = 0`) | `U(1)₄` `a = 1, 3` (`h = 1/8`) | `U(1)₄` `a = 2` (`h₂ = 1/2`) |
| --- | --- | --- | --- | --- | --- | --- |
| `0` | `1` | `1` | `1` | `1` | `1` | `2` |
| `1` | `1` | `1` | `1` | `1` | `2` | `2` |
| `2` | `2` | `2` | `2` | `4` *(+2 from* `2 q²` *in* `Θ_{⟨v⟩}`*)* | `3` | `4` |
| `3` | `3` | `3` | `3` | `5` | `6` | `6` |
| `4` | `5` | `5` | `5` | `9` | `9` | `12` |
| `5` | `7` | `7` | `7` | `13` | `14` | `16` |
| `6` | `11` | `11` | `11` | `21` | `22` | `26` |
---
## 3. Honest Physical Conclusion (Completing Bridge D)
1. **Exact Intra-Sector Li–Haldane Chiral Counting (**`1, 1, 2, 3, 5, 7, 11`**):** Across the virtual bulk cut of the Hofstadter cylinder (`Φ = 1/4` and `Φ = 1/8`), the entanglement spectrum reproduces a single chiral mode crossing `ξ = 0` (`|chirality| = 1 = |C₀|`), and its many-body reduced density matrix reproduces the **exact** `c = 1` **chiral oscillator partition sequence** `1, 1, 2, 3, 5, 7, 11` (`1/η(q)`) for `ΔK = 0..6` — identical to the chiral descendant tower inside any single fixed-charge sector of `U(1)₄` (`ν = 1/4`).
2. **Honest 1-Sector vs. 4-Sector Distinction (Consistent with Bridge D2):** The non-interacting Hofstadter cylinder has **1 topological ground-state sector** (`U(1)₁`, `D = 1`, `γ = 0`), whereas the interacting `ν = 1/4` `U(1)₄` KMS theory (`|A_M| = 4`, `D = 2`, `γ = ln 2`) has **4 distinct topological ground-state sectors** `a ∈ ℤ/4ℤ` (`h_a = 0, 1/8, 1/2, 1/8`), and in the vacuum sector `χ_0(q) = Θ_{⟨v⟩}(q) / η(q)` the jump from `2` to `4` at `ΔK = 2` comes directly from the `2 q²` charge-shift primaries of our K3 lattice theta series `Θ_{⟨v⟩}(q) = 1 + 2 q² + 2 q⁸ + …` (`v² = −4`).
> *Open-question analysis (unverified working hypothesis on passing from this lattice entanglement tower to continuum Landau levels via* `U(1)₄` *KMS) has been moved to:* [\[044\] Bridge D3 Analysis: Lee-Haldane Tower and Landau Levels via KMS](https://app.notion.com/p/43e90e851bce8190b59acdebd758788c).
---
## 4. Script Source Code (`k3_bridge_d3_li_haldane_es.py` — Complete Verbatim Source)
Полный код скрипта вынесен в GitHub: [`k3_bridge_d3_li_haldane_es.py`](https://github.com/semjoninkin/embeddings/blob/main/D/D3/k3_bridge_d3_li_haldane_es.py)
---
## 5. Related Pages
- [\[044\] Bridge D3 Analysis: Lee-Haldane Tower and Landau Levels via KMS](https://app.notion.com/p/43e90e851bce8190b59acdebd758788c)
- [\[044\] Bridge D: Bulk-Edge Correspondence — SL(2, Z) Duality Meets Hofstadter Bulk Zones](https://app.notion.com/p/43e90e851bce81b7b8d8f4eb5ad37d90)
- [\[044\] Bridge D1: Cylinder Edge Test — SL(2, Z) Duality and Chern Edge Modes](https://app.notion.com/p/43e90e851bce81e2b087f84ba7686d8f)
- [\[044\] Bridge D2: Edge Entropy vs SL(2, Z) KMS — Kitaev-Preskill Topological Entropy](https://app.notion.com/p/43e90e851bce8163b6ebe5d3bf730483)
- [\[044\] Bridge C: KMS Poles vs. Hofstadter Flat Bands — Spectral Boundary](https://app.notion.com/p/43e90e851bce8123ab26d9068d6771c7)
- 📄 [\[044\] Bridge D3 Analysis: Lee-Haldane Tower and Landau Levels via KMS](%5B044%5D%20Bridge%20D3_%20Lee-Haldane%20Entanglement%20Spectrum%20%E2%80%94%20Fractional%20Quantum%20Hall%20Counting%2043e90e85/%5B044%5D%20Bridge%20D3%20Analysis_%20Lee-Haldane%20Tower%20and%20Landau%20Levels%20via%20KMS%2043e90e85.md)
