# K3 Surface Analysis

`[032] K3 Surface Analysis` (`43c90e85`)

*Translated from `[032] K3 Surface Analysis` (`43c90e85`) in the private `semjoninkin/Notion` archive. The original page, already written in English, remains archived there and was not modified. Its attached scripts and console outputs were in Russian; they are kept here as separate files with their Russian comments and printed text translated into English and their logic unchanged.*

## 1. Motivation
The line of work on connection sections, the Hofstadter butterfly, and chirality has run into a wall. Neither a fractal structure, nor stable chirality, nor three generations was obtained in any of the algebras: su(2), su(3), and su(3) ⊕ su(2) ⊕ u(1). All of these calculations are model calculations.
The way forward is to return to known mathematics. K3 is built into string theory through compactification. The question is whether compactification on K3 produces something similar to the Standard Model by itself, without artificially chosen connection sections.
## 2. K3 in String Theory
K3 appears as a building block in compactifications.
- The heterotic string on the Leech lattice.
- K3 obtained from a quotient by a group.
- The elliptic fibration of K3 connects 26, 24, and 22 dimensions.
See [\[037\] Plebanski Complex and Self-Dual Gravity](../../loop_quantum_gravity/self_dual_gravity/plebanski_complex_self_dual_gravity.md), section «4. Ladder of Dimensions».
## 3. Open Experiments
Experiments to carry out:
- (a) Compactification of the heterotic string on K3 and extraction of the spectrum of gauge bosons. **Completed.** See «Experiment (a): Heterotic Spectrum on Leech Lattice» below.
- (b) Check whether a chiral spectrum of fermions arises from the compactification itself, without a manual choice of section. **Completed, with a positive result.** See «Experiment (b): Dirac Index Chirality from K3 Geometry — Positive Result» below. Whether the asymmetry passes into the chiral spectrum of fermions after compactification remains an open next step.
- (c) ~~The relation of a monad bundle on K3 to generations.~~ **Completed, with a negative result.** See «Experiment (c): Monad Bundles on K3 and Generations — Negative Result» below.
- (d) Comparison with the results on [\[036\] Ashtekar Variables and Self-Dual Connections](../../loop_quantum_gravity/self_dual_gravity/ashtekar_variables_self_dual_connections.md), section «Galois Representations and Étale Cohomology».
### Experiment (a): Heterotic Spectrum on Leech Lattice
**Status: completed.**
**Note.** This is a real calculation based on known mathematics, not a model calculation. However, the geometry of K3 has not yet been included.
The script `heterotic_spectrum_leech.py` computed the spectrum of the heterotic string on the Leech lattice.
Both moving sectors, the right-moving supersymmetric sector and the left-moving bosonic sector, were built on the Leech lattice. The mass operator was computed for the levels N = 0 and N = 1.
- The Leech lattice has zero roots, as it should for a lattice without roots.
- The enumeration found 196560 minimal vectors with squared length 4, which matches the known number.
- The number of massless vector bosons of the internal sector came out to be 24. All of them are oscillator states, corresponding to u(1)^24.
- E8 × E8 with 480 roots was not obtained, because the roots of E8 live in the bosonic left-moving sector through conformal blocks, and not in the lattice itself.
- The geometry of compactification on K3 was not included in the calculation.
Script `heterotic_spectrum_leech.py`. Notion saves the attached file as `heterotic_spectrum_leech.py.txt`:
[`heterotic_spectrum_leech.py`](./heterotic_spectrum_leech.py)
Console output `heterotic_spectrum_leech_output.txt`:
[`heterotic_spectrum_leech_output.txt`](./heterotic_spectrum_leech_output.txt)
### Experiment (a2): K3 Geometry Connected to Heterotic Spectrum — Negative Result
**Status: completed, with a negative result.**
**Note.** A negative result is also a result.
The script `heterotic_spectrum_leech_k3.py` connected the geometry of K3 to the calculation of the heterotic spectrum on the Leech lattice.
The elliptic K3 is given by `y^2 = x^3 + (t^8 - 1) x + t^12`. The periods of its holomorphic two-form form a 3 × 2 matrix:
```
[  9.358993          -7.132258i ]
[  2.622607          -2.032661i ]
[ -2.622607i         -2.164030  ]
```
The left-moving sector was written as `L0_L = N_L + p^2 / 2 - 1 + delta_K3`. The shifts `delta_K3` were built from ratios of the absolute values of entries of the period matrix and from the ratio of its singular values, with both signs. These ratios lie between 0.010046 and 0.303414.
- The shifts built from ratios of the periods do not give massless states in the left-moving sector.
- For the minimal vectors of the Leech lattice to become massless, a shift of −1 is needed, but it cannot be assembled from the periods of K3.
- When the shift −1 is set by hand, all 196560 states fall on the mass shell, rather than 240 or 480.
- There is no splitting into E8 × E8.
**Conclusion.** K3 moduli in this form are not the mechanism through which E8 arises. This is a negative result, but it narrows the search space.
Script `heterotic_spectrum_leech_k3.py`. Notion saves the attached file as `heterotic_spectrum_leech_k3.py.txt`:
[`heterotic_spectrum_leech_k3.py`](./heterotic_spectrum_leech_k3.py)
Console output `heterotic_spectrum_leech_k3_output.txt`:
[`heterotic_spectrum_leech_k3_output.txt`](./heterotic_spectrum_leech_k3_output.txt)
### Experiment (b): Dirac Index Chirality from K3 Geometry — Positive Result
**Status: completed, with a positive result.**
The script `k3_dirac_index_chirality.py` checked whether a chiral spectrum of fermions arises from compactification on K3 without a manual choice of connection section.
- The Dirac index on the elliptic K3, `y^2 = x^3 + (t^8 - 1) x + t^12`, is 2.
- There are 2 left zero modes and 0 right zero modes, so the difference is 2. The result is **chiral from geometry**.
- The formula from the request, `(c1^2 - 2 c2) / 12`, gave −4, not 2. The formula was written incorrectly, but the index itself was calculated correctly through the Riemann–Roch theorem.
- With the line bundle of the Kähler class `2F + S`, the index is 3, and the difference is also 3.
- The script does not check whether the asymmetry passes into the chiral spectrum of fermions after compactification. This is an open next step.
- Unlike the algebraic checks for su(2), su(3), and su(3) ⊕ su(2) ⊕ u(1), where chirality did not arise, here chirality arose from the geometry of K3.
- This is the first positive result in the line of work on chirality.
Script `k3_dirac_index_chirality.py`. Notion saves the attached file as `k3_dirac_index_chirality.py.txt`:
[`k3_dirac_index_chirality.py`](./k3_dirac_index_chirality.py)
Console output `k3_dirac_index_chirality_output.txt`:
[`k3_dirac_index_chirality_output.txt`](./k3_dirac_index_chirality_output.txt)
### Experiment (b2): Fermion Spectrum from Dirac Zero Modes with External Gauge Groups — Partial Result
**Status: completed, with a partial result.**
The script `k3_fermion_spectrum_external_groups.py` checked the passage of geometric chirality into the fermion spectrum through external gauge representations of u(1), su(2), and su(3). Geometric chirality here means the Dirac index equal to 2, with 2 left zero modes and 0 right zero modes. These groups are not embedded in the connection; they act on the fermion fields.
- For all three groups the result is **chiral**: the right modes remain zero, and the difference equals twice the dimension of the representation.
- The number of generations according to the formula is 2 for every representation. Three generations were not obtained.
- **Honest caveat.** The representation multiplies the left and right modes equally, so the preservation of the asymmetry is built into the construction and was not found independently.
**This is a partial result:** the chirality from the geometry of K3 is reproduced, but the mechanism of three generations has not been found.
Results by representation:
| Group | Representation | Left | Right | Difference | Generations | Result |
| --- | --- | --- | --- | --- | --- | --- |
| u(1) | charge +1, 0, or −1 | 2 | 0 | 2 | 2 | chiral |
| su(2) | singlet 1 | 2 | 0 | 2 | 2 | chiral |
| su(2) | fundamental 2 | 4 | 0 | 4 | 2 | chiral |
| su(2) | adjoint 3 | 6 | 0 | 6 | 2 | chiral |
| su(3) | singlet 1 | 2 | 0 | 2 | 2 | chiral |
| su(3) | fundamental 3 | 6 | 0 | 6 | 2 | chiral |
| su(3) | antifundamental 3\* | 6 | 0 | 6 | 2 | chiral |
| su(3) | adjoint 8 | 16 | 0 | 16 | 2 | chiral |
Script `k3_fermion_spectrum_external_groups.py`. Notion saves the attached file as `k3_fermion_spectrum_external_groups.py.txt`:
[`k3_fermion_spectrum_external_groups.py`](./k3_fermion_spectrum_external_groups.py)
Console output `k3_fermion_spectrum_external_groups_output.txt`:
[`k3_fermion_spectrum_external_groups_output.txt`](./k3_fermion_spectrum_external_groups_output.txt)
### Experiment (c): Monad Bundles on K3 and Generations — Negative Result
**Status: completed, with a negative result.**
The script `k3_monad_generations.py` investigated the relation of monad bundles on the elliptic K3, `y^2 = x^3 + (t^8 - 1) x + t^12`, to the number of fermion generations.
The monad bundle was defined as the kernel of the map `O(a) ⊕ O(b) → O(c) ⊕ O(d)`, with classes in Pic(K3) ≈ Z^2, generated by the fiber class F and the section class S (S^2 = 2).
- Three sets of parameters were checked, (2,3,1,4), (1,1,2,0), and (3,2,4,1), together with an enumeration of classes of general form. None of the three sets gave index 3.
- The kernel of the map has rank zero, because both bundles have rank 2.
- In the enumeration, sets with index 3 occur numerically, but their kernel also has rank zero.
- The separate values of h^0 and h^1 are not determined by the Chern classes, so the number of generations cannot be recovered through them.
**Conclusion.** Index 3 is reachable in Pic(K3), but a monad on K3 does not encode generations. This is a negative result, which narrows the search for the mechanism of three generations.
Script `k3_monad_generations.py`. Notion saves the attached file as `k3_monad_generations.py.txt`:
[`k3_monad_generations.py`](./k3_monad_generations.py)
Console output `k3_monad_generations_output.txt`:
[`k3_monad_generations_output.txt`](./k3_monad_generations_output.txt)
### Experiment (d): Galois Representations Comparison — Negative Result
**Status: completed, with a negative result.**
**Note.** The Galois action used here is a model. It is taken from the section «Butterfly from Galois and Twistors» on [\[036\] Ashtekar Variables and Self-Dual Connections](../../loop_quantum_gravity/self_dual_gravity/ashtekar_variables_self_dual_connections.md), where the model Frobenius matrix is diagonal, of size 22 × 22, with 24th roots of unity on the diagonal. It is not a computed Galois action for this elliptic K3.
The script `k3_galois_comparison.py` compared the results of the section «Galois Representations and Étale Cohomology» on [\[036\] Ashtekar Variables and Self-Dual Connections](../../loop_quantum_gravity/self_dual_gravity/ashtekar_variables_self_dual_connections.md) with the current conclusions on K3.
- The caveat in that section says that the integral singular cohomology H²(K3, ℤ) is free, of rank 22, and has no torsion. The dimension of étale H² is therefore 22.
- The request describes a 20-dimensional torsion-free space with b2 = 22. The dimension 20 matches the transcendental part when the Picard rank is 2: 22 − 2 = 20. For the elliptic K3, the classes F and S lie in the Picard group, so the Picard rank is at least 2.
- The Galois orbits were counted for the action of Gal(Q(ζ₂₄)/Q) on the 24th roots of unity. Two roots lie in one orbit exactly when they have the same order.
- The model eigenvalues ζ₂₄^k, for k = 0, …, 21, have orders 1, 2, 3, 4, 6, 8, 12 and 24. The number of Galois orbits is 8. On all 24th roots of unity, and on the transcendental part of dimension 20, the number of orbits is also 8.
- Experiment (b) gave 2 left zero modes and 0 right zero modes. The number of orbits, 8, equals neither the 2 left modes nor 3 generations.
- The model action permutes roots within orbits of the same order and does not divide the space into left and right modes. In terms of the Galois action, the result is **non-chiral**.
**Conclusion.** In this model, the number of Galois orbits does not coincide with the 2 left zero modes or with 3 generations, and the Galois action does not reproduce the chirality from experiment (b). This is a negative result.
Script `k3_galois_comparison.py`. Notion saves the attached file as `k3_galois_comparison.py.txt`:
[`k3_galois_comparison.py`](./k3_galois_comparison.py)
Console output `k3_galois_comparison_output.txt`:
[`k3_galois_comparison_output.txt`](./k3_galois_comparison_output.txt)
## 4. Notes
## 5. Summary of Experiments So Far
1. **Heterotic Spectrum on Leech Lattice.** A real calculation. It found 196560 minimal vectors of length 4 and 24 massless oscillator bosons, corresponding to u(1)^24. E8 × E8 was not obtained. The geometry of K3 was not included.
2. **K3 Geometry Connected to Heterotic Spectrum.** A negative result. The shifts built from the periods of K3, which form a 3 × 2 matrix, do not give the required shift of −1. When the shift −1 is set by hand, 196560 states lie on the mass shell. There is no splitting into E8 × E8.
3. **Dirac Index Chirality from K3 Geometry.** A positive result. The Dirac index is 2, with 2 left modes and 0 right modes. The result is chiral from geometry. The formula from the request was incorrect: it gave −4 instead of 2.
4. **Fermion Spectrum with External Gauge Groups.** A partial result. Chirality is preserved for u(1), su(2), and su(3), but the number of generations is 2 instead of 3. The preservation of the asymmetry is built into the construction.
5. All algebraic checks of chirality, for su(2), su(3), and su(3) ⊕ su(2) ⊕ u(1), and all attempts to obtain the Hofstadter butterfly through the Leech lattice gave negative results. These were model calculations.
**Conclusion.** There are two real results: the heterotic spectrum and the Dirac index. There are two model failures: E8 through the K3 moduli, and three generations. The mechanism of three generations has not been found.

## Cross-References

- [`./k3_surface.md`](./k3_surface.md) — K3 surface (`[030]`): the holomorphic 2-form and Ricci-flat metric, the Kummer limit, the Yau–Zaslow formula, Mathieu moonshine, K3 in AdS₃/CFT₂, the bridge to loop quantum gravity, and the p-adic layer.
- [`./frobenius_traces_lefschetz_k3.md`](./frobenius_traces_lefschetz_k3.md) — Frobenius traces and the Lefschetz formula on K3 (`[038]`), which moves beyond the toy model of experiment (d) above.
- [`./k3_co0_e8_internal_arithmetic.md`](./k3_co0_e8_internal_arithmetic.md) — internal arithmetic of the chain K3 / Co₀ / E₈ (`[026]`).
- [`./README.md`](./README.md) — K3 surfaces.
- [`../../low_dimensional_topology/exotic_phenomena_dimension_4.md`](../../low_dimensional_topology/exotic_phenomena_dimension_4.md) — exotic phenomena in dimension 4 (`[025]`).
- [`../../group_theory/galois_representations/README.md`](../../group_theory/galois_representations/README.md) — Galois representations.
