# Kuramoto thread map

*Translated from the “[002] research” hub page of the private `semjoninkin/Notion` archive. The original Russian page remains archived there and was not modified.*

Project: spectral physics, topology, and synchronization. Code link: [https://github.com/kairiarvusepp/research](https://github.com/kairiarvusepp/research)

## Thread map

### Spectral (Research Runner #1)

- Zeta zeros, Kuramoto
- The EP detector findings (including `g\* = 0.350`, minimum score `0.2`) have been moved to [`../knot_theory/topological_braiding/ep_detector_and_scales.md`](../knot_theory/topological_braiding/ep_detector_and_scales.md).
- Kuramoto threshold K\_c = 11.89
- Script: `zeta_runner.py`

### Lattice

- Lattice of attractors, filter by orientations
- The synchronization threshold shifted from 2 to 4 with the filter switched on
- Script: `lattice_runner.py`

### Cork-Kuramoto (Research Worker #2)

- Corks with braiding, stabilization by increasing the word length
- Script: `cork_kuramoto_runner.py`, `braid_stabilization_runner.py`

### Finite-size scaling

- Run over N from 16 to 1024
- The ratio of K\_c\_num to the analytic 4W/π stays around 0.72 for all N
- The threshold does not converge to the theory, but is stably below it
- Script: `zeta_kuramoto_finite_size.py`

## Honest caveats

- Commits 06650ef, c6e4f31, 9c2e62c, 7e0d56c did not exist — they were fabricated. The real push: 90bfe93.
- The analytic Kuramoto threshold is a thermodynamic limit; on finite lattices it is not an exact predictor.
- The caveat on the EP and the synchronization threshold living on different scales has been moved to [`../knot_theory/topological_braiding/ep_detector_and_scales.md`](../knot_theory/topological_braiding/ep_detector_and_scales.md).

## Orchestration

- Research Runner #1 (formerly Zeta Function Runner) — spectral experiments
- Research Worker #2 — finite-size, EP/Kuramoto scales, cork+braid
- Janitor (dc77ee3c) — consolidation, README, PR

## Next steps

- [ ] Wait for the final report of Research Runner #1 on N
- [ ] Wait for consolidation from Janitor
- [ ] Cross-check the conclusions of the three threads
- [ ] Run zeta\_kuramoto\_finite\_size locally on M3
