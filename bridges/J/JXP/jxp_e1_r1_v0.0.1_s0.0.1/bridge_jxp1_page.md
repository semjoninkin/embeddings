# [044] Bridge jxp_e1 (v0.0.1, s0.0.1): 2D Pillowcase T²/ℤ₂ (C₂ Orbifold, 4 TRIM Conical Points) on J1 / JX1 / JXY1 — Experiment Specification

**Status:** FAIL (`B_ext = 0`, zero fitting parameters). Full `--run` executed. Folder tagged `jxp_e1_r1_v0.0.1_s0.0.1`.<br>**Format:** clean Unicode, no LaTeX.<br>**Related pages:** [[044] Bridge JXP: From Magic-Angle Graphene to Pillowcase (T²/ℤ₂) and Kummer (T⁴/ℤ₂) Orbifolds — Hypothesis](../bridge_jxp_page.md) · [[044] Bridge jxp_e2 (v0.0.1, s0.0.1, stub)](../jxp_e2_v0.0.1_s0.0.1/bridge_jxp2_page.md) · [[044] Bridge jxp_e3 (v0.0.1, s0.0.1, stub)](../jxp_e3_v0.0.1_s0.0.1/bridge_jxp3_page.md) · [[044] Bridge J1](../../J1/bridge_j1_page.md) · [[044] Bridge JX1](../../JX/JX1/bridge_jx1_page.md) · [[044] Bridge JXY1](../../JXY/JXY1/bridge_jxy1_page.md) · [Pillowcases and Quasi-Modular Forms](../../../../research/number_theory/quasi_modular_forms/pillowcases_and_quasi_modular_forms.md) · [Majorana Knot & Quasiholes (Arf Invariant)](../../../../research/majorana_particles/majorana_knot_quasiholes.md)

---

## 1. Purpose

`Bridge jxp_e1 (v0.0.1, s0.0.1)` is the pure 2D foundation of the `Bridge JXP` ladder (Pillowcase `T²/ℤ₂` → Kummer `T⁴/ℤ₂` → smooth `K3`). It tests whether the moiré Brillouin zone `T²` of the already verified `J1`, `JX1` and `JXY1` models, quotiented by `C₂` inversion, behaves as a flat **pillowcase orbifold `T²/ℤ₂`** whose geometry is controlled by its **4 conical fixed points**.

## 2. Fixed inputs (no new free parameters)

| Source | Input | Value |
|---|---|---|
| `J1` | chiral magic couplings | `α₁ = 0.5856635584`, `α₂ = 2.2211821738`, `α₃ = 3.7514055591` |
| `J1` | chiral magic angles | `θ₁ = 1.06326°`, `θ₂ = 0.28035°`, `θ₃ = 0.16599°`; `κ = 0` |
| `JX1` / `JXY1` | realistic benchmark | `κ = 0.75`, `θ₁ = 1.07647°` |
| `JXY1` | one-sided hBN mass | `Δ_hBN = 15 meV` |
| all | graphene constants | `a₀ = 2.46 Å`, `ℏv_F = 5.944 eV·Å`, `w₁ = 110 meV` |
| all | external field | `B_ext = 0` |

## 3. The pillowcase and its 4 TRIM points

The fixed points of `C₂` inversion on the moiré torus `T²` are the four time-reversal-invariant momenta (TRIM), written in fractional coordinates `(s, t)` with `k = Γ_m + s·B₁ + t·B₂`:

| Point | `(s, t)` |
|---|---|
| `Γ` | `(0, 0)` |
| `M₁` | `(1/2, 0)` |
| `M₂` | `(0, 1/2)` |
| `M₃` | `(1/2, 1/2)` |

`T²/ℤ₂` with these 4 conical points is the pillowcase. The moiré corners `K_m` and `K_m'` are `C₃` points and are **not** inversion fixed points.

**Coordinate caveat (to be respected in the implementation):** in the local helper modules the momentum origin is the layer-1 Dirac point `K_m`, and `Γ_m = −(B₁ + B₂)/3`. Inversion must therefore be taken about `Γ_m`, i.e. `k → 2·Γ_m − k`, not about the coordinate origin.

**Symmetry caveat:** the one-sided hBN mass `Δ_hBN·σ_z` of `JXY1` breaks `C_2z`. `C₂` inversion parities are therefore defined only in the inversion-symmetric setting `Δ_hBN = 0`; at `Δ_hBN = 15 meV` the parity and Arf checks are reported as *not applicable*, not forced.

## 4. Planned observables

1. Berry curvature `Ω(k)` of the isolated flat bands and its distribution around the 4 TRIM points (on the parameter-free partition of the BZ into the Voronoi cells of the 4 TRIM points).
2. `C₂` inversion parities `ξ_i ∈ {+1, −1}` at `Γ, M₁, M₂, M₃` (only for `Δ_hBN = 0`).
3. Parity product `∏_i ξ_i` and its consistency with the recorded band topology.
4. Spin-structure **Arf invariant** `Arf(q) ∈ ℤ₂`, built from the TRIM parity data through the fixed correspondence between spin structures and theta characteristics (Atiyah, 1971); the discrete rule is to be written into the script before the run, with no adjustable parameter.
5. Mesh convergence on the `24×24` and `36×36` BZ grids already used in `JXY1`.

## 5. Pass / fail criteria (declared in advance)

- **C1 (geometry):** the fixed-point set of inversion about `Γ_m` consists of exactly 4 points, identical to `Γ, M₁, M₂, M₃`, and contains neither `K_m` nor `K_m'`.
- **C2 (descent to the pillowcase):** for `Δ_hBN = 0`, `Ω(k)` is `C₂`-even, so it descends to `T²/ℤ₂`.
- **C3 (`C₃` consistency):** `Ω(M₁) = Ω(M₂) = Ω(M₃)` within the numerical precision already used in `JXY1`, since `C₃` cycles the three `M` points.
- **C4 (localization):** every grid maximum of `|Ω(k)|` lies at one of the 4 TRIM points, at `α₁, α₂, α₃` (chiral) and at the `JX1` benchmark.
- **C5 (parities and Arf):** for `Δ_hBN = 0`, all `ξ_i` are well defined (`±1`) and `Arf(q)` is uniquely determined by the 4 TRIM data.

**PASS:** C1–C5 all hold. **FAIL:** any of C1–C4 is violated. **INCONCLUSIVE:** the bands are not isolated at a TRIM point, or the Arf assignment is ambiguous. Localization fractions per Voronoi cell are reported descriptively and are not thresholded (a threshold would be a free parameter).

## 6. Files

- [`k3_bridge_jxp1_pillowcase.py`](./k3_bridge_jxp1_pillowcase.py) — stub script. Default / `--dry-check` prints the fixed inputs, the 4 TRIM points and the planned observables and exits 0; `--svd-check` runs only the matrix-free Lanczos symmetry check; `--run` executes the full pillowcase calculation.
- [`bridge_jxp1_svd_check.txt`](./bridge_jxp1_svd_check.txt) — full stdout of `--svd-check`.
- `k3_bridge_i1_defect_configuration.py`, `k3_bridge_jx1_real_graphene.py`, `k3_bridge_jxy1_topological_insulator.py` — local helper copies from [`../../JXY/JXY1/`](../../JXY/JXY1/) (stand-alone folder).

## 7. Dense Kronecker SVD Bottleneck & Matrix-Free Lanczos Resolution

The symmetry check searches for an intertwiner `U` of

`L(U) = [U A_j − sign · B_j U]_(j=1..3)`

by the smallest singular values of `L`. The original implementation assembled the dense Kronecker matrix `M` of shape `(3 d²) × d²` and called a full dense `np.linalg.svd(M)` 16 times (4 targets × 2 signs × 2 conjugations). That representation stores `O(d⁴)` complex entries and costs `O(d⁶)` arithmetic. With the shell cutoff this growth is exponential-like: each added shell multiplies the plane-wave count, and the Kronecker matrix grows with the fourth power of the Hamiltonian dimension. The numerical artifacts and the memory and time limits of the first attempt come from this blow-up, not from a failure of the symmetry itself.

| `N_shell` | `d = dim H` | dense `M` shape `(3 d²) × d²` | memory of `M` | outcome of dense SVD |
|---:|---:|---:|---:|---|
| 1 | 28 | `2 352 × 784` | 28.1 MiB (29.50 MB) | seconds; exact dense benchmark |
| 2 | 76 | `17 328 × 5 776` | 1.53 GB for `M` alone; peak RSS 3.91 GB | 38 min CPU time across 8 cores (663% CPU) for 16 dense SVDs; stalled |
| 3 | 148 | `65 712 × 21 904` | 21.96 GB | out of memory on 15 GiB RAM |
| 6 | 508 | `774 192 × 258 064` | 3.05 TB | impossible for dense SVD |

**Resolution.** `--svd-check` applies `L` matrix-free through `scipy.sparse.linalg.LinearOperator`:

- `U → U A_j − sign · B_j U`
- `V → V A_jᴴ − sign · B_jᴴ V`

and computes the smallest eigenvalues of `Lᴴ L` with `eigsh(..., which='SM')`. The `(3 d²) × d²` Kronecker matrix is never formed. Each Hamiltonian pair is normalized by `scale = max(||A_j||₂, ||B_j||₂)` before the Lanczos iteration, and the singular values are multiplied back by `scale` when reported. Shift-invert is not used: `eigsh(G, sigma=0)` requires an inverse operator that a `LinearOperator` does not provide, and the fallback `which='SM'` on the unnormalized meV-scale Hamiltonian was the stalled path.

`C₂` and `C₂T` are also applied directly as permutation-with-phase operators (`apply_c2_perm_phase`, `apply_c2t_perm_phase`), without assembling a dense symmetry matrix.

- Single-valley `C₂T`: sublattice swap `A ↔ B`, phase `+1`, complex conjugation, `k → k`.
- Two-valley `C₂`: valley swap `K ↔ K'`, sublattice swap `A ↔ B`, phase `+1`. With the JXY2 convention `H_K'(k) = [H_K(−k)]*`, this operator intertwines `H_2v(k)` with `H_2v(−k)`, i.e. inversion about the coordinate origin `K_m`, at `Δ_hBN = 0`.

The specification inversion `inv` is about `Γ_m`: `k → 2 Γ_m − k`. The rows labelled `minus` are the diagnostic inversion about `K_m`, `k → −k`.

### Permutation-with-phase residuals

Relative Frobenius residuals. At `Δ_hBN = 0`, `C₂T` and the two-valley `C₂` with `k → −k` are exact. The one-sided hBN mass breaks both. Inversion about `Γ_m` is not realized by these permutation operators.

| `N_shell` | `d` | `Δ_hBN` (meV) | `‖C₂T H (C₂T)⁻¹ − H‖` | `‖C₂ H_2v(k) − H_2v(−k) C₂‖` | `‖C₂ H_2v(k) − H_2v(2Γ_m−k) C₂‖` | time (s) |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 28 | 0 | 0.000000e+00 | 0.000000e+00 | 9.252551e−01 | 0.001 |
| 1 | 28 | 15 | 4.847842e−02 | 5.159267e−02 | 9.263850e−01 | 0.001 |
| 2 | 76 | 0 | 0.000000e+00 | 0.000000e+00 | 6.371603e−01 | 0.005 |
| 2 | 76 | 15 | 3.446702e−02 | 3.553458e−02 | 6.380500e−01 | 0.004 |
| 6 | 508 | 0 | 0.000000e+00 | 0.000000e+00 | 2.696193e−01 | 0.405 |
| 6 | 508 | 15 | 1.495467e−02 | 1.503868e−02 | 2.700308e−01 | 0.332 |

### Lanczos versus dense SVD at `N_shell = 1`

Single-valley `d = 28`. Dense matrix `2352 × 784`, 29.50 MB. The largest absolute discrepancy between the five smallest dense singular values and the Lanczos values is `2.533e−05`, and it occurs only on the exact zero of `C₂T` at `Δ_hBN = 0`: dense `3.402741e−13`, Lanczos `2.533141e−05`. Both are counted as nullity 1. The discrepancy is the square-root amplification of the eigenvalue roundoff of `Lᴴ L` near a zero singular value (`σ = sqrt(λ)`); the eigen-residual of `Lᴴ L` there is `9.5e−15`. On every non-zero singular value the discrepancy is at most `1.3e−11`.

| model | `Δ_hBN` | target | map | dense `σ_min` | Lanczos `σ_min` | max abs diff | nullity dense/Lanczos |
|---|---:|---|---|---:|---:|---:|---|
| `H_K` | 0 | `C₂` | inv | 1.572694e+02 | 1.572694e+02 | 1.148e−11 | 0/0 |
| `H_K` | 0 | `C₂T` | id | 3.402741e−13 | 2.533141e−05 | 2.533e−05 | 1/1 |
| `H_K` | 0 | `P` | inv | 1.608319e+02 | 1.608319e+02 | 6.935e−12 | 0/0 |
| `H_K` | 0 | `PT` | inv | 1.608319e+02 | 1.608319e+02 | 1.262e−11 | 0/0 |
| `H_K` | 15 | `C₂` | inv | 1.575333e+02 | 1.575333e+02 | 1.245e−11 | 0/0 |
| `H_K` | 15 | `C₂T` | id | 1.229733e+01 | 1.229733e+01 | 1.590e−11 | 0/0 |
| `H_K` | 15 | `P` | inv | 1.610828e+02 | 1.610828e+02 | 1.762e−12 | 0/0 |
| `H_K` | 15 | `PT` | inv | 1.611598e+02 | 1.611598e+02 | 9.749e−12 | 0/0 |

Two-valley Lanczos at `N_shell = 1` (`d_2v = 56`). The dense two-valley Kronecker matrix is `9408 × 3136` (472 MB) and about 28 s per target, so it is not part of the saved `--svd-check` benchmark.

| model | `Δ_hBN` | target | map | Lanczos smallest singular values | nullity |
|---|---:|---|---|---|---:|
| `H_2v` | 0 | `C₂` | inv (`Γ_m`) | 1.155453e+02 1.192702e+02 1.221145e+02 1.301840e+02 1.365467e+02 | 0 |
| `H_2v` | 0 | `C₂T` | id | 0.000000e+00 6.341067e−06 6.427300e+01 7.133520e+01 7.658662e+01 | 2 |
| `H_2v` | 0 | `P` | inv | 1.135550e+02 1.283758e+02 1.395014e+02 1.396783e+02 1.403733e+02 | 0 |
| `H_2v` | 0 | `PT` | inv | 1.135550e+02 1.283758e+02 1.395014e+02 1.396783e+02 1.403733e+02 | 0 |
| `H_2v` | 0 | `C₂` | minus (`K_m`) | 0.000000e+00 0.000000e+00 6.427300e+01 7.133520e+01 7.658662e+01 | 2 |
| `H_2v` | 15 | `C₂` | inv | 1.155545e+02 1.202393e+02 1.222779e+02 1.301839e+02 1.367908e+02 | 0 |
| `H_2v` | 15 | `C₂T` | id | 1.225057e+01 1.229733e+01 6.451717e+01 7.159679e+01 7.685851e+01 | 0 |
| `H_2v` | 15 | `C₂` | minus | 1.225057e+01 1.229733e+01 6.451717e+01 7.159679e+01 7.685851e+01 | 0 |

### `N_shell = 2` matrix-free Lanczos, single valley `d = 76`

Two-valley `N_shell = 2` (`d = 152`, `n = d² = 23104`) was not sent through `eigsh(which='SM')`. Two-valley results are the `N_shell = 1` Lanczos rows above. Peak RSS of the whole `--svd-check` is 200.1 MB. Total wall time 45.89 s.

| `Δ_hBN` | target | map | Lanczos smallest singular values | nullity | wall time (s) | peak RSS (MB) |
|---:|---|---|---|---:|---:|---:|
| 0 | `C₂` | inv | 1.054183e+02 1.133973e+02 1.214759e+02 1.240132e+02 1.251709e+02 | 0 | 1.24 | 200.1 |
| 0 | `C₂T` | id | 0.000000e+00 4.055682e+01 4.720083e+01 5.428197e+01 6.092207e+01 | 1 | 2.52 | 200.1 |
| 0 | `P` | inv | 9.583192e+01 1.061620e+02 1.148353e+02 1.197635e+02 1.255325e+02 | 0 | 1.28 | 200.1 |
| 0 | `PT` | inv | 9.583192e+01 1.061620e+02 1.148353e+02 1.197635e+02 1.255325e+02 | 0 | 1.28 | 200.1 |
| 0 | `C₂` | minus | 8.504851e+01 8.825401e+01 1.006165e+02 1.115754e+02 1.136689e+02 | 0 | 1.46 | 200.1 |
| 15 | `C₂` | inv | 1.055584e+02 1.134655e+02 1.217056e+02 1.241519e+02 1.254055e+02 | 0 | 1.25 | 200.1 |
| 15 | `C₂T` | id | 8.542321e+00 4.074783e+01 4.737031e+01 5.443525e+01 6.094207e+01 | 0 | 2.03 | 200.1 |
| 15 | `P` | inv | 9.608231e+01 1.063093e+02 1.151281e+02 1.199555e+02 1.256455e+02 | 0 | 1.33 | 200.1 |
| 15 | `PT` | inv | 9.612133e+01 1.063102e+02 1.151308e+02 1.199667e+02 1.256290e+02 | 0 | 1.33 | 200.1 |

Nullity counts singular values `≤ 1e−6 · ||H(k_1)||₂`.

**Reading.** At `Δ_hBN = 0`, single-valley `C₂T` has nullity 1 at `N_shell = 1` and `2`. Single-valley `C₂`, `P` and `PT` about `Γ_m` have nullity 0. On the two-valley model at `N_shell = 1` and `Δ_hBN = 0`, `C₂T` has nullity 2, and `C₂` has nullity 2 for inversion about `K_m` but nullity 0 for inversion about `Γ_m`. At `Δ_hBN = 15 meV` those nullities drop to 0, consistent with the one-sided hBN mass breaking `C_2z`.

Full log: [`bridge_jxp1_svd_check.txt`](./bridge_jxp1_svd_check.txt).

**Status of this check:** SVD symmetry check passed. The full `--run` is reported in section 8.

## 8. Full run and verdict

**Verdict: FAIL.** `C1` passes. `C2`, `C3` and `C4` fail. `C5` is not satisfied: the inversion parities at the four pillowcase TRIM points are undefined, so the parity product and the Arf invariant are not assigned.

Run settings: `N_shell = 6`, BZ grids `24×24` and `36×36`, `B_ext = 0`, zero fitting parameters. Symmetry checks use the permutation-with-phase `C₂` / `C₂T` operators only. No dense Kronecker SVD is used in `--run`. Wall time of the recorded `--run`: `978.66 s` (the machine was heavily loaded during part of the run).

The FHS curvature `Ω[i, j]` is the plaquette whose lower-left corner is `(i, j)`. Inversion about `Γ_m` sends that plaquette to the plaquette with lower-left corner `(-i-1, -j-1)`. The evenness residual below uses that plaquette map.

![Bridge jxp_e1 (v0.0.1, s0.0.1) main diagnostics](./bridge_jxp1_pillowcase.png)

![Bridge jxp_e1 (v0.0.1, s0.0.1) 2D rainbow diagnostics](./bridge_jxp1_rainbow.png)

### Criteria

| Criterion | Result |
|---|---|
| C1 geometry | PASS: fixed points of inversion about `Γ_m` are exactly `Γ, M₁, M₂, M₃`; `K_m` and `K_m'` are not fixed |
| C2 descent, `Δ_hBN = 0` | FAIL: `Ω₋(k)` is not `C₂`-even about `Γ_m` |
| C3 `C₃` consistency | FAIL: only chiral `α₁` exceeds the `1e−6` spread; the other three cases agree at the three `M` points |
| C4 localization | FAIL: grid maxima of `|Ω₋|` are not all at the 4 TRIM points |
| C5 parities and Arf | not satisfied: `ξ_i` undefined at `Δ_hBN = 0`; at `15 meV` reported as not applicable |

### Berry curvature, Chern numbers and tests

| Case | `Δ_hBN` | grid | flat direct gap (meV) | remote gap (meV) | `C₋` | `C₊` | evenness rel. `Ω₋` | C3 spread | maxima of `|Ω₋|` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| chiral `α₁` | 0 | 24 | 8.584626e−14 | 1.027651e+02 | +0.000000 | −0.000000 | 1.997745e+00 | 9.079074e−06 | (8,7) |
| chiral `α₁` | 0 | 36 | 8.584626e−14 | 1.027651e+02 | +0.000000 | +0.000000 | 1.996734e+00 | 6.989840e−06 | (11,12) |
| chiral `α₁` | 15 | 36 | 1.408635e+01 | 9.519327e+01 | −1.000000 | +1.000000 | 8.470296e−04 | 2.518983e−05 | (0,35), (35,0) |
| chiral `α₂` | 0 | 24 | 2.581709e−08 | 1.204475e+01 | −1.000000 | +1.000000 | 3.339323e−06 | 2.419566e−08 | (0,23), (23,0) |
| chiral `α₂` | 0 | 36 | 1.567670e−08 | 1.204475e+01 | −1.000000 | +1.000000 | 2.000000e+00 | 8.507570e−09 | (0,35), (35,0) |
| chiral `α₂` | 15 | 36 | 1.344265e+01 | 5.641329e+00 | −1.000000 | +1.000000 | 2.013673e−01 | 1.834819e−04 | (0,35), (35,0) |
| chiral `α₃` | 0 | 24 | 9.679559e−05 | 1.526673e+00 | −0.000000 | +0.000000 | 1.000000e+00 | 6.217739e−12 | several, not all TRIM |
| chiral `α₃` | 0 | 36 | 2.553657e−05 | 1.526673e+00 | +0.000000 | −0.000000 | 2.000000e+00 | 2.513497e−12 | several, not all TRIM |
| chiral `α₃` | 15 | 36 | 1.149262e+01 | 1.943430e−02 | −0.999313 | +0.999313 | 9.772089e−01 | 3.375199e−04 | (26,26) |
| JX1 benchmark | 0 | 24 | 1.017283e−13 | 3.343768e+01 | +1.000021 | −1.000020 | 2.000000e+00 | 2.580166e−16 | not TRIM |
| JX1 benchmark | 0 | 36 | 1.017283e−13 | 3.352129e+01 | +0.999987 | −1.000011 | 2.000000e+00 | 2.452222e−16 | not TRIM |
| JX1 benchmark | 15 | 36 | 4.297606e+00 | 2.855584e+01 | −1.000000 | +1.000000 | 6.347902e−03 | 1.587109e−06 | (0,35), (35,0) |

A relative evenness residual near `2` means the mapped curvature is odd rather than even. Chiral `α₂` at `Δ_hBN = 0` is even on `24×24` (`3.339323e−06`) but not on `36×36` (`2.000000e+00`).

### Parities and Arf

At every pillowcase TRIM point, the two-valley permutation `C₂` does not intertwine the Hamiltonian under inversion about `Γ_m` (relative residual about `0.21`–`0.27`). At `Δ_hBN = 0` the same operator does intertwine under `k → −k` about `K_m` (residual `0`), but those TRIM points are not fixed by `k → −k` (`dist(−k, k) = 1`). Therefore `ξ_i` is undefined, the parity product is undefined, and `Arf(q)` is not assigned.

At `Δ_hBN = 15 meV`, parity and Arf are not applicable because the one-sided hBN mass breaks `C_2z`.

Arf rule fixed before the run: bits `b_i = 0` if `ξ_i = +1` and `1` if `ξ_i = −1`; `a = b_M1 + b_Gamma mod 2`, `b = b_M2 + b_Gamma mod 2`; `Arf = a·b`, only if `b_M3 = b_Gamma + b_M1 + b_M2 mod 2` and every `ξ_i = ±1`.

Full log: [`bridge_jxp1_run.txt`](./bridge_jxp1_run.txt).
