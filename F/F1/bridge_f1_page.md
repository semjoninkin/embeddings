# [044] Bridge F1: Theta Series from Jacobi Identities — Vacuum Character Decomposition

<b>Status:</b> Completed — Zero Free Parameters (<code>k3_bridge_f1_jacobi_theta.py</code>, precision <code>10⁻¹⁶</code>–<code>10⁻¹⁵</code>).<br /><b>Format:</b> Clean Unicode math, no LaTeX.<br /><b>Parent / Reference:</b> [[044] Bridge F: KMS States as Generators of Non-Abelian Statistics and Theta Series](../bridge_f_page.md) · [[044] Bridge H: Jacobi Identities and Theta Functions](../../H/bridge_h_page.md) · [[041] Pre-Bridge 0: FQH Modular SL(2, Z) Representation and K3 Monodromy](https://app.notion.com/p/43e90e851bce81babc54d77c13df4768)

---

## 1. Experiment Setup (Zero Free Parameters)

From [[041] Pre-Bridge 0: FQH Modular SL(2, Z) Representation and K3 Monodromy](https://app.notion.com/p/43e90e851bce81babc54d77c13df4768) we take the even rank-1 lattice <code>Λ = ⟨v⟩</code> (<code>v = P − S − 2F</code>, <code>|v²| = 4</code>, discriminant group <code>A_M ≅ ℤ/4ℤ</code>) of our elliptic K3 surface <code>y² = x³ + (t⁸ − 1)x + t¹²</code> with the vacuum theta series:

- <code>Θ_{⟨v⟩}(τ) = ∑_{n ∈ ℤ} q^{2 n²} = 1 + 2 q² + 2 q⁸ + 2 q¹⁸ + …</code> (<code>q = e^{2πi τ}</code>)

The script <code>k3_bridge_f1_jacobi_theta.py</code>, with not a single fitting parameter, checks at six values of the modulus <code>τ</code> (including the high-temperature regime <code>τ = 0.3 i</code>, the self-dual point <code>τ = i</code>, the complex modulus <code>τ = 0.25 + 0.3 i</code>, and the hexagonal torus <code>τ = e^{2πi/3}</code>):

1. The exact decomposition of <code>Θ_{⟨v⟩}(τ)</code> and of all four numerators of the <code>U(1)₄</code> characters (<code>θ_a(τ) = ∑_{n ∈ ℤ} q^{2 (n + a/4)²}</code>, <code>a = 0, 1, 2, 3</code>) in terms of the classical Jacobi theta constants <code>ϑ₂, ϑ₃, ϑ₄</code>:
   - <code>θ₀(τ) = Θ_{⟨v⟩}(τ) = ϑ₃(0 | 4τ) = (ϑ₃(0 | τ) + ϑ₄(0 | τ)) / 2</code>
   - <code>θ₂(τ) = ϑ₂(0 | 4τ) = (ϑ₃(0 | τ) − ϑ₄(0 | τ)) / 2</code>
   - <code>θ₁(τ) = θ₃(τ) = ϑ₂(0 | τ) / 2</code>
2. The relation of the even theta functions to the <b>odd </b><b><code>ϑ₁(z | τ)</code></b> and the Dedekind denominator <code>η(τ)</code>:
   - Jacobi identity: <code>ϑ₃(0 | τ)⁴ − ϑ₂(0 | τ)⁴ − ϑ₄(0 | τ)⁴ = 0</code>
   - Derivative at zero: <code>∂_z ϑ₁(0 | τ) = π ϑ₂(0 | τ) ϑ₃(0 | τ) ϑ₄(0 | τ) = 2π η(τ)³</code>
   - The “even → odd” transition by a shift by the torus half-period <code>(1 + τ) / 2</code>: <code>ϑ₃(z + (1 + τ)/2 | τ) = i q^{−1/8} e^{−iπ z} ϑ₁(z | τ)</code>
3. Modular <code>S</code>-duality (<code>τ ↦ −1/τ</code>) and the vortex winding number of the phase <code>arg ϑ₁(z | 0.3 i)</code> around the zero <code>z = 0</code>.

---

## 2. Verified Numerical Results (<code>10⁻¹⁶</code>–<code>10⁻¹⁵</code>)

![](./bridge_f1_jacobi_theta.png)

### Table 1 — Decomposition of <code>Θ_{⟨v⟩}(τ)</code> and of all four <code>U(1)₄</code> numerators in terms of <code>ϑ₂, ϑ₃, ϑ₄</code>

\| Modulus <code>τ</code> \| <code>|Θ_{⟨v⟩}(τ)|</code> \| Error <code>Θ_{⟨v⟩} − (ϑ₃ + ϑ₄)/2</code> \| Error <code>θ₀ − Θ_{⟨v⟩}</code> \| Error <code>θ₂ − (ϑ₃ − ϑ₄)/2</code> \| Error <code>θ₁,₃ − ϑ₂/2</code> \|<br />\| --- \| --- \| --- \| --- \| --- \| --- \|<br />\| <code>0.3 i</code> (high-temp. KMS) \| <code>1.046109</code> \| <code>2.123 × 10⁻¹⁶</code> \| <code>2.123 × 10⁻¹⁶</code> \| <code>1.110 × 10⁻¹⁶</code> \| <code>1.110 × 10⁻¹⁶</code> \|<br />\| <code>0.5 i</code> \| <code>1.003735</code> \| <code>2.212 × 10⁻¹⁶</code> \| <code>0.000</code> \| <code>5.551 × 10⁻¹⁷</code> \| <code>0.000</code> \|<br />\| <code>1.0 i</code> (self-dual) \| <code>1.000007</code> \| <code>0.000</code> \| <code>0.000</code> \| <code>2.776 × 10⁻¹⁷</code> \| <code>0.000</code> \|<br />\| <code>2.0 i</code> (low-temp.) \| <code>1.000000</code> \| <code>0.000</code> \| <code>0.000</code> \| <code>7.026 × 10⁻¹⁷</code> \| <code>0.000</code> \|<br />\| <code>0.25 + 0.3 i</code> \| <code>0.953892</code> \| <code>5.646 × 10⁻¹⁸</code> \| <code>1.110 × 10⁻¹⁶</code> \| <code>0.000</code> \| <code>0.000</code> \|<br />\| <code>e^{2πi/3}</code> (hexagonal) \| <code>1.000038</code> \| <code>1.093 × 10⁻¹⁹</code> \| <code>0.000</code> \| <code>9.576 × 10⁻¹⁷</code> \| <code>5.551 × 10⁻¹⁷</code> \|

Maximum relative error over all moduli and all four <code>U(1)₄</code> sectors: <b><code>2.212 × 10⁻¹⁶</code></b>.

### Table 2 — Jacobi identities and the “even <code>ϑ₃</code> ↔ odd <code>ϑ₁</code>” transition

| Modulus <code>τ</code> | Error <code>ϑ₃⁴ − ϑ₂⁴ − ϑ₄⁴</code> | Error <code>∂_z ϑ₁(0) − π ϑ₂ϑ₃ϑ₄</code> | Error <code>∂_z ϑ₁(0) − 2π η³</code> | Error of the shift <code>ϑ₃ → ϑ₁</code> |
| --- | --- | --- | --- | --- |
| <code>0.3 i</code> | <code>4.612 × 10⁻¹⁶</code> | <code>0.000</code> | <code>4.776 × 10⁻¹⁶</code> | <code>2.657 × 10⁻¹⁶</code> |
| <code>0.5 i</code> | <code>2.256 × 10⁻¹⁶</code> | <code>1.202 × 10⁻¹⁶</code> | <code>1.443 × 10⁻¹⁵</code> | <code>4.827 × 10⁻¹⁶</code> |
| <code>1.0 i</code> | <code>6.375 × 10⁻¹⁶</code> | <code>0.000</code> | <code>3.118 × 10⁻¹⁶</code> | <code>5.393 × 10⁻¹⁷</code> |
| <code>2.0 i</code> | <code>6.563 × 10⁻¹⁶</code> | <code>0.000</code> | <code>5.100 × 10⁻¹⁶</code> | <code>2.149 × 10⁻¹⁶</code> |
| <code>0.25 + 0.3 i</code> | <code>7.276 × 10⁻¹⁶</code> | <code>2.589 × 10⁻¹⁶</code> | <code>2.287 × 10⁻¹⁶</code> | <code>8.046 × 10⁻¹⁷</code> |
| <code>e^{2πi/3}</code> | <code>1.160 × 10⁻¹⁵</code> | <code>1.377 × 10⁻¹⁶</code> | <code>8.712 × 10⁻¹⁶</code> | <code>2.559 × 10⁻¹⁶</code> |

### Check at the point <code>τ = 0.3 i</code> (<code>S: τ ↦ −1/τ = 3.3333 i</code>)

- <code>|q(0.3 i)| = 0.151836</code>, <code>|q(−1 / 0.3 i)| = 8.020 × 10⁻¹⁰</code>
- <code>Θ_{⟨v⟩}(0.3 i) = (ϑ₃(0 | 0.3 i) + ϑ₄(0 | 0.3 i)) / 2 = 1.046108786494</code>
- Error of modular <code>S</code>-duality for the odd <code>ϑ₁(z | 0.3 i)</code>: <b><code>1.271 × 10⁻¹⁶</code></b>
- Error of modular <code>S</code>-duality for the 4-vector of characters <code>χ_a(0.3 i)</code> (<code>U(1)₄</code>): <b><code>1.608 × 10⁻¹⁶</code></b>
- Topological winding number of the phase <code>arg ϑ₁(z | 0.3 i)</code> around the zero <code>z = 0</code>: <b><code>+1.000000000000</code></b> (an exact point vortex zero).

<b>Conclusion of the experiment:</b> the agreement <code>Θ_{⟨v⟩}(τ) = (ϑ₃(0 | τ) + ϑ₄(0 | τ)) / 2</code> is not a coincidence at a single point, but an exact modular identity over the entire upper half-plane <code>Im(τ) > 0</code> (including <code>τ = 0.3 i</code> and the hexagonal torus <code>τ = e^{2πi/3}</code>). When the argument <code>z</code> is shifted to the half-period <code>(1 + τ)/2</code>, the even vacuum function <code>ϑ₃</code> smoothly vanishes and turns into the odd <code>ϑ₁</code> with exact vortex winding <code>+1</code> (panels C and D).

---

## 3. Unverified working hypothesis: connection with Twisted Bilayer Graphene (TBG) and the magic angle

> <b>Status: open question, not verified (this script checks only the Jacobi identities for K3 / </b><b><code>U(1)₄</code></b><b>, not the graphene Hamiltonian).</b>

- In twisted bilayer graphene (TBG) at the magic angle (in the chiral limit of Tarnopolsky–Kruchkov–Vishwanath), the flat-band wave functions on the moiré hexagonal torus (<code>τ = e^{2πi/3}</code>) have the form of ratios of odd Jacobi theta functions <code>ϑ₁(z − z₀ | τ)</code> with simple zeros at the moiré defect points.
- <b>Working hypothesis:</b> the Hofstadter flat bands associated with our K3 lattice (<code>Pre-Root</code>, <code>Bridge C</code>, <code>Bridge D</code>) and the magic-angle flat bands in TBG may be described by a single modular structure via Jacobi theta series (even lattice series for the vacuum characters and the odd <code>ϑ₁(z | τ)</code> for point zeros / flat bands on the torus). Verifying this connection requires a separate clean numerical test of the chiral TBG Hamiltonian and remains an open question.

---

## 4. Full Source Code (<code>k3_bridge_f1_jacobi_theta.py</code>)

Full source code: [`k3_bridge_f1_jacobi_theta.py`](./k3_bridge_f1_jacobi_theta.py) · Run log: [`bridge_f1_jacobi_theta_run.txt`](./bridge_f1_jacobi_theta_run.txt)
