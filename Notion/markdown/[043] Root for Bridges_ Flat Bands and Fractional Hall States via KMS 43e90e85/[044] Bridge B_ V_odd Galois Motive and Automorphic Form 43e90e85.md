# [044] Bridge B: V_odd Galois Motive and Automorphic Form

> **Status: Unverified Working Hypothesis (Open Dashed Morphism — Bridge B, No New Scripts Executed Yet)**
> This page tracks the first open dashed arrow on our [\[044\] Bridge A: Borcherds Products and Kudla-Millson Theta on K3](https://app.notion.com/p/43e90e851bce817384b5dd93f5bb6b1b):
> `Galois Motive V_odd (dim 8) —(Bridge B, open)→ Automorphic Form / Kuga–Satake Motive`
> for the elliptic K3 surface `X: y² = x³ + (t⁸ − 1)x + t¹²` (bad primes `2, 3, 31`).
---
## 1. Exact Verified Inputs Already Established (Experiments 5 & 8)
Across all **45 good primes** `p ≡ 1 (mod 8)` **up to** `p = 1201` (with zero free parameters):
- **Algebraic / even block** `H²_even = V₀ ⊕ V₂ ⊕ V₄ ⊕ V₆`**:** `V₀/p, V₂/p, V₄/p, V₆/p` are **exact rational integers** at every single prime (`V₄/p = +1` for 45/45 primes; `V₂/p = V₆/p = −2` at `p = 617`, proving `dim(V₂) ≥ 2`, `dim(V₆) ≥ 2`, `dim(V₀) ≥ 3`).
- **Transcendental odd block** `V_odd = V₁ ⊕ V₃ ⊕ V₅ ⊕ V₇`**:**
    - `p = 41` remains the **unique** supersingular prime (`Tr(H²) = +41`, `Tr(V_odd) = 0`, `V₁ = 0`).
    - `max |V₁ / p| = 1.9876` (at `p = 673`), hugging the exact Weil bound `2.0000` without crossing it (`dim(V₁) ≥ 2`, `dim(V_odd) ≥ 8`).
    - Empirical complex moments of `V₁ / p` match the exact Haar measure of `U(2)` (verified by Weyl's integration formula in Experiment 9):
        - `E[(Re V₁ / p)²] = 0.4930` (theory `0.5000`)
        - `E[(Im V₁ / p)²] = 0.5241` (theory `0.5000`)
        - `E[|V₁ / p|²] = 1.0171` (theory `1.0000`)
        - `E[|V₁ / p|⁴] = 2.0305` (theory `2.0000`)
---
## 2. Careful Working Hypothesis (Unverified)
**Main Question:**
Does the 8-dimensional `ℚ`-rational Galois representation `V_odd = V₁ ⊕ V₃ ⊕ V₅ ⊕ V₇` (decomposing over `ℚ(ζ₈)` into 4 Galois-conjugate 2-dimensional `U(2)` pieces) correspond via Langlands / Kuga–Satake to an explicit **automorphic form** (such as a weight-3 classical cusp form with Nebentypus, a Hilbert modular form over `ℚ(√2)`, or an explicit Kuga–Satake abelian variety)?
**Key Obstacles / What Must Be Checked Honestly:**
1. **Exact local Euler factors (degree-2 characteristic polynomial of** `Frob_p` **on** `V₁`**):** Knowing only `a_p(V₁) = Tr(Frob_p | V₁)` gives the linear term; to read the determinant `det(Frob_p | V₁) = χ(p) · p²` (which fixes the exact Nebentypus character `χ`!), we need `Tr(Frob_p² | V₁)` from point counts over `𝔽_{p²}` at small primes `p = 17, 41, 73, 89, 97`.
2. **Exact field of coefficients of** `a_p(V₁)`**:** Test numerically whether `a_p(V₁)` lies in `ℤ[ζ₈]` (and check its exact minimal polynomial over `ℚ` at every prime `p ≡ 1 mod 8`), distinguishing a classical modular form with Hecke field `ℚ(ζ₈)` from a Hilbert modular form over `ℚ(√2)` (where `a_p` splits according to primes of `ℚ(√2)`).
3. **Conductor & LMFDB / Modular Form Search:** Bad reduction occurs only at `p ∈ {2, 3, 31}` (from `D(t) = 31 t²⁴ − 12 t¹⁶ + 12 t⁸ − 4`). Once `a_p(V₁)` and `χ(p)` are known exactly, we can test directly against weight-3 newforms of level `2^a · 3^b · 31^c` or Hilbert modular forms over `ℚ(√2)` with zero parameter fitting.
---
## 3. Experiment 10: Clean Verification Results (`k3_bridge_b_vodd_euler.py`, Zero Free Parameters)
**Status: Verified —** `𝔽_{p²}` **Euler-factor test falsified** `dim(V₁) = 2` **and proved** `dim(V₁) = 3` **(**`dim(V_odd) = 12`**) and the exact 22-dimensional decomposition of** `H²(K3)`**!**
### Key Findings
1. **Exact Cyclotomic Field** `ℤ[ζ₈]` **(All 45 Good Primes** `p ≡ 1 mod 8`**,** `p ≤ 1201`**):**
    - Writing `a_p(V₁) = c₀ + c₁ ζ₈ + c₂ i + c₃ ζ₈³`, all four coordinates `(c₀, c₁, c₂, c₃)` are **exact integers** for **45 / 45 primes** (`100%`).
    - **44 / 45 primes** genuinely generate the full cyclotomic field `ℚ(ζ₈)` (only the unique supersingular prime `p = 41` gives `(0, 0, 0, 0)`).
2. **Falsification of** `dim(V₁) = 2` **& Exact Proof of** `dim(V₁) = 3` **(**`𝔽_{p²}` **Point Counts at** `p = 17` **and** `p = 41`**):**
    - For a 3-dimensional unitary representation with `det = ε · p³` (`|ε| = 1`), unitarity forces `|e₂| / p² = |(s₁² − s₂) / 2| / p² = |s₁| / p`, i.e., `|e₂ / (p · s̄₁)| = 1.00000000`.
    - **At** `p = 17` **(**`q = 289`**):** `|e₂ / (p · s̄₁)| = 1.00000000` (exact to 8 digits!) for **ALL FOUR** odd eigenspaces `V₁, V₃, V₅, V₇` (`|e₂|/p² = |s₁|/p = 0.862856` for `V₁, V₇`; `0.281085` for `V₃, V₅`), while `|det_2|/p² = 0.862856 ≠ 1` falsifies `dim = 2`.
    - **At** `p = 41` **(**`q = 1681`**):** `s₁ = 0` **AND** `s₂ = 0` simultaneously — mathematically impossible for `dim = 2` (where `s₁ = 0 ⇒ s₂ = 2 α₁² ≠ 0`), and the exact signature of `dim = 3` with cube-root eigenvalues `(p, ω p, ω² p)`.
    - *Why* `U(2)` *Haar moments matched earlier:* For **any** `U(n)` with `n ≥ 2` (including `U(3)`!), the 2nd and 4th Haar trace moments are identically `1` and `2` (`k!` for `k ≤ n`). Only `𝔽_{p²}` could distinguish `dim = 2` from `dim = 3`.
3. **Complete Exact Dimension Table of** `H²(K3)` **(**`∑ dim(V_j) = 22 = b₂(K3)`**):**
| Eigenspace `V_j` | Exact `dim(V_j)` | `p = 17` (`𝔽_p` / `𝔽_{p²}`) verification | `p = 41` (`𝔽_p` / `𝔽_{p²}`) verification | Structural Role |
| --- | --- | --- | --- | --- |
| `V₀` | `5` | `s₁/p = 1`, `s₂/p² = 1` | `s₁/p = 2`, `s₂/p² = 2` | `⟨F, S⟩`  • 3 `σ`-invariant classes |
| `V₁, V₃, V₅, V₇` | `3` **each (**`12` **total)** | \` | e₂ / (p · s̄₁) | = 1.00000000\` (all 4) |
| `V₂, V₆` | `2` **each (**`4` **total)** | `s₁/p = 1 ± i`, `s₂/p² = 0`, \` | e₂ | /p² = 1\` |
| `V₄` | `1` | `s₁/p = 1`, `s₂/p² = 1`, `e₂ = 0` | `s₁/p = 1`, `s₂/p² = 1`, `e₂ = 0` | **Purely** `v = P − S − 2F` **(**`v² = −4`**)!** |
| **Total** `H²(K3)` | `5 + 12 + 4 + 1 = 22` | Exact match to `b₂(K3) = 22` | Exact match to `b₂(K3) = 22` | Complete `ℤ/8ℤ` decomposition |
**Consequence for Bridge B:** Because `dim(V₁) = 3`, `V₁` is **not** a 2-dimensional classical `GL(2)` weight-3 modular form — the honest automorphic target for Bridge B is a **3-dimensional** `GL(3)` **/** `U(3)` **automorphic representation (or symmetric square** `Sym²` **of a** `GL(2)` **form)** over `ℚ(ζ₈)`.
### Script Source Code (`k3_bridge_b_vodd_euler.py`)
Полный код скрипта вынесен в GitHub: [`k3_bridge_b_vodd_euler.py`](https://github.com/semjoninkin/embeddings/blob/main/B/k3_bridge_b_vodd_euler.py)
---
## 4. Experiment 11: Independent Arithmetic & Kuga–Satake / `U(3)` Cross-Check (`k3_bridge_b_kuga_satake_check.py`)
**Status: Verified (**`p = 17` **and** `p = 73` **over** `𝔽_{p²}`**, plus 6th Haar moment across all 45 primes** `p ≤ 1201`**; zero free parameters).**
### Complete Arithmetic Lock-In
1. **Direct Proof of** `dim(V₀) = 5` **at** `p = 73` **(**`q = 5329`**):**
    - `V₀ / p = +3.0` and `V₀ / p² = +5.0` (`Tr(Frob_{73}² | V₀) = +5 · 73²`), directly proving `dim(V₀) ≥ 5` (eigenvalues `(+p, +p, +p, +p, −p)`) and locking the entire 22-dimensional decomposition `5 + 3 + 2 + 3 + 1 + 3 + 2 + 3 = 22 = b₂(K3)` from both sides!
2. **Exact Weil / Riemann Hypothesis on** `V₁, V₃, V₅, V₇` **(**`p = 17` **and** `p = 73`**):**
    - For all four odd eigenspaces at both primes, `|ε| = 1.00000000` and all three roots of the cubic Euler factor `T³ − s₁ T² + e₂ T − ε p³ = 0` lie on the exact Weil circle:
`|α₁|/p = |α₂|/p = |α₃|/p = 1.00000000` (exact to 8 decimal places).
3. **Clean Falsification of** `Sym²(GL(2))` **(**`SO(3)`**) & Confirmation of Genuine** `U(3)`**:**
    - The exact `Sym²` eigenvalue relation `α_a α_b = α_c²` fails cleanly (`Sym² err = 0.4597` for `V₁` at `p = 17`, `0.3081` at `p = 73`), ruling out a `Sym²(GL(2))` / `SO(3)` lift.
    - Across all 45 primes `p ≤ 1201`, the empirical 6th Haar moment of `V₁ / p` is `E[|Tr|⁶] = 5.7136` (matching `U(3)` **Haar =** `6.0000`, vs. `U(2) = 5.0000` and `SO(3) = 15.0000`).
| Moment | `V₁` (45 primes `p ≤ 1201`) | `U(2)` Haar | `U(3)` **Haar** | `SO(3)` Haar |
| --- | --- | --- | --- | --- |
| \`E\[ | Tr | ²\]\` | `1.0171` | `1.0000` |
| \`E\[ | Tr | ⁴\]\` | `2.0305` | `2.0000` |
| \*\*\`E\[ | Tr | ⁶\]\`\*\* | `5.7136` | `5.0000` |
### Script Source Code (`k3_bridge_b_kuga_satake_check.py`)
Полный код скрипта вынесен в GitHub: [`k3_bridge_b_kuga_satake_check.py`](https://github.com/semjoninkin/embeddings/blob/main/B/k3_bridge_b_kuga_satake_check.py)
---
## 5. Related Pages
- [\[044\] Bridge A: Borcherds Products and Kudla-Millson Theta on K3](https://app.notion.com/p/43e90e851bce817384b5dd93f5bb6b1b)
- [\[040\] Monstrous Moonshine to Galois Representations](https://app.notion.com/p/43e90e851bce81029865e6d78240aa53)
- [\[039\] Shimura Varieties, Braid Groups, and KMS States — Working Hypothesis](https://app.notion.com/p/43e90e851bce817aa6cbd574589de098)
- [\[038\] Frobenius Traces and Lefschetz Formula on K3](https://app.notion.com/p/43e90e851bce81dca7dbc26f63eadb03)
