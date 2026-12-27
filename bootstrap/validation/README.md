# Algebras

This folder collects research notes on **Virasoro and von Neumann algebras**, translated from Notion into technical English: the Virasoro algebra and its central charge, the modular flow and modular operators of Tomita–Takesaki theory for von Neumann algebras (the KMS condition on the CAR algebra of Landau levels), and character identities (the KMS partition function of Landau levels as the Virasoro character of the free NS fermion at $c = 1/2$, checked against the Euler infinite product).

The original Notion pages remain archived in the private `semjoninkin/Notion` repository and were not modified.

## Files

| File | Source (private `Notion` archive) | Description |
| --- | --- | --- |
| [`virasoro_algebras.md`](./virasoro_algebras.md) | `[022]` Virasoro algebras (`43b90e85`) | The central charge $c$ as a topological charge, the modular group and the $j$-invariant, the Virasoro formula, minimal surfaces and soap films, nested endomorphisms and inner automorphisms, sheaves on a minimal surface, Casson handles, the holographic principle, three theses on inverted SL(2,Z) cusps, the unverified hypothesis “central singularity = zeroth Landau level”, the Poincaré disk, SL(2,Z) as a holographic screen, twistronics and the magic angle, the Hofstadter butterfly as an SL(2,Z) inversion, the bridge to Monstrous Moonshine, theta series as the missing link |
| [`kms_character_check.md`](./kms_character_check.md) | `[027]` KMS states: Landau levels and Virasoro (`43b90e85`) | The KMS partition function of Landau levels as the Virasoro character of the free NS fermion at $c = 1/2$ (breakthrough, $S$-invariance to $10^{-31}$), the Tomita–Takesaki modular flow and the modular operator $\Delta_n$, the Pauli principle and 24 fermions → $c = 12$, the chain from Conway Moonshine (Co₀) to the Monster (Monstrous Moonshine); the embedded script is kept as [`kms_landau_check.py`](./artifacts/kms_landau_check.py) |
| [`euler_vs_virasoro_check.md`](./euler_vs_virasoro_check.md) | `[028]` Second check: Euler versus Virasoro (`43b90e85`) | Independent check of the $c = 1/2$ fermion character: the Landau-level KMS partition function versus the Euler infinite product, at $\beta = 1$ to 30 digits, $q$-series coefficients up to $q^{20}$, and $S$-invariance (confirmed verification, December 19, 2026); the embedded script is kept as [`euler_vs_virasoro_check.py`](./artifacts/euler_vs_virasoro_check.py) |

## Scripts

- [`kms_landau_check.py`](./artifacts/kms_landau_check.py) — the script embedded in `[027]`, extracted verbatim (the note refers to it as `/workspace/kms_landau_check.py`).
- [`euler_vs_virasoro_check.py`](./artifacts/euler_vs_virasoro_check.py) — the script embedded in `[028]`, extracted verbatim (the note refers to it as `/workspace/euler_vs_virasoro_check.py`).

The scripts are kept for reference and are linked from the notes instead of being duplicated there. The numerical results recorded in the notes are kept in the notes as reported.

## Related sections

- [`../../research/kms_states/README.md`](../../research/kms_states/README.md) — KMS states: KMS energy states, the Hawking flux, and KMS and Landau levels.
- [`../../research/kms_states/landau_levels/README.md`](../../research/kms_states/landau_levels/README.md) — Landau levels: Hofstadter, Wannier and Landau levels, and the minimal orbit and Landau levels.
- [`../../research/minimal_surfaces/k3/k3_surface.md`](../../research/minimal_surfaces/k3/k3_surface.md) — K3 Surface (`[030]`), which cross-links to `[022]`, `[027]` and `[028]`.
- [`../../research/skyrmionic_string_theory/skyrmionic_m_theory.md`](../../research/skyrmionic_string_theory/skyrmionic_m_theory.md) — Skyrmionic M-theory (`[033]` + `[034]`), whose section “From 26 to 24” cross-links to `[027]` and `[028]`.
