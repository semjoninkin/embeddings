# Validation Tests

Automated test suite for `bootstrap/validation`, verifying the `c = 1/2` free NS fermion KMS / Virasoro character identities at **50-digit precision** (`mpmath`).

## Pass criteria

- **Mandatory (`mpmath`, 50 digits — must pass):**
  - Working precision `mp.dps = 65` with strict tolerance `10⁻⁵⁰` on every numerical identity.
  - `test_kms_character.py`:
    1. Canonical anticommutation relations (CAR) `{a, a†} = I`, `a² = (a†)² = 0`, and the KMS condition `ω_β(A · α_{iβ}(B)) = ω_β(B · A)` on Landau levels `E_n = n + 1/2` (`n = 0..9`) at `β ∈ {1, 2, 4}` (`err < 10⁻⁵⁰`).
    2. Fermi–Dirac occupation numbers `ω_β(a_n† a_n) = 1 / (exp(β E_n) + 1)` and Tomita–Takesaki modular operator diagonal `Δ_0 = diag(1, e^{1/2}, e^{-1/2}, 1)` at `n = 0, β = 1` (`err < 10⁻⁵⁰`).
    3. Modular `S`-invariance `χ_NS(τ) = χ_NS(-1/τ)` and `T²` relation `χ_NS(τ + 2) = e^{-iπ/12} χ_NS(τ)` (and `|χ_NS(τ + 2)| = |χ_NS(τ)|`) at `τ = iβ/(2π)` for `β ∈ {1, 2, 4, 2π}` (`err < 10⁻⁵⁰`).
  - `test_euler_vs_virasoro.py`:
    1. Independent numerical agreement `|χ_Landau(β) − χ_Euler(β)| < 10⁻⁵⁰` for `β ∈ {1, 2, 4, 2π}`, where `χ_Euler` is expressed as `q^{-1/48} φ(q)² / (φ(q^{1/2}) φ(q²))`.
    2. Exact agreement of all 41 `q`-series coefficients (`q^{m/2}`, `m = 0..40`, up to `q²⁰`) between Pauli-occupation dynamic programming and Euler's pentagonal number theorem (`max diff < 10⁻⁵⁰`, exact integers).
    3. Independent `S`-invariance (`β → 4π²/β`) of both `χ_Landau` and `χ_Euler` for `β ∈ {1, 2, 4, 2π}` (`err < 10⁻⁵⁰`).
- **SageMath symbolic / modular checks:** the 3 SageMath validation tests live in [`../../environment/environment/tests/test_sage_validation.py`](../../environment/environment/tests/test_sage_validation.py) (runtime smoke, `SL(2, ℤ)` and the theta subgroup, and the eta quotient and theta series up to `q²⁰`). They are part of the 14 tests in `bootstrap/environment/environment/tests`, not of this folder.

## How to run

```bash
pytest -v -rs bootstrap/validation/tests
```

Requires Python 3, `pytest`, and `mpmath`.
