# Validation

Algebraic and numerical validation layer of the bootstrap pipeline (`bootstrap/validation`). Before moving to the K3 Hofstadter and monodromy seed (`bootstrap/seed`) and the bridge programme (`bridges/A–J`), this folder establishes and cross-checks the core `c = 1/2` free-fermion KMS / Virasoro character identity.

## Validation chain

1. **Theory — [`virasoro_algebras.md`](./virasoro_algebras.md):** lays out the Virasoro algebra, central charge `c`, modular group `SL(2, ℤ)` and `j`-invariant, minimal surfaces, Casson handles, and the link from Landau levels to theta series and Monstrous Moonshine.
2. **Primary check — [`kms_character_check.md`](./kms_character_check.md) + [`artifacts/kms_landau_check.py`](./artifacts/kms_landau_check.py):** verifies numerically that the grand canonical KMS partition function of Landau levels reproduces the free NS fermion Virasoro character at `c = 1/2` (`S`-invariance to `10⁻³¹` in the original 30-digit run), checks the CAR/KMS condition and the Tomita–Takesaki modular operator `Δ_n`, and traces 24 fermions (`c = 12`) to Conway and Monstrous Moonshine.
3. **Independent cross-check — [`euler_vs_virasoro_check.md`](./euler_vs_virasoro_check.md) + [`artifacts/euler_vs_virasoro_check.py`](./artifacts/euler_vs_virasoro_check.py):** cross-validates the same `c = 1/2` character by comparing two independent computations — the Landau-level KMS partition function via Pauli occupation numbers versus the Euler infinite product / Dedekind eta representation via Euler's pentagonal number theorem — at `β = 1`, `q`-series coefficients up to `q²⁰`, and `S`-invariance.

## Validation criteria (checks)

Validation passes when all mandatory 50-digit `mpmath` checks (`mp.dps = 65`, tolerance `< 10⁻⁵⁰`) pass in [`tests/`](./tests/README.md):

| Check | Status | Criterion | Test |
| --- | --- | --- | --- |
| CAR algebra & KMS condition | Mandatory (PASS) | `{a, a†} = I`, `a² = (a†)² = 0`, and `ω_β(A · α_{iβ}(B)) = ω_β(B · A)` on `E_n = n + 1/2` (`n = 0..9`) at `β ∈ {1, 2, 4}` with error `< 10⁻⁵⁰` | [`test_kms_character.py`](./tests/test_kms_character.py) |
| Fermi–Dirac occupation & `Δ_0` | Mandatory (PASS) | `ω_β(a_n† a_n) = 1 / (exp(β E_n) + 1)` (`n = 0..9`, `β ∈ {1, 2, 4}`) and Tomita–Takesaki `Δ_0 = diag(1, e^{1/2}, e^{-1/2}, 1)` (`n = 0, β = 1`) with error `< 10⁻⁵⁰` | [`test_kms_character.py`](./tests/test_kms_character.py) |
| Modular `S` and `T²` invariance | Mandatory (PASS) | `χ_NS(τ) = χ_NS(-1/τ)` and `χ_NS(τ + 2) = e^{-iπ/12} χ_NS(τ)` at `τ = iβ/(2π)` for `β ∈ {1, 2, 4, 2π}` with error `< 10⁻⁵⁰` | [`test_kms_character.py`](./tests/test_kms_character.py) |
| Landau vs Euler character | Mandatory (PASS) | `|χ_Landau(β) − χ_Euler(β)| < 10⁻⁵⁰` for `β ∈ {1, 2, 4, 2π}` using `q^{-1/48} φ(q)² / (φ(q^{1/2}) φ(q²))` | [`test_euler_vs_virasoro.py`](./tests/test_euler_vs_virasoro.py) |
| `q`-series coefficients (`q⁰..q²⁰`) | Mandatory (PASS) | Exact agreement of all 41 coefficients (`q^{m/2}`, `m = 0..40`) between Pauli-occupation DP and Euler's pentagonal number theorem (`max diff < 10⁻⁵⁰`, exact integers) | [`test_euler_vs_virasoro.py`](./tests/test_euler_vs_virasoro.py) |
| Independent `S`-invariance (both) | Mandatory (PASS) | `|χ_Landau(β) − χ_Landau(4π²/β)| < 10⁻⁵⁰` and `|χ_Euler(β) − χ_Euler(4π²/β)| < 10⁻⁵⁰` for `β ∈ {1, 2, 4, 2π}` | [`test_euler_vs_virasoro.py`](./tests/test_euler_vs_virasoro.py) |

The independent SageMath symbolic and modular checks (Dedekind eta quotient, exact `q`-expansion, and `SL(2, ℤ)`) are the 3 tests in [`../environment/environment/tests/test_sage_validation.py`](../environment/environment/tests/test_sage_validation.py). They are part of the 14 tests in `bootstrap/environment/environment/tests`, not of `bootstrap/validation/tests/`.

## Layout

- `*.md` — research notes and recorded verification results (kept as reported).
- `artifacts/` — reference Python verification scripts (`kms_landau_check.py`, `euler_vs_virasoro_check.py`) and any generated outputs.
- [`tests/`](./tests/README.md) — automated 50-digit `mpmath` validation suite (6 mandatory tests).

## Running the checks

Automated test suite (Python 3, `pytest`, `mpmath`):

```bash
pytest -v -rs bootstrap/validation/tests
```

Reference standalone scripts (Python 3, `mpmath`):

```bash
python3 bootstrap/validation/artifacts/kms_landau_check.py
python3 bootstrap/validation/artifacts/euler_vs_virasoro_check.py
```

## Files

| File | Source | Description |
| --- | --- | --- |
| [`virasoro_algebras.md`](./virasoro_algebras.md) | Virasoro algebras | The central charge `c` as a topological charge, the modular group and the `j`-invariant, the Virasoro formula, minimal surfaces and soap films, nested endomorphisms and inner automorphisms, sheaves on a minimal surface, Casson handles, the holographic principle, three theses on inverted `SL(2, ℤ)` cusps, the unverified hypothesis “central singularity = zeroth Landau level”, the Poincaré disk, `SL(2, ℤ)` as a holographic screen, twistronics and the magic angle, the Hofstadter butterfly as an `SL(2, ℤ)` inversion, the bridge to Monstrous Moonshine, theta series as the missing link |
| [`kms_character_check.md`](./kms_character_check.md) | KMS states: Landau levels and Virasoro | The KMS partition function of Landau levels as the Virasoro character of the free NS fermion at `c = 1/2` (breakthrough, `S`-invariance to `10⁻³¹`), the Tomita–Takesaki modular flow and the modular operator `Δ_n`, the Pauli principle and 24 fermions → `c = 12`, the chain from Conway Moonshine (`Co₀`) to the Monster (Monstrous Moonshine); the embedded script is kept as [`artifacts/kms_landau_check.py`](./artifacts/kms_landau_check.py) |
| [`euler_vs_virasoro_check.md`](./euler_vs_virasoro_check.md) | Second check: Euler versus Virasoro | Independent check of the `c = 1/2` fermion character: the Landau-level KMS partition function versus the Euler infinite product, at `β = 1` to 30 digits, `q`-series coefficients up to `q²⁰`, and `S`-invariance (confirmed verification, December 19, 2026); the embedded script is kept as [`artifacts/euler_vs_virasoro_check.py`](./artifacts/euler_vs_virasoro_check.py) |

## Scripts

- [`artifacts/kms_landau_check.py`](./artifacts/kms_landau_check.py) — the script embedded in [KMS states: Landau levels and Virasoro](./kms_character_check.md), extracted verbatim (the note refers to it as `/workspace/kms_landau_check.py`).
- [`artifacts/euler_vs_virasoro_check.py`](./artifacts/euler_vs_virasoro_check.py) — the script embedded in [Second check: Euler versus Virasoro](./euler_vs_virasoro_check.md), extracted verbatim (the note refers to it as `/workspace/euler_vs_virasoro_check.py`).

The scripts are kept for reference and are linked from the notes instead of being duplicated there. The numerical results recorded in the notes are kept in the notes as reported.

## Related sections

- [`../seed/README.md`](../seed/README.md) — `bootstrap/seed`: root hypothesis hub (`seed.md`), K3 Hofstadter butterfly & KMS (`hofstadter/`), and K3 modular monodromy (`monodromy/`).
- [`../../research/kms_states/README.md`](../../research/kms_states/README.md) — KMS states: KMS energy states, the Hawking flux, and KMS and Landau levels.
- [`../../research/kms_states/landau_levels/README.md`](../../research/kms_states/landau_levels/README.md) — Landau levels: Hofstadter, Wannier and Landau levels, and the minimal orbit and Landau levels.
- [`../../research/minimal_surfaces/k3/k3_surface.md`](../../research/minimal_surfaces/k3/k3_surface.md) — K3 Surface, which cross-links to [Virasoro algebras](./virasoro_algebras.md), [KMS states: Landau levels and Virasoro](./kms_character_check.md) and [Second check: Euler versus Virasoro](./euler_vs_virasoro_check.md).
- [`../../research/skyrmionic_string_theory/skyrmionic_m_theory.md`](../../research/skyrmionic_string_theory/skyrmionic_m_theory.md) — Skyrmionic M-theory, whose section “From 26 to 24” cross-links to [KMS states: Landau levels and Virasoro](./kms_character_check.md) and [Second check: Euler versus Virasoro](./euler_vs_virasoro_check.md).
