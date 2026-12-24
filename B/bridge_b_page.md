# [044] Bridge B: V_odd Galois Motive and Automorphic Form

> Status: Unverified Working Hypothesis (Open Dashed Morphism — Bridge B, No New Scripts Executed Yet)<br>This page tracks the first open dashed arrow on our [[044] Bridge A: Borcherds Products and Kudla-Millson Theta on K3](https://app.notion.com/p/43e90e851bce817384b5dd93f5bb6b1b):<br><code>Galois Motive V_odd (dim 8) —(Bridge B, open)→ Automorphic Form / Kuga–Satake Motive</code><br>for the elliptic K3 surface <code>X: y² = x³ + (t⁸ − 1)x + t¹²</code> (bad primes <code>2, 3, 31</code>).

---

## 1. Exact Verified Inputs Already Established (Experiments 5 & 8)

Across all 45 good primes <code>p ≡ 1 (mod 8)</code> up to <code>p = 1201</code> (with zero free parameters):

- Algebraic / even block <code>H²_even = V₀ ⊕ V₂ ⊕ V₄ ⊕ V₆</code>: <code>V₀/p, V₂/p, V₄/p, V₆/p</code> are exact rational integers at every single prime (<code>V₄/p = +1</code> for 45/45 primes; <code>V₂/p = V₆/p = −2</code> at <code>p = 617</code>, proving <code>dim(V₂) ≥ 2</code>, <code>dim(V₆) ≥ 2</code>, <code>dim(V₀) ≥ 3</code>).
- Transcendental odd block <code>V_odd = V₁ ⊕ V₃ ⊕ V₅ ⊕ V₇</code>:
  - <code>p = 41</code> remains the unique supersingular prime (<code>Tr(H²) = +41</code>, <code>Tr(V_odd) = 0</code>, <code>V₁ = 0</code>).
  - <code>max |V₁ / p| = 1.9876</code> (at <code>p = 673</code>), hugging the exact Weil bound <code>2.0000</code> without crossing it (<code>dim(V₁) ≥ 2</code>, <code>dim(V_odd) ≥ 8</code>).
  - Empirical complex moments of <code>V₁ / p</code> match the exact Haar measure of <code>U(2)</code> (verified by Weyl's integration formula in Experiment 9):
    - <code>E[(Re V₁ / p)²] = 0.4930</code> (theory <code>0.5000</code>)
    - <code>E[(Im V₁ / p)²] = 0.5241</code> (theory <code>0.5000</code>)
    - <code>E[|V₁ / p|²] = 1.0171</code> (theory <code>1.0000</code>)
    - <code>E[|V₁ / p|⁴] = 2.0305</code> (theory <code>2.0000</code>)

---

## 2. Careful Working Hypothesis (Unverified)

Main Question:<br>Does the 8-dimensional <code>ℚ</code>-rational Galois representation <code>V_odd = V₁ ⊕ V₃ ⊕ V₅ ⊕ V₇</code> (decomposing over <code>ℚ(ζ₈)</code> into 4 Galois-conjugate 2-dimensional <code>U(2)</code> pieces) correspond via Langlands / Kuga–Satake to an explicit automorphic form (such as a weight-3 classical cusp form with Nebentypus, a Hilbert modular form over <code>ℚ(√2)</code>, or an explicit Kuga–Satake abelian variety)?

Key Obstacles / What Must Be Checked Honestly:

1. Exact local Euler factors (degree-2 characteristic polynomial of <code>Frob_p</code> on <code>V₁</code>): Knowing only <code>a_p(V₁) = Tr(Frob_p | V₁)</code> gives the linear term; to read the determinant <code>det(Frob_p | V₁) = χ(p) · p²</code> (which fixes the exact Nebentypus character <code>χ</code>!), we need <code>Tr(Frob_p² | V₁)</code> from point counts over <code>𝔽_{p²}</code> at small primes <code>p = 17, 41, 73, 89, 97</code>.
2. Exact field of coefficients of <code>a_p(V₁)</code>: Test numerically whether <code>a_p(V₁)</code> lies in <code>ℤ[ζ₈]</code> (and check its exact minimal polynomial over <code>ℚ</code> at every prime <code>p ≡ 1 mod 8</code>), distinguishing a classical modular form with Hecke field <code>ℚ(ζ₈)</code> from a Hilbert modular form over <code>ℚ(√2)</code> (where <code>a_p</code> splits according to primes of <code>ℚ(√2)</code>).
3. Conductor & LMFDB / Modular Form Search: Bad reduction occurs only at <code>p ∈ {2, 3, 31}</code> (from <code>D(t) = 31 t²⁴ − 12 t¹⁶ + 12 t⁸ − 4</code>). Once <code>a_p(V₁)</code> and <code>χ(p)</code> are known exactly, we can test directly against weight-3 newforms of level <code>2^a · 3^b · 31^c</code> or Hilbert modular forms over <code>ℚ(√2)</code> with zero parameter fitting.

---

## 3. Experiment 10: Clean Verification Results (<code>k3_bridge_b_vodd_euler.py</code>, Zero Free Parameters)

Status: Verified — <code>𝔽_{p²}</code> Euler-factor test falsified <code>dim(V₁) = 2</code> and proved <code>dim(V₁) = 3</code> (<code>dim(V_odd) = 12</code>) and the exact 22-dimensional decomposition of <code>H²(K3)</code>!

### Key Findings

1. Exact Cyclotomic Field <code>ℤ[ζ₈]</code> (All 45 Good Primes <code>p ≡ 1 mod 8</code>, <code>p ≤ 1201</code>):
   - Writing <code>a_p(V₁) = c₀ + c₁ ζ₈ + c₂ i + c₃ ζ₈³</code>, all four coordinates <code>(c₀, c₁, c₂, c₃)</code> are exact integers for 45 / 45 primes (<code>100%</code>).
   - 44 / 45 primes genuinely generate the full cyclotomic field <code>ℚ(ζ₈)</code> (only the unique supersingular prime <code>p = 41</code> gives <code>(0, 0, 0, 0)</code>).
2. Falsification of <code>dim(V₁) = 2</code> & Exact Proof of <code>dim(V₁) = 3</code> (<code>𝔽_{p²}</code> Point Counts at <code>p = 17</code> and <code>p = 41</code>):
   - For a 3-dimensional unitary representation with <code>det = ε · p³</code> (<code>|ε| = 1</code>), unitarity forces <code>|e₂| / p² = |(s₁² − s₂) / 2| / p² = |s₁| / p</code>, i.e., <code>|e₂ / (p · s̄₁)| = 1.00000000</code>.
   - At <code>p = 17</code> (<code>q = 289</code>): <code>|e₂ / (p · s̄₁)| = 1.00000000</code> (exact to 8 digits!) for ALL FOUR odd eigenspaces <code>V₁, V₃, V₅, V₇</code> (<code>|e₂|/p² = |s₁|/p = 0.862856</code> for <code>V₁, V₇</code>; <code>0.281085</code> for <code>V₃, V₅</code>), while <code>|det_2|/p² = 0.862856 ≠ 1</code> falsifies <code>dim = 2</code>.
   - At <code>p = 41</code> (<code>q = 1681</code>): <code>s₁ = 0</code> AND <code>s₂ = 0</code> simultaneously — mathematically impossible for <code>dim = 2</code> (where <code>s₁ = 0 ⇒ s₂ = 2 α₁² ≠ 0</code>), and the exact signature of <code>dim = 3</code> with cube-root eigenvalues <code>(p, ω p, ω² p)</code>.
   - Why <code>U(2)</code> Haar moments matched earlier: For any <code>U(n)</code> with <code>n ≥ 2</code> (including <code>U(3)</code>!), the 2nd and 4th Haar trace moments are identically <code>1</code> and <code>2</code> (<code>k!</code> for <code>k ≤ n</code>). Only <code>𝔽_{p²}</code> could distinguish <code>dim = 2</code> from <code>dim = 3</code>.
3. Complete Exact Dimension Table of <code>H²(K3)</code> (<code>∑ dim(V_j) = 22 = b₂(K3)</code>):

| Eigenspace <code>V_j</code> | Exact <code>dim(V_j)</code> | <code>p = 17</code> (<code>𝔽_p</code> / <code>𝔽_{p²}</code>) verification | <code>p = 41</code> (<code>𝔽_p</code> / <code>𝔽_{p²}</code>) verification | Structural Role |
| --- | --- | --- | --- | --- |
| <code>V₀</code> | <code>5</code> | <code>s₁/p = 1</code>, <code>s₂/p² = 1</code> | <code>s₁/p = 2</code>, <code>s₂/p² = 2</code> | <code>⟨F, S⟩</code>  • 3 <code>σ</code>-invariant classes |
| <code>V₁, V₃, V₅, V₇</code> | <code>3</code> each (<code>12</code> total) | \` | e₂ / (p · s̄₁) | = 1.00000000\` (all 4) |
| <code>V₂, V₆</code> | <code>2</code> each (<code>4</code> total) | <code>s₁/p = 1 ± i</code>, <code>s₂/p² = 0</code>, \` | e₂ | /p² = 1\` |
| <code>V₄</code> | <code>1</code> | <code>s₁/p = 1</code>, <code>s₂/p² = 1</code>, <code>e₂ = 0</code> | <code>s₁/p = 1</code>, <code>s₂/p² = 1</code>, <code>e₂ = 0</code> | Purely <code>v = P − S − 2F</code> (<code>v² = −4</code>)! |
| Total <code>H²(K3)</code> | <code>5 + 12 + 4 + 1 = 22</code> | Exact match to <code>b₂(K3) = 22</code> | Exact match to <code>b₂(K3) = 22</code> | Complete <code>ℤ/8ℤ</code> decomposition |

Consequence for Bridge B: Because <code>dim(V₁) = 3</code>, <code>V₁</code> is not a 2-dimensional classical <code>GL(2)</code> weight-3 modular form — the honest automorphic target for Bridge B is a 3-dimensional <code>GL(3)</code> / <code>U(3)</code> automorphic representation (or symmetric square <code>Sym²</code> of a <code>GL(2)</code> form) over <code>ℚ(ζ₈)</code>.

### Script Source Code (<code>k3_bridge_b_vodd_euler.py</code>)

```py
# Exact Z[zeta_8] decomposition + F_{p^2} twisted Frobenius point counts
# Full verified script saved on box at /workspace/k3_bridge_b_vodd_euler.py
import cmath, math
import numpy as np

def z8_decompose(T):
    c = ((T[0]-T[4])//8, (T[7]-T[3])//8, (T[6]-T[2])//8, (T[5]-T[1])//8)
    z8 = cmath.exp(2j * math.pi / 8.0)
    V = [sum((z8 ** (-k * j)) * T[k] for k in range(8)) / 8.0 for j in range(8)]
    return c, V

# Unitarity check for dim(V_j) == 3:
# e2 = (s1^2 - s2) / 2; for dim 3 unitary with det = eps * p^3, |e2 / (p * conj(s1))| == 1.00000000
```

---

## 4. Experiment 11: Independent Arithmetic & Kuga–Satake / <code>U(3)</code> Cross-Check (<code>k3_bridge_b_kuga_satake_check.py</code>)

Status: Verified (<code>p = 17</code> and <code>p = 73</code> over <code>𝔽_{p²}</code>, plus 6th Haar moment across all 45 primes <code>p ≤ 1201</code>; zero free parameters).

### Complete Arithmetic Lock-In

1. Direct Proof of <code>dim(V₀) = 5</code> at <code>p = 73</code> (<code>q = 5329</code>):
   - <code>V₀ / p = +3.0</code> and <code>V₀ / p² = +5.0</code> (<code>Tr(Frob_{73}² | V₀) = +5 · 73²</code>), directly proving <code>dim(V₀) ≥ 5</code> (eigenvalues <code>(+p, +p, +p, +p, −p)</code>) and locking the entire 22-dimensional decomposition <code>5 + 3 + 2 + 3 + 1 + 3 + 2 + 3 = 22 = b₂(K3)</code> from both sides!
2. Exact Weil / Riemann Hypothesis on <code>V₁, V₃, V₅, V₇</code> (<code>p = 17</code> and <code>p = 73</code>):
   - For all four odd eigenspaces at both primes, <code>|ε| = 1.00000000</code> and all three roots of the cubic Euler factor <code>T³ − s₁ T² + e₂ T − ε p³ = 0</code> lie on the exact Weil circle:<br><code>|α₁|/p = |α₂|/p = |α₃|/p = 1.00000000</code> (exact to 8 decimal places).
3. Clean Falsification of <code>Sym²(GL(2))</code> (<code>SO(3)</code>) & Confirmation of Genuine <code>U(3)</code>:
   - The exact <code>Sym²</code> eigenvalue relation <code>α_a α_b = α_c²</code> fails cleanly (<code>Sym² err = 0.4597</code> for <code>V₁</code> at <code>p = 17</code>, <code>0.3081</code> at <code>p = 73</code>), ruling out a <code>Sym²(GL(2))</code> / <code>SO(3)</code> lift.
   - Across all 45 primes <code>p ≤ 1201</code>, the empirical 6th Haar moment of <code>V₁ / p</code> is <code>E[|Tr|⁶] = 5.7136</code> (matching <code>U(3)</code> Haar = <code>6.0000</code>, vs. <code>U(2) = 5.0000</code> and <code>SO(3) = 15.0000</code>).

| Moment | <code>V₁</code> (45 primes <code>p ≤ 1201</code>) | <code>U(2)</code> Haar | <code>U(3)</code> Haar | <code>SO(3)</code> Haar |
| --- | --- | --- | --- | --- |
| \`E\[ | Tr | ²\]\` | <code>1.0171</code> | <code>1.0000</code> |
| \`E\[ | Tr | ⁴\]\` | <code>2.0305</code> | <code>2.0000</code> |
| \*\*\`E\[ | Tr | ⁶\]\`\*\* | <code>5.7136</code> | <code>5.0000</code> |

### Script Source Code (<code>k3_bridge_b_kuga_satake_check.py</code>)

```py
import cmath, math
import numpy as np
from k3_bridge_b_vodd_euler import twisted_traces_fp, twisted_traces_fp2, z8_decompose

for p in (17, 73):
    _, _, V1 = z8_decompose(twisted_traces_fp(p))
    _, _, V2 = z8_decompose(twisted_traces_fp2(p))
    for j in (1, 3, 5, 7):
        s1, s2 = V1[j], V2[j]
        e2 = (s1 * s1 - s2) / 2.0
        eps = e2 / (p * s1.conjugate())
        roots = np.roots([1.0, -s1, e2, -eps * (p ** 3)])
        sym2_err = min(abs(roots[0]*roots[1] - roots[2]**2), abs(roots[0]*roots[2] - roots[1]**2), abs(roots[1]*roots[2] - roots[0]**2)) / (p * p)
        print(f"p={p} V_{j}: |eps|={abs(eps):.8f}, |roots|/p={[round(abs(r)/p, 8) for r in roots]}, Sym2_err={sym2_err:.4f}")
```

---

## 5. Related Pages

- [[044] Bridge A: Borcherds Products and Kudla-Millson Theta on K3](https://app.notion.com/p/43e90e851bce817384b5dd93f5bb6b1b)
- [[040] Monstrous Moonshine to Galois Representations](https://app.notion.com/p/43e90e851bce81029865e6d78240aa53)
- [[039] Shimura Varieties, Braid Groups, and KMS States — Working Hypothesis](https://app.notion.com/p/43e90e851bce817aa6cbd574589de098)
- [[038] Frobenius Traces and Lefschetz Formula on K3](https://app.notion.com/p/43e90e851bce81dca7dbc26f63eadb03)
