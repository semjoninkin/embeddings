# Virasoro algebras

`[022] Virasoro algebras` (`43b90e85`)

*Translated from `[022] Virasoro algebras` (`43b90e85`) in the private `semjoninkin/Notion` archive. The original Russian page remains archived there and was not modified.*

## The central charge c as a topological charge

The central charge $c$ does not change under continuous deformations that preserve conformal symmetry — it is constant within a phase and jumps only at phase transitions. In Chern–Simons theory $c$ is directly equal to the number of levels, that is, to a topological invariant. Therefore $c$ behaves like a charge that cannot be decreased gradually, only jumped over.

## The modular group and the j-invariant

The central charge $c$ determines how Virasoro characters transform under the action of the modular group. At $c = 24$, which corresponds to the 24 dimensions of the Leech lattice, Virasoro characters become modular forms of weight zero. The generator of all such forms is the $j$-invariant. This is precisely the bridge from Virasoro to Monstrous Moonshine.
The value $c = 24$ corresponds to the 24 dimensions of the Leech lattice on which the Monster vertex algebra is built (the Frenkel–Lepowsky–Meurman / Borcherds construction), so the modular connection passes precisely through the Leech lattice.

## The Virasoro formula

Commutation relation:
$$[L_m, L_n] = (m - n)L_{m+n} + \frac{c}{12}(m^3 - m)\,\delta_{m, -n}$$
The cubic term $m^3 - m$ is the unique nontrivial Gelfand–Fuchs cocycle on the Witt algebra; the minus $m$ is subtracted so that at $m = -1, 0, 1$ the central term vanishes and the subalgebra $\mathfrak{sl}(2)$ remains free of the anomaly. The denominator $12$ is a normalization convention: one free boson gives $c = 1$.
In the bosonic string the ghosts give $c = -26$, and cancelling the anomaly requires 26 dimensions; after subtracting the two longitudinal-timelike modes, 24 transverse modes remain — hence the 24-dimensional Leech lattice and the $j$-invariant in Monstrous Moonshine.

## Minimal surfaces and soap films

A soap film is stretched between two cusps as a minimal surface — a variational principle for the area, with nothing superfluous anywhere. Cobordisms are the language of such gluings: two edges are sewn together without a break, and the film is continuous. The central charge $c$ flows from one well into the other through the film while the film is being stretched. Each time the next bubble is drawn out of the previous one, a more precise nested structure is obtained, which moves from one Landau level to the next. Nested morphisms: a bubble inside a bubble, each smaller than the previous one, an infinite chain.

## Geometry of nested endomorphisms

Bidirectional Wilson loops (winding number) give inversions, so the monoid grows into a group. Between Landau levels / Virasoro representations, minimal surfaces arise through cobordisms — like a soap film between two cusps, stretched without a break. The central charge $c$ flows through the film and measures the “thickness” of the anomaly.
Each next bubble is an endomorphism of the previous one, nested in it and contracted to a smaller size; the chain is infinite, with no visible end, but the count starts from the minimal energy level (the zeroth Landau level). The two unlabeled lenses on the Venn diagram are nested endomorphisms. Cobordisms here act as monomorphisms by feel: the edge enters the volume as an embedding and is not lost.

### Monomorphisms → inner automorphisms

A monomorphism inserts one object into another injectively, but in the category of cobordisms the boundary enters the volume as an embedding — the edge is not lost and becomes part of the whole. When the bubble is contracted to a smaller one, the endomorphism closes inward: what was an external embedding (a monomorphism) becomes an inner automorphism — a group of symmetries acting inside the structure without going outside. Thus a monomorphism turns into an inner automorphism.
> **Remark:** no injective functions. Everything consists of endomorphic structures. A monomorphism here is not an external embedding through an injection, but an internal one: the object is mapped into itself, generating a chain of nested endomorphisms without going outside.

The Leech lattice is already in place: it fixes the points and the symmetries. The inner automorphisms over it assemble into a group — the Conway group $\mathrm{Co}_0$ (of order $8\,315\,553\,613\,086\,720\,000$). No injections are needed: everything already lies inside, and the task is only to stretch the connections between the levels correctly. Endomorphisms leading from itself outward are impossible — everything is nested in one another, so the morphisms remain internal.

## Sheaves on a minimal surface

The minimal surface (the soap film) is a real carrier, not a background. Sheaves defined on it give genuine cohomology: the sections live on the film, and the transition functions live on the edges between the cusps. These are not Grothendieck schemes (there is no sheaf structure in the strict sense), but the geometry of nested endomorphisms stretches a bundle over the surface in which each Landau level corresponds to a fiber. Connection with Casson handles and Whitehead’s theorem: the gluing makes the operation trivial, which corresponds to the continuity of the sheaf through the cobordism.

## Remark: Casson handles

Two rings are a cobordism, that is, a connection of two rings plus the minimal surface between them. A Casson handle is not an emergency patch but the bridge itself: when the minimal surface cannot be stretched smoothly, an infinite tower of hooks is inserted, and the gluing becomes trivial through Whitehead’s theorem. The handle is a standard part of the construction, not an exception.

## The holographic principle

The soap film as a minimal surface is an embedding of all the information that flows between two rings (cobordisms). All the information about the flow between the rings sits on the film itself, not inside the volume — exactly as in the holographic principle, where the contents of the volume are recovered from the boundary. Whitehead’s theorem provides the mathematical apparatus of continuity: the surface can be continuously deformed without losing the encoded information. This is a bridge from cobordisms and Casson handles to holography.

## Three theses on inverted SL(2,Z) cusps

*Not yet checked — only theses for sequential examination.*

1. **Thesis 1 (algebraic):** the inversion of an SL(2,Z) cusp — the cusp goes to zero, and zero goes to infinity; the j-invariant should remain unchanged.
    - *Clarification:* The generators of SL(2,Z) are the matrices S (z → -1/z) and T (z → z+1); the central charge c is a scalar in the cocycle and does not move z. Connection: the reflection symmetry of the critical line of the Riemann zeta function (Re = 1/2) is analogous to the inversion of a cusp — the cusp goes to zero, and zero goes to infinity. It is not c that is the generator, but the group reflection itself.
2. **Thesis 2 (physical):** the inverted cusp coincides with the zeroth Landau energy level.
3. **Thesis 3 (via the diagram):** the arrow from the winding number to the cobordisms goes toward the cusp, not away from it.

## Unverified hypothesis: central singularity = zeroth Landau level

The central singularity on the SL(2,Z) diagram may coincide with the zeroth Landau level — the minimal-energy level from which the chain of nested endomorphisms is counted. In the standard picture the zeroth Landau level is a real energy. The central singularity of the modular diagram is a point that cannot be derived from the group action, a geometric fact. The coincidence is tempting but has not been checked. The check goes through Thesis 2 (physical): the inverted cusp should coincide with the zeroth energy level. Alternative: the slice may be purely relational, without an absolute minimum.

### Hypothetical check via Whitehead’s theorem

If the map from the inverted cusp to the zeroth Landau level induces isomorphisms on all homotopy groups, then by Whitehead’s theorem it is a homotopy equivalence — the two objects are topologically indistinguishable. This is a topological way to confirm the second thesis (the coincidence of the inverted cusp with the zeroth energy level) without directly computing energies. Connection with negative temperature: a drop below the zeroth level through the inversion of the cusp may correspond to a transition to the negative branch of the spectrum.
**Method of checking:** it is not necessary to build a flat representation space. Whitehead’s theorem needs a continuous map between cell complexes that hits all homotopy groups. A flat space would simplify the computations and remove torsion, but that is a luxury, not a condition. The real path is a finite-dimensional approximation: take the first few Landau levels, build a map in a neighborhood of the cusp, and compute the homotopies by hand or symbolically.

## Postulate: holographic embedding of the Poincaré circle into the central cusp

The central singularity on the SL(2,Z) diagram embeds into itself the entire Poincaré circle (the boundary of the disk) as an inner automorphism of the same singularity. The entire Poincaré disk is holographically embedded inside the central cusp. This is a postulate, not a verified theorem: it connects the hypothesis “central singularity = zeroth Landau level” with the holographic principle and the infinite chain of nested endomorphisms.

## SL(2,Z) as a holographic screen (Thesis 3)

In the view where the singularities on the SL(2,Z) diagram are seen as circles, SL(2,Z) works as a holographic screen: the circle-shaped singularities spread apart in the same way as the points of the Leech lattice in 24 dimensions, but compressed into 2. This is the most compact form for the holographic mapping of all the information sought through modular curves. Thesis 3 (the direction of the arrow): if the arrow from the winding number to the cobordisms goes toward the cusp, not away from it, then the screen does not emit but receives — the causality on the diagram is reversed. Connection with the thesis of the diagram: *“The cusps from SL(2,Z) are inverted!”*

## Checking the connection with twistronics: the magic angle and SL(2,Z)

1. Magic angles are not set directly through SL(2,Z) — they are eigenvalues of an operator in a non-abelian pseudomagnetic field; only commensurate lattice rotation angles are set through integers and a rational cosine. No direct works linking the moiré superlattice of graphene with the fundamental domain of SL(2,Z) or with its cusps were found.
2. **Confirmed:** flat bands in the chiral limit are an exact mapping onto the wave functions of the zeroth Landau level with one flux quantum per moiré cell (the second thesis receives physical confirmation).
3. **Confirmed:** the Hofstadter butterfly is built from Farey fractions and Ford circles generated by the action of SL(2,Z) on the upper half-plane (the third thesis receives geometric confirmation).

**Conclusion:** SL(2,Z) as a holographic screen is consistent with the real physics of twistronics through the zeroth Landau level and the fractal structure of Hofstadter.

## The Hofstadter butterfly as an SL(2,Z) inversion

The Hofstadter butterfly is the same fundamental domain of SL(2,Z), read from the outside: the cusp at infinity became zero magnetic flux, and zero became the limit at large fluxes. This is exactly the inversion from the first thesis. The zeroth Landau level is not the center of the butterfly (there the flux is zero and there are no bands), but the limit to which the butterfly contracts at large flux.
**Question:** are the butterfly and the fundamental domain isomorphic through this inversion, and does the inversion give an inner automorphism? The S-transformation is a generator of SL(2,Z), so the inversion is realized by an element of the group itself; but the center of PSL(2,Z) is trivial, so conjugation by S is an inner automorphism of the group, whereas the action of S on the upper half-plane is a group action, not an automorphism of the action.
**Hypothesis to check:** the inversion cusp ↔ flux is an inner auto in the sense that it does not lead outside the structure generated by the group itself.

## Bridge to Monstrous Moonshine through the j-invariant

The j-invariant is invariant under the entire action of SL(2,Z) — it changes neither under S nor under T. What for the group itself is an external motion (the S-transformation as a group element) becomes an internal property for j. This is the bridge to Monstrous Moonshine: moonshine asserts that the coefficients of j are traces of representations of the Monster, that is, the group “counts itself” through j.
**Hypothesis:** the inversion cusp ↔ flux, realized through S, is for the j-invariant an internal property rather than an external action — in this sense j behaves as an inner automorphism of the modular group at the level of functions.
Further from this bridge: the connection with Borcherds’ vertex algebra on the Leech lattice (c=24) is already recorded in the section “The Virasoro formula”.

## Theta series as the missing link

The theta series of a lattice is a sum over all lattice points $q^{\|v\|^2}$ (the square of the length of the vector), and it is automatically a modular form. For $E_8$ it is a form of weight 4, and for the Leech lattice a form of weight 12. Borcherds showed that the j-invariant can be extracted from the Leech theta series through a change of variables. Étale L-functions arise when the same modularity is viewed not through complex numbers but through points over finite fields — the same symmetry that generates the Hofstadter butterfly and the cusps of SL(2,Z) is encoded in arithmetic.
**Chain:** Leech theta series → j-invariant → coefficients as traces of the Monster → étale L-functions as an arithmetic reading of the same symmetry.
**Clarification (correction):** the connection of theta series with étale L-functions is NOT direct. Étale L-functions arise from étale cohomology (Grothendieck, varieties over finite fields). The bridge goes through the Langlands program and the theory of automorphic forms: theta series act as lifting operators that generate L-functions through correlators. Reciprocal space is the natural arena where this unfolds: direct space (the lattice, points) and reciprocal space (the spectrum, L-functions) are connected by the Fourier transform, and Langlands makes this correspondence functorial. The original formulation “theta series → étale L-functions in one step” was overly smooth and has been corrected.
