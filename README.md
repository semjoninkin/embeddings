# embeddings

Embeddings is the laboratory of the **Bridges** series ([Root for Bridges: Flat Bands and Fractional Hall States via KMS](./bootstrap/seed/seed.md)): bridges from the arithmetic of the K3 surface (Borcherds products, the V_odd motive, KMS states) to Hofstadter flat bands, the fractional quantum Hall effect, Majorana modes, and twisted bilayer graphene (TBG). All calculations are performed with zero fitting parameters.

Division of roles: **GitHub** stores everything — code, run logs, diagrams, and page texts; **Notion** is the showcase with hypotheses and results.

## Structure rule

- The repository root contains the folder **`bridges/`**, which holds the **10 single-letter bridge folders**: `bridges/A`, `bridges/B`, `bridges/C`, `bridges/D`, `bridges/E`, `bridges/F`, `bridges/G`, `bridges/H`, `bridges/I`, `bridges/J`. The root also contains the folder **`research/`** ([research/README.md](research/README.md)), which holds research notes copied from Notion, starting with [research/homotopy_theory/topos_theory/fully_faithful_embedding.md](research/homotopy_theory/topos_theory/fully_faithful_embedding.md). Apart from `bridges/`, `research/`, and `bootstrap/`, the root contains `README.md`, `ACKNOWLEDGEMENTS.md`, `LICENSE`, `.gitignore`, `.dockerignore`, `.github/`, and `experiments/`.
- Each numbered sub-bridge lies in its own subfolder inside its parent letter folder (`bridges/D/D1/`, `bridges/I/I4/`, `bridges/J/J1/`, `bridges/J/JX/JX1/`, `bridges/J/JXY/JXY1/`, …). The branches `JX`, `JXY`, `JXZ` are nested in `bridges/J/`; `GG` — in `bridges/G/`, `II` — in `bridges/I/`.
- Single-page bridges without sub-bridges (`A`, `B`, `C`, `H`) keep their files directly in their own folder.
- Each folder is self-contained: helper modules imported by a script are copied locally into the same folder, and `sys.path` points to the directory of the script itself.
- Output paths in the scripts of bridges A–I and JXZ still point to `/workspace/galois_k3`; the logs and PNG files in the folders are the results of runs already performed.

## Bridge index

| Folder | Bridges | Main result / status |
| --- | --- | --- |
| [A/](bridges/A/) | Bridge A (directions 1–3) | Weyl representation ρ_(T_M) = U(1)₄ (≤ 1.6 × 10⁻¹⁶); Borcherds / Kudla–Millson c_d(0) + a_d = 0; Frobenius traces over 45 primes; commutativity of the categorical diagram. Verified. |
| [B/](bridges/B/) | Bridge B | A test over 𝔽_(p²) proved dim(V₁) = 3 (dim(V_odd) = 12) and the 22-dimensional decomposition of H²(K3); Kuga–Satake check at p = 17, 73. Verified. No PNG. |
| [C/](bridges/C/) | Bridge C | SL(2, ℤ) KMS duality, γ = ln 2, Connes–Marcolli pole at β_c = 2; bulk Z_Hof(β) is entire. Verified. No PNG. |
| [D/](bridges/D/) | Bridge D, D1 (+D1 Analysis), D2, D3 (+D3 Analysis) | D1: edge chirality ±1 = \|C₀\|; D2: γ_free ≈ 0 (U(1)₁, not ln 2); D3: Lee–Haldane counting 1, 1, 2, 3, 5, 7, 11. All three tests completed. |
| [E/](bridges/E/) | Bridge E, E1, E2, E3 (+Analysis) | Majorana zero modes: Pfaffian ℤ₂ = −1; γ_R = γ_R⁺; exchange gives U² → −I (non-Abelian statistics). Completed. |
| [F/](bridges/F/) | Bridge F, F1, F2, F3 | Jacobi identities (≤ 1.4 × 10⁻¹⁵), winding of θ₁ = +1; F3: 24 parabolic matrices and B₂₄ (algebraically). Completed. |
| [G/](bridges/G/) | Bridge G, G1 (+G1 Analysis), G2, G3, GG | G1: α₁ = 0.58566356 (θ₁ = 1.06326°), flat band, winding +1; G2: edge KMS = even character; G3: honest negative result for a single layer; GG — hypothesis without scripts. |
| [H/](bridges/H/) | Bridge H | Reference section (“not a bridge”) on Jacobi identities and theta functions. No scripts or PNG. |
| [I/](bridges/I/) | Bridge I, I1, I2, I3, I4 (+I4 Analysis), II | Non-Abelian Berry braiding and level 4 U(1)₄ (d_gs = 4) for multi-defect 2D configurations; I4: a zero Landau level exists, but no full ladder; II — hypothesis without scripts. |
| [J/](bridges/J/) | Bridge J, J1 | α₁ = 0.5856635584 (θ₁ = 1.06326°), α₂ = 2.2211821738, α₃ = 3.7514055591; C = +1, AB winding +1. Completed. |
| [J/JX/](bridges/J/JX/) | Bridge JX, JX1 | Realistic TBG: κ = 0.75 → θ₁ = 1.07647°, n_s = 2.6940 × 10¹² cm⁻², C = +1; consistent with Jarillo-Herrero (2018). Completed. |
| [J/JXY/](bridges/J/JXY/) | Bridge JXY, JXY1, JXY2 (stub) | One-sided hBN: E_gap = 4.2976 meV, C∓ = ∓1, Kubo σ_xy = −1 · e²/h — a Chern insulator in a single valley K. JXY2 has not been run. |
| [J/JXZ_FAIL/](bridges/J/JXZ_FAIL/) | Bridge JXZ **[Failed]**, JXZ1 **[Failed]** (+JXZ1 Analysis) | Spectral zeta and the link to Connes–Marcolli — yes; the ⟨r⟩ statistics and the critical line do not track the Riemann zeros — **[Failed]**. |

## Chain J → JX → JXY

**bridges/J/J1/ (Bridge J1) → bridges/J/JX/JX1/ (Bridge JX1) → bridges/J/JXY/JXY1/ (Bridge JXY1)**

- Each of the folders `bridges/J/J1/`, `bridges/J/JX/JX1/`, `bridges/J/JXY/JXY1/` contains a local copy of `k3_bridge_i1_defect_configuration.py` — the helper for lattice geometry and vortex monodromy (Bridge I1).
- `bridges/J/JX/JX1/` (JX1) builds on the result of J1: the chiral-limit benchmark α₁ = 0.5856635584 (θ₁ = 1.06326°), which JX1 reproduces at κ = 0 with an accuracy of 1.023 × 10⁻¹¹ meV.
- `bridges/J/JXY/JXY1/` (JXY1) imports the local copy of `k3_bridge_jx1_real_graphene.py` from its own folder and takes the fixed parameters κ = 0.75, θ₁ = 1.07647° from JX1.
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
└── bridges/
    ├── A/                     Bridge A
    ├── B/                     Bridge B
    ├── C/                     Bridge C
    ├── D/                     Bridge D (hub)
    │   ├── D1/
    │   ├── D2/
    │   └── D3/
    ├── E/                     Bridge E (hub)
    │   ├── E1/
    │   ├── E2/
    │   └── E3/
    ├── F/                     Bridge F (hub)
    │   ├── F1/
    │   ├── F2/
    │   └── F3/
    ├── G/                     Bridge G (hub)
    │   ├── G1/
    │   ├── G2/
    │   ├── G3/
    │   └── GG/
    ├── H/                     Bridge H
    ├── I/                     Bridge I (hub)
    │   ├── I1/
    │   ├── I2/
    │   ├── I3/
    │   ├── I4/
    │   └── II/
    └── J/                     Bridge J (hub)
        ├── J1/
        ├── JX/                Bridge JX
        │   └── JX1/
        ├── JXY/               Bridge JXY
        │   ├── JXY1/
        │   └── JXY2/
        └── JXZ_FAIL/               Bridge JXZ [Failed]
            └── JXZ1_FAIL/
└── research/
    ├── homotopy_theory/
    │   ├── cohesive_homotopy_type_theory/
    │   ├── motivic_homotopy_theory/
    │   └── topos_theory/
    │   └── fully_faithful_embedding.md
    ├── skyrmionic_string_theory/
    │   ├── chiral_bobber/
    │   └── brane_structure/
    ├── kms_states/
    │   ├── landau_levels/
    │   └── fractional_quantum_hall/
    ├── minimal_surfaces/
    ├── quasi_modular_forms/
    ├── kuramoto_model/
    ├── holographic_principle/
    ├── knot_theory/
    │   ├── topological_braiding/
    │   └── virtual_knot_theory/
    ├── loop_quantum_gravity/
    │   └── self_dual_gravity/
    ├── majorana_particles/
    ├── group_theory/
    │   ├── galois_representations/
    │   └── thompson_group/
    ├── perfectoid_spaces/
    │   ├── casson_handles/
    │   └── kms_states_p_adic_structures.md
    ├── virtual_reflection_theory/
    │   ├── virtual_reflection_conspectus.md
    │   └── relational_thermodynamics/
    ├── algorithmic_information_theory/
    │   ├── aixi/
    │   └── lossless_compression/
    └── number_theory/
```

Each folder contains a `README.md` and text copies of the corresponding Notion pages.

- [research/README.md](research/README.md) — index of research notes; [research/homotopy_theory/topos_theory/fully_faithful_embedding.md](research/homotopy_theory/topos_theory/fully_faithful_embedding.md) — fully faithful embedding, in `research/homotopy_theory/topos_theory/`; [research/skyrmionic_string_theory/README.md](research/skyrmionic_string_theory/README.md) — skyrmionic string theory (elbow, windings and skyrmions), with the subsection `brane_structure/` (the D4–NS5 brane configuration): the two Notion elbow pages, split into thematic files with no loss of text.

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

## Acknowledgements

See [`ACKNOWLEDGEMENTS.md`](./ACKNOWLEDGEMENTS.md).

## License

Copyright (C) 2026 Semjon Inkin.

This project is licensed under the GNU General Public License, version 3 only (`GPL-3.0-only`). See [`LICENSE`](./LICENSE).
