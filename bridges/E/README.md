# E/ — Bridge E: Majorana Zero Modes from Chern Edge States via Particle-Hole Symmetry

Bridge pages:
- [Bridge E (hub)](bridge_e_page.md)
- [Bridge E1: Particle-Hole Symmetry on Hofstadter Cylinder](E1/bridge_e1_page.md)
- [Bridge E2: Right-Edge Majorana Mode](E2/bridge_e2_page.md)
- [Bridge E3 (E1 + E2): Majorana Braiding](E3/bridge_e3_page.md)

Results (zero free parameters):
- **E1** (Experiment 16): class D, Δ = 1, Φ = 1/4, μ = −1.85 — spectral ℤ₂ Pfaffian ν_1D(0) = ν_1D(π) = −1 (topological), zero modes E₀ ≈ 10⁻¹⁵; the Δ = 0 control is trivial (+1).
- **E2** (Experiment 17): the right Majorana mode γ_R = γ_R⁺ is isolated independently: ‖Ξψ_R − ψ_R‖ ~ 10⁻¹⁵, {g_R, g_R⁺} = 2.000000, leakage to the left edge → 0 as L_x grows.
- **E3** (Experiment 18): adiabatic exchange of Majorana modes: U_braid → [[0, −1], [1, 0]], U_braid² → −I (‖U² + I‖ = 1.1 × 10⁻⁸ at L_arm = 36); the unbraiding control gives +I.


The scripts were copied unchanged from the source files on disk (these are the same scripts that appear on the corresponding bridge pages). Output paths inside the scripts are resolved relative to the folder of the script itself, so logs and figures are written next to the script; the logs and PNG files stored here are the results of runs already performed. No calculations were rerun during the transfer.

## Files (in this folder)
- `bridge_e_page.md` — page text

## Subfolders

- [`E1/`](E1/) — Bridge E1: Particle-Hole Symmetry on Hofstadter Cylinder (+E1 Analysis).
- [`E2/`](E2/) — Bridge E2: Right-Edge Majorana Mode (+E2 Analysis).
- [`E3/`](E3/) — Bridge E3: Majorana Braiding (+E3 Analysis).

Structure: each numbered sub-bridge lies in its own subfolder; each subfolder is self-contained (the required helper modules are copied locally).
