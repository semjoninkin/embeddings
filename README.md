# embeddings

Embeddings is the laboratory of the **Bridges** series ([Root for Bridges: Flat Bands and Fractional Hall States via KMS](./bootstrap/seed/seed.md)): bridges from the arithmetic of the K3 surface (Borcherds products, the V_odd motive, KMS states) to Hofstadter flat bands, the fractional quantum Hall effect, Majorana modes, and twisted bilayer graphene (TBG). All calculations are performed with zero fitting parameters.

**GitHub** stores everything — code, run logs, diagrams, and page texts.

## Structure rule

- The repository root contains the folder **`bridges/`**, which holds the **10 single-letter bridge folders**: `bridges/A`, `bridges/B`, `bridges/C`, `bridges/D`, `bridges/E`, `bridges/F`, `bridges/G`, `bridges/H`, `bridges/I`, `bridges/J`. The root also contains the folder **`research/`** ([research/README.md](research/README.md)), which holds research notes organized by topic, starting with [research/homotopy_theory/topos_theory/fully_faithful_embedding.md](research/homotopy_theory/topos_theory/fully_faithful_embedding.md). The folder **`bootstrap/`** holds the [validation layer](bootstrap/validation/README.md), the [seed of the bridge programme](bootstrap/seed/README.md), and the [computational environment](bootstrap/environment/README.md). Apart from `bridges/`, `research/`, and `bootstrap/`, the root contains `README.md`, `REFERENCES.md`, `LICENSE`, `.gitignore`, `.dockerignore`, `.github/`, and `experiments/`.
- Each numbered sub-bridge lies in its own subfolder inside its parent letter folder (`bridges/D/D1/`, `bridges/I/I4/`, `bridges/J/J1/`, `bridges/J/JX/JX1/`, `bridges/J/JXY/JXY1/`, …). The branches `JX`, `JXY`, `JXZ`, `JXP` are nested in `bridges/J/`; `GG` — in `bridges/G/` (`GGX` — in `bridges/G/GG/`), `II` — in `bridges/I/`.
- Single-page bridges without sub-bridges (`A`, `B`, `C`, `H`) keep their files directly in their own folder.
- Each folder is self-contained: helper modules imported by a script are copied locally into the same folder, and `sys.path` points to the directory of the script itself.
- Output paths in the scripts are resolved relative to the folder of the script itself (`Path(__file__).resolve().parent`), so logs and figures are written next to the script; the logs and PNG files in the folders are the results of runs already performed.

## Bridge index

| Folder | Bridges | Main result / status |
| --- | --- | --- |
| [A/](bridges/A/) | Bridge A (directions 1–3) | Weyl representation ρ_(T_M) = U(1)₄ (≤ 1.6 × 10⁻¹⁶); Borcherds / Kudla–Millson c_d(0) + a_d = 0; Frobenius traces over 45 primes; commutativity of the categorical diagram. Verified. |
| [B/](bridges/B/) | Bridge B | A test over 𝔽_(p²) proved dim(V₁) = 3 (dim(V_odd) = 12) and the 22-dimensional decomposition of H²(K3); Kuga–Satake check at p = 17, 73. Verified. No PNG. |
| [C/](bridges/C/) | Bridge C | SL(2, ℤ) KMS duality, γ = ln 2, Connes–Marcolli pole at β_c = 2; bulk Z_Hof(β) is entire. Verified. No PNG. |
| [D/](bridges/D/) | Bridge D, D1 (+D1 Analysis), D2, D3 (+D3 Analysis) | D1: edge chirality ±1 = \|C₀\|; D2: γ_free ≈ 0 (U(1)₁, not ln 2); D3: Lee–Haldane counting 1, 1, 2, 3, 5, 7, 11. All three tests completed. |
| [E/](bridges/E/) | Bridge E, E1, E2, E3 (+Analysis) | Majorana zero modes: Pfaffian ℤ₂ = −1; γ_R = γ_R⁺; exchange gives U² → −I (non-Abelian statistics). Completed. |
| [F/](bridges/F/) | Bridge F, F1, F2, F3 | Jacobi identities (≤ 1.4 × 10⁻¹⁵), winding of θ₁ = +1; F3: 24 parabolic matrices and B₂₄ (algebraically). Completed. |
| [G/](bridges/G/) | Bridge G, G1 (+G1 Analysis), G2, G3, GG | G1: α₁ = 0.58566356 (θ₁ = 1.06326°), flat band, winding +1; G2: edge KMS = even character; G3: honest negative result for a single layer; GG — 3D bulk defect geometry with numerical sub-bridges. |
| [G/GG/](bridges/G/GG/) | Bridge GG, [GG1 **[Partial]**](bridges/G/GG/GG1_PARTIAL/), [GG2 **[Partial]**](bridges/G/GG/GG2_PARTIAL/), [GG3 **[Partial]**](bridges/G/GG/GG3_PARTIAL/), [GG4 **[Partial]**](bridges/G/GG/GG4_PARTIAL/), [GG5 **[Partial]**](bridges/G/GG/GG5_PARTIAL/), [GG6 **[Partial]**](bridges/G/GG/GG6_PARTIAL/), [GG8 (stub)](bridges/G/GG/GG8/), [GGX](bridges/G/GG/GGX/) | GG1: 3D chiral bobber in {7, 3, 3}; GG2: 2D horizon and holographic entropy; GG3: effective metric and Hawking/KMS temperature; GG4: static Schwarzschild analogue; GG5: rotating Kerr analogue; GG6: empirical EHT benchmark (M87* and Sgr A*); GG8: synthesis stub. GG1–GG6 are **[Partial]**. |
| [G/GG/GGX/](bridges/G/GG/GGX/) | Bridge GGX, [GGX1 **[Failed]**](bridges/G/GG/GGX/GGX1_FAIL/), [GGX2 (stub)](bridges/G/GG/GGX/GGX2/) | 3D lattice of interacting chiral bobbers in {7, 3, 3}. GGX1 (GG7) — **[Failed]** on the Block 1 geometry gate (bfs_vs_dist_edge_mismatch = 6); GGX2 (GG7.1) has not been run. |
| [H/](bridges/H/) | Bridge H | Reference section (“not a bridge”) on Jacobi identities and theta functions. No scripts or PNG. |
| [I/](bridges/I/) | Bridge I, I1, I2, I3, I4 (+I4 Analysis), II | Non-Abelian Berry braiding and level 4 U(1)₄ (d_gs = 4) for multi-defect 2D configurations; I4: a zero Landau level exists, but no full ladder; II — hypothesis without scripts. |
| [J/](bridges/J/) | Bridge J, J1 | α₁ = 0.5856635584 (θ₁ = 1.06326°), α₂ = 2.2211821738, α₃ = 3.7514055591; C = +1, AB winding +1. Completed. |
| [J/JX/](bridges/J/JX/) | Bridge JX, JX1 | Realistic TBG: κ = 0.75 → θ₁ = 1.07647°, n_s = 2.6940 × 10¹² cm⁻², C = +1; consistent with Jarillo-Herrero (2018). Completed. |
| [J/JXY/](bridges/J/JXY/) | Bridge JXY, JXY1, [JXY2](bridges/J/JXY/JXY2/) | One-sided hBN: E_gap = 4.2976 meV, C∓ = ∓1, Kubo σ_xy = −1 · e²/h — a Chern insulator in a single valley K. JXY2: two-valley model; at ν = +1, C_total = +1 and σ_xy = +1 · e²/h; at ν = +3 no net Chern number or QAHE plateau is established on this mesh. |
| [J/JXZ_FAIL/](bridges/J/JXZ_FAIL/) | Bridge JXZ **[Failed]**, JXZ1 **[Failed]** (+JXZ1 Analysis) | Spectral zeta and the link to Connes–Marcolli — yes; the ⟨r⟩ statistics and the critical line do not track the Riemann zeros — **[Failed]**. |
| [J/JXP/](bridges/J/JXP/) | Bridge JXP, [JXP1 **[Failed]**](bridges/J/JXP/jxp_e1_r1_v0.0.1_s0.0.1/), [JXP2 (stub)](bridges/J/JXP/jxp_e2_v0.0.1_s0.0.1/), [JXP3 (stub)](bridges/J/JXP/jxp_e3_v0.0.1_s0.0.1/), [JXP4 (stub)](bridges/J/JXP/jxp_e4_v0.0.1_s0.0.1/) | Orbifold ladder: Pillowcase T²/ℤ₂ → Kummer surface T⁴/ℤ₂ → K3, parallel to JXY and JXZ on top of JX1. JXP1 (2D pillowcase) — **[Failed]**; JXP2 (Kummer surface), JXP3 (K3 elliptic genus and 5D black-hole entropy), and JXP4 (phase-space Kummer orbifold) have not been run. |

## Chain J → JX → JXY

**bridges/J/J1/ (Bridge J1) → bridges/J/JX/JX1/ (Bridge JX1) → bridges/J/JXY/JXY1/ (Bridge JXY1)**

- Each of the folders `bridges/J/J1/`, `bridges/J/JX/JX1/`, `bridges/J/JXY/JXY1/` contains a local copy of `k3_bridge_i1_defect_configuration.py` — the helper for lattice geometry and vortex monodromy (Bridge I1).
- `bridges/J/JX/JX1/` (JX1) builds on the result of J1: the chiral-limit benchmark α₁ = 0.5856635584 (θ₁ = 1.06326°), which JX1 reproduces at κ = 0 with an accuracy of 1.023 × 10⁻¹¹ meV.
- `bridges/J/JXY/JXY1/` (JXY1) imports the local copy of `k3_bridge_jx1_real_graphene.py` from its own folder and takes the fixed parameters κ = 0.75, θ₁ = 1.07647° from JX1.
- `bridges/J/JXP/` (JXP) is a parallel branch on top of `bridges/J/JX/JX1/`, alongside `bridges/J/JXY/` and `bridges/J/JXZ_FAIL/`.
- `bridges/J/JXZ_FAIL/JXZ1_FAIL/` (JXZ1, [Failed]) uses the same JX1 and I1 from local copies inside `bridges/J/JXZ_FAIL/JXZ1_FAIL/`.

### bridges/J/J1/ — Bridge J1
- α₁ = 0.5856635584 (θ₁ = 1.06326°), α₂ = 2.2211821738 (θ₂ = 0.28035°), α₃ = 3.7514055591 (θ₃ = 0.16599°)
- \|α₁ − 0.58566356\| = 1.610 × 10⁻⁹; steps Δα₁₂ = 1.6355186154, Δα₂₃ = 1.5302233852
- At all three magic angles: C(A) = +1, winding(ψ₂) = +1, Berry curvature strictly positive

### bridges/J/JX/JX1/ — Bridge JX1
- κ = 0: θ₁ = 1.06326°; κ = 0.75: θ₁ = 1.07647°, W₀ = 0.5856 meV, Δ₀ = 34.9179 meV, n_s = 2.6940 × 10¹² cm⁻², C = +1.0000
- κ = 0.80: θ₁ = 1.07836°; κ = 1.00: C = 0 (gap closed)
- Jarillo-Herrero experiment 2018: θ₁ = 1.05–1.16°, n_s = 2.56–3.10 × 10¹² cm⁻²

### bridges/J/JXY/JXY1/ — Bridge JXY1
- E_gap = 4.2976 meV (symmetric hBN: 10.2771 meV), Δ₀ = 28.4410 meV
- C₋ = −1.000000, C₊ = +1.000000; Kubo plateau σ_xy = −1.000000 · e²/h (max. deviation 1.83 × 10⁻¹³)
- Wilson loop / WCC: ±1.000000; phase map (κ, Δ_hBN): 120 / 132 cells — Chern insulator
- Caveat: the result holds strictly in a single valley K; with equal population of K and K′ the contributions cancel.

## Directory tree

```
embeddings/
├── bridges/
│   ├── A/                     Bridge A
│   ├── B/                     Bridge B
│   ├── C/                     Bridge C
│   ├── D/                     Bridge D (hub)
│   │   ├── D1/
│   │   ├── D2/
│   │   └── D3/
│   ├── E/                     Bridge E (hub)
│   │   ├── E1/
│   │   ├── E2/
│   │   └── E3/
│   ├── F/                     Bridge F (hub)
│   │   ├── F1/
│   │   ├── F2/
│   │   └── F3/
│   ├── G/                     Bridge G (hub)
│   │   ├── G1/
│   │   ├── G2/
│   │   ├── G3/
│   │   └── GG/                Bridge GG
│   │       ├── GG1_PARTIAL/   Bridge GG1 [Partial]
│   │       ├── GG2_PARTIAL/   Bridge GG2 [Partial]
│   │       ├── GG3_PARTIAL/   Bridge GG3 [Partial]
│   │       ├── GG4_PARTIAL/   Bridge GG4 [Partial]
│   │       ├── GG5_PARTIAL/   Bridge GG5 [Partial]
│   │       ├── GG6_PARTIAL/   Bridge GG6 [Partial]
│   │       ├── GG8/           Bridge GG8 (stub)
│   │       └── GGX/           Bridge GGX
│   │           ├── GGX1_FAIL/  Bridge GGX1 [Failed]
│   │           └── GGX2/      Bridge GGX2 (stub)
│   ├── H/                     Bridge H
│   ├── I/                     Bridge I (hub)
│   │   ├── I1/
│   │   ├── I2/
│   │   ├── I3/
│   │   ├── I4/
│   │   └── II/
│   └── J/                     Bridge J (hub)
│       ├── J1/
│       ├── JX/                Bridge JX
│       │   └── JX1/
│       ├── JXY/               Bridge JXY
│       │   ├── JXY1/
│       │   └── JXY2/
│       ├── JXZ_FAIL/          Bridge JXZ [Failed]
│       │   └── JXZ1_FAIL/
│       └── JXP/               Bridge JXP
│           ├── jxp_e1_r1_v0.0.1_s0.0.1/  Bridge JXP1 [Failed]
│           ├── jxp_e2_v0.0.1_s0.0.1/  Bridge JXP2 (stub)
│           ├── jxp_e3_v0.0.1_s0.0.1/  Bridge JXP3 (stub)
│           └── jxp_e4_v0.0.1_s0.0.1/  Bridge JXP4 (stub)
├── research/
│   ├── homotopy_theory/
│   │   ├── cohesive_homotopy_type_theory/
│   │   ├── motivic_homotopy_theory/
│   │   └── topos_theory/
│   │       └── fully_faithful_embedding.md
│   ├── skyrmionic_string_theory/
│   │   ├── chiral_bobber/
│   │   └── brane_structure/
│   ├── kms_states/
│   │   ├── landau_levels/
│   │   └── fractional_quantum_hall/
│   ├── minimal_surfaces/
│   │   └── k3/
│   ├── kuramoto_model/
│   ├── holographic_principle/
│   ├── knot_theory/
│   │   ├── topological_braiding/
│   │   └── virtual_knot_theory/
│   ├── loop_quantum_gravity/
│   │   └── self_dual_gravity/
│   ├── majorana_particles/
│   ├── group_theory/
│   │   ├── galois_representations/
│   │   └── thompson_group/
│   ├── virtual_reflection_theory/
│   │   ├── virtual_reflection_conspectus.md
│   │   └── relational_thermodynamics/
│   ├── algorithmic_information_theory/
│   │   ├── aixi/
│   │   └── lossless_compression/
│   ├── number_theory/
│   │   ├── perfectoid_spaces/
│   │   │   └── kms_states_p_adic_structures.md
│   │   ├── quasi_modular_forms/
│   │   └── theta_series/
│   └── low_dimensional_topology/
│       └── casson_handles/
└── bootstrap/
    ├── environment/           Computational environment
    │   ├── environment/
    │   │   └── tests/
    │   ├── environment-cuda/
    │   │   └── tests/
    │   └── environment-metal/
    │       └── tests/
    ├── seed/                  Seed of the bridge programme
    │   ├── hofstadter/        Experiment 6A
    │   │   ├── artifacts/
    │   │   └── tests/
    │   ├── monodromy/         Experiment 6B
    │   │   ├── artifacts/
    │   │   └── tests/
    │   └── seed.md
    └── validation/            Validation layer
        ├── artifacts/
        └── tests/
```

Each research folder contains a `README.md`. The research notes are organized and split into thematic files; some folders also contain verification scripts, run logs, and diagrams.

- [research/README.md](research/README.md) — index of research notes; [research/homotopy_theory/topos_theory/fully_faithful_embedding.md](research/homotopy_theory/topos_theory/fully_faithful_embedding.md) — fully faithful embedding, in `research/homotopy_theory/topos_theory/`; [research/skyrmionic_string_theory/README.md](research/skyrmionic_string_theory/README.md) — skyrmionic string theory (elbow, windings and skyrmions), with the subsections [chiral_bobber/](research/skyrmionic_string_theory/chiral_bobber/README.md) (the elbow) and [brane_structure/](research/skyrmionic_string_theory/brane_structure/README.md) (the D4–NS5 brane configuration).
- [research/low_dimensional_topology/README.md](research/low_dimensional_topology/README.md) — four-dimensional topology, including [casson_handles/](research/low_dimensional_topology/casson_handles/README.md); [research/minimal_surfaces/k3/README.md](research/minimal_surfaces/k3/README.md) — the K3 surface; [research/number_theory/README.md](research/number_theory/README.md) — number theory, with [perfectoid_spaces/](research/number_theory/perfectoid_spaces/README.md), [quasi_modular_forms/](research/number_theory/quasi_modular_forms/README.md), and [theta_series/](research/number_theory/theta_series/README.md).

## Installation and running

Create the pinned Conda environment from [`bootstrap/environment/environment/environment.yml`](./bootstrap/environment/environment/environment.yml) using `mamba`, `micromamba`, or `conda` (`conda-forge`, Python `3.12.16`):

```bash
mamba env create -f bootstrap/environment/environment/environment.yml
# or: micromamba create -f bootstrap/environment/environment/environment.yml
# or: conda env create -f bootstrap/environment/environment/environment.yml
```

`bootstrap/environment/environment/` is the CPU base environment and is always used. Choose the variant by hardware:

| Target hardware | Folders to use |
| --- | --- |
| CPU only | [`bootstrap/environment/environment/`](./bootstrap/environment/environment/) |
| NVIDIA CUDA GPU (Linux) | [`bootstrap/environment/environment/`](./bootstrap/environment/environment/) plus [`bootstrap/environment/environment-cuda/`](./bootstrap/environment/environment-cuda/) |
| Apple Silicon / Metal GPU (macOS) | [`bootstrap/environment/environment/`](./bootstrap/environment/environment/) plus [`bootstrap/environment/environment-metal/`](./bootstrap/environment/environment-metal/) |

Set up and verify the CPU environment in one command:

```bash
bash bootstrap/environment/environment/setup-environment.sh --recreate
```

Build and run the CPU Docker image (its default command runs the 20-test bootstrap suite: 14 tests in `bootstrap/environment/environment/tests` and 6 tests in `bootstrap/validation/tests`):

```bash
docker build -f bootstrap/environment/environment/Dockerfile -t embeddings-env .
docker run --rm embeddings-env
```

Build and run the CUDA Docker image on an NVIDIA GPU host with the NVIDIA Container Toolkit:

```bash
docker build -f bootstrap/environment/environment-cuda/Dockerfile -t embeddings-env-cuda .
docker run --rm --gpus all embeddings-env-cuda
```

See [`bootstrap/environment/README.md`](./bootstrap/environment/README.md) for the full pinned dependency list, setup commands, Docker images, and CI setup.

During the transfer of all bridges, no calculation was rerun.

## References

See [`REFERENCES.md`](./REFERENCES.md).
