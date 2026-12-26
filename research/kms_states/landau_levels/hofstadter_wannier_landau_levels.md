# Hofstadter, Wannier, Landau levels

## Landau levels
A magnetic field perpendicular to the plane quantizes the electron orbits: the continuous spectrum becomes a discrete energy ladder. This is the basis of the quantum Hall effect.
## Hofstadter model
The magnetic field is built into the lattice through the Peierls phase: the wave functions of neighboring sites acquire a phase factor proportional to the flux through a cell. At a rational flux ($p/q$) the spectrum splits into $q$ subbands — the fractal “Hofstadter butterfly”, self-similar at every scale. Landau levels on a lattice are the same ladder in the form of a butterfly.
## Wannier centers and Chern numbers
The eigenvalues of the Wilson loop of the Berry connection give the Wannier centers. The Berry phase is the local rotation of the wave function along a loop; the Chern number is how many rotations accumulate over the Brillouin zone (the integral of the Berry curvature over the zone, divided by $2\pi$).
In the Hofstadter model this is related to the shift of the Wannier centers. According to [Huang, Arovas, arXiv:1201.0733](https://arxiv.org/abs/1201.0733) (published as *Phys. Rev. B* **86**, 245109, 2012, [DOI:10.1103/PhysRevB.86.245109](https://doi.org/10.1103/PhysRevB.86.245109)): for a single band the $y$-Wannier center equals the Berry phase $\gamma_n(k_x)/2\pi$, and the Chern number of the band is *minus* the winding of this phase over the cycle $k_x \in [0, 2\pi]$. Therefore the center of band $n$ shifts by $-C_n$ magnetic cells per period; the total shift of all (inequivalent) Wannier centers equals the sum of the Chern numbers of the occupied bands (with sign).
## Connection to “Iterator”
🌀 Working hypothesis, not verified.
Landau levels, the Hofstadter butterfly, Wannier and Chern are one object in three languages: spectrum, lattice, topology. Compactification: extra dimensions curl up into defects; at saturation above the threshold the patterns merge into a single level.
Open question: the connection of Landau levels with saturation and destructive interference. This is the same narrow gap as on the page [\[016\] Iterator](../../virtual_reflection_theory/iterator.md): “saturation sets the Chern number of the saturated system”.
## Connection to Thompson’s group V
The section “Connection to Thompson’s group V” has been moved to [`../../group_theory/thompson_group/thompson_group_v_hofstadter_butterfly.md`](../../group_theory/thompson_group/thompson_group_v_hofstadter_butterfly.md).
## Quadratic modulation and self-synchronization
Quadratic modulation: the signal is multiplied by itself, and new harmonics are born from this — the pattern synchronizes itself, without an external blueprint. This is self-synchronization at a single scale.
But quadratic modulation is not enough: the Hofstadter butterfly is a fractal pattern, self-similar at every scale. What is needed is not a single multiplication step, but a fractal structure that recognizes itself at a new level — like a self-referential analysis function that does not count harmonics but recognizes them.
🌀 Working hypothesis, not verified. The butterfly as a recognized pattern, not a constructed object. A system with self-similarity as an axiom at some point sees: “this is the same structure at another scale” — and the butterfly arises as recognition.
Open question: how to build a mechanism in which quadratic modulation generates the fractal spectrum of the butterfly, and not only new harmonics.
## Exceptional points and fractal awareness
The section “Exceptional points and fractal awareness” has been moved to [`../../knot_theory/topological_braiding/exceptional_points_fractal_awareness.md`](../../knot_theory/topological_braiding/exceptional_points_fractal_awareness.md).
