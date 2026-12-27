# Second check: Euler versus Virasoro

`[028] Second check: Euler versus Virasoro` (`43b90e85`)

*Translated from `[028] Second check: Euler versus Virasoro` (`43b90e85`) in the private `semjoninkin/Notion` archive. The original page remains archived there and was not modified.*

## Starting context

1. **Hypothesis:** the character of the free Virasoro fermion at $c = 1/2$ can be computed in two independent ways:
    - **(a) through Landau levels and the KMS partition function:** a sum over the spectrum of Landau levels $E_n = \hbar\omega(n + 1/2)$ at the modular parameter $\tau = i\beta/(2\pi)$ ($q = e^{2\pi i\tau} = e^{-\beta}$);
    - **(b) through the Euler infinite product** (and/or the expansion in the Euler–Jacobi modular functions $\phi(q) = \prod_{k=1}^{\infty}(1 - q^k)$ and $\eta(\tau)$).
    - If the coefficients and the values of both representations coincide at high precision, the bridge between the physical spectrum of Landau levels and the Virasoro character at $c = 1/2$ is confirmed from both sides.
2. **Plan:** first record the hypothesis on this page, then write and run code for an independent numerical check.
3. **Open question:** will the two representations coincide at 30 digits of precision?

## Script: Euler versus Virasoro (two independent computations of the c = 1/2 fermion character)

**Script.** The embedded Python script of the original page is kept as a separate file: [`euler_vs_virasoro_check.py`](./artifacts/euler_vs_virasoro_check.py). It carries out two genuinely independent computations at 30-digit precision (`mpmath`): (1) the Landau-level KMS grand canonical partition function $\chi_{\mathrm{Landau}}(\tau) = q^{-1/48}\prod_{n=0}^{N_{\max}}(1 + q^{n + 1/2})$, with Fourier coefficients via Pauli occupation numbers (0/1 per level $E_n = n + 1/2$); (2) the Euler infinite product / Dedekind eta representation $\chi_{\mathrm{Euler}}(\tau) = q^{-1/48}\,\phi(q)^2 / (\phi(q^{1/2})\,\phi(q^2)) = \eta(\tau)^2 / (\eta(\tau/2)\,\eta(2\tau))$, where $\phi(q) = \prod_{k=1}^{\infty}(1 - q^k)$, with Fourier coefficients via Euler’s pentagonal number theorem. It compares the values at $\beta = 1$, the $q$-series coefficients up to $q^{20}$, and the $S$-invariance $\tau \to -1/\tau$.

[`euler_vs_virasoro_check.py`](./artifacts/euler_vs_virasoro_check.py)

## Run result

*(Status:* ***CONFIRMED VERIFICATION****, December 19, 2026,* `mpmath`*, 30 digits,* `/workspace/euler_vs_virasoro_check.py`*.)*

1. **Coincidence of the two independent computations (**$c = 1/2$**):**
    - At $\beta = 1$ ($\tau = i/(2\pi)$):
        - KMS partition function of Landau levels $E_n = n + 1/2$: `2.27610815771497889922157254961`
        - Euler infinite product $\phi(q)^2 / (\phi(q^{1/2})\,\phi(q^2))$: `2.27610815771497889922157254961`
        - Discrepancy: `9.03 × 10⁻³⁶` (complete coincidence in all 30 digits).
    - **Fourier coefficients (the** $q$**-series up to order** $q^{20}$**, all 41 half-integer terms** $q^0, q^{1/2}, \dots, q^{20}$**):** the maximum discrepancy between the Pauli filling over Landau levels and Euler’s pentagonal series is `0.0` (exact coincidence: $q^0 \to 1$, $q^1 \to 0$, $q^2 \to 1$, $q^3 \to 1$, $q^4 \to 2$, $q^5 \to 2$, ..., $q^{10} \to 7$, ..., $q^{20} \to 46$).
2. $S$**-invariance** $\tau \to -1/\tau$ **(**$\beta \to 4\pi^2/\beta$**):** confirmed for both expressions to an accuracy better than `10⁻³⁰` (in fact down to `1.8 × 10⁻³⁵` at $\beta = 1, 2, 4, 2\pi$).
3. **Verdict:** the bridge between the spectrum of Landau levels and the Virasoro character at $c = 1/2$ is confirmed from two independent sides — the algebraic one (Euler) and the spectral one (Landau). The hypothesis of the page is passed.
