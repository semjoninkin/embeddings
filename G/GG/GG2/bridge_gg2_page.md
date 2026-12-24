# [044] Bridge GG2: Topological Defect as a 2D Horizon and Holographic Entropy

**Status:** Hypothesis and autonomous skeleton script ready; calculation NOT run yet (awaiting explicit user green light).<br>**Format:** Clean Unicode math, no LaTeX.<br>**Skeleton script:** [k3_bridge_gg2_2d_horizon.py](./k3_bridge_gg2_2d_horizon.py) · [README.md](./README.md)<br>**Parent hypothesis:** [[044] Bridge GG: 3D Bulk Defect Geometry — Chiral Bobber, {7, 3, 3} Honeycomb and Non-Abelian Monodromy](../bridge_gg_page.md)<br>**Predecessor:** [[044] Bridge GG1: 3D Chiral Bobber in {7, 3, 3} Honeycomb — 2D Vortex Projection and Multi-Defect Non-Abelian Monodromy](../GG1/bridge_gg1_page.md)<br>**Next step (effective metric / Hawking bridge):** [[044] Bridge GG3: Effective Metric, Surface Gravity, and Hawking Radiation (KMS Temperature T_H) — Stub](../GG3/bridge_gg3_page.md)<br>**Black-hole analogues:** [[044] Bridge GG4: Topological Defect as a Microscopic Static Schwarzschild Black Hole — Stub](../GG4/bridge_gg4_page.md) · [[044] Bridge GG5: Rotating Topological Defect as a Microscopic Kerr Black Hole — Stub](../GG5/bridge_gg5_page.md)<br>**Defect lattice:** [[044] Bridge GG6: 3D Lattice of Interacting Chiral Bobbers in {7, 3, 3} Honeycomb — Non-Abelian Monodromy and Emergent KMS State](../GG6/bridge_gg6_page.md)<br>**Synthesis:** [[044] Bridge GG7: Synthesis — 3D Chiral Bobber in {7, 3, 3} Incorporating GG2–GG6 — Stub](../GG7/bridge_gg7_page.md)<br>**Russian Notion page:** [[044] Bridge GG2](https://app.notion.com/p/44090e851bce8114818ff3c6de7a8b53)<br>**Root:** [[043] Root for Bridges: Flat Bands and Fractional Hall States via KMS](https://app.notion.com/p/43e90e851bce81968e14f4faae634187)

---

## 1. Place in the GG1–GG7 Chain and Statement of Hypothesis GG2

- [Bridge GG1](../GG1/bridge_gg1_page.md) verified a single 3D chiral bobber: Bloch-point charge `Q_BP = −0.999910`, a skyrmion-number step `Q_sk(z): −1.000 → 0.000` across the Bloch point `z_BP`, and a 2D projection that collapses into an Abelian vortex `W = +1`.
- **Bridge GG2** takes the next step: instead of projecting the whole bobber along `z`, it looks at individual **horizontal 2D slices** and treats the Bloch point as the tip of a **two-dimensional horizon**.
- [Bridge GG3](../GG3/bridge_gg3_page.md) will then connect this horizon entropy to an effective metric, surface gravity `κ` and the Hawking / KMS temperature `T_H`; [GG4](../GG4/bridge_gg4_page.md) and [GG5](../GG5/bridge_gg5_page.md) develop the static and rotating black-hole analogues, [GG6](../GG6/bridge_gg6_page.md) the defect lattice, and [GG7](../GG7/bridge_gg7_page.md) the synthesis.

**Hypothesis GG2.** The surface `n_z(x, y, z) = 0` of the bobber is a closed surface of revolution that encloses the bobber core and ends at the Bloch point. Every slice `z < z_BP` cuts it in a ring — the **2D horizon contour** — of radius `R_H(z)`, which shrinks to zero at `z_BP`. A 2D-material slice (a square tight-binding lattice of electrons with exchange coupling to the texture `n` and Rashba spin–orbit coupling) placed at such a `z` should:

1. carry a **defect excess entanglement entropy** `ΔS_H` that is localised near the horizon ring;
2. show an **area law** for disks: in 2D the "area" of the boundary is the perimeter `2π R`, so `S_ent(R) ≈ α_L · 2π R + γ` (holographic boundary law) rather than a volume law `α_V · π R² + c`;
3. have a reduced state of the disk bounded by the horizon ring that is a **modular KMS state** `ρ_A = exp(−H_mod) / Z_A` at modular inverse temperature `β_mod = 1`, whose entanglement spectrum is related to the spectrum of the one-dimensional modes living on the horizon ring.

All of this is to be tested without fitted parameters.

### Honest caveat fixed before any run

In the verified GG1 parametrization the field is a skyrmion only for `z < z_BP` and is uniform `n = +ẑ` **at and above** `z_BP`. Therefore, on the lattice, the slice `z = z_BP` (Bloch-point regime) and every slice `z > z_BP` (trivial regime) are identical to the uniform control `n = (0, 0, +1)`, and `R_H(z_BP) = 0`: the horizon has collapsed to the Bloch point. The Bloch-point and trivial regimes therefore act as built-in null checks (their excess entropy must vanish), while the horizon-ring physics is tested on the skyrmion slices `z < z_BP` and through the `z`-profile as `z` approaches `z_BP` from below. This is stated in advance so that a null result at `z = z_BP` is not misread.

---

## 2. Mathematical Formulation

### 2.1 Block 1 — 3D chiral bobber and 2D horizon slicing

The GG1 bobber is reproduced verbatim (autonomously, with no import from GG1), in lattice units `a = 1` with bobber radius `6.0` (GG1 used `0.25` in Poincaré-ball units; only the ratio matters):

- for `z < z_BP`: `θ(ρ, z) = π · exp(−(ρ / s(z))²)`, `s(z) = R_b · clip((z_BP − z) / R_b, 0, 1)`, `n_z = cos θ`, in-plane azimuth `φ + π/2` (Bloch type, chirality `+1`);
- for `z ≥ z_BP`: `n = +ẑ`.

Diagnostics:

- Bloch-point charge `Q_BP` by the Berg–Lüscher solid-angle sum on a small sphere around `(0, 0, z_BP)`;
- layer skyrmion number `Q_sk(z)` by the same sum on each slice;
- 2D horizon contour `n_z(x, y; z) = 0`: `θ = π/2` gives `R_H(z) = s(z) · √(ln 2)`; it is also measured independently from the discrete slice by linear interpolation of the radial profile of `n_z`;
- 2D horizon perimeter `L_H(z) = 2π R_H(z)` (sum of contour segments);
- 3D horizon surface area `A_H = ∫ 2π R_H(z) √(1 + (dR_H/dz)²) dz` over `z < z_BP` (surface of revolution around the Bloch point).

### 2.2 Block 2 — 2D-material tight-binding model

On an `L × L` square lattice (`L = 20`, open boundaries, `2 × 400 = 800` spin-orbital states) at slice `z`:

`H_2D(z) = −t Σ_⟨i,j⟩ (c_i† c_j + h.c.) + J_H Σ_i c_i† (σ · n(r_i; z)) c_i + λ_SO Σ_⟨i,j⟩ c_i† (i σ · (d_ij × ẑ)) c_j`

with fixed canonical dimensionless parameters `t = 1.0`, `J_H = 2.0`, `λ_SO = 0.5`, half filling `μ = 0`. The Rashba term uses ordered nearest-neighbour pairs with `d_ij × ẑ = (d_y, −d_x, 0)`, which keeps `H_2D` Hermitian.

### 2.3 Peschel correlation matrix and entanglement entropy

- Exact ground-state one-particle correlation matrix `C = U_occ U_occ†`, with occupied states `E < μ`.
- For a disk subsystem `A(R)` of radius `R` centred on the defect core, the eigenvalues `ν_k` of the reduced matrix `C_A` give Peschel's free-fermion entanglement entropy `S_ent(R) = −Σ_k [ν_k ln ν_k + (1 − ν_k) ln(1 − ν_k)]`.
- Radii `R = 1.0, 1.5, …, 8.0`.
- Four regimes: (1) clean control, uniform ferromagnet `n = (0, 0, +1)`; (2) skyrmion slice `z = −6.0 < z_BP`; (3) Bloch-point slice `z = z_BP = 0`; (4) trivial slice `z = +6.0 > z_BP`.
- Defect excess horizon entropy `ΔS_H(R) = S_ent^(defect)(R) − S_ent^(uniform)(R)`, plus a `z`-profile `ΔS_H(z)` over 33 slices in `z ∈ [−8, 8]`, evaluated at each slice's own `R_H(z)` and at the fixed reference radius of the skyrmion slice.

### 2.4 Area law vs volume law

On the fixed window `2.0 ≤ R ≤ 7.0`, `S_ent(R)` is fitted by ordinary least squares against

- the boundary law `α_L · (2π R) + γ` (area law in 2D, holographic), and
- the volume law `α_V · (π R²) + c`.

The coefficient of determination `R²` and the RMS residual of both fits are reported; no model parameter is changed.

### 2.5 Block 3 — modular Hamiltonian and boundary KMS state

- For the disk `A` with `R ≈ R_H`, the reduced state is Gaussian, `ρ_A = exp(−H_mod) / Z_A`, i.e. a KMS state at modular inverse temperature `β_mod = 1`. Its entanglement (modular) spectrum is `ξ_k = ln((1 − ν_k) / ν_k)`.
- The 1D horizon ring is the set of sites with `|r − R_H| ≤ 1.5`. The projected ring Hamiltonian is `H_ring = P_ring H_2D P_ring`.
- Horizon-localised modes: mid-gap local density of states (states with `|E − μ| ≤ 0.5`) averaged on the ring compared with the rest of the slice, and with the uniform control.
- Thermal entropy of free fermions on the ring, `S_KMS(β) = −Σ_k [f_k ln f_k + (1 − f_k) ln(1 − f_k)]`, `f_k = 1 / (1 + exp(β (ε_k − μ)))`, for `β ∈ {0.25, 0.5, 1.0, 2.0, 4.0}`.
- Comparison at the natural scale (no rescaling): `S_ent(R_H)` against `S_KMS(β = 1)`, and the shape of the lowest `|ξ_k|` against the lowest `|ε_k − μ|` of the ring (Pearson correlation).

---

## 3. Zero-Fitting Clean Controls and Explicit PASS/FAIL Criteria

Fixed in advance: `seed = 20261224`, `L = 20`, `t = 1.0`, `J_H = 2.0`, `λ_SO = 0.5`, `μ = 0`, `R_b = 6.0`, `z_BP = 0`, slices `z = −6, 0, +6`, charge tolerance `0.05`, area-law margin `0.02`, excess significance factor `3`, spectrum-correlation threshold `0.9`. Nothing is tuned after a run.

**Clean controls**

- Uniform ferromagnet `n = (0, 0, +1)` with no defect: baseline `S_ent(R)`.
- Trivial slice `z > z_BP`: must reproduce the uniform control (`ΔS_H ≈ 0`); its maximal `|ΔS_H|` is the control drift.
- Bloch-point slice `z = z_BP`: tip of the horizon, expected null (see the caveat in section 1).
- Analytic vs measured `R_H(z)`: internal consistency of the horizon extraction.

**Block 1**

- PASS: `|Q_BP + 1| < 0.05`; `|Q_sk(z) + 1| < 0.05` for `z ≤ z_BP − 1`; `|Q_sk(z)| < 0.05` for `z > z_BP`; a horizon ring exists only below `z_BP`; `R_H(z)` grows monotonically as `z` decreases away from `z_BP`.
- PARTIAL: the charges pass but the horizon ring checks fail. FAIL: otherwise.

**Block 2**

- PASS: on the skyrmion slice the boundary-law fit is at least as good as the volume-law fit within the margin (`R²_area ≥ R²_volume − 0.02`); the maximal `|ΔS_H|` on the skyrmion slice exceeds `3 ×` the control drift of the trivial slice; half filling `N_occ = L²` holds in all regimes.
- PARTIAL: only one of the area-law and excess-entropy conditions holds (with half filling). FAIL: otherwise.

**Block 3**

- PASS: the mid-gap LDOS on the skyrmion slice is larger on the horizon ring than off it, and the correlation between the lowest modular levels `|ξ_k|` and ring levels `|ε_k|` is at least `0.9`.
- PARTIAL: exactly one of the two holds. FAIL: neither.

**Overall:** PASS if all three blocks pass; FAIL if all three fail; PARTIAL otherwise. Every outcome, including null results, is recorded as is.

---

## 4. Planned Outputs (written only on `--run`)

- `bridge_gg2_run.txt`: structured log with `Q_BP`, `Q_sk(z)`, `R_H(z)`, `L_H(z)`, `A_H`, `S_ent(R)` and `ΔS_H(R)` for the four regimes, both scaling fits, the `z`-profile of `ΔS_H`, modular and ring spectra, `S_KMS(β)`, and PASS / PARTIAL / FAIL verdicts per block and overall.
- `bridge_gg2_horizon_2d.png`: (1) skyrmion slice `n_z(x, y)` with the ring `n_z = 0`; (2) `S_ent(R)` vs perimeter `2π R` for all four regimes; (3) excess entropy `ΔS_H(R)`; (4) modular spectrum `|ξ_k|` vs horizon-ring spectrum `|ε_k|`.
- `bridge_gg2_rainbow.png`: (1) charge density `q(x, y)` on the slice just below `z_BP`; (2) mid-gap LDOS with the ring `n_z = 0`; (3) `z`-profile of `Q_sk(z)`, `R_H(z)`, `ΔS_H(z)`; (4) `S_KMS(β)` vs `S_ent(R_H)`.

Running the script without flags only prints the plan and the fixed parameters. The numerical blocks run only with `--run`, after an explicit green light from the user.

---

## 5. Status

Hypothesis and autonomous skeleton script ready; calculation NOT run yet (awaiting explicit user green light). Only `python3 -m py_compile` and a dry import were performed; no numerical block has been executed. GG1 and GG3–GG7 were not modified.
