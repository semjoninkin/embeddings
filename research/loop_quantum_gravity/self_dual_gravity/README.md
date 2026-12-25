# Self-Dual Gravity

This folder collects research notes on **self-dual gravity**, the gauge formulation of four-dimensional gravity in loop quantum gravity: **Ashtekar variables** (self-dual connections with values in the Lie algebra of SL(2, ℂ), with a densitized triad as the conjugate variable) and the **Plebański formalism** (gravity written as a gauge theory on SL(2) through self-dual 2-forms, a connection and a conformal factor). It sits inside [`../`](../README.md), Loop Quantum Gravity (LQG).

The original Notion pages remain archived in the private `semjoninkin/Notion` repository and were not modified.

## Files

| File | Source (private `Notion` archive) | Description |
| --- | --- | --- |
| [`ashtekar_variables_self_dual_connections.md`](./ashtekar_variables_self_dual_connections.md) | `[036]` Ashtekar Variables and Self-Dual Connections (`43c90e85`) | Ashtekar variables as the canonical variables of loop quantum gravity; Plebański as a classical theory of self-dual gravity on SL(2) and the elliptic Plebański complex of Krasnov and Shaw; working hypotheses on the mask on K3 as a choice of gauge section, on dark energy, KMS states and solitons as sections of one connection, and on Grothendieck gradual descent; the relation to AdS/CFT; K3 in string compactifications; the monodromy check on an elliptic K3; Galois representations and étale cohomology; twistor theory and Betti numbers; the Hofstadter butterfly as a visualization of the mask; the butterfly from Galois and twistors (orders 24 and 22); the Leech lattice bridge to the Harper spectrum, with the higher-resolution runs |
| [`plebanski_complex_self_dual_gravity.md`](./plebanski_complex_self_dual_gravity.md) | `[037]` Plebanski Complex and Self-Dual Gravity (`43e90e85`) | The Plebański formalism; holonomy SU(2) on K3 and the signature (3, 19); the connection to Ashtekar variables; the ladder of dimensions 26 → 24 → 22; open questions; the elliptic fibration numerical probe of connection sections; the working hypothesis on the Yang–Mills spectrum from connection sections; the chirality checks for su(2), su(3) and su(3) ⊕ su(2) ⊕ u(1) (non-chiral results); the working hypothesis on a different algebra for chirality |

No paragraph, list item, quotation, equation, table, or note of the source pages has been omitted or shortened.

## Figures

The figures attached to the source pages are kept in this folder and shown as inline images in the notes.

- From `[036]`: [`hofstadter_butterfly.png`](./hofstadter_butterfly.png), [`hofstadter_from_twistors.png`](./hofstadter_from_twistors.png), [`hofstadter_comparison.png`](./hofstadter_comparison.png), [`hofstadter_from_twistors_b22.png`](./hofstadter_from_twistors_b22.png), [`hofstadter_comparison_24_22.png`](./hofstadter_comparison_24_22.png), [`leech_harper_bridge.png`](./leech_harper_bridge.png), [`leech_harper_bridge_q60.png`](./leech_harper_bridge_q60.png), [`leech_harper_bridge_q60_vertical.png`](./leech_harper_bridge_q60_vertical.png) (the version attached in Notion, saved with a reduced colour palette).
- From `[037]`: [`plebanski_connection_section_k3.png`](./plebanski_connection_section_k3.png), [`plebanski_connection_section_k3_eps.png`](./plebanski_connection_section_k3_eps.png), [`plebanski_chiral_check.png`](./plebanski_chiral_check.png), [`plebanski_chiral_check_su3.png`](./plebanski_chiral_check_su3.png), [`plebanski_chiral_check_su3_su2_u1.png`](./plebanski_chiral_check_su3_su2_u1.png).

## Scripts and tables

- [`k3_mask_check.py`](./k3_mask_check.py) and [`sage_k3_mask_check.sage`](./sage_k3_mask_check.sage) — the Python and SageMath monodromy checks on the elliptic K3 described in `[036]`; the SageMath file is attached on [\[035\] Flag Configurations](../../gradual_descent/flag_configurations.md).
- [`hofstadter_butterfly.py`](./hofstadter_butterfly.py) — the Hofstadter butterfly from the Harper operator (`[036]`).
- [`hofstadter_from_twistors_order24.py`](./hofstadter_from_twistors_order24.py) — the model from 24th roots of unity (`[036]`; attached as `hofstadter_from_twistors.py`). An identical copy is kept as [`hofstadter_from_twistors.py`](./hofstadter_from_twistors.py), the name used in the note.
- [`hofstadter_from_twistors_b22.py`](./hofstadter_from_twistors_b22.py) — the rerun with 22nd roots of unity (`[036]`).
- [`leech_harper_bridge.py`](./leech_harper_bridge.py) — the Leech lattice bridge, q up to 30 (`[036]`).
- [`leech_harper_bridge_q60.py`](./leech_harper_bridge_q60.py) — the higher-resolution run, q up to 60 (`[036]`).
- [`leech_harper_bridge_q60_vertical.py`](./leech_harper_bridge_q60_vertical.py) — the run with higher vertical resolution, q up to 60 and 96 values of k (`[036]`).
- [`plebanski_connection_section_k3.py`](./plebanski_connection_section_k3.py) — the model calculation of connection sections on the elliptic K3 (`[037]`).
- [`plebanski_chiral_check.py`](./plebanski_chiral_check.py) and [`plebanski_chiral_check_table.txt`](./plebanski_chiral_check_table.txt) — the chirality check for su(2) and its full console table (`[037]`).
- [`plebanski_chiral_check_su3.py`](./plebanski_chiral_check_su3.py) and [`plebanski_chiral_check_su3_table.txt`](./plebanski_chiral_check_su3_table.txt) — the chirality check for su(3) and its full console table (`[037]`).
- [`plebanski_chiral_check_su3_su2_u1.py`](./plebanski_chiral_check_su3_su2_u1.py) and [`plebanski_chiral_check_su3_su2_u1_table.txt`](./plebanski_chiral_check_su3_su2_u1_table.txt) — the chirality check for su(3) ⊕ su(2) ⊕ u(1) and its full console table (`[037]`).

The scripts and tables were attached in Notion with Russian comments, printed strings and plot labels; these were translated into English without altering the mathematics or the numerical values. Each attached script is identical to the full version kept on the workspace, so none of them was a truncated excerpt. The scripts are kept for reference and are linked from the notes instead of being duplicated there. The numerical results recorded in the notes are kept in the notes as reported.

## Related sections

- [`../../low_dimensional_topology/percolation_and_transitivity.md`](../../low_dimensional_topology/percolation_and_transitivity.md) — percolation and transitivity of monodromy (semantic spin foam).
- [`../../minimal_surfaces/k3/k3_surface.md`](../../minimal_surfaces/k3/k3_surface.md) — K3 Surface (`[030]`).
- [`../../minimal_surfaces/k3/k3_surface_analysis.md`](../../minimal_surfaces/k3/k3_surface_analysis.md) — K3 Surface Analysis (`[032]`), which cross-links to `[036]` and `[037]`.
- [`../../minimal_surfaces/k3/frobenius_traces_lefschetz_k3.md`](../../minimal_surfaces/k3/frobenius_traces_lefschetz_k3.md) — Frobenius traces and the Lefschetz formula on K3 (`[038]`), which cross-links to `[036]`.
- [`../../kms_states/shimura_braid_groups_kms_states.md`](../../kms_states/shimura_braid_groups_kms_states.md) — Shimura varieties, braid groups and KMS states (`[039]`), which cross-links to `[036]`.
- [`../../group_theory/galois_representations/monstrous_moonshine_galois_representations.md`](../../group_theory/galois_representations/monstrous_moonshine_galois_representations.md) — Monstrous Moonshine to Galois representations (`[040]`), which cross-links to `[036]`.
- [`../../kms_states/landau_levels/hofstadter_wannier_landau_levels.md`](../../kms_states/landau_levels/hofstadter_wannier_landau_levels.md) — Hofstadter, Wannier and Landau levels, a related page of `[036]`.
