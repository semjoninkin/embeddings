# Skyrmionic String Theory

*Skyrmionic strings: elbow, windings and skyrmions.*

> **Note:** the **elbow** corresponds to what Zhao calls a *chiral bobber*.

This folder (formerly named elbow) collects the research notes on the **elbow**, windings and skyrmions, and skyrmionic strings, from the Notion folder `[002] research`, translated into technical English. The term **elbow** is kept untranslated inside the files.

The original Russian Notion pages remain archived in the private `semjoninkin/Notion` repository and were not modified.

## The two elbow pages

This folder collects two Notion pages from `[002] research`:

- `elbow` (52,502 bytes, 167 lines)
- `Elbow — winding and viewpoint` (49,055 bytes, 156 lines)

### How the two pages are related

The pages almost coincide: the shared text is identical word for word, and only three places differ.

| What | Page `elbow` | Page `Elbow — winding and viewpoint` |
| --- | --- | --- |
| Line 1, title | `# elbow` | `# Elbow — winding and viewpoint` |
| Before `## Quasiholes and the Moore–Read Pfaffian` | two blank lines (lines 124–125) | no blank lines |
| End of the page | two more sections: `## Ripples` and `## Schlieren optics and ripples` (lines 159–167) | the page ends with the section `## Distortion sheath` |

All other lines (2–123 and 126–158 in the numbering of `elbow`) match character for character. There are no sections that appear only in `Elbow — winding and viewpoint`. There are also no textual discrepancies within the shared sections.

The thematic files `01`–`08` are therefore consecutive pieces of the page `elbow` (the more complete of the two), translated into technical English. In the original Russian, concatenating them in the order `01` → `08` reproduced the page `elbow` byte for byte. The page `Elbow — winding and viewpoint` was reconstructed from the same pieces: take its title, drop the two blank lines before `## Quasiholes and the Moore–Read Pfaffian`, and leave out `08_ripples_schlieren.md`.

## Files

### Thematic files of the two elbow pages

Line numbers refer to the original Russian page `elbow`; for `Elbow — winding and viewpoint` the numbers coincide up to line 123 and are shifted by 2 after that.

| File | Lines in `elbow` | Sections | Source |
| --- | --- | --- | --- |
| [01_core_idea_and_context.md](01_core_idea_and_context.md) | 1–12 | `# elbow`, `## Core idea`, `## Context (for myself)` and the expanded statement of the core idea | both pages (only the title on line 1 differs) |
| [02_critique_and_literature.md](02_critique_and_literature.md) | 13–37 | `## Critique`: what is correct, what is not established, the main numerical error, real works, the rigorous version of the note | both pages |
| [03_horn_sphere.md](03_horn_sphere.md) | 38–55 | `## Horn sphere`, `## Horn sphere (mathematical object)` | both pages |
| [04_mobius_covering_minimal_surfaces.md](04_mobius_covering_minimal_surfaces.md) | 56–72 | `## Möbius and folds`, `## Orienting covering`, `## Minimal surfaces and holomorphic functions` | both pages |
| [05_worldsheet_strings_monodromy.md](05_worldsheet_strings_monodromy.md) | 73–89 | `## Worldsheet and Feynman diagrams`, `## String theory`, `## Monodromy` | both pages |
| [06_majorana_knot_quasiholes.md](06_majorana_knot_quasiholes.md) | 90–135 | `## Majorana particles`, `## Majorana knot`, `## Quasiholes and the Moore–Read Pfaffian`, `## Phase and amplitude at the elbow point` | both pages (in `elbow` there are two extra blank lines before `## Quasiholes…`); these sections have been moved to [`../majorana_particles/majorana_knot_quasiholes.md`](../majorana_particles/majorana_knot_quasiholes.md), and the file keeps a cross-link there |
| [07_chiral_bobber_bloch_point_sheath.md](07_chiral_bobber_bloch_point_sheath.md) | 136–158 | `## Chiral bobber`, `## Chiral bobber as a geometric prototype of the elbow`, `## Bloch point`, `## Distortion sheath` | both pages |
| [08_ripples_schlieren.md](08_ripples_schlieren.md) | 159–167 | `## Ripples`, `## Schlieren optics and ripples` | only `elbow` |

### Skyrmions and windings

| File | Source (private `Notion` archive, `[002] research`) | Description |
| --- | --- | --- |
| [skyrmions_grammar_of_handles.md](skyrmions_grammar_of_handles.md) | Skyrmions as a physical realization of the grammar of handles (`40890e85`), moved here from [`../perfectoid_spaces/casson_handles/`](../perfectoid_spaces/casson_handles/README.md) | The skyrmion as a topological defect; Zhao’s bobber as a skyrmion on a lattice; fractional angle; open question |
| [skyrmions_and_fractional_angles.md](skyrmions_and_fractional_angles.md) | Skyrmions and fractional angles (`40890e85`) | Bobbers (Zhao’s work): the phase of the helix on the bobber surface controls repulsion, a local minimum or bonding with the string; a testable prediction (a 180° phase shift); fractional angle; open question |
| [winding_chain.md](winding_chain.md) | Winding chain (`40890e85`) | One and the same winding seen in different materials: the fractional quantum Hall effect, skyrmions (Zhao bobbers, hopfions), the Kitaev code, and the grammar of words |

The text inside the files is a complete translation: no paragraph, list item, link, quotation, equation, or note has been omitted or shortened.

The notes on the sheath and on helicity and twisted Seifert surfaces have been moved to [`../minimal_surfaces/`](../minimal_surfaces/README.md).

## Subsections

- [`chiral_bobber/`](./chiral_bobber/README.md) — chiral bobber (the physical counterpart of the **elbow**): holds [`chiral_bobber/chiral_bobber_zhao_2026.md`](./chiral_bobber/chiral_bobber_zhao_2026.md), a detailed analysis of Zhao–Yan–Dong (`arXiv:2607.04266`) on phase-factor-controlled ($\phi_0$) bobber–string interaction, bonding, hysteresis, and scope caveats.
- [`brane_structure/`](./brane_structure/README.md) — brane structure: how branes combine with one another. Currently holds [`brane_structure/d4_ns5_brane_configuration.md`](./brane_structure/d4_ns5_brane_configuration.md), the unverified hypothesis on the configuration of D4–NS5 branes in Type IIA string theory (minimal surfaces stretched between the branes, holonomy, Kan extensions and knot concordance, the testable step with the Jones polynomial of the figure-eight knot, Eskin–Okounkov and the pillowcase).

## Connection to Casson handles

- [`../perfectoid_spaces/casson_handles/handle_and_angle.md`](../perfectoid_spaces/casson_handles/handle_and_angle.md) — the handle and angle, including *Virtual crossing as a defect trace*; its context mentions the geometry of winding and the elbow.
- [`../perfectoid_spaces/casson_handles/theta_function_and_grammar_of_handles.md`](../perfectoid_spaces/casson_handles/theta_function_and_grammar_of_handles.md) — the theta function and the grammar of handles, the grammar that [`skyrmions_grammar_of_handles.md`](skyrmions_grammar_of_handles.md) realizes physically through skyrmions.
- [`../perfectoid_spaces/casson_handles/symbolic_dynamics_of_handles.md`](../perfectoid_spaces/casson_handles/symbolic_dynamics_of_handles.md) — symbolic dynamics as the grammar of the elbow.
- See [`../perfectoid_spaces/casson_handles/`](../perfectoid_spaces/casson_handles/README.md).

## Related sections

- [`../semantic_spin_foam/`](../semantic_spin_foam/README.md) — semantic spin foam, percolation and transitivity of monodromy; [`05_worldsheet_strings_monodromy.md`](05_worldsheet_strings_monodromy.md) describes the worldsheet as referring to counters and holes, semantic foam in analogy with spin foam in LQG.

- [`../majorana_particles/`](../majorana_particles/README.md) — Majorana particles and anyons; the sections “Majorana particles”, “Majorana knot”, “Quasiholes and the Moore–Read Pfaffian” and “Phase and amplitude at the elbow point” of [`06_majorana_knot_quasiholes.md`](06_majorana_knot_quasiholes.md) have been moved to [`../majorana_particles/majorana_knot_quasiholes.md`](../majorana_particles/majorana_knot_quasiholes.md). Passing mentions of Majorana, the Majorana sign, anyons and the Kitaev code in [`01_core_idea_and_context.md`](01_core_idea_and_context.md), [`02_critique_and_literature.md`](02_critique_and_literature.md), [`03_horn_sphere.md`](03_horn_sphere.md), [`07_chiral_bobber_bloch_point_sheath.md`](07_chiral_bobber_bloch_point_sheath.md), [`winding_chain.md`](winding_chain.md) and [`skyrmions_grammar_of_handles.md`](skyrmions_grammar_of_handles.md) are kept intact, with cross-links there.

## Names

Both elbow pages were checked. There are no personal or non-academic names. Only the surnames of authors of scientific works appear (for example, Nayak, Simon, Stern, Freedman, Das Sarma; Zhao–Yan–Dong; Eskin–Okounkov), plus one mention of a time zone: “15:26 Tallinn time (UTC+3)” in the section `## Chiral bobber`. Everything is kept as in the original.
