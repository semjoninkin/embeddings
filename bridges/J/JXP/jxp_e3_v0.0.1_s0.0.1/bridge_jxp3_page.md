# [044] Bridge jxp_e3 (v0.0.1, s0.0.1): Kummer Orbifold T⁴/ℤ₂ → K3 Elliptic Genus → 5D Black-Hole Entropy (Γ₀(2) Pillowcase-Product Link) — Experiment Specification

**Status:** Stub / Not yet run (zero fitting parameters; no series expansion or numerical calculation has been executed).<br>**Format:** clean Unicode, no LaTeX.<br>**Related pages:** [[044] Bridge JXP: From Magic-Angle Graphene to Pillowcase (T²/ℤ₂) and Kummer (T⁴/ℤ₂) Orbifolds — Hypothesis](../bridge_jxp_page.md) · [[044] Bridge jxp_e1 (v0.0.1, s0.0.1, stub)](../jxp_e1_r1_v0.0.1_s0.0.1/bridge_jxp1_page.md) · [[044] Bridge jxp_e2 (v0.0.1, s0.0.1, stub)](../jxp_e2_v0.0.1_s0.0.1/bridge_jxp2_page.md) · [K3 Surface (Kummer limit, Yau–Zaslow, elliptic genus)](../../../../research/minimal_surfaces/k3/k3_surface.md) · [Pillowcases and Quasi-Modular Forms](../../../../research/number_theory/quasi_modular_forms/pillowcases_and_quasi_modular_forms.md) · [Eskin–Okounkov Quasi-Modular Counts](../../../../research/number_theory/quasi_modular_forms/eskin_okounkov_quasi_modular_counts.md)

---

## 1. Purpose

`Bridge jxp_e3 (v0.0.1, s0.0.1)` is the further horizon of the `Bridge JXP` ladder. In the Kummer orbifold limit `T⁴/ℤ₂`, the `K3` elliptic genus and the microscopic entropy of 5D black holes are expected to decompose into an untwisted `T⁴` sector plus 16 twisted sectors, one per Kummer node. The test checks this decomposition exactly and examines its link to the product of two pillowcases and to the Eskin–Okounkov `Γ₀(2)` quasi-modular forms. It is a mathematical check on modular and Jacobi forms; it uses no graphene parameters.

## 2. Fixed target objects (no free parameters)

- `χ(K3) = 24`.
- Yau–Zaslow series: `∑_(g ≥ 0) n_g q^(g−1) = 1 / η(τ)²⁴ = 1 / Δ(τ)`.
- `K3` elliptic genus, a weak Jacobi form of weight 0 and index 1: `φ_(0,1)(τ, z) = 8 · ∑_(i = 2,3,4) (θ_i(τ, z) / θ_i(τ, 0))²`, with `φ_(0,1)(τ, 0) = 24`.
- Strominger–Vafa / DMVV generating function `1 / Φ₁₀` (preparation only).

## 3. Planned decomposition and checks

1. **Euler-characteristic bookkeeping** of the resolved Kummer surface: removing the 16 fixed points from `T⁴` and dividing by `ℤ₂` gives `−8`; each of the 16 nodes is replaced by an exceptional `S²` with `χ(S²) = 2`, giving `32`; hence `24 = 32 − 8`.
2. **Orbifold sector decomposition:** write `φ_(0,1)(τ, z)` as the untwisted `T⁴` sector plus 16 twisted sectors (one per Kummer node), and compare the coefficients with the known `K3` elliptic genus, order by order, up to a truncation order declared before the run.
3. **Yau–Zaslow series:** check that the same sector bookkeeping is compatible with `1 / η(τ)²⁴`.
4. **Pillowcase product:** distinguish `T⁴/ℤ₂` (diagonal involution, the Kummer orbifold, 16 nodes of type `ℂ²/ℤ₂`) from `T⁴/(ℤ₂ × ℤ₂) = (T²/ℤ₂) × (T²/ℤ₂)` (product of two pillowcases, `4 × 4 = 16` conical points, but a different quotient). The link is a comparison, not an identification.
5. **`Γ₀(2)` check:** test whether the Eskin–Okounkov `Γ₀(2)` quasi-modular forms appear as pillowcase factors compatible with the Kummer sector structure.
6. **Preparation for black holes:** record the relation of the `K3` elliptic genus to the DMVV product `1 / Φ₁₀`, without evaluating a black-hole entropy.

## 4. Pass / fail criteria (declared in advance)

- **PASS:** the sector decomposition reproduces `χ(K3) = 24` and every compared coefficient of `φ_(0,1)(τ, z)` exactly, and the `Γ₀(2)` comparison holds as an exact identity.
- **FAIL:** any coefficient mismatch, or the `Γ₀(2)` comparison fails.
- **INCONCLUSIVE:** the sector decomposition or the `Γ₀(2)` correspondence cannot be defined unambiguously without an extra choice.

## 5. Files

- [`k3_bridge_jxp3_k3_elliptic_genus.py`](./k3_bridge_jxp3_k3_elliptic_genus.py) — stub script. Default / `--dry-check` prints the planned q-series, the orbifold sector decomposition and the `Γ₀(2)` checks and exits 0; `--run` is a locked stub (`NotImplementedError`) awaiting an explicit user green light.
