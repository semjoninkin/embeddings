# [044] Bridge D3: Lee-Haldane Entanglement Spectrum — Fractional Quantum Hall Counting

> Status: Completed — Experiment 15 (Bridge D3, Zero Free Parameters; Exact <code>1, 1, 2, 3, 5, 7, 11</code> Chiral Li–Haldane Counting & Honest 1-Sector vs. 4-Sector <code>U(1)₄</code> Distinction)<br>This page records Bridge D3 under [[044] Bridge D: Bulk-Edge Correspondence — SL(2, Z) Duality Meets Hofstadter Bulk Zones](https://app.notion.com/p/43e90e851bce81b7b8d8f4eb5ad37d90), computing the exact Peschel single-particle entanglement spectrum <code>ξ(k_y)</code> and many-body reduced density matrix entanglement tower on the half-cylinder cut of the Harper–Hofstadter cylinder (<code>Φ = 1/4</code> and <code>Φ = 1/8</code>) and comparing directly against the 4-sector <code>U(1)₄</code> (<code>ν = 1/4</code>) KMS characters <code>χ_a(q) = θ_a(q) / η(q)</code>.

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

> Open-question analysis (unverified working hypothesis on passing from this lattice entanglement tower to continuum Landau levels via <code>U(1)₄</code> KMS) has been moved to: [[044] Bridge D3 Analysis: Lee-Haldane Tower and Landau Levels via KMS](https://app.notion.com/p/43e90e851bce8190b59acdebd758788c).

---

## 4. Script Source Code (<code>k3_bridge_d3_li_haldane_es.py</code> — Complete Verbatim Source)

```py
"""
Experiment 15 (Bridge D3): Li-Haldane Entanglement Spectrum on the Hofstadter Cylinder
vs. U(1)_4 (nu = 1/4) Fractional Quantum Hall KMS Counting (Zero Free Parameters).
"""

import math
from itertools import combinations
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def cylinder_hamiltonian(ky, phi, Lx=40):
    H = np.zeros((Lx, Lx), dtype=np.float64)
    for x in range(Lx):
        H[x, x] = 2.0 * math.cos(ky + 2.0 * math.pi * phi * x)
    for x in range(Lx - 1):
        H[x, x + 1] = 1.0
        H[x + 1, x] = 1.0
    return H

def peschel_entanglement_spectrum(phi, E_F, Lx=40, Nk=181):
    half = Lx // 2
    kys = np.linspace(0.0, 2.0 * math.pi, Nk)
    dk = kys[1] - kys[0]
    all_xi = np.zeros((Nk, half))

    for i, ky in enumerate(kys):
        evals, evecs = np.linalg.eigh(cylinder_hamiltonian(ky, phi, Lx=Lx))
        U_occ = evecs[:, evals < E_F]
        C_A = U_occ[:half, :] @ U_occ[:half, :].T
        lam = np.clip(np.linalg.eigvalsh(C_A), 1e-12, 1.0 - 1e-12)
        all_xi[i] = np.sort(np.log((1.0 - lam) / lam))

    crossings = []
    for b in range(half):
        xb = all_xi[:, b]
        for i in range(Nk - 1):
            x0, x1 = xb[i], xb[i + 1]
            if (x0 * x1 <= 0.0) and (x0 != x1) and abs(x1 - x0) < 3.0:
                frac = -x0 / (x1 - x0)
                crossings.append((kys[i] + frac * dk, (x1 - x0) / dk))
    return kys, all_xi, crossings

def partition_numbers(max_n):
    p = [0] * (max_n + 1)
    p[0] = 1
    for k in range(1, max_n + 1):
        for n in range(k, max_n + 1):
            p[n] += p[n - k]
    return p

def many_body_chiral_es_counting(phi, E_F, Lx=40, Ly=64, max_dK=6):
    half = Lx // 2
    chiral_modes = []
    for m in range(Ly):
        ky = 2.0 * math.pi * m / Ly
        evals, evecs = np.linalg.eigh(cylinder_hamiltonian(ky, phi, Lx=Lx))
        U_occ = evecs[:, evals < E_F]
        C_A = U_occ[:half, :] @ U_occ[:half, :].T
        lam = np.clip(np.linalg.eigvalsh(C_A), 1e-12, 1.0 - 1e-12)
        xi = np.log((1.0 - lam) / lam)
        for xval in xi:
            if abs(xval) < 8.0:
                chiral_modes.append((m, float(xval)))

    zero_m = min(chiral_modes, key=lambda t: abs(t[1]))[0]
    by_dm = {}
    for m, xval in chiral_modes:
        dm = (m - zero_m + Ly // 2) % Ly - Ly // 2
        if abs(dm) <= max_dK + 2:
            if dm not in by_dm or abs(xval) < abs(by_dm[dm]):
                by_dm[dm] = xval

    slope_sign = 1 if by_dm.get(1, 1.0) > by_dm.get(-1, -1.0) else -1
    particles = [(slope_sign * dm, xv) for dm, xv in by_dm.items() if xv > 0 and slope_sign * dm >= 0]
    holes = [(slope_sign * dm, -xv) for dm, xv in by_dm.items() if xv <= 0 and slope_sign * dm <= 0]

    levels_by_dK = {dK: [] for dK in range(max_dK + 1)}
    levels_by_dK[0].append(0.0)
    for n_ph in range(1, min(4, len(particles), len(holes)) + 1):
        for p_sub in combinations(particles, n_ph):
            pk, pe = sum(p[0] for p in p_sub), sum(p[1] for p in p_sub)
            for h_sub in combinations(holes, n_ph):
                dK = pk - sum(h[0] for h in h_sub)
                if 0 <= dK <= max_dK:
                    levels_by_dK[dK].append(pe + sum(h[1] for h in h_sub))
    for dK in levels_by_dK:
        levels_by_dK[dK].sort()
    return levels_by_dK

def u1_4_kms_sector_degeneracies(max_dK=6):
    p = partition_numbers(max_dK + 10)
    sectors = {}
    for a in range(4):
        exps = sorted(set(((4 * m + a) ** 2) / 8.0 for m in range(-4, 5)))
        h_a = exps[0]
        theta_coeffs = [0] * (max_dK + 1)
        for m in range(-4, 5):
            diff = ((4 * m + a) ** 2) / 8.0 - h_a
            if abs(diff - round(diff)) < 1e-12:
                n = int(round(diff))
                if 0 <= n <= max_dK:
                    theta_coeffs[n] += 1
        chi_coeffs = [sum(theta_coeffs[k] * p[n - k] for k in range(n + 1)) for n in range(max_dK + 1)]
        sectors[a] = (h_a, theta_coeffs, chi_coeffs)
    return p[:max_dK + 1], sectors
```

---

## 5. Related Pages

- [[044] Bridge D3 Analysis: Lee-Haldane Tower and Landau Levels via KMS](https://app.notion.com/p/43e90e851bce8190b59acdebd758788c)
- [[044] Bridge D: Bulk-Edge Correspondence — SL(2, Z) Duality Meets Hofstadter Bulk Zones](https://app.notion.com/p/43e90e851bce81b7b8d8f4eb5ad37d90)
- [[044] Bridge D1: Cylinder Edge Test — SL(2, Z) Duality and Chern Edge Modes](https://app.notion.com/p/43e90e851bce81e2b087f84ba7686d8f)
- [[044] Bridge D2: Edge Entropy vs SL(2, Z) KMS — Kitaev-Preskill Topological Entropy](https://app.notion.com/p/43e90e851bce8163b6ebe5d3bf730483)
- [[044] Bridge C: KMS Poles vs. Hofstadter Flat Bands — Spectral Boundary](https://app.notion.com/p/43e90e851bce8123ab26d9068d6771c7)

- [[044] Bridge D3 Analysis: Lee-Haldane Tower and Landau Levels via KMS](https://app.notion.com/p/43e90e851bce8190b59acdebd758788c)
