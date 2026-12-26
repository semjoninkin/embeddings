# Iterator

*Translated from `[016]` Iterator (`41090e85`) in the private `semjoninkin/Notion` archive. The original Russian page remains archived there and was not modified.*

## What was found (existing physics, already working)
- Resonant tunneling diode (RTD) with phase synchronization: injection locking of RTD oscillators is an existing field.
- A PLL on a varactor near 600 GHz with a linewidth below one hertz.
- RTD arrays with mutual locking and coherent emission (including an eleven-element array).
- Conclusion: RTD + phase synchronization is ordinary terahertz electronics; people build it.
## Gap (what does not exist)
- No single work was found that combines an RTD with Chern numbers, the Berry phase, or a topological laser.
- The closest: an RTD with a vortex beam, but this is the topological charge of the radiation, not Chern bands.
- Conclusion: the combination “resonant tunneling + phase synchronization + topology” is a real gap; there is no single work on it.
## Idea (the authors’ hypothesis, not verified)
- Iterator: the condition “tunneling frequency = shutter frequency” as a single object uniting the RTD, the PLL and the phased array.
- Winding of the phase along the cusps, a dynamic lattice (a comb filter of harmonics), virtual Landau levels as supports of the winding.
- Self-similarity: the spectrum is preserved as the energy is lowered, and the winding continues without going beyond the limits of the devices.
- Chiral bobber = cusp; skyrmionic string = iterator; the electron around it = a clock cycle.
## Mode spectrum via Thompson V
1. **Idea.** The mode spectrum of the “semantic plasma” is computed from the action of Thompson’s group V on the Cantor set. V permutes the pieces of the Cantor set by bijections while preserving the topology — it is a candidate for the group of modes of the plasma.
2. **Method.** A finite approximation of the Cantor set is taken — a partition into pieces (8, 16, 32…). The action of V on the pieces is written as a permutation matrix: a one where the piece moved to, a zero elsewhere. Mode spectrum = the eigenvalues of this matrix (they give the frequencies of the modes).
3. **Isomorphism check.** The spectrum is compared with the spectrum of an ordinary plasma — the plasma frequency plus thermal broadening. Agreement in shape = the isomorphism is alive; a discrepancy = a hole.
4. **Convergence check.** The partition is doubled (8 → 16 → 32), and one watches how the spectrum changes with scale. If the spectrum converges to a stable form as the partition grows, the modes live in the structure of V and are not an artefact of the approximation. If it drifts, V has nothing to do with it.
5. **Status.** Hypothesis, not verified. The first step is the matrix of V on 8 pieces and its eigenvalues. Connection with the rest: asymptotic freedom of QCD as an analogue of “semantic freedom” at a fine scale; degrees of freedom of the plasma = independent, uncoupled modes.
## Mode spectrum via Thompson V: computation results
**Old result (involution of order 2).**
- A generator of Thompson V of order 2: the exchange `[0,1/4] ↔ [1/4,1/2]`, with `[1/2,1]` fixed. The same partitions 8 / 16 / 32.
- Spectrum: only `±1`, both on the unit circle.
- Multiplicities for N atoms: `+1` with multiplicity `3N/4`; `−1` with multiplicity `N/4`.
    - 8 atoms: `+1` × 6, `−1` × 2
    - 16 atoms: `+1` × 12, `−1` × 4
    - 32 atoms: `+1` × 24, `−1` × 8
- Also stable as the partition grows: there is one nontrivial frequency — `π`.
**New result (element of order 3).**
- A generator of Thompson V of order 3: on the Cantor prefixes `00* → 01* → 10* → 00*`, with the prefix `11*` fixed (intervals `[0,1/4) → [1/4,1/2) → [1/2,3/4) → [0,1/4)`, `[3/4,1)` fixed). The action on the Cantor partitions into 8, 16 and 32 atoms (levels n = 3, 4, 5).
- Frequency spectrum: `0`, `2π/3`, `4π/3` — all on the unit circle (`|λ| = 1`).
- Multiplicities for N = 2ⁿ atoms:  `+1` with multiplicity `2^{n−1}`; `2π/3` and `4π/3` (that is, `ω` and `ω²`) each with multiplicity `2^{n−2}`.
    - n = 3 (8 atoms): `+1` × 4, `2π/3` × 2, `4π/3` × 2
    - n = 4 (16 atoms): `+1` × 8, `2π/3` × 4, `4π/3` × 4
    - n = 5 (32 atoms): `+1` × 16, `2π/3` × 8, `4π/3` × 8
- There is no eigenvalue `−1` (multiplicity 0).
- The frequencies do not drift as the partition grows 8 → 16 → 32: the spectrum is fixed by the structure of V, not by the grid.
**Result (element of order 4).**
- A generator of Thompson V of order 4: on the Cantor prefixes `00* → 01* → 10* → 11* → 00*` (intervals `[0,1/4) → [1/4,1/2) → [1/2,3/4) → [3/4,1) → [0,1/4)`). The same partitions 8 / 16 / 32 (n = 3, 4, 5).
- Frequency spectrum: `0`, `π/2`, `π`, `3π/2` — that is, the fourth roots of unity `{+1, +i, −1, −i}`, all on the unit circle (`|λ| = 1`).
- Multiplicities for N = 2ⁿ atoms: each of `{+1, +i, −1, −i}` with multiplicity `2^{n−2}`.
    - n = 3 (8 atoms): each × 2
    - n = 4 (16 atoms): each × 4
    - n = 5 (32 atoms): each × 8
- The eigenvalue `−1` **is present** (multiplicity `2^{n−2}`).
- The frequencies do not drift for 8 → 16 → 32. The prediction of the hypothesis (the fourth roots of unity) matched.
**Conclusion.** Together, the three results (orders 2, 3, 4) support the hypothesis: the spectrum of V is determined by the group structure, not by the approximating grid — in favour of the hypothesis of the “modes of the semantic plasma”. Status: hypothesis, not proved; the next step is a stricter test.
## References
### Injection locking and mutual locking of RTD oscillators; arrays
1. Hiraoka T., Arikawa T., Yasuda H., Inose Y., Sekine N., Hosako I., Ito H., Tanaka K. Injection locking and noise reduction of resonant tunneling diode terahertz oscillator. *APL Photonics* (2021). [arXiv:2101.04828](https://arxiv.org/abs/2101.04828) · [DOI:10.1063/5.0033459](https://doi.org/10.1063/5.0033459)
2. Asada M., Suzuki S. Theoretical analysis of coupled oscillator array using resonant tunneling diodes in subterahertz and terahertz range. *J. Appl. Phys.* **103**, 124514 (2008). [DOI:10.1063/1.2947600](https://doi.org/10.1063/1.2947600)
3. Meng F., Tang Z., Ourednik P., Hazarika J., Feiginov M., Suzuki S., Roskos H. G. High-power even- and odd mode emission from linear arrays of resonant-tunneling-diode (RTD) oscillators in the 0.4- to 0.8-THz frequency range. *APL Photonics* (2024). 11-element array, coherent even/odd emission. [arXiv:2404.07394](https://arxiv.org/abs/2404.07394) · [DOI:10.1063/5.0213695](https://doi.org/10.1063/5.0213695)
### PLL on a varactor near 600 GHz, linewidth \< 1 Hz
1. Ogino K., Suzuki S., Asada M. Spectral Narrowing of a Varactor-Integrated Resonant-Tunneling-Diode Terahertz Oscillator by Phase-Locked Loop. *J. Infrared Millim. Terahertz Waves* **38**, 1477–1486 (2017). \~610 GHz, free-running 18.6 MHz → locked \< 1 Hz. [DOI:10.1007/s10762-017-0439-1](https://doi.org/10.1007/s10762-017-0439-1)
2. Ogino K., Suzuki S., Asada M. Phase locking of resonant-tunneling-diode terahertz oscillators. IRMMW-THz (2017). [DOI:10.1109/irmmw-thz.2017.8066879](https://doi.org/10.1109/irmmw-thz.2017.8066879)
### RTD + topology (Chern / Berry / topological laser)
1. ❌ A search with queries of the form “resonant tunneling diode” + Chern / Berry phase / topological laser **did not yield** a work in which an Esaki–Tsu RTD is connected with Chern numbers, the Berry phase, or a topological laser in a single system. The gap on the page is confirmed (as of the search of 6.11.2026).

## Defects as internal axioms
🌀 Working formulation (not verified), except for the last item — that is a confirmed search gap of November 2026.
- Axioms are not imposed from above on an algorithm but built into the structure: defects (Casson handles) are not confinement, but a law that executes itself.
- A saturable absorber is the same principle: it does not hold energy by force, but sets a condition (absorb at a small signal, release at a large one) — a counter-resonance that grows together with the energy.
- Consequence: more energy does not always strengthen the resonance — at sufficient pumping, destructive interference destroys it (as in an RTD after the peak, where the current drops).
- Contrast with the stellarator: there the confinement is static and consists of real materials (superconducting magnets), whereas the language of the plasma is dynamic — external compensation cannot keep up with the dynamics, the spectrum is not respected, and the plasma cools.
- Meta-level: topology (Chern numbers, the Berry phase) does not tire and does not heat up — it sets where one may flow and where one may not. The spectrum is the law.
✅ Confirmed gap from the search (November 2026): in topological lasers the Chern number is always taken from linear bands (Harari, Bandres, the review by Smirnova et al. 2020), and saturation serves only as a stabilizer of the regime. The closest is Apostolidis et al., *Phys. Rev. B*, 17 February 2026: the topology is set by the gain modulation and is preserved under saturation, but the strength of the saturation does not set the Chern number. The idea that pumping destroys the resonance through destructive interference was not found in the literature. Narrow formulation of the gap: “saturation sets the Chern number of the saturated system”.
## Test: the quasi-modular correction as the rate of convergence
🌀 Working hypothesis, not verified. The links were checked on 10.11.2026.
1. **Test.** Take the Darboux–Halphen solutions from Petropoulos–Vanhove ([arXiv:1206.0571](https://arxiv.org/abs/1206.0571)): the 1/T behaviour at late times there is governed by the quasi-modular E2. Compute the deviation Ω(T) − 1/T numerically. If the next-order correction coincides with the anomalous term of the transformation of E2 (E2\* = E2 − 3/(π Im τ), Zagier), then the quasi-modular correction sets the rate of convergence. 🌀 Connection with almost-KMS: polynomial growth = almost-KMS, exponential growth = divergence, the Grothendieck threshold = the remainder stops converging.
2. **Context.**
    - ✅ The correction in E2 arises from the conditional convergence of a double series (the Hecke trick).
    - ✅ Movasati ([arXiv:1110.3664](https://arxiv.org/abs/1110.3664)): quasi-modular forms via the Gauss–Manin connection, the Ramanujan ODEs as a vector field — the monodromy is matrix-valued. 🌀 This coincides with the idea of “monodromy as a convergence vector, not a scalar”.
    - ✅ Zagier’s criterion: the Riemann hypothesis is equivalent to the equidistribution of long horocycles with error O(y^{1/2−ε}).
3. **Status.** ❌ No works were found in which the zeros of ζ are read simultaneously through quasi-modular forms and a monodromy matrix. ❌ No “quasi-modular” behaviour of KMS states was found.
4. **Open check.** Compare the Euler class of Funar–Sergiescu ([arXiv:0802.2996](https://arxiv.org/abs/0802.2996)) with the E2 cocycle of Connes–Moscovici ([math/0301089](https://arxiv.org/abs/math/0301089)). If they coincide — a bridge Thompson T → E2. ✅ Supports: T ≅ piecewise PSL(2,Z) via the Minkowski question-mark function ?(x) ([arXiv:1609.05086](https://arxiv.org/abs/1609.05086)); Alkauskas ([arXiv:1209.4588](https://arxiv.org/abs/1209.4588)) connects the Stieltjes transform of ?(x) with E2.

**Script.** The embedded Python script of the original page is kept as a separate file: [`iterator_darboux_halphen_test.py`](./iterator_darboux_halphen_test.py). It tests the Darboux–Halphen flow of Petropoulos–Vanhove ([arXiv:1206.0571](https://arxiv.org/abs/1206.0571)): it integrates the flow, fits the late-time asymptotics Ω_i(T) ≈ A/T + B/T² + C/T³, and compares the next-order coefficient B with the Zagier E2\* anomaly term 3/(π Im τ). The script’s own notes record that the anomaly already gives the leading term 1/T (A = 1 for all solutions) and that B depends on the initial data, so the comparison of B with 3/(π Im τ) is an ill-posed test; the script is meant to show this numerically rather than to fit it.

## Cross-References

- [`./README.md`](./README.md) — `virtual_reflection_theory/` overview.
- [`./virtual_reflection_conspectus.md`](./virtual_reflection_conspectus.md) — combined translation of the Virtual Reflection conspectus pages `[018]` and `[019]`.
- [`./relational_thermodynamics/README.md`](./relational_thermodynamics/README.md) — Relational Thermodynamics, nested inside `virtual_reflection_theory/`.
- [`../group_theory/thompson_group/README.md`](../group_theory/thompson_group/README.md) — Thompson’s group, including Thompson’s group V and the Hofstadter butterfly, and the Minkowski question-mark function.
- [`../skyrmionic_string_theory/chiral_bobber/README.md`](../skyrmionic_string_theory/chiral_bobber/README.md) — the chiral bobber.
- [`../kms_states/landau_levels/README.md`](../kms_states/landau_levels/README.md) — Landau levels and KMS states, including the connection of Landau levels with saturation and the narrow gap “saturation sets the Chern number of the saturated system”.
- [`../number_theory/quasi_modular_forms/README.md`](../number_theory/quasi_modular_forms/README.md) — quasi-modular forms, including the Darboux–Halphen system and the E2 correction.
