# Number theory

This folder collects research notes on **number theory**, including the theta series of the Leech lattice and its $L$-functions. It sits at the top level of [`research/`](../README.md), alongside [`../loop_quantum_gravity/self_dual_gravity/gradual_descent_flag_configurations.md`](../loop_quantum_gravity/self_dual_gravity/gradual_descent_flag_configurations.md), [`../algorithmic_information_theory/lossless_compression/`](../algorithmic_information_theory/lossless_compression/README.md) and the other thematic folders.

## Files

| File | Title | Description |
| --- | --- | --- |
| [`leech_theta_series_numerical_check.md`](./theta_series/leech_theta_series_numerical_check.md) | “Leech theta series: numerical check” | A separate computational line on the Leech lattice $\Lambda_{24}$: generation of its theta series $\Theta_{\Lambda_{24}}(\tau) = \sum_{n=0}^{\infty} N_{2n} q^n$ and comparison with $E_{12}(\tau) - \frac{65520}{691}\,\Delta(\tau)$; the correction on the indices ($N_2 = 0$, since the Leech lattice has no roots); the table of coefficients for $n = 0\dots 11$ and their contributions to the $L$-series at $s = 14$; the numerical check of the $L$-identity $L(\Theta_{\Lambda_{24}}, s) = \frac{65520}{691}\bigl(\zeta(s)\,\zeta(s-11) - L(\Delta, s)\bigr)$ at $s = 14$; and the unverified hypothesis linking $N_4 = 196\,560$ with exotic spheres in dimension 4 through the action of the Conway group $\mathrm{Co}_0$ |
| [`leech_theta_series_numerical_check.py`](./theta_series/leech_theta_series_numerical_check.py) | embedded in [Leech theta series: numerical check](./theta_series/leech_theta_series_numerical_check.md) as “Full Python code (`mpmath`, 30 digits)” | the Python check with `mpmath` (30 digits): Ramanujan’s $\tau(n)$ from $\Delta(q)$, the coefficients $N_{2n}$ of the Leech theta series with the exact divisibility by $691$, and the $L$-identity at $s = 14$ |

## Subsections

- [`./perfectoid_spaces/`](./perfectoid_spaces/README.md) — perfectoid spaces and $p$-adic structures.
- [`./quasi_modular_forms/`](./quasi_modular_forms/README.md) — quasi-modular forms.
- [`./theta_series/`](./theta_series/README.md) — theta series of the Leech lattice.

## Related sections

- [`../kms_states/landau_levels/hofstadter_butterfly.md`](../kms_states/landau_levels/hofstadter_butterfly.md) — Hofstadter butterfly, related to [Leech theta series: numerical check](./theta_series/leech_theta_series_numerical_check.md), with the bridge Virasoro → $L$-functions through the Leech theta series, $E_{12}$, $\Delta$ and $L(\Delta, s)$.
- [`../minimal_surfaces/k3/k3_surface.md`](../minimal_surfaces/k3/k3_surface.md) — K3 Surface, which lists [Leech theta series: numerical check](./theta_series/leech_theta_series_numerical_check.md) among its cross-links to related pages.
- [`../minimal_surfaces/k3/k3_co0_e8_internal_arithmetic.md`](../minimal_surfaces/k3/k3_co0_e8_internal_arithmetic.md) — Internal arithmetic of the K3 / Co₀ / E₈ chain, with the factorization of $N_4 = 196\,560$.
- [`../low_dimensional_topology/exotic_phenomena_dimension_4.md`](../low_dimensional_topology/exotic_phenomena_dimension_4.md) — Exotic Phenomena dimension 4, related to the unverified hypothesis on $N_4$ and exotic spheres.
- [`./quasi_modular_forms/`](quasi_modular_forms/README.md) — quasi-modular forms.
