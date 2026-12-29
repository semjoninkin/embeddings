# Self-Dual Gravity

This folder collects research notes on **self-dual gravity**, the gauge formulation of four-dimensional gravity in loop quantum gravity: **Ashtekar variables** (self-dual connections with values in the Lie algebra of SL(2, ℂ), with a densitized triad as the conjugate variable) and the **Plebański formalism** (gravity written as a gauge theory on SL(2) through self-dual 2-forms, a connection and a conformal factor). It sits inside [`../`](../README.md), Loop Quantum Gravity (LQG).

## Files

| File | Source | Description |
| --- | --- | --- |
| [`ashtekar_variables_self_dual_connections.md`](./ashtekar_variables_self_dual_connections.md) | Ashtekar Variables and Self-Dual Connections | Ashtekar variables as the canonical variables of loop quantum gravity; Plebański as a classical theory of self-dual gravity on SL(2) and the elliptic Plebański complex of Krasnov and Shaw; working hypotheses on the mask on K3 as a choice of gauge section, on dark energy, KMS states and solitons as sections of one connection, and on Grothendieck gradual descent; the relation to AdS/CFT; K3 in string compactifications; the monodromy check on an elliptic K3; Galois representations and étale cohomology; twistor theory and Betti numbers; the Hofstadter butterfly as a visualization of the mask; the butterfly from Galois and twistors (orders 24 and 22); the Leech lattice bridge to the Harper spectrum, with the higher-resolution runs |
| [`plebanski_complex_self_dual_gravity.md`](./plebanski_complex_self_dual_gravity.md) | Plebanski Complex and Self-Dual Gravity | The Plebański formalism; holonomy SU(2) on K3 and the signature (3, 19); the connection to Ashtekar variables; the ladder of dimensions 26 → 24 → 22; open questions; the elliptic fibration numerical probe of connection sections; the working hypothesis on the Yang–Mills spectrum from connection sections; the chirality checks for su(2), su(3) and su(3) ⊕ su(2) ⊕ u(1) (non-chiral results); the working hypothesis on a different algebra for chirality |

No paragraph, list item, quotation, equation, table, or note of the source pages has been omitted or shortened.

## Figures

The figures attached to the source pages are kept in this folder and shown as inline images in the notes.

- From [Ashtekar Variables and Self-Dual Connections](./ashtekar_variables_self_dual_connections.md): [`hofstadter_butterfly.png`](./hofstadter_butterfly.png), [`hofstadter_from_twistors.png`](./hofstadter_from_twistors.png), [`hofstadter_comparison.png`](./hofstadter_comparison.png), [`hofstadter_from_twistors_b22.png`](./hofstadter_from_twistors_b22.png), [`hofstadter_comparison_24_22.png`](./hofstadter_comparison_24_22.png), [`leech_harper_bridge.png`](./leech_harper_bridge.png), [`leech_harper_bridge_q60.png`](./leech_harper_bridge_q60.png), [`leech_harper_bridge_q60_vertical.png`](./leech_harper_bridge_q60_vertical.png) (the attached version, saved with a reduced colour palette).
- From [Plebanski Complex and Self-Dual Gravity](./plebanski_complex_self_dual_gravity.md): [`plebanski_connection_section_k3.png`](./plebanski_connection_section_k3.png), [`plebanski_connection_section_k3_eps.png`](./plebanski_connection_section_k3_eps.png), [`plebanski_chiral_check.png`](./plebanski_chiral_check.png), [`plebanski_chiral_check_su3.png`](./plebanski_chiral_check_su3.png), [`plebanski_chiral_check_su3_su2_u1.png`](./plebanski_chiral_check_su3_su2_u1.png).

## Scripts and tables

- [`k3_mask_check.py`](./k3_mask_check.py) and [`sage_k3_mask_check.sage`](./sage_k3_mask_check.sage) — the Python and SageMath monodromy checks on the elliptic K3 described in [Ashtekar Variables and Self-Dual Connections](./ashtekar_variables_self_dual_connections.md); the SageMath file is attached on [Flag Configurations](./gradual_descent_flag_configurations.md).
- [`hofstadter_butterfly.py`](./hofstadter_butterfly.py) — the Hofstadter butterfly from the Harper operator.
- [`hofstadter_from_twistors_order24.py`](./hofstadter_from_twistors_order24.py) — the model from 24th roots of unity (attached as `hofstadter_from_twistors.py`).
- [`hofstadter_from_twistors_b22.py`](./hofstadter_from_twistors_b22.py) — the rerun with 22nd roots of unity.
- [`leech_harper_bridge.py`](./leech_harper_bridge.py) — the Leech lattice bridge, q up to 30.
- [`leech_harper_bridge_q60.py`](./leech_harper_bridge_q60.py) — the higher-resolution run, q up to 60.
- [`leech_harper_bridge_q60_vertical.py`](./leech_harper_bridge_q60_vertical.py) — the run with higher vertical resolution, q up to 60 and 96 values of k.
- [`plebanski_connection_section_k3.py`](./plebanski_connection_section_k3.py) — the model calculation of connection sections on the elliptic K3.
- [`plebanski_chiral_check.py`](./plebanski_chiral_check.py) and [`plebanski_chiral_check_table.txt`](./plebanski_chiral_check_table.txt) — the chirality check for su(2) and its full console table.
- [`plebanski_chiral_check_su3.py`](./plebanski_chiral_check_su3.py) and [`plebanski_chiral_check_su3_table.txt`](./plebanski_chiral_check_su3_table.txt) — the chirality check for su(3) and its full console table.
- [`plebanski_chiral_check_su3_su2_u1.py`](./plebanski_chiral_check_su3_su2_u1.py) and [`plebanski_chiral_check_su3_su2_u1_table.txt`](./plebanski_chiral_check_su3_su2_u1_table.txt) — the chirality check for su(3) ⊕ su(2) ⊕ u(1) and its full console table.

Each attached script is identical to the full version kept on the workspace, so none of them was a truncated excerpt. The scripts are kept for reference and are linked from the notes instead of being duplicated there. The numerical results recorded in the notes are kept in the notes as reported.

## Related sections

- [`../../low_dimensional_topology/percolation_and_transitivity.md`](../../low_dimensional_topology/percolation_and_transitivity.md) — percolation and transitivity of monodromy (semantic spin foam).
- [`../../minimal_surfaces/k3/k3_surface.md`](../../minimal_surfaces/k3/k3_surface.md) — K3 Surface.
- [`../../minimal_surfaces/k3/k3_surface_analysis.md`](../../minimal_surfaces/k3/k3_surface_analysis.md) — K3 Surface Analysis, which cross-links to [Ashtekar Variables and Self-Dual Connections](./ashtekar_variables_self_dual_connections.md) and [Plebanski Complex and Self-Dual Gravity](./plebanski_complex_self_dual_gravity.md).
- [`../../minimal_surfaces/k3/frobenius_traces_lefschetz_k3.md`](../../minimal_surfaces/k3/frobenius_traces_lefschetz_k3.md) — Frobenius traces and the Lefschetz formula on K3, which cross-links to [Ashtekar Variables and Self-Dual Connections](./ashtekar_variables_self_dual_connections.md).
- [`../../kms_states/shimura_braid_groups_kms_states.md`](../../kms_states/shimura_braid_groups_kms_states.md) — Shimura varieties, braid groups and KMS states, which cross-links to [Ashtekar Variables and Self-Dual Connections](./ashtekar_variables_self_dual_connections.md).
- [`../../group_theory/galois_representations/monstrous_moonshine_galois_representations.md`](../../group_theory/galois_representations/monstrous_moonshine_galois_representations.md) — Monstrous Moonshine to Galois representations, which cross-links to [Ashtekar Variables and Self-Dual Connections](./ashtekar_variables_self_dual_connections.md).
- [`../../kms_states/landau_levels/hofstadter_wannier_landau_levels.md`](../../kms_states/landau_levels/hofstadter_wannier_landau_levels.md) — Hofstadter, Wannier and Landau levels, a related page of [Ashtekar Variables and Self-Dual Connections](./ashtekar_variables_self_dual_connections.md).
