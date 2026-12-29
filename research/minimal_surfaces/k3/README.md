# K3 surfaces

This subsection of [`../`](../README.md) collects work on **K3 surfaces**.

## Files

| File | Source | Description |
| --- | --- | --- |
| [`k3_co0_e8_internal_arithmetic.md`](./k3_co0_e8_internal_arithmetic.md) | `[026] Internal arithmetic of the K3 / Co_0 / E_8 chain` | Numerical check that the internal arithmetic of the chain K3 / Co₀ / E₈ does not produce a specific discrete level k: unimodularity of the basic lattices, discriminants of the invariant sublattices Λ₂₄^G, and the factorization of N₄ = 196 560 |
| [`k3_surface.md`](./k3_surface.md) | `[030] K3 Surface` | The holomorphic 2-form and Ricci-flat metric of K3, the Kummer limit and Eguchi–Hanson metrics, the parallel with Eskin–Okounkov, the Yau–Zaslow formula and 24, the 2026 explicit Kummer metric (Fu–Xiao–Yau), Mathieu moonshine M₂₄ and the elliptic genus, K3 in AdS₃/CFT₂, the bridge through Kuramoto and the dimensional ladder 1D → 2D → 3D → 4D, sources, the bridge to loop quantum gravity (Plebański–Ashtekar), the p-adic layer, and the final geometric intuition; its embedded script is kept as [`k3_yau_zaslow_m24_check.py`](./k3_yau_zaslow_m24_check.py) |
| [`k3_surface_analysis.md`](./k3_surface_analysis.md) | `[032] K3 Surface Analysis` | Motivation and K3 in string theory; experiments (a) heterotic spectrum on the Leech lattice, (a2) K3 geometry connected to the heterotic spectrum (negative), (b) Dirac index chirality from K3 geometry (positive), (b2) fermion spectrum with external gauge groups (partial), (c) monad bundles on K3 and generations (negative), (d) Galois representations comparison (negative); the six attached scripts and their console outputs are kept as separate files |
| [`frobenius_traces_lefschetz_k3.md`](./frobenius_traces_lefschetz_k3.md) | `[038] Frobenius Traces and Lefschetz Formula on K3` | Exact point counts and arithmetic Frobenius traces on the elliptic K3 y² = x³ + (t⁸ − 1)x + t¹² for 5 ≤ p ≤ 97 via the Grothendieck–Lefschetz trace formula, the splitting by p mod 8, next steps toward KMS states, and Shimura varieties, braid groups and Kudla–Millson Thom forms; its embedded script is kept as [`k3_frobenius_traces.py`](./k3_frobenius_traces.py), with the attached console output as [`k3_frobenius_traces_output.txt`](./k3_frobenius_traces_output.txt) |

Scripts and outputs kept as separate files (Russian comments and printed text translated into English, logic unchanged; syntax checked with `py_compile` only, not run):

- [`k3_yau_zaslow_m24_check.py`](./k3_yau_zaslow_m24_check.py) — embedded script of `[030]`: Yau–Zaslow curve counts, the modular S-transformation, the elliptic genus of K3 and the M₂₄ multiplicities.
- From `[032]`: [`heterotic_spectrum_leech.py`](./heterotic_spectrum_leech.py) and [`heterotic_spectrum_leech_output.txt`](./heterotic_spectrum_leech_output.txt) (a); [`heterotic_spectrum_leech_k3.py`](./heterotic_spectrum_leech_k3.py) and [`heterotic_spectrum_leech_k3_output.txt`](./heterotic_spectrum_leech_k3_output.txt) (a2); [`k3_dirac_index_chirality.py`](./k3_dirac_index_chirality.py) and [`k3_dirac_index_chirality_output.txt`](./k3_dirac_index_chirality_output.txt) (b); [`k3_fermion_spectrum_external_groups.py`](./k3_fermion_spectrum_external_groups.py) and [`k3_fermion_spectrum_external_groups_output.txt`](./k3_fermion_spectrum_external_groups_output.txt) (b2); [`k3_monad_generations.py`](./k3_monad_generations.py) and [`k3_monad_generations_output.txt`](./k3_monad_generations_output.txt) (c); [`k3_galois_comparison.py`](./k3_galois_comparison.py) and [`k3_galois_comparison_output.txt`](./k3_galois_comparison_output.txt) (d).
- [`k3_frobenius_traces.py`](./k3_frobenius_traces.py) and [`k3_frobenius_traces_output.txt`](./k3_frobenius_traces_output.txt) — embedded script and attached console output of `[038]`.

The verification script of `[026]` is byte-identical to the script extracted from `[025]` and is kept once, as [`../../low_dimensional_topology/k3_co0_e8_arithmetic_test.py`](../../low_dimensional_topology/k3_co0_e8_arithmetic_test.py).

Related: [exotic phenomena in dimension 4](../../low_dimensional_topology/exotic_phenomena_dimension_4.md) in [`../../low_dimensional_topology/`](../../low_dimensional_topology/README.md) — K3 as the common denominator of exotic ℝ⁴ and the Conway group Co₀, and the internal arithmetic of the chain K3 / Co₀ / E₈.
