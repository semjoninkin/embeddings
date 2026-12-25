# Low-dimensional topology

Low-dimensional topology: four-dimensional topology (exotic ℝ⁴, Casson handles, the Whitney trick) together with knot, link and braid theory (slice and ribbon knots, braid groups, the Jones polynomial, Chern–Simons theory), Penrose tessellations and Whitney stratification, and percolation and the transitivity of monodromy.

The original Notion pages remain archived in the private `semjoninkin/Notion` repository and were not modified.

## Files

| File | Source (private `Notion` archive) | Description |
| --- | --- | --- |
| [`exotic_phenomena_dimension_4.md`](./exotic_phenomena_dimension_4.md) | `[025] Exotic Phenomena dimension 4` (`43b90e85`) | Exotic phenomena in dimension 4: exotic spheres and exotic ℝ⁴, the unverified hypothesis on N₄ = 196 560 and the Conway group Co₀, K3 as the common denominator, slice and ribbon knots and Piccirillo’s Conway knot 11n34, the braid group as a process, the unconfirmed hypothesis “braids → c through Chern–Simons”, the derivation of the discreteness of k from the infinite braid tower, the internal arithmetic of the chain K3 / Co₀ / E₈, and the numerical and experimental confirmation of Chern–Simons and the Jones polynomial |
| [`braid_tower_k_test.py`](./braid_tower_k_test.py) | embedded script of `[025]` | Script of step 2: derivation of the discreteness of k from the tower of braid groups (Burau representation from the Fox calculus, Squier Hermitian form, Jones index / Wenzl positivity) |
| [`k3_co0_e8_arithmetic_test.py`](./k3_co0_e8_arithmetic_test.py) | embedded script of `[025]` | Internal arithmetic of the chain K3 / Co₀ / E₈: lattice discriminants, invariant sublattices Λ₂₄^G, factorization and divisibility of 196 560 |
| [`jones_chern_simons_tl_test.py`](./jones_chern_simons_tl_test.py) | embedded script of `[025]` | Verification script: Jones polynomial via the Temperley–Lieb algebra TL₃ versus SU(2)ₖ Chern–Simons formulas |
| [`penrose_tiling_whitney_stratification.md`](./penrose_tiling_whitney_stratification.md) | `[008] Penrose Tessellation and Whitney Stratification` (`40a90e85`) + `[009] Tiling` (`40c90e85`), combined into one file | Penrose tessellation lifted to a Whitney stratification: the continuous hull `Ω_T` as a bundle over a torus with Cantor fibre (Sadun & Williams), the hull as a projective limit of branched oriented flat compact manifolds, Penrose inflation and the open question of the Whitney frontier condition, Schlieren optics; instantons as fractons and trapping in FQHE; a non-periodic tiling inside the hopfion tubes and the fractional quantum Hall effect |
| [`percolation_and_transitivity.md`](./percolation_and_transitivity.md) | Bubble counter (`40090e85`), extracted from [`../perfectoid_spaces/casson_handles/bubble_counter.md`](../perfectoid_spaces/casson_handles/bubble_counter.md) | Erdős–Rényi and transitivity of monodromy: the transposition graph of a covering of P¹ with simple branching, the giant-component and full-connectivity thresholds, Riemann–Hurwitz and Schramm; percolation and transitivity: loss of transitivity as loss of connectedness of the transposition graph, bond percolation, and the incipient infinite cluster at the critical density held together by Casson handles. Formerly in the semantic spin foam folder, moved here on 25 December 2026 |

The embedded Python scripts of the original page are kept as separate files (links, not copies); their comments and output strings were already in English, and the mathematical logic and constants are unchanged.

## Related sections

- [`../minimal_surfaces/k3/README.md`](../minimal_surfaces/k3/README.md) — K3 surfaces, including the [internal arithmetic of the chain K3 / Co₀ / E₈](../minimal_surfaces/k3/k3_co0_e8_internal_arithmetic.md).
- [`../perfectoid_spaces/casson_handles/README.md`](../perfectoid_spaces/casson_handles/README.md) — Casson handles, including the [Casson tower and exotic R⁴](../perfectoid_spaces/casson_handles/casson_tower_exotic_r4.md) and [Gompf, exotic R⁴ and concordance](../perfectoid_spaces/casson_handles/gompf_exotic_r4_concordance.md).
- [`../perfectoid_spaces/kms_states_p_adic_structures.md`](../perfectoid_spaces/kms_states_p_adic_structures.md) — KMS states and p-adic structures; sections 10–11 cover the Whitney trick, slice knots and monodromy, and Gompf, exotic R⁴ and concordance.
- [`../majorana_particles/kitaev_and_the_braid_group.md`](../majorana_particles/kitaev_and_the_braid_group.md) — Kitaev and the braid group (anyons, topological quantum computation).
- [`../perfectoid_spaces/casson_handles/bubble_counter.md`](../perfectoid_spaces/casson_handles/bubble_counter.md) — the bubble counter, from which the Erdős–Rényi and percolation sections of [`percolation_and_transitivity.md`](./percolation_and_transitivity.md) were extracted; it keeps cross-links there.
- [`../skyrmionic_string_theory/chiral_bobber/05_worldsheet_strings_monodromy.md`](../skyrmionic_string_theory/chiral_bobber/05_worldsheet_strings_monodromy.md) — the worldsheet and Feynman diagrams, string theory and monodromy; here the worldsheet refers to counters and holes, semantic foam in analogy with spin foam in LQG.
- [`../virtual_reflection_theory/relational_thermodynamics/README.md`](../virtual_reflection_theory/relational_thermodynamics/README.md) — Relational Thermodynamics, extracted from the same bubble counter note, which connects it with percolation and transitivity of monodromy.
- [`../kuramoto_model/README.md`](../kuramoto_model/README.md) — Kuramoto oscillators and synchronization; the bubble counter ties the tessellation to avoiding Kuramoto desynchronization, and Relational Thermodynamics mentions Kuramoto on random lifts near the transitivity threshold.
- [`../README.md`](../README.md) — research overview.
