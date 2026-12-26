# Group Theory

This folder collects research notes on **group theory**. It has two subsections: [`thompson_group/`](./thompson_group/README.md), on **Thompson’s groups** `T`, `V` and `F`, and [`galois_representations/`](./galois_representations/README.md), on **Galois representations**, the exceptional Lie algebras and the theta correspondence. This folder sits alongside [`../skyrmionic_string_theory/`](../skyrmionic_string_theory/README.md), [`../kms_states/`](../kms_states/README.md), [`../minimal_surfaces/`](../minimal_surfaces/README.md), [`../number_theory/quasi_modular_forms/`](../number_theory/quasi_modular_forms/README.md), [`../homotopy_theory/motivic_homotopy_theory/`](../homotopy_theory/motivic_homotopy_theory/README.md), [`../kuramoto_model/`](../kuramoto_model/README.md), [`../holographic_principle/`](../holographic_principle/README.md), [`../knot_theory/topological_braiding/`](../knot_theory/topological_braiding/README.md), [`../low_dimensional_topology/`](../low_dimensional_topology/README.md), [`../virtual_reflection_theory/relational_thermodynamics/`](../virtual_reflection_theory/relational_thermodynamics/README.md), [`../majorana_particles/`](../majorana_particles/README.md), [`../number_theory/perfectoid_spaces/`](../number_theory/perfectoid_spaces/README.md) and [`../virtual_reflection_theory/`](../virtual_reflection_theory/README.md).

Through group theory, this section is connected with **hexagonal numbers** and **Galois representations**: Thompson’s group works as a **generator** for the hexagonal numbers and their Galois representations. Thompson’s group `T` is in turn linked to the modular group `PSL(2,ℤ)` through **Minkowski’s question-mark function** `?(x)`, and the open check in [`thompson_group/`](./thompson_group/README.md) asks whether the trace of the Euler class of the central extension of `T` and the `E₂` cocycle coincide. The Galois representations themselves, with the exceptional Lie algebras and the theta correspondence, are collected in [`galois_representations/`](./galois_representations/README.md), which records their connection with hexagonal numbers, Landau levels and KMS states.

The original Russian Notion pages remain archived in the private `semjoninkin/Notion` repository and were not modified.

## Files

| File | Source (private `Notion` archive, `[002] research`) | Description |
| --- | --- | --- |
| [`schottky_two_bridges.md`](./schottky_two_bridges.md) | Schottky: two bridges (`40890e85`), moved here from [`../kms_states/`](../kms_states/README.md) (previously moved there from [`../low_dimensional_topology/casson_handles/`](../low_dimensional_topology/casson_handles/README.md)) | Symbolic dynamics (Selberg zeta, modular knots); holography (Euclidean AdS₃ solutions with handles); the OGY niche; context |

## Subsections

| Subsection | Contents |
| --- | --- |
| [`thompson_group/`](./thompson_group/README.md) | Thompson’s groups `T`, `V` and `F`. It holds [Thompson’s group $T$ and Minkowski’s question-mark function](./thompson_group/thompson_group_and_minkowski_function.md), the open check “(a) Trace of the Euler class of the extension of $T$ and the $E_2$ cocycle” extracted from “Motive as a process” in [`../homotopy_theory/motivic_homotopy_theory/`](../homotopy_theory/motivic_homotopy_theory/README.md), and [Thompson’s group V and the Hofstadter butterfly](./thompson_group/thompson_group_v_hofstadter_butterfly.md), the section “Connection to Thompson’s group V” extracted from Hofstadter, Wannier and Landau levels in [`../kms_states/landau_levels/`](../kms_states/landau_levels/README.md) |
| [`galois_representations/`](./galois_representations/README.md) | Galois representations, the exceptional Lie algebras `E₇½`, `E₇` and `E₈`, `PGSp₆` and the exceptional theta correspondence, connected with hexagonal numbers, Landau levels and KMS states through Galois representations. It holds [exceptional Lie algebras and the theta correspondence](./galois_representations/exceptional_lie_algebras_and_theta_correspondence.md), extracted from the monodromy of Casson handles in [`../low_dimensional_topology/casson_handles/`](../low_dimensional_topology/casson_handles/README.md). It also holds [Monstrous Moonshine to Galois Representations](./galois_representations/monstrous_moonshine_galois_representations.md) (`[040]`), the continuation of `[039]` with Experiment 5 on the modularity of the transcendental Galois representation $V_{\text{odd}}$, with its embedded script kept as [`k3_moonshine_galois_modularity.py`](./galois_representations/k3_moonshine_galois_modularity.py) |

The extracted blocks are kept verbatim; no paragraph, list item, quotation, equation, or note has been omitted or shortened.

## Passing mentions kept in other sections

No passing mentions of Thompson’s groups or of Minkowski’s question-mark function remain in the body text of other notes: both blocks in which they occurred were standalone sections and have been extracted into [`thompson_group/`](./thompson_group/README.md), and each source file keeps a cross-link in their place. The only remaining references are descriptive ones in section READMEs:

- [`../homotopy_theory/motivic_homotopy_theory/README.md`](../homotopy_theory/motivic_homotopy_theory/README.md) — describes the open check on the Euler class of the central extension of Thompson’s group $T$ and the $E_2$ cocycle, and links to [`thompson_group/`](./thompson_group/README.md).
- [`../kms_states/landau_levels/README.md`](../kms_states/landau_levels/README.md) — lists “connection to Thompson’s group V” among the topics of the Hofstadter note, and links to [`thompson_group/`](./thompson_group/README.md).

## Related sections

- [`thompson_group/README.md`](./thompson_group/README.md) — Thompson’s groups `T` and `V`, Minkowski’s question-mark function and the Hofstadter butterfly; Thompson’s group works as a generator for the hexagonal numbers and their Galois representations.
- [`galois_representations/README.md`](./galois_representations/README.md) — Galois representations, the exceptional Lie algebras and the theta correspondence, connected with hexagonal numbers, Landau levels and KMS states.
- [`../homotopy_theory/motivic_homotopy_theory/motive_as_process.md`](../homotopy_theory/motivic_homotopy_theory/motive_as_process.md) — the motive as a process, from which the open check on Thompson’s group $T$ and Minkowski’s question-mark function was extracted; it keeps a cross-link to [`thompson_group/`](./thompson_group/README.md).
- [`../homotopy_theory/motivic_homotopy_theory/README.md`](../homotopy_theory/motivic_homotopy_theory/README.md) — motivic homotopy theory: the motive as a process and the K-theory and spectra route.
- [`../kms_states/landau_levels/hofstadter_wannier_landau_levels.md`](../kms_states/landau_levels/hofstadter_wannier_landau_levels.md) — Hofstadter, Wannier and Landau levels, from which the section on Thompson’s group V was extracted; it keeps a cross-link to [`thompson_group/`](./thompson_group/README.md).
- [`../kms_states/landau_levels/README.md`](../kms_states/landau_levels/README.md) — Landau levels, the Hofstadter butterfly and Wannier centers.
- [`../kms_states/README.md`](../kms_states/README.md) — KMS states, including the Bost–Connes system; [`schottky_two_bridges.md`](./schottky_two_bridges.md) was moved here from this folder.
- [`../low_dimensional_topology/casson_handles/symbolic_dynamics_of_handles.md`](../low_dimensional_topology/casson_handles/symbolic_dynamics_of_handles.md) — symbolic dynamics of handles, including Schottky groups and the Farey diagram.
- [`../holographic_principle/README.md`](../holographic_principle/README.md) — the holographic principle; the second bridge of [`schottky_two_bridges.md`](./schottky_two_bridges.md) is holography (Euclidean AdS₃ solutions with handles).
- [`../low_dimensional_topology/casson_handles/README.md`](../low_dimensional_topology/casson_handles/README.md) — Casson handles, including the monodromy of Casson handles and Galois representations and the Grothendieck threshold with $E_2$.
- [`../number_theory/quasi_modular_forms/README.md`](../number_theory/quasi_modular_forms/README.md) — quasi-modular forms, including $E_2$, the cocycle of the open check on Thompson’s group $T$.
