# Kuramoto: Compilation

*Translated from `[001] Kuramoto: compilation` (`3fa90e85`) in the private `semjoninkin/Notion` archive. The original Russian page remains archived there and was not modified.*

Theory skeleton + route to K-theory. 15 October 2026.

---

## 1. Foundation: Winfree → Kuramoto

**Winfree (1975).** Reduction of the system to a single complex order parameter:

$$r e^{i\psi} = \frac{1}{N}\sum_{j=1}^{N} e^{i\theta_j}$$

Each oscillator obeys:

$$\dot{\theta}_j = \omega_j + Kr\sin(\psi - \theta_j)$$

**Closure.** $r$ is itself expressed through the distribution of locked oscillators → a self-consistent equation.

- **Lorentzian distribution** ($\sigma = 1$): $r = \sqrt{1 - 2\sigma/K}$ → **$K_c = 2\sigma$**. The Ott–Antonsen ansatz closes the infinite hierarchy of moments at the first moment.
- **Gaussian distribution** ($\sigma = 1$): instead of a square root, the Dawson function → **$K_c = 2\sigma/\sqrt{\pi} \approx 1.13$**, in the thermodynamic limit.
- **Finite $N$:** fluctuations of order $1/\sqrt{N}$ smear the threshold upward. $N = 100 \to \sim 1.5\text{–}2.5$; $N = 1000 \to$ closer to theory.

## 2. Algebraic Side

- **Harrington, Schenck, Stillman** — `arXiv:2312.16069`. The Kuramoto ideal in commutative algebra. Solutions lie on a variety; positive-dimensional components are never linearly stable. Segre embedding $\mathbb{P}^1 \times \mathbb{P}^{n-1}$.
- **Chen, Davis, Mehta** — `arXiv:1708.09246`. Counting equilibria via a birationally invariant intersection index on toric varieties. For trees: $2^{n-1}$; for cycles: exact counts.

## 3. Topological Side

- **Bacić, Schaub, Kurths, Witthaut** — `arXiv:2510.05831`. Topological Kuramoto model on cell complexes. Phase-locked states are classified by winding numbers around independent cycles. Nonlinear Kirchhoff conditions. Multistability occurs only if the boundary contains $\ge 5$ cells.
- **Delabays, Coletta, Jacquod** — `arXiv:1512.04266`. Winding numbers on single-loop networks; algebraic bound on the number of stable solutions.
- **Bastidas (2024).** Self-organized Kuramoto fields → quantum spin chains driven into Floquet phases. Topology is governed by **Chern numbers**. The hardest piece of the bridge.

## 4. Route to K-Theory

1. Winding numbers on complexes = classes in **$K_1(T^n) = H_1(S^1)$**. Every trapped cycle is a group element.
2. Dirac operator on the phase configuration space. Index = sum of winding numbers. By Atiyah–Singer, the index = Chern character in K-theory.
3. K-groups of bundles over the torus → **Chern numbers** — matching Bastidas.
4. **Bott periodicity:** $K_1 \to K_0$. The spectrum $KU = BU \times \mathbb{Z}$ with structure maps given by multiplication by the Bott class. K-groups = homotopy groups of the sequence. Not a representation of a spectrum, but the spectrum itself as the definition.

A spectrum compresses homotopies into a single structure — as an automaton compresses transitions into states, but from the opposite side: not a machine, but a trajectory. K-theory does not count; it transports structure.

## 5. Open Questions

- There are no direct papers on “Kuramoto → K-groups”. The bridge goes through topology, not directly through K-groups.
- Motivic homotopy theory — a speculative line via $\mathbb{F}_1$ and tropical geometry. Voevodsky built it for algebraic geometry; there is no direct bridge to synchronization.
- Cohesive HoTT by Schreiber–Shulman (`arXiv:1408.0054`, `1311.1172`, `1310.7930`) — already in `[000] Data References`. This is a hint toward a motive, not a theorem.

## 6. References

*Additional Kuramoto review and synchronization-topology references consolidated from `[000] Data References` (`3f690e85`); papers already cited in Sections 2–5 are not duplicated here.*

- [Synchronization of Heterogeneous Kuramoto Oscillators with Arbitrary Topology](https://arxiv.org/abs/1410.7448) — `arXiv:1410.7448`, Gushchin, Mallada, Tang. Positively invariant sets; computational-analytical bounds exploiting topology.
- [Sufficiently dense Kuramoto networks are globally synchronizing](https://arxiv.org/abs/2105.11406) — `arXiv:2105.11406`, Kassabov, Strogatz, Townsend. Connectivity threshold $\mu_c \le 0.75$; global synchronization regardless of wiring.
- [Synchronisation Properties of Trees in the Kuramoto Model](https://arxiv.org/abs/1210.1273) — `arXiv:1210.1273`, Dekker, Taylor. Closed-form critical coupling for trees.
- [Synchronization of Kuramoto Oscillators via Cutset Projections](https://arxiv.org/abs/1711.03711) — `arXiv:1711.03711`. Kuramoto map; nodal/edge balance; cutset projection theorem.
- [From Kuramoto to Crawford: exploring the onset of synchronization in populations of coupled oscillators](https://mit.edu/jadbabai/www/ESE680/Strogatz_Kuramoto.pdf) — Strogatz, *Physica D* 143 (2000). Review: 25 years from Kuramoto to Crawford; $K_c = 2/(\pi g(0))$.
- [The Kuramoto model: A simple paradigm for synchronization phenomena](https://www.researchgate.net/publication/301232692_The_Kuramoto_model_A_simple_paradigm_for_synchronization_phenomena) — Acebrón et al., *Rev. Mod. Phys.* 77:137 (2005). Comprehensive review; Winfree reduction; order parameter; applications.
- *Kuramoto model of synchronization: equilibrium and nonequilibrium aspects* — Gupta, *J. Stat. Mech.* (2014). Unified framework; inertial and noisy extensions; long-range interaction perspective.
- *Synchronization in the complexified Kuramoto model* — *Nonlinearity* 39(1):015003 (2025). Complex-analytic approach; finite-time blow-up; homoclinic orbits at criticality; exact period for $N = 2$.
- [Exponential synchronization for nonidentical high-dimensional Kuramoto model](https://www.researchgate.net/publication/371978189) — (2023). High-dimensional extensions.
- [Inertia perturbation theory for the inertial Kuramoto model](https://www.researchgate.net/publication/394525064) — Dong (2025). Tikhonov theorem; small-inertia regime; phase velocity determinability.

## 7. Cross-References

- [`./kuramoto_theory_skeleton.md`](./kuramoto_theory_skeleton.md) — standalone equations and numerical test checklist (`[029]`).
- [`./kuramoto_thread_map.md`](./kuramoto_thread_map.md) — Kuramoto thread map (`[002] research`).
- [`../homotopy_theory/motivic_homotopy_theory/k_theory_spectra_route.md`](../homotopy_theory/motivic_homotopy_theory/k_theory_spectra_route.md) — K-theory and spectra route from `[002] research`.
- [`[000] Data References`](../cohesive_homotopy_type_theory/cohesive_hott.md) (`3f690e85`) — consolidated in `../cohesive_homotopy_type_theory/cohesive_hott.md`.
