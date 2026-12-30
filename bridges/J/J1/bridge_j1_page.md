**Status:** Completed — Executed with Zero Free Parameters, `B_ext = 0` ([`k3_bridge_j_magic_angle.py`](./k3_bridge_j_magic_angle.py)).  
**Format:** Clean Unicode math, no LaTeX.  
**Cross-References:** [Bridge I4: 2D Multi-Defect Configuration — Landau Levels from Vacuum Symmetry Breaking](../../I/I4/bridge_i4_page.md) · [Bridge I4 Analysis: Emergent Zeroth Landau Level vs Missing Higher Ladder at B_ext = 0](../../I/I4/bridge_i4_analysis_page.md) · [Bridge I: 2D Multi-Defect Planar Configuration — Braiding, Level-4 and Non-Abelian KMS Statistics](../../I/bridge_i_page.md) · [Bridge II: Emergent Landau Levels from Vacuum Symmetry Breaking](../../I/II/bridge_ii_page.md) · [Bridge G3: Direct Hamiltonian Monodromy — Testing B24 and U(1)4 Without Intermediate Theta Series](../../G/G3/bridge_g3_page.md) · [Bridge GG: 3D Bulk Defect Geometry — Chiral Bobber, {7, 3, 3} Honeycomb and Non-Abelian Monodromy](../../G/GG/bridge_gg_page.md)

---

## 1. Thesis and experimental protocol of `Bridge J`

A clean experiment with **zero free parameters**, **zero fitting**, and **zero external magnetic field (`B_ext = 0`)**: instead of setting the magic angle `α₁ = 0.58566356` as an input (as in `Bridge G3 / I1–I4`), we directly scan the dimensionless interlayer coupling `α ∈ [0.0, 4.2]` in the exact chiral Hamiltonian of the twisted bilayer `H(k) = [[0, D(k)†], [D(k), 0]]` (`build_chiral_D`, as in `Bridge G3 / I1`).

We extract the discrete sequence of magic angles `α₁, α₂, α₃` directly from the roots of the renormalized Dirac velocity `v*(α) = ⟨ψ_B | ψ_A⟩ = 0` (where `D(0) ψ_A = 0`, `D(0)† ψ_B = 0`, and `∂_k D = I`) and the simultaneous collapse of the central band `W₀(α) → 0`, check convergence with respect to the reciprocal-lattice shell radius (`N_shell = 6, 8, 9`), compare the extracted `α₁` with the baseline value `0.58566356`, and measure the vortex at the `AB` point, the Chern number `C(A)`, the uniformity of the Berry curvature `std(Ω) / |mean(Ω)|`, the remote gap `Δ₀(α_n)`, and the width of the first remote band `W₁(α_n)` at all three magic points.

> **Important distinction:** the dimensionless sequence `α₁, α₂, α₃` consists of **pure mathematical invariants of the Hamiltonian** with zero external parameters. The conversion to degrees `θ_n` is performed separately by the exact formula of `Bridge G1`: `k_θ = w₁ / (ℏ v_F α)`, `θ = 2 arcsin(k_θ / (2 k_D))` with the standard graphene constants `a = 2.46 Å`, `ℏ v_F = 5.944 eV·Å`, `w₁ = 110 meV`.

---

## 2. 4-panel diagnostics and honest verdict

![](bridge_j_magic_angle.png)

### 2D rainbow of phase portraits and collapse valleys (`bridge_j1_rainbow.png`)

![](bridge_j1_rainbow.png)

*Caption (2D Rainbow, clean Unicode):* **Panels 1–3** — 2D HSV rainbow phase portraits `arg(ψ_B(r)) ∈ [−π, π]` of the zero mode at the `K` point in real moiré space (`2 × 2` moiré cells) at the three magic angles `α₁ = 0.585664` (`θ₁ = 1.063°`), `α₂ = 2.221182` (`θ₂ = 0.280°`), and `α₃ = 3.751406` (`θ₃ = 0.166°`); black and white dots mark the vortex zeros at `AB = (1/3, 2/3) + (ℤ, ℤ)` with exact winding `winding = +1` and Chern number `C = +1`, while increasing `α_n` generates an ever richer higher harmonic of the moiré phase texture. **Panel 4** — a 2D rainbow heat map (`turbo`) of `log₁₀(E₊(k, α))` on the plane `(α ∈ [0.10, 4.20], k-path Γ → K → M → Γ)` (`N_shell = 6`), clearly showing three narrow vertical dark valleys of complete flat-band collapse exactly at `α₁ = 0.5857`, `α₂ = 2.2212`, and `α₃ = 3.7514`.

### Honest physical verdict (`B_ext = 0`, zero fitting)
1. **YES — the Hamiltonian itself generates a discrete sequence of magic angles:** a scan over `α ∈ [0.0, 4.2]` (`N_shell = 8`, `dim D = 434`) detects exactly 3 sign changes of `v*(α)` (with `max |Im(v*)| = 1.509 × 10⁻¹³`) and yields converged roots (`N_shell = 9`, `dim D = 542`, Brent method accuracy `< 10⁻¹¹`):
   - **`α₁ = 0.5856635584`** (`θ₁ = 1.06326°`)
   - **`α₂ = 2.2211821738`** (`θ₂ = 0.28035°`)
   - **`α₃ = 3.7514055591`** (`θ₃ = 0.16599°`)
2. **Exact agreement with the `Bridge G3 / I1–I4` baseline:** the extracted `α₁` agrees with `0.58566356` with a residual of **`|α₁ − 0.58566356| = 1.610 × 10⁻⁹`** (full agreement of all 8 significant digits).
3. **Asymptotic periodicity:** the steps of the sequence are **`Δα₁₂ = α₂ − α₁ = 1.6355186154`** and **`Δα₂₃ = α₃ − α₂ = 1.5302233852`**, rapidly approaching the asymptotic periodicity of the chiral model `Δα ≈ 1.5`.
4. **Evolution of the zero Landau level (LLL) analogue with increasing `n`:** at all three magic points `α₁, α₂, α₃`, the central flat band `n = 0` retains the exact Chern flux **`C(A) = +1`**, a strictly positive Berry curvature `Ω(k) > 0` over **`100.00%`** of the Brillouin zone, and unit vortex winding **`winding(ψ₂) = +1`** around the point `AB = (1/3, 2/3)`. As `α₁ → α₂ → α₃`, the Berry curvature becomes **noticeably more uniform** (`std(Ω) / |mean(Ω)|` drops from **`0.374048`** to **`0.197587`** and **`0.173839`**, approaching the ideal LLL with `0`), but at the same time the remote gap `Δ₀` shrinks exponentially (`0.547143 → 0.243217 → 0.052435`), and the first remote band `n = 1` remains dispersive (`W₁ = 0.240944 → 0.027227 → 0.003178 > 0`).

---

## 3. Verified numerical tables (zero free parameters)

### Blocks 1–2: Extracted roots `v*(α_n) = 0` and shell convergence in `N_shell`

| Index `n` | `α_n (N_shell = 6, dim 254)` | `α_n (N_shell = 8, dim 434)` | `α_n (N_shell = 9, dim 542)` | `|R9 − R6|` | `|R9 − R8|` | `θ_n` (graphene) |
| --- | --- | --- | --- | --- | --- | --- |
| `n = 1` | `0.5856635584` | `0.5856635584` | **`0.5856635584`** | `8.882 × 10⁻¹⁶` | `1.443 × 10⁻¹⁵` | `1.06326°` |
| `n = 2` | `2.2211818494` | `2.2211821738` | **`2.2211821738`** | `3.244 × 10⁻⁷` | `3.196 × 10⁻¹²` | `0.28035°` |
| `n = 3` | `3.7507751608` | `3.7514079725` | **`3.7514055591`** | `6.304 × 10⁻⁴` | `2.413 × 10⁻⁶` | `0.16599°` |

- Comparison with the `Bridge G3 / I1–I4` baseline (`0.58566356`): **`|α₁ − 0.58566356| = 1.610 × 10⁻⁹`**.
- Ladder steps: **`Δα₁₂ = 1.6355186154`**, **`Δα₂₃ = 1.5302233852`** (convergence to `≈ 1.5`).
- Minimum of the width on the zoom `[0.54, 0.63]` (`N_shell = 6`): `W₀(0.5856635584) = 1.565 × 10⁻¹¹` (collapse by more than a factor of `10¹⁰` from `W₀(0) = 1.000000`).

### Block 3: Flat band `n = 0`, `AB` vortex, Chern number, Berry curvature, and remote band `n = 1` (`N_shell = 8`, `18 × 18` BZ grid)

| Magic point | `W₀(α_n)` | `Δ₀(α_n)` | `W₀ / Δ₀` | `W₁(α_n)` (`n = 1`) | `winding(ψ₂)` at `AB` | `C(A)` (FHS) | `std(Ω)/|mean(Ω)|` | `Ω [min, max]` | Sign `Ω > 0` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `α₁ = 0.5856635584` | `1.1716 × 10⁻¹³` | `0.547143` | `2.1412 × 10⁻¹³` | `0.240944` | `+1.0000000000` | `+1.0000000000` | `0.374048` | `[+1.5096, +5.1303]` | `100.00%` |
| `α₂ = 2.2211821738` | `1.3252 × 10⁻⁹` | `0.243217` | `5.4485 × 10⁻⁹` | `0.027227` | `+1.0000000000` | `+1.0000000000` | `0.197587` | `[+1.7562, +3.5887]` | `100.00%` |
| `α₃ = 3.7514079725` | `1.1222 × 10⁻⁵` | `0.052435` | `2.1401 × 10⁻⁴` | `0.003178` | `+1.0000000000` | `+0.9999986122` | `0.173839` | `[+1.7790, +3.3830]` | `100.00%` |

*(Note: for `ψ₁` around `AB`, `winding(ψ₁) = 0.0000000000` at all three points.)*

---

## 4. Full source code ([`k3_bridge_j_magic_angle.py`](./k3_bridge_j_magic_angle.py))

Full source code: [`k3_bridge_j_magic_angle.py`](./k3_bridge_j_magic_angle.py) · Run log: [`bridge_j_magic_angle_run.txt`](./bridge_j_magic_angle_run.txt)
