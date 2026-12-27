# KMS states

The note “KMS states and p-adic structures” has been moved to [`../number_theory/perfectoid_spaces/kms_states_p_adic_structures.md`](../number_theory/perfectoid_spaces/kms_states_p_adic_structures.md), in [`../number_theory/perfectoid_spaces/`](../number_theory/perfectoid_spaces/README.md), together with [`../low_dimensional_topology/casson_handles/`](../low_dimensional_topology/casson_handles/README.md).

Working research notes on **KMS states** (Kubo–Martin–Schwinger states) from the Notion folder `[002] research`: KMS states and p-adic structures (the Bost–Connes system, the Bruhat–Tits tree, arithmetic topology, Witt vectors), KMS energy states (the KMS condition, the generator of the dynamics, the “cost of an operation”, negative energy and passivity, Landau levels, pairwise connections of the Hawking flux, KMS and Landau levels, surface gravity and minimal surfaces, Wilson loops and thermal states), and the literature check on the Hawking flux, KMS states and Landau levels. “Schottky: two bridges”, formerly kept in this folder, has been moved to [`../group_theory/schottky_two_bridges.md`](../group_theory/schottky_two_bridges.md). The notes on Landau levels are kept in the subsection [`landau_levels/`](./landau_levels/README.md). The note on the fractional quantum Hall effect and monodromy is kept in the subsection [`fractional_quantum_hall/`](./fractional_quantum_hall/README.md).

The original Russian Notion pages remain archived in the private `semjoninkin/Notion` repository and were not modified.

## Files

| File | Source (private `Notion` archive, `[002] research`) | Description |
| --- | --- | --- |
| [`kms_states_p_adic_structures.md`](../number_theory/perfectoid_spaces/kms_states_p_adic_structures.md) (moved to [`../number_theory/perfectoid_spaces/`](../number_theory/perfectoid_spaces/README.md)) | KMS states and p-adic structures (`40990e85`), moved here from [`../low_dimensional_topology/casson_handles/`](../low_dimensional_topology/casson_handles/README.md) | Bost–Connes KMS states, Bruhat–Tits tree, dihedral groups as kaleidoscopes, Bourdon’s formula, arithmetic topology, Witt vectors, own scheme, Ricci flow on Coxeter complexes; section 10 (Whitney trick, slice knots, monodromy; Freedman’s Casson handles) and section 11 (Gompf summary) |
| [`kms_energy_states.md`](./kms_energy_states.md) | KMS energy states (`40a90e85`) | Check of claims about KMS states and the energy of operations (31.10.2026): definition and formula of the KMS condition, generator of the dynamics, “cost of an operation”, negative energy and passivity, connection with Landau levels, sources; pairwise connections of the Hawking flux, KMS and Landau levels; surface gravity, minimal surfaces and dynamics; Wilson loops, Landau levels and thermal states |
| [`hawking_flux_kms_landau_levels.md`](./hawking_flux_kms_landau_levels.md) | Hawking flux, KMS, Landau levels (`40a90e85`) | Literature check (31.10.2026): Hawking flux as a flux of negative energy, KMS states on the horizon, formalization of the flux (modular/KMS dynamics vs “parallel transport”), Landau levels near the horizon, Landau levels and KMS, all three together |
| [`shimura_braid_groups_kms_states.md`](./shimura_braid_groups_kms_states.md) | `[039]` Shimura Varieties, Braid Groups, and KMS States — Working Hypothesis (`43e90e85`), outside `[002] research` | Working hypothesis connecting the elliptic K3 y² = x³ + (t⁸ − 1)x + t¹² to orthogonal Shimura varieties, Kuga–Satake, Galois representations, the spherical braid group B₂₄ and KMS states, with the Kudla–Millson Thom form on Noether–Lefschetz special divisors; Experiments 1–4 (twisted Frobenius traces under ℤ/8ℤ, the 24 discriminant roots and exact SL(2, ℤ) monodromy, Hasse–Weil partial Euler products and stratified KMS critical inverse temperatures with ρ(ℚ) = 3, the Picard Gram matrix and the Kudla–Millson Thom class index d = 2); the four embedded scripts are kept as separate files |

Scripts of `[039]`, kept as separate files and linked from the note: [`k3_twisted_frobenius_z8.py`](./k3_twisted_frobenius_z8.py) (Experiment 1), [`k3_braid_monodromy_24.py`](./k3_braid_monodromy_24.py) (Experiment 2), [`k3_hasse_weil_kms.py`](./k3_hasse_weil_kms.py) (Experiment 3) and [`k3_thom_picard_gram.py`](./k3_thom_picard_gram.py) (Experiment 4).

Each source page is kept as a single file. The text is a complete translation: no paragraph, list item, quotation, equation, or note has been omitted or shortened.

## Subsections

- [`landau_levels/`](./landau_levels/README.md) — Landau levels. Holds [`landau_levels/hofstadter_wannier_landau_levels.md`](./landau_levels/hofstadter_wannier_landau_levels.md), Hofstadter, Wannier and Landau levels (moved here from this folder), and [`landau_levels/minimal_orbit_landau_levels.md`](./landau_levels/minimal_orbit_landau_levels.md), the unverified hypothesis “minimal orbit → Landau levels” and the subsection “4. Landau levels”, extracted from [`../low_dimensional_topology/casson_handles/casson_handle_monodromy.md`](../low_dimensional_topology/casson_handles/casson_handle_monodromy.md), and [`landau_levels/hofstadter_butterfly.md`](./landau_levels/hofstadter_butterfly.md), `[023]` Hofstadter butterfly: the S-transformation and the zeros of the Riemann zeta function, the invariants of the set of zeta zeros under SL(2,Z), and the bridge Virasoro → L-functions through the Langlands program.
- [`fractional_quantum_hall/`](./fractional_quantum_hall/README.md) — the fractional quantum Hall effect. Holds [`fractional_quantum_hall/fractional_quantum_hall_monodromy.md`](./fractional_quantum_hall/fractional_quantum_hall_monodromy.md), `[011]` Fractional Quantum Hall Effect and Monodromy, moved from the section “Term: “A commutative covering specifies the deviation vector of elliptic curves”” of [`../number_theory/quasi_modular_forms/eskin_okounkov_quasi_modular_counts.md`](../number_theory/quasi_modular_forms/eskin_okounkov_quasi_modular_counts.md) (`[005]`).

## Galois representations

[`kms_states_p_adic_structures.md`](../number_theory/perfectoid_spaces/kms_states_p_adic_structures.md) mentions the Galois action on KMS states and Galois groups in passing, inside its KMS and p-adic sections; those paragraphs are kept intact. The notes on Galois representations, the exceptional Lie algebras and the theta correspondence are collected in [`../group_theory/galois_representations/`](../group_theory/galois_representations/README.md).

## Connection to Casson handles

[`kms_states_p_adic_structures.md`](../number_theory/perfectoid_spaces/kms_states_p_adic_structures.md) connects KMS states with [`../low_dimensional_topology/casson_handles/`](../low_dimensional_topology/casson_handles/README.md) through section 10, “Whitney trick, slice knots, and monodromy”: in dimension four the Whitney trick breaks down, and Freedman bypassed this topologically with **Casson handles**. Section 11 summarizes Gompf, exotic R⁴ and concordance, which is kept in [`../low_dimensional_topology/casson_handles/gompf_exotic_r4_concordance.md`](../low_dimensional_topology/casson_handles/gompf_exotic_r4_concordance.md). [`../group_theory/schottky_two_bridges.md`](../group_theory/schottky_two_bridges.md) (“Schottky: two bridges”, moved from this folder to [`../group_theory/`](../group_theory/README.md)) also connects to the Schottky-group sections of [`../low_dimensional_topology/casson_handles/symbolic_dynamics_of_handles.md`](../low_dimensional_topology/casson_handles/symbolic_dynamics_of_handles.md) and [`../low_dimensional_topology/casson_handles/theta_function_and_grammar_of_handles.md`](../low_dimensional_topology/casson_handles/theta_function_and_grammar_of_handles.md).

## Virasoro and von Neumann algebras

The notes on the Virasoro algebra and on KMS states of Landau levels and the Virasoro character are kept in [`../../bootstrap/validation/README.md`](../../bootstrap/validation/README.md): [`virasoro_algebras.md`](../../bootstrap/validation/virasoro_algebras.md) (`[022]`), [`kms_landau_levels_virasoro.md`](../../bootstrap/validation/kms_landau_levels_virasoro.md) (`[027]`) and [`euler_vs_virasoro_check.md`](../../bootstrap/validation/euler_vs_virasoro_check.md) (`[028]`).

## Bridge experiments

KMS states also appear in the bridge experiments; see the [bridges table of contents](../../bridges/TABLE_OF_CONTENTS.md).

## Related Notion pages (not transferred)

Other Notion pages outside `[002] research` concern KMS states and have not yet been transferred:

- `[027]` KMS states: Landau levels and Virasoro — migrated to [`../../bootstrap/validation/kms_landau_levels_virasoro.md`](../../bootstrap/validation/kms_landau_levels_virasoro.md)
- `[039]` Shimura Varieties, Braid Groups, and KMS States — Working Hypothesis — migrated to [`shimura_braid_groups_kms_states.md`](./shimura_braid_groups_kms_states.md)
- `[042]` Pre-Root: Hofstadter Butterfly, Chern Flat Bands, and KMS Comparison — migrated to [`../../bridges/root_to_zero/pre_root_hofstadter_kms.md`](../../bridges/root_to_zero/pre_root_hofstadter_kms.md)
- `[043]` Root for Bridges: Flat Bands and Fractional Hall States via KMS — migrated to [`../../bridges/root_to_zero/root_for_bridges.md`](../../bridges/root_to_zero/root_for_bridges.md)

Inside `[002] research`, “[Motive as a process](../homotopy_theory/motivic_homotopy_theory/motive_as_process.md)” (`41490e85`) mentions KMS states (the Bost–Connes system and “almost-KMS”), but it is primarily about motives and is kept separately in [`../homotopy_theory/motivic_homotopy_theory/`](../homotopy_theory/motivic_homotopy_theory/README.md).

## Perfectoid spaces and virtual reflections

- [`../number_theory/perfectoid_spaces/README.md`](../number_theory/perfectoid_spaces/README.md) — perfectoid spaces and $p$-adic structures (Peter Scholze) and $p$-adic numbers; [`kms_states_p_adic_structures.md`](../number_theory/perfectoid_spaces/kms_states_p_adic_structures.md) discusses perfectoids (Fontaine–Wintenberger, Witt vectors) and places perfectoid spaces in its own unverified scheme.
- [`../virtual_reflection_theory/README.md`](../virtual_reflection_theory/README.md) — Virtual Reflection Theory: *virtual reflection* is a working term that is not yet formally defined; [`kms_states_p_adic_structures.md`](../number_theory/perfectoid_spaces/kms_states_p_adic_structures.md) mentions virtual reflections in section 7 (combinatorial reflections in a $p$-adic tree, walls of an apartment in a building) and in section 10 (the holonomy/monodromy angle preserved under the smoothing of knots).
