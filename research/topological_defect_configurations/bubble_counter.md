# Bubble counter

*(unverified note)* Working hypothesis: the bubble counter in my model and the counter of conformations of a polymer chain in Bianchi (“Black Hole Entropy, Loop Gravity, and Polymer Physics”, 2010, `arXiv:1011.5628`) are presumably representations of one and the same mathematical object: both count the shapes of the tessellation, not its contents. The isomorphism is not proved; this is an assumption.

## Tessellation on the other side of the fiber

*(unverified note)* To avoid Kuramoto desynchronization, the tessellation must be done on the other side of the fiber, so that the branched covering does not tear.
This is the same as trying to reassemble entropy once it has already dissipated: it cannot be reassembled, so the initial parameters must be set correctly from the start. The bubble counter is precisely such an initial parameter: it fixes how many pieces of entropy are admissible before they dissipate. Connection with monodromy: if the representation π₁ → S(d) is specified incorrectly, the covering falls apart into components, and no tessellation will glue it back together.

## Erdős–Rényi and transitivity of monodromy

A covering of P¹ of degree d with simple branching, b branch points, a transposition above each. Graph: d vertices (sheets), b edges (transpositions). Transitivity of monodromy ⇔ connectedness of the graph ⇔ the covering is connected; then the monodromy group is all of S(d).
This is the Erdős–Rényi multigraph process: a giant component at b ≈ d/2; full connectivity at b ≈ (d/2)(log d + c).
By Riemann–Hurwitz, a connected covering needs at least b = 2d − 2 (genus 0), whereas random transpositions connect the covering only at genus \~ (d/4)·log d — randomness is spent on the genus.
Schramm: a giant cycle in a product of random transpositions appears after approximately d/2 steps (`arXiv:math/0404356`).

## Percolation and transitivity

Loss of transitivity of the monodromy of a covering with simple branching is literally a question of connectedness of the transposition graph (d vertices = sheets, b edges = transpositions): the covering falls apart into components exactly when the graph loses connectedness. This is the same picture as bond percolation: bonds are destroyed at random, and a giant component appears at a critical density. For random transpositions the thresholds are known from Erdős–Rényi: a giant component at b ≈ d/2, full connectivity at b ≈ (d/2)(log d + c).
The closest known result to “larger, but more fragile” is the incipient infinite cluster at the critical density p\_c: it is fractal, held together by Casson handles, and the removal of a single such handle breaks it (Kesten 1986; Hara–Slade, `arXiv:math-ph/9805023`). No work directly calls the monodromy-transitivity transition “percolation”; no connection of percolation with the Hitchin fibration or spectral coverings has been found. Google Scholar was not checked; an omission is possible.

## Relational Thermodynamics

*(unverified note)* Main idea: entropy is not a property of a system, but a property of comparison. How much semantic information is needed to distinguish one configuration from another.
Plan: develop this starting from E7, and then move toward SL(2,Z).
Connection with the sections above: percolation and transitivity of monodromy; tubes that converge and diverge in the holes; Kuramoto on random lifts near the transitivity threshold. Comparing two configurations here is a question of which sheets and which pairs of holes are connected, not of how many there are.
