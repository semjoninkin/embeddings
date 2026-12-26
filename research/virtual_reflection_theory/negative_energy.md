# Negative Energy

*Translated from `[012] negative energy` (`40c90e85`) in the private `semjoninkin/Notion` archive. The original Russian page remains archived there and was not modified.*

- ✅ Negative temperature was obtained experimentally: Munich, 2013 (Braun et al., Science 339, 52), potassium-39 atoms in an optical lattice, starting from a Bose–Einstein condensate; inversion of the population of energy levels.
- ⚠️ “Below absolute zero” is a press formulation. Physically, a negative temperature is “hotter” than any positive one: the scale runs +0 → +∞ = −∞ → −0 (the system passes “through infinity”, not through zero).
- ⚠️ There are no vortices in the 2013 work. Stable vortex clusters at negative temperature (Onsager vortices) were observed later in 2D condensates: Gauthier et al. and Johnstone et al., Science 364 (2019), Australia.
- 🌀 The authors’ connection: negative temperature and vortices from the same laboratory — this resonates with the flow of negative energy and the Casimir effect. ⚠️ Negative temperature does not mean a negative energy density, as in the Casimir effect.
- ✅ Casimir effect: the plates attract because the vacuum fluctuations between them are suppressed; the energy density is negative. For parallel plates: F/A = −π²ħc/(240 d⁴), where d is the distance.
- 🌀 The authors’ formula for the wedge: F/L = −π²ħc/(240θ³), where θ is the opening angle. ⚠️ Not found in this form: the standard formula with 240 is for parallel plates (d⁴); for the wedge the energy depends on the distance to the edge and on a different function of the angle (needs to be checked).
- ⚠️ Zeta regularization: the 240 for the plates comes from ζ(−3) = 1/120. The value ζ(−1) = −1/12 gives the one-dimensional case (string, −π/24).

### self-organized criticality

- 🌀 The authors’ hypothesis (discussion of 02.11.2026), not an established result.
- 🌀 In Munich the lattice was tilted and released, and the system relaxed. The idea: not to let the system relax, but to capture the negative energy and return it to the system — a recursive loop (loopback), self-referential feedback.
- 🌀 The vortices are then built not from external chaos, but from controlled chaos: tuning of the system + recursive feedback. This is negative feedback with the sign reversed.
- 🌀 In the language of dynamical systems: recursive feedback generates attractors; the attractor as a branch point around which monodromy lives (connection with helicity and branched coverings above).
- ✅ The closest established notion is self-organized criticality (Bak, Tang, Wiesenfeld 1987): the system tunes itself to the critical point. 🌀 The authors’ inversion: not tuning to the critical point, but recursive capture of negative energy for building structure.
- ✅ Feedback in a BEC has been studied for cooling and stabilization (Szigeti et al. 2009, 2010; Hush et al. 2013). ❌ No works on feedback for creating vortices, or at negative temperature, were found.

### References (negative energy)

- Braun et al., “Negative Absolute Temperature for Motional Degrees of Freedom”, Science 339, 52 (2013), doi 10.1126/science.1227831
- Gauthier et al., “Giant vortex clusters in a two-dimensional quantum fluid”, Science 364, 1264 (2019), doi 10.1126/science.aat5718
- Johnstone et al., “Evolution of large-scale flow from turbulence in a two-dimensional superfluid”, Science 364, 1267 (2019), doi 10.1126/science.aat5793
- Casimir, “On the attraction between two perfectly conducting plates”, Proc. K. Ned. Akad. Wet. 51, 793 (1948)
- Hawking, “Zeta function regularization of path integrals in curved spacetime”, Commun. Math. Phys. 55, 133 (1977)
- Bak, Tang, Wiesenfeld, “Self-organized criticality: An explanation of the 1/f noise”, PRL 59, 381 (1987), doi 10.1103/PhysRevLett.59.381
- Szigeti et al., PRA 80, 013614 (2009), doi 10.1103/PhysRevA.80.013614; PRA 82, 043632 (2010), doi 10.1103/PhysRevA.82.043632
- Hush et al., NJP 15, 113060 (2013), doi 10.1088/1367-2630/15/11/113060

## Conformal Trace Anomaly

### What it is

- ✅ In quantum field theory on a curved background, the trace of the energy-momentum tensor ⟨T^μ\_μ⟩ is not zero even for classically conformal theories (trace anomaly).
- ✅ In 4D it is proportional to curvature invariants: the Euler density E₄ and the square of the Weyl tensor W², with the central charges a and c as coefficients. In 2D: ⟨T^μ\_μ⟩ ∝ c·R.
- ⚠️ The anomaly itself is a local expression in the curvature; the effective action that generates it is non-local (the Polyakov action in 2D, Riegert in 4D).
- 🌀 This is a global, non-impulsive effect: a condition of the background, not an excitation. For descriptions of the Yang–Mills type, which see only local fast modes, it looks like uniform noise.

### Connection with the authors’ framework

- 🌀 A candidate for the “slow, uniform, non-impulsive” background that standard gauge theory (Yang–Mills) does not see.
- 🌀 A possible connection with the potential difference, left/right movers and the divergence between geometry and content. ✅ In 2D CFT the anomaly is indeed set by the central charge, common to the left and right movers; the difference c\_L − c\_R gives the gravitational anomaly.
- ✅ This is not a new particle and not a new force, but a condition on the geometry.

### References

- Polyakov, “Quantum geometry of bosonic strings”, Phys. Lett. B 103, 207 (1981): [doi.org/10.1016/0370-2693(81)90743-7](https://doi.org/10.1016/0370-2693(81)90743-7)
- Duff, “Observations on conformal anomalies”, Nucl. Phys. B 125, 334 (1977): [doi.org/10.1016/0550-3213(77)90410-2](https://doi.org/10.1016/0550-3213(77)90410-2)
- Deser, Duff, Isham, “Non-local conformal anomalies”, Nucl. Phys. B 111, 45 (1976): [doi.org/10.1016/0550-3213(76)90480-6](https://doi.org/10.1016/0550-3213(76)90480-6)
- Birrell, Davies, “Quantum Fields in Curved Space”, Cambridge University Press (1982): [doi.org/10.1017/CBO9780511622632](https://doi.org/10.1017/CBO9780511622632)

## Zorn’s Lemma

### Statement

- ✅ If in a partially ordered set (poset) every chain has an upper bound, then the set has a maximal element.
- ✅ The lemma is non-constructive: it proves that a maximal element exists, but does not construct any such element.
- ✅ The proof proceeds by transfinite induction over the ordinals: the chain is extended step by step, and at some step the process must stop.

### Limits

- ✅ The lemma needs the axiom of choice; over ZF they are equivalent.
- ✅ The lemma says nothing about where the maximal element is or how to find it.
- ✅ A standard tool for proving the existence of maximal ideals, bases of vector spaces and ultrafilters.

### Connection with the framework of the page

- 🌀 Quasi-states as elements “between lemmas”: they are not proved, but their set is not empty.
- 🌀 If quasi-states form chains with upper bounds, then Zorn’s lemma guarantees the existence of a maximal quasi-state, even if nobody has ever seen it.
- 🌀 Connection with the potential difference: the upper bound of a chain can be understood as the potential difference between the current state and the maximal element. This is a gradient along which the system moves, just as a potential difference drives a current.
- ⚠️ The lemma itself contains neither a metric, nor a gradient, nor dynamics: it is a purely order-theoretic statement of existence. The interpretation through a “potential difference” requires additional structure, which the lemma does not provide.

### References

- [Zorn, M. (1935). A remark on method in transfinite algebra. Bull. Amer. Math. Soc. 41(10), 667–670](https://doi.org/10.1090/S0002-9904-1935-06166-X)
- [Bourbaki, N. Theory of Sets (Springer, Elements of Mathematics)](https://doi.org/10.1007/978-3-642-59309-3)
- [Halmos, P. R. Naive Set Theory (Springer, Undergraduate Texts in Mathematics)](https://doi.org/10.1007/978-1-4757-1645-0)

## Alephs (ℵ₀, ℵ₁, ℵ₂, …)

### What it is

- ✅ Alephs are the cardinal numbers of infinite well-ordered sets.
- ✅ ℵ₀ is the cardinality of the natural numbers; ℵ₁ is the cardinality of the first uncountable ordinal ω₁; ℵ₂ is the next cardinal, and so on.
- ✅ Cantor’s theorem: 2^ℵ₀ > ℵ₀, so the continuum is at least ℵ₁ (the comparison with alephs relies on the axiom of choice).
- ✅ The continuum hypothesis (CH) asks whether 2^ℵ₀ = ℵ₁. It is independent of ZFC: Gödel (1938) showed that it cannot be refuted, Cohen (1963) that it cannot be proved.

### Connection with the framework of the page

- 🌀 Alephs as a hierarchy of “sizes” of infinity that cannot be built element by element: the existence is non-constructive, as for the maximal element in Zorn’s lemma.
- 🌀 A parallel with the theme of the page: negative energy as a balance or a remainder, not a substance.
- ❌ The connection of alephs with negative energy is not established. How they are connected is not yet known; this is an open question, not a statement.

### References

- [Cantor, G. (1895). Beiträge zur Begründung der transfiniten Mengenlehre. Math. Annalen 46, 481–512](https://doi.org/10.1007/BF02124929)
- [Gödel, K. (1938). The Consistency of the Axiom of Choice and of the Generalized Continuum-Hypothesis. PNAS 24(12), 556–557](https://doi.org/10.1073/pnas.24.12.556)
- [Gödel, K. (1940). The Consistency of the Continuum Hypothesis. Annals of Mathematics Studies 3, Princeton](https://doi.org/10.1515/9781400881635)
- [Cohen, P. J. (1963). The Independence of the Continuum Hypothesis. PNAS 50(6), 1143–1148](https://doi.org/10.1073/pnas.50.6.1143)
- [Jech, T. (2003). Set Theory. Springer Monographs in Mathematics](https://doi.org/10.1007/3-540-44761-X)

## Shape Modality as a Candidate for the Gradient

### What it is

- ✅ In cohesive homotopy type theory (cohesive HoTT) there are three modalities forming an adjoint triple ʃ ⊣ ♭ ⊣ ♯: shape, flat (the discrete part) and sharp (the codiscrete part). This topic is developed by Urs Schreiber (NYU Abu Dhabi).
- ✅ Shape assigns to an object its homotopy type: only the extent to which the object is topologically “twisted” compared with the flat/discrete base remains.
- 🌀 In the framework of the page: flat is the current state, sharp is the target state, and shape is the observed gap between them. This gap is a candidate for the gradient of negative energy.
- ⚠️ In the theory itself, shape is not defined as the gap between flat and sharp; the reading “flat = current, sharp = target” is an interpretation of this page.

### Condition

- 🌀 **The gradient must be uniform across the whole structure.** Only then does the candidate work. If the gradient is non-uniform, it is something else, not this candidate.

### Connection with virtual reflections

- 🌀 The shape modality resembles virtual reflections in the framework of the page: the same logic of measuring the gap between a state and its reflection.

### References

- [Schreiber, U. Differential cohomology in a cohesive ∞-topos (arXiv:1310.7930)](https://arxiv.org/abs/1310.7930)
- [nLab: cohesive homotopy type theory](https://ncatlab.org/nlab/show/cohesive+homotopy+type+theory)
- [nLab: cohesive (∞,1)-topos](https://ncatlab.org/nlab/show/cohesive+%28infinity%2C1%29-topos)
- [nLab: shape modality](https://ncatlab.org/nlab/show/shape+modality)
- [nLab: flat modality](https://ncatlab.org/nlab/show/flat+modality)
- [nLab: sharp modality](https://ncatlab.org/nlab/show/sharp+modality)

## Quasi-States as Degrees of Freedom

🌀 **Unverified hypothesis.** The whole section is a candidate, like “Shape modality as a candidate for the gradient”. See also the section “Zorn’s Lemma” above on this page.

### 1. Definition

- 🌀 A quasi-state is an element of a chain between lemmas: not proved, but not empty.
- 🌀 The number of such intermediate elements is counted as the degrees of freedom of the system.

### 2. Counting

- ✅ Standard counting: degrees of freedom = dimension of the configuration space minus the symmetries (the dimension of the quotient by a free group action).
- 🌀 For E8: 248 − 248 = 0. The symmetry absorbs everything, and the dynamics lives only in the difference between two copies of E8.
- ⚠️ 248 is the dimension of E8 (✅). But “248 − 248 = 0” holds only for the action of E8 on itself (a single orbit); for a different configuration space the count is different.
- 🌀 The continuum hypothesis is independent of ZFC (✅), so the continuum has exactly one degree of freedom that the axioms do not fix — its cardinality 2^ℵ₀.
- ⚠️ This is one parameter, but it has many admissible values: 2^ℵ₀ can be ℵ₁, ℵ₂ and so on (any cardinal of uncountable cofinality), but not ℵ\_ω (König’s theorem).

### 3. Bridge to physics

- ✅ Negative absolute temperature is an inversion of the populations of levels (population inversion): the upper levels are populated more strongly than the lower ones.
- 🌀 The “free” states in this framework are precisely these overpopulated upper levels.

### Caveat

- ⚠️ This is an interpretative framework, not a theorem. Zorn’s lemma says nothing about degrees of freedom: it only guarantees the existence of a maximal element.

Candidates for the role of the “degrees of freedom” of the system are the different alephs (ℵ₁, ℵ₂ and so on), but ℵ\_ω is excluded by König’s theorem.

## Casimir Force as Control of Vortices

🌀 **Working hypothesis:** the Casimir force can be used to control vortices.

- ✅ The Casimir effect is a measurable force between boundaries, not a hypothesis.
- The vortices, meanwhile, live in the bulk.
- 🌀 The bridge between them is quasi-states and monodromy: if a vortex is a topological object, the Casimir effect may move it not locally, but through the geometry of the covering.
- 🌀 This links the section “Quasi-States as Degrees of Freedom” with the negative energy of the Casimir effect.

## Cross-References

- [`./README.md`](./README.md) — `virtual_reflection_theory/` overview.
- [`./virtual_reflection_conspectus.md`](./virtual_reflection_conspectus.md) — combined translation of the Virtual Reflection conspectus pages `[018]` and `[019]`.
- [`./empirical_benchmarks.md`](./empirical_benchmarks.md) — external physical benchmarks, including controlled chaos (OGY).
- [`./relational_thermodynamics/README.md`](./relational_thermodynamics/README.md) — Relational Thermodynamics, nested inside `virtual_reflection_theory/`.
- [`../kms_states/kms_energy_states.md`](../kms_states/kms_energy_states.md) — KMS energy states: KMS states at negative temperature (β < 0) and the interpretation “negative energy as a resource”.
- [`../kms_states/hawking_flux_kms_landau_levels.md`](../kms_states/hawking_flux_kms_landau_levels.md) — Hawking flux as a flux of negative energy, and the trace anomaly.
- [`../homotopy_theory/cohesive_homotopy_type_theory/README.md`](../homotopy_theory/cohesive_homotopy_type_theory/README.md) — cohesive HoTT and the shape, flat and sharp modalities.
- [`../minimal_surfaces/hitchin_section_and_spectral_covers.md`](../minimal_surfaces/hitchin_section_and_spectral_covers.md) — notes on cohesive toposes and the shape modality, and on reverse energy flow and negative energy flux.
- [`../number_theory/quasi_modular_forms/README.md`](../number_theory/quasi_modular_forms/README.md) — quasi-modular forms, double and branched coverings, and monodromy.
