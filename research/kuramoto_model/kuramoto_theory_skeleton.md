# Kuramoto: Theory Skeleton

*Translated from `[029] Kuramoto: theory skeleton` (`3fa90e85`) in the private `semjoninkin/Notion` archive. The original Russian page remains archived there and was not modified.*

## 1. Winfree Reduction (1975)

System of $N$ oscillators:

$$\dot{\theta}_j = \omega_j + \frac{K}{N}\sum_{k=1}^{N}\sin(\theta_k - \theta_j)$$

Introduce the **complex order parameter**:

$$r e^{i\psi} = \frac{1}{N}\sum_{j=1}^{N} e^{i\theta_j}$$

- $r \in [0, 1]$ — synchronization measure ($0 =$ complete chaos, $1 =$ all in phase)
- $\psi$ — mean phase of the ensemble

Each oscillator obeys:

$$\dot{\theta}_j = \omega_j + Kr\sin(\psi - \theta_j)$$

## 2. Closure: Self-Consistent Equation

$r$ is expressed through the distribution of locked oscillators. In the stationary state:

$$r = \int_{-Kr}^{Kr} \cos\theta\, g(\omega)\,d\omega$$

where $g(\omega)$ is the frequency distribution and $\theta = \arcsin(\omega / Kr)$.

### Lorentzian (Winfree)

$$g(\omega) = \frac{1}{\pi}\frac{\sigma}{\omega^2 + \sigma^2}$$

$$r = \sqrt{1 - \frac{2\sigma}{K}}, \quad K_c = 2\sigma$$

### Gaussian

$$g(\omega) = \frac{1}{\sqrt{2\pi}\sigma} e^{-\omega^2 / (2\sigma^2)}$$

$$K_c = \frac{2\sigma}{\sqrt{\pi}}$$

For $\sigma = 1$: $K_c \approx 1.128$.

## 3. Ott–Antonsen Ansatz

For a Lorentzian $g$, the infinite hierarchy of moments closes at the first moment. Exact dimensionality reduction: instead of $N$ equations, there are $2$ ($r$ and $\psi$).

## 4. Finite $N$

Fluctuations of order $1/\sqrt{N}$ smear the threshold. For $N = 100$ it is roughly $1.5\text{–}2.5$; for $N = 1000$ it lies closer to the theoretical value.

## 5. Numerical Checks to Run

- Table of $r(K)$ for fixed $N$
- $K_c(N)$ — threshold trend
- Comparison of Lorentzian and Gaussian distributions on the same axes

## Cross-References

- **Skyrmionic M-theory — draft** (`[033]` in the private `semjoninkin/Notion` archive, pending migration; see also [`../hopfionic_string_theory/skyrmionic_string_theory/README.md`](../hopfionic_string_theory/skyrmionic_string_theory/README.md)): notes that the way spaces twist is dictated by the phase shift from the Kuramoto model.
- Follow-up note to discuss: **chimera states** and their relation to the phase shift.
- [`./kuramoto_compilation.md`](./kuramoto_compilation.md) — full Kuramoto compilation and route to K-theory (`[001]`).
- [`./kuramoto_thread_map.md`](./kuramoto_thread_map.md) — Kuramoto thread map (`[002] research`).
