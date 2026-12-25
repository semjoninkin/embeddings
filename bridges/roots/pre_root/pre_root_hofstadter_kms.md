# Hofstadter Butterfly, Chern Flat Bands, and KMS Comparison

**Status: completed clean test (standard Harper–Hofstadter tight-binding model `t_x = t_y = 1`, zero free parameters).**

## 1. Diagram: Exact Hofstadter Butterfly and KMS Specific Heat

![Exact Hofstadter Butterfly and KMS Specific Heat](./hofstadter_butterfly_k3.png)

*Left:* Exact Harper–Hofstadter butterfly spectrum (E vs. magnetic flux per plaquette θ = p/q, q ≤ 36, t_x = t_y = 1) with vertical markers at the K3-motivated rational fluxes θ = 1/24 (24 singular I₁ fibers), θ = 1/8 (ℤ/8ℤ automorphism), and θ = 1/4 (|v²| = 4).

*Right:* KMS specific heat C_V(β) = β² Var_β(H) showing the smooth Schottky peak across the Chern gap near β ≈ 1.0.

---

## 2. Exact Band Spectrum, Flatness Ratios, and Chern Numbers

Computed with zero parameter fitting using the Fukui–Hatsugai–Suzuki (FHS) discrete Berry curvature on the periodic magnetic Brillouin zone [0, 2π) × [0, 2π):

| Flux θ | K3 structural origin | Lowest band W₀ | First gap Δ₀ | Flatness Δ₀ / W₀ | Chern numbers C_n (middle Dirac pair grouped) | ∑ C_n |
| --- | --- | --- | --- | --- | --- | --- |
| 1/4 | \|v²\| = 4 (Exp. 4) | `0.21530` | `1.53073` | `7.11` | | |
| 1/8 | ℤ/8ℤ (Exp. 1) | `0.00167` | `1.26496` | `758.87` | `[-1, -1, -1, (+6), -1, -1, -1]` | `0.000000` |
| 1/24 | 24 I₁ fibers (Exp. 2) | `4.34 × 10⁻¹²` | `0.49003` | `1.13 × 10¹¹` | `C₀ = C₁ = C₂ = -1` (ultra-flat Landau limit) | `0.000000` |

### Detailed Band Edges at θ = 1/8

| Band n | E_min | E_max | Width W_n | Gap above Δ_n | Chern C_n |
| --- | --- | --- | --- | --- | --- |
| 0 | `-3.29066` | `-3.28899` | `0.00167` | `1.26496` | `-1` |
| 1 | `-2.02403` | `-2.00000` | `0.02403` | `0.91761` | `-1` |
| 2 | `-1.08239` | `-0.94204` | `0.14035` | `0.49664` | `-1` |
| 3, 4 (Dirac pair) | `-0.44540` | `+0.44540` | `0.89080` | `0.49664` | `+6` (combined) |
| 5 | `+0.94204` | `+1.08239` | `0.14035` | `0.91761` | `-1` |
| 6 | `+2.00000` | `+2.02403` | `0.02403` | `1.26496` | `-1` |
| 7 | `+3.28899` | `+3.29066` | `0.00167` | — | `-1` |

---

## 3. Honest KMS Comparison: Bounded Lattice vs. Arithmetic K3 Hasse–Weil Zeta

- **What matches cleanly without fitting:** The exact Hofstadter butterfly appears directly from the parameter-free magnetic Bloch Hamiltonian, and the lowest bands at θ = 1/8 (Δ₀ / W₀ ≈ 759) and θ = 1/24 (Δ₀ / W₀ ≈ 1.13 × 10¹¹) are genuine ultra-flat topological Chern bands with exact integer Chern number C₀ = −1.
- **Where the two KMS systems genuinely differ:** Because the lattice Harper–Hofstadter Hamiltonian is **bounded** (E ∈ [−4, 4]), its KMS partition function Z(β) = Tr(e^(−β H)) is **entire** for all finite β ∈ ℝ — it has **no finite-β pole**, only a smooth Schottky specific-heat peak near β ≈ 1.0 (C_V = 0.774 at 1/4, 1.118 at 1/8, 1.289 at 1/24) followed by smooth freezing into the lowest flat Chern band as β → ∞. In contrast, the arithmetic K3 Hasse–Weil zeta Z(K3, β) (Experiment 3) has an **unbounded** logarithmic prime spectrum {log p}, which is what produces genuine finite-β phase-transition poles at β_c = 1, 2, 3.

---

## 4. Complete Script Source Code (`k3_hofstadter_flatbands_kms.py`)

[k3_hofstadter_flatbands_kms.py](./k3_hofstadter_flatbands_kms.py)

---

## 5. Related Pages

- [Root for Bridges: Flat Bands and Fractional Hall States via KMS](../../root_for_bridges/root_for_bridges.md)
- [\[040\] Monstrous Moonshine to Galois Representations](../../../research/group_theory/galois_representations/monstrous_moonshine_galois_representations.md)
- [\[039\] Shimura Varieties, Braid Groups, and KMS States — Working Hypothesis](../../../research/kms_states/shimura_braid_groups_kms_states.md)
- [\[038\] Frobenius Traces and Lefschetz Formula on K3](../../../research/minimal_surfaces/k3/frobenius_traces_lefschetz_k3.md)
- [\[036\] Ashtekar Variables and Self-Dual Connections](../../../research/loop_quantum_gravity/self_dual_gravity/ashtekar_variables_self_dual_connections.md)
- [\[032\] K3 Surface Analysis](../../../research/minimal_surfaces/k3/k3_surface_analysis.md)
