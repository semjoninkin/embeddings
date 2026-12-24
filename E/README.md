# E/ — Bridge E: Majorana Zero Modes from Chern Edge States via Particle-Hole Symmetry

Notion:
- [\[044\] Bridge E (hub)](https://app.notion.com/p/43e90e851bce8130adbbd6bb69a52568)
- [\[044\] Bridge E1: Particle-Hole Symmetry on Hofstadter Cylinder](https://app.notion.com/p/43e90e851bce819aa781f19da27a8739)
- [\[044\] Bridge E2: Right-Edge Majorana Mode](https://app.notion.com/p/43e90e851bce81569e0dfd19f1e1ca1b)
- [\[044\] Bridge E3 (E1 + E2): Majorana Braiding](https://app.notion.com/p/43e90e851bce815fb871f4e119e20c17)

Results (zero free parameters):
- **E1** (Experiment 16): class D, Δ = 1, Φ = 1/4, μ = −1.85 — spectral ℤ₂ Pfaffian ν_1D(0) = ν_1D(π) = −1 (topological), zero modes E₀ ≈ 10⁻¹⁵; the Δ = 0 control is trivial (+1).
- **E2** (Experiment 17): the right Majorana mode γ_R = γ_R⁺ is isolated independently: ‖Ξψ_R − ψ_R‖ ~ 10⁻¹⁵, {g_R, g_R⁺} = 2.000000, leakage to the left edge → 0 as L_x grows.
- **E3** (Experiment 18): adiabatic exchange of Majorana modes: U_braid → [[0, −1], [1, 0]], U_braid² → −I (‖U² + I‖ = 1.1 × 10⁻⁸ at L_arm = 36); the unbraiding control gives +I.


The scripts were copied unchanged from the source files on disk (these are the same scripts that appear on the Notion pages). Output paths inside the scripts still point to `/workspace/galois_k3`; the logs and PNG files stored here are the results of runs already performed. No calculations were rerun during the transfer.

## Files (in this folder)
- `bridge_e_page.md` — Notion page text

## Subfolders

- [`E1/`](E1/) — Bridge E1: Particle-Hole Symmetry on Hofstadter Cylinder (+E1 Analysis).
- [`E2/`](E2/) — Bridge E2: Right-Edge Majorana Mode (+E2 Analysis).
- [`E3/`](E3/) — Bridge E3: Majorana Braiding (+E3 Analysis).

Structure: each numbered sub-bridge lies in its own subfolder; each subfolder is self-contained (the required helper modules are copied locally).
