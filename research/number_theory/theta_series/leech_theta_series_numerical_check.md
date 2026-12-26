# Leech theta series: numerical check

`[024] Leech theta series: numerical check` (`43b90e85`)

*Translated from `[024]` (`43b90e85`) in the private `semjoninkin/Notion` archive. The original Russian page remains archived there and was not modified. The page has no attachments or figures. The embedded Python script (“Full Python code (`mpmath`, 30 digits)”) is kept as a separate file, [`leech_theta_series_numerical_check.py`](./leech_theta_series_numerical_check.py), with its three Russian comments translated into English without altering the code; the page refers to the page “[Hofstadter butterfly](../../kms_states/landau_levels/hofstadter_butterfly.md)” (`[023]`).*

## Context
A separate computational line on the Leech lattice $\Lambda_{24}$ and its coefficients (separate from the page “[Hofstadter butterfly](../../kms_states/landau_levels/hofstadter_butterfly.md)”, devoted to the invariants of the zeros of zeta and the Hofstadter butterfly).
- **Goal:** to generate the theta series of the Leech lattice $\Theta_{\Lambda_{24}}(\tau) = \sum_{n=0}^{\infty} N_{2n} q^n$ from its coefficients and to compare it with the expansion through the Eisenstein series of weight 12 and the Ramanujan cusp form $\Delta$:
$$\Theta_{\Lambda_{24}}(\tau) = E_{12}(\tau) - \frac{65520}{691}\,\Delta(\tau).$$
- **Physical and geometric context:**
    - 24 transverse dimensions of the bosonic string ($26 - 2 = 24$), central charge $c = 24$;
    - the weight of the theta series of the Leech lattice is $24 / 2 = 12$;
    - the Leech lattice as the skeleton and the intersection point of the bosonic construction ($c = 24$) with a higher theory (M-theory).
## Code and verification results
### Correction on the indices
The Leech lattice $\Lambda_{24}$ **has no roots** (no vectors of squared norm 2), therefore $N_2 = 0$:
- $N_0 = 1$
- $N_2 = 0$
- $N_4 = 196\,560$
- $N_6 = 16\,773\,120$
- $N_8 = 398\,034\,000$
- $N_{10} = 4\,629\,381\,120$
- $N_{12} = 34\,417\,656\,000$
For all $n \ge 1$ the numerator $65520(\sigma_{11}(n) - \tau(n))$ is divisible by $691$ exactly, and the coefficients coincide exactly with the expansion $\Theta_{\Lambda_{24}} = E_{12} - \frac{65520}{691}\Delta$ to all 30 digits (difference `0.0` at the same truncation).
### Table of coefficients ($n = 0\dots 11$) and contributions to the $L$-series at $s = 14$
| $n$ | $2n$ | $N_{2n}$ | $\sigma_{11}(n)$ | $\tau(n)$ | Contribution $N_{2n}/n^{14}$ |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | 1 | — | — | — |
| 1 | 2 | 0 | 1 | 1 | `0.0` |
| 2 | 4 | 196 560 | 2 049 | -24 | `11.9970703125` |
| 3 | 6 | 16 773 120 | 177 148 | 252 | `3.50684271631282` |
| 4 | 8 | 398 034 000 | 4 196 353 | -1 472 | `1.48279219865799` |
| 5 | 10 | 4 629 381 120 | 48 828 126 | 4 830 | `0.75847780270080` |
| 6 | 12 | 34 417 656 000 | 362 976 252 | -6 048 | `0.43920146915415` |
| 7 | 14 | 187 489 935 360 | 1 977 326 744 | -16 744 | `0.27644287383562` |
| 8 | 16 | 814 879 774 800 | 8 594 130 945 | 84 480 | `0.18528220944063` |
| 9 | 18 | 2 975 551 488 000 | 31 381 236 757 | -113 643 | `0.13006856157209` |
| 10 | 20 | 9 486 551 299 680 | 100 048 830 174 | -115 920 | `0.09486551299680` |
| 11 | 22 | 27 052 945 920 000 | 285 311 670 612 | 534 612 | `0.07123886181788` |
### Check of the $L$-identity at $s = 14$
$$L(\Theta_{\Lambda_{24}}, s) = \frac{65520}{691}\bigl(\zeta(s)\,\zeta(s-11) - L(\Delta, s)\bigr)$$
- **Exact right-hand side (30 digits):** `19.300187878829346617355`
- **Left-hand side over the first 10 nonzero terms (**$n = 2\dots 11$**):** `18.9422825189887717767744` — relative error `1.85%` (`0.0185441`, the tail of the series $n > 11$, since the terms decrease as $n^{-3}$)
- **Left-hand side at** $N = 200$**:** `19.29900826262184913701549` — relative error `6.11e-5`
- **Difference of the LHS and the RHS at the same truncation** $n \le 10$**:** `0.0`
### Conclusion
The bridge through the Mellin transform and the Ramanujan $L$-function $L(\Delta, s)$ is confirmed numerically.
### Full Python code (`mpmath`, 30 digits)
The embedded Python script is kept as a separate file: [`leech_theta_series_numerical_check.py`](./leech_theta_series_numerical_check.py).
## Unverified hypothesis: $N_4$ and exotic spheres
*Status: an open question for further work.*
The coefficient $N_4 = 196\,560$ of the theta series of the Leech lattice coincides by index with dimension 4, with which the question of exotic spheres is associated (Milnor, the group of exotic spheres $\Theta_n$).
**Hypothesis:** the bridge from $N_4$ to four-dimensional exotic topology may go not only through a coincidence of the number/index, but through a construction — through the action of the Conway group $\mathrm{Co}_0$ on the Leech lattice (on the 196 560 minimal vectors): possibly, the action of this group generates structures related to exotic 4-dimensional topology.
So far this is **unverified**: the connection is only nominal, without an explicit topological construction.
*(Reference clarification for further checking: 196 560 is not the order of the group* $\mathrm{Co}_0$*, which is* $\approx 8{,}3 \times 10^{18}$*, but the size of its orbit of minimal vectors of the Leech lattice; the first exotic spheres of Milnor are in dimension 7,* $\Theta_7 \cong \mathbb{Z}/28\mathbb{Z}$*, and the existence of exotic 4-spheres is the open smooth Poincaré conjecture in 4D, although exotic* $\mathbb{R}^4$ *exist and are related to Casson handles.)*
