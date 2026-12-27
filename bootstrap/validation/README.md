# Validation

Algebraic and numerical validation layer of the bootstrap pipeline (`bootstrap/validation`). Before moving to the K3 Hofstadter and monodromy seed (`bootstrap/seed`) and the bridge programme (`bridges/A–J`), this folder establishes and cross-checks the core `c = 1/2` free-fermion KMS / Virasoro character identity at 30-digit precision (`mpmath`).

The original Notion pages remain archived in the private `semjoninkin/Notion` repository and were not modified.

## Validation chain

1. **Theory — [`virasoro_algebras.md`](./virasoro_algebras.md):** lays out the Virasoro algebra, central charge `c`, modular group `SL(2, ℤ)` and `j`-invariant, minimal surfaces, Casson handles, and the link from Landau levels to theta series and Monstrous Moonshine.
2. **Primary check — [`kms_character_check.md`](./kms_character_check.md) + [`artifacts/kms_landau_check.py`](./artifacts/kms_landau_check.py):** verifies numerically (`mpmath`, 30 digits) that the grand canonical KMS partition function of Landau levels reproduces the free NS fermion Virasoro character at `c = 1/2` (`S`-invariance to `10⁻³¹`), checks the CAR/KMS condition and the Tomita–Takesaki modular operator `Δ_n`, and traces 24 fermions (`c = 12`) to Conway and Monstrous Moonshine.
3. **Independent cross-check — [`euler_vs_virasoro_check.md`](./euler_vs_virasoro_check.md) + [`artifacts/euler_vs_virasoro_check.py`](./artifacts/euler_vs_virasoro_check.py):** cross-validates the same `c = 1/2` character by comparing two independent computations — the Landau-level KMS partition function via Pauli occupation numbers versus the Euler infinite product / Dedekind eta representation via Euler's pentagonal number theorem — at `β = 1` (30 digits), `q`-series coefficients up to `q²⁰`, and `S`-invariance.

## Layout

- `*.md` — research notes and recorded verification results (kept as reported).
- `artifacts/` — reference Python verification scripts (`kms_landau_check.py`, `euler_vs_virasoro_check.py`) and any generated outputs.
- [`tests/`](./tests/README.md) — automated 50-digit `mpmath` validation suite plus a `pending Sage` skipped stub.

## Running the checks

Both scripts require Python 3 with `mpmath`:

```bash
python3 bootstrap/validation/artifacts/kms_landau_check.py
python3 bootstrap/validation/artifacts/euler_vs_virasoro_check.py
```

## Files

| File | Source (private `Notion` archive) | Description |
| --- | --- | --- |
| [`virasoro_algebras.md`](./virasoro_algebras.md) | `[022]` Virasoro algebras (`43b90e85`) | The central charge `c` as a topological charge, the modular group and the `j`-invariant, the Virasoro formula, minimal surfaces and soap films, nested endomorphisms and inner automorphisms, sheaves on a minimal surface, Casson handles, the holographic principle, three theses on inverted `SL(2, ℤ)` cusps, the unverified hypothesis “central singularity = zeroth Landau level”, the Poincaré disk, `SL(2, ℤ)` as a holographic screen, twistronics and the magic angle, the Hofstadter butterfly as an `SL(2, ℤ)` inversion, the bridge to Monstrous Moonshine, theta series as the missing link |
| [`kms_character_check.md`](./kms_character_check.md) | `[027]` KMS states: Landau levels and Virasoro (`43b90e85`) | The KMS partition function of Landau levels as the Virasoro character of the free NS fermion at `c = 1/2` (breakthrough, `S`-invariance to `10⁻³¹`), the Tomita–Takesaki modular flow and the modular operator `Δ_n`, the Pauli principle and 24 fermions → `c = 12`, the chain from Conway Moonshine (`Co₀`) to the Monster (Monstrous Moonshine); the embedded script is kept as [`artifacts/kms_landau_check.py`](./artifacts/kms_landau_check.py) |
| [`euler_vs_virasoro_check.md`](./euler_vs_virasoro_check.md) | `[028]` Second check: Euler versus Virasoro (`43b90e85`) | Independent check of the `c = 1/2` fermion character: the Landau-level KMS partition function versus the Euler infinite product, at `β = 1` to 30 digits, `q`-series coefficients up to `q²⁰`, and `S`-invariance (confirmed verification, December 19, 2026); the embedded script is kept as [`artifacts/euler_vs_virasoro_check.py`](./artifacts/euler_vs_virasoro_check.py) |

## Scripts

- [`artifacts/kms_landau_check.py`](./artifacts/kms_landau_check.py) — the script embedded in `[027]`, extracted verbatim (the note refers to it as `/workspace/kms_landau_check.py`).
- [`artifacts/euler_vs_virasoro_check.py`](./artifacts/euler_vs_virasoro_check.py) — the script embedded in `[028]`, extracted verbatim (the note refers to it as `/workspace/euler_vs_virasoro_check.py`).

The scripts are kept for reference and are linked from the notes instead of being duplicated there. The numerical results recorded in the notes are kept in the notes as reported.

## Related sections

- [`../seed/README.md`](../seed/README.md) — `bootstrap/seed`: root hypothesis hub (`seed.md`), K3 Hofstadter butterfly & KMS (`hofstadter/`), and K3 modular monodromy (`monodromy/`).
- [`../../research/kms_states/README.md`](../../research/kms_states/README.md) — KMS states: KMS energy states, the Hawking flux, and KMS and Landau levels.
- [`../../research/kms_states/landau_levels/README.md`](../../research/kms_states/landau_levels/README.md) — Landau levels: Hofstadter, Wannier and Landau levels, and the minimal orbit and Landau levels.
- [`../../research/minimal_surfaces/k3/k3_surface.md`](../../research/minimal_surfaces/k3/k3_surface.md) — K3 Surface (`[030]`), which cross-links to `[022]`, `[027]` and `[028]`.
- [`../../research/skyrmionic_string_theory/skyrmionic_m_theory.md`](../../research/skyrmionic_string_theory/skyrmionic_m_theory.md) — Skyrmionic M-theory (`[033]` + `[034]`), whose section “From 26 to 24” cross-links to `[027]` and `[028]`.
