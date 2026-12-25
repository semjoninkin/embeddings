# [028] Second check: Euler versus Virasoro

## Стартовый контекст
1. **Гипотеза:** характер свободного фермиона Вирасоро при $c = 1/2$ можно вычислить двумя независимыми способами:
    - **(а) через уровни Ландау и КМС-статсумму:** сумма по спектру уровней Ландау $E_n = \hbar\omega(n + 1/2)$ при модулярном параметре $\tau = i\beta/(2\pi)$ ($q = e^{2\pi i\tau} = e^{-\beta}$);
    - **(б) через бесконечное произведение Эйлера** (и/или разложение по модулярным функциям Эйлера–Якоби $\phi(q) = \prod_{k=1}^{\infty}(1 - q^k)$ и $\eta(\tau)$).
    - Если коэффициенты и значения обоих представлений совпадут на высокой точности — мост между физическим спектром уровней Ландау и характером Вирасоро при $c = 1/2$ подтверждён с двух сторон.
2. **План:** сначала зафиксировать гипотезу на этой странице, затем написать и выполнить код независимой численной проверки.
3. **Открытый вопрос:** совпадут ли два представления на 30 знаках точности?
## Скрипт: Эйлер versus Вирасоро (два независимых вычисления характера фермиона c = 1/2)
```python
"""
Second check: Euler versus Virasoro (c = 1/2 free NS fermion character)
Two genuinely independent computations at 30-digit precision (mpmath):
  1) Landau-level KMS grand canonical partition function:
     chi_Landau(tau) = q^(-1/48) * prod_{n=0}^{N_max} (1 + q^(n + 1/2)),
     with Fourier coefficients via Pauli occupation numbers (0/1 per level E_n = n + 1/2).
  2) Euler infinite product / Dedekind eta representation:
     chi_Euler(tau) = q^(-1/48) * phi(q)^2 / (phi(q^(1/2)) * phi(q^2))
                    = eta(tau)^2 / (eta(tau/2) * eta(2*tau)),
     where phi(q) = prod_{k=1}^{inf} (1 - q^k), with Fourier coefficients via
     Euler's pentagonal number theorem.
"""
import mpmath as mp

mp.mp.dps = 35  # 35 internal digits, print 30 digits


def chi_landau(beta, n_max=300):
    """KMS partition function of Landau levels E_n = n + 1/2 at tau = i*beta/(2*pi)."""
    tau = mp.mpc(0, beta) / (2 * mp.pi)
    q = mp.exp(2 * mp.pi * 1j * tau)  # = exp(-beta)
    prod_val = mp.mpf(1)
    for n in range(n_max + 1):
        prod_val *= 1 + q ** (mp.mpf(n) + mp.mpf("0.5"))
    return (q ** (mp.mpf(-1) / 48)) * prod_val


def euler_phi(q, k_max=400):
    """Euler function phi(q) = prod_{k=1}^{k_max} (1 - q^k)."""
    res = mp.mpf(1)
    qk = q
    for _ in range(1, k_max + 1):
        res *= 1 - qk
        qk *= q
    return res


def chi_euler(beta, k_max=400):
    """Free NS fermion character via Euler infinite product phi(q)^2 / (phi(q^(1/2)) * phi(q^2))."""
    tau = mp.mpc(0, beta) / (2 * mp.pi)
    q = mp.exp(2 * mp.pi * 1j * tau)
    q_half = mp.sqrt(q)
    q_sq = q * q
    return (q ** (mp.mpf(-1) / 48)) * (euler_phi(q, k_max) ** 2) / (
        euler_phi(q_half, k_max) * euler_phi(q_sq, k_max)
    )


def fourier_coeffs_landau(max_q_power=20):
    """
    Exact q-series coefficients of prod_{n=0}^inf (1 + q^(n+1/2)) up to q^max_q_power,
    indexed by m = 0..2*max_q_power corresponding to t^m = q^(m/2),
    computed by Pauli occupation DP over Landau levels E_n = (2n+1)/2.
    """
    M = 2 * max_q_power
    dp = [mp.mpf(0)] * (M + 1)
    dp[0] = mp.mpf(1)
    for n in range(max_q_power + 1):
        step = 2 * n + 1  # exponent in t = q^(1/2)
        if step > M:
            break
        for m in range(M, step - 1, -1):
            dp[m] += dp[m - step]
    return dp


def pentagonal_phi_series(M, scale=1):
    """
    Series for phi(t^scale) = sum_{k=-inf}^{inf} (-1)^k t^(scale * k*(3k-1)/2)
    truncated at t^M.
    """
    c = [mp.mpf(0)] * (M + 1)
    k = 0
    while True:
        added = False
        for kk in ([0] if k == 0 else [k, -k]):
            exp_t = scale * (kk * (3 * kk - 1) // 2)
            if exp_t <= M:
                c[exp_t] += mp.mpf(-1) ** kk
                added = True
        if not added:
            break
        k += 1
    return c


def series_mul(a, b, M):
    out = [mp.mpf(0)] * (M + 1)
    for i in range(M + 1):
        if a[i] == 0:
            continue
        for j in range(M + 1 - i):
            out[i + j] += a[i] * b[j]
    return out


def series_inv(a, M):
    """Inverse of formal power series a(t) with a[0] = 1 up to t^M."""
    inv = [mp.mpf(0)] * (M + 1)
    inv[0] = mp.mpf(1) / a[0]
    for m in range(1, M + 1):
        s = mp.mpf(0)
        for k in range(1, m + 1):
            s += a[k] * inv[m - k]
        inv[m] = -s / a[0]
    return inv


def fourier_coeffs_euler(max_q_power=20):
    """
    q-series coefficients of phi(q)^2 / (phi(q^(1/2)) * phi(q^2)) up to q^max_q_power
    in t = q^(1/2) (m = 0..2*max_q_power), computed purely from Euler's pentagonal series.
    """
    M = 2 * max_q_power
    phi_t1 = pentagonal_phi_series(M, scale=1)  # phi(q^(1/2))
    phi_t2 = pentagonal_phi_series(M, scale=2)  # phi(q)
    phi_t4 = pentagonal_phi_series(M, scale=4)  # phi(q^2)
    num = series_mul(phi_t2, phi_t2, M)
    den = series_mul(phi_t1, phi_t4, M)
    return series_mul(num, series_inv(den, M), M)


if __name__ == "__main__":
    print("=== 1 & 2. Numerical comparison at beta = 1 (30 digits) ===")
    beta = mp.mpf(1)
    val_landau = mp.re(chi_landau(beta))
    val_euler = mp.re(chi_euler(beta))
    diff_val = abs(val_landau - val_euler)
    print(f"chi_Landau(beta=1) = {mp.nstr(val_landau, 30)}")
    print(f"chi_Euler (beta=1) = {mp.nstr(val_euler, 30)}")
    print(f"|diff|             = {mp.nstr(diff_val, 6)}")

    print("\n=== 3. Fourier (q-series) coefficients up to q^20 (m = 0..40 in q^(m/2)) ===")
    c_landau = fourier_coeffs_landau(20)
    c_euler = fourier_coeffs_euler(20)
    max_coeff_diff = max(abs(a - b) for a, b in zip(c_landau, c_euler))
    for m in range(0, 41, 2):
        q_pow = m // 2
        print(
            f"q^{q_pow:2d}: Landau={int(mp.nint(c_landau[m])):6d}, "
            f"Euler={mp.nstr(c_euler[m], 30)}, diff={mp.nstr(abs(c_landau[m]-c_euler[m]), 6)}"
        )
    print(f"Max |c_Landau - c_Euler| across all 41 terms (q^0 .. q^20): {mp.nstr(max_coeff_diff, 6)}")

    print("\n=== 4. S-invariance (tau -> -1/tau, i.e. beta -> 4*pi^2/beta) ===")
    for b in [mp.mpf(1), mp.mpf(2), mp.mpf(4), 2 * mp.pi]:
        b_dual = 4 * (mp.pi ** 2) / b
        l1, l2 = mp.re(chi_landau(b)), mp.re(chi_landau(b_dual))
        e1, e2 = mp.re(chi_euler(b)), mp.re(chi_euler(b_dual))
        print(
            f"beta={mp.nstr(b, 6)}: "
            f"|L(tau)-L(-1/tau)|={mp.nstr(abs(l1-l2), 6)}, "
            f"|E(tau)-E(-1/tau)|={mp.nstr(abs(e1-e2), 6)}, "
            f"|L(tau)-E(tau)|={mp.nstr(abs(l1-e1), 6)}"
        )
```
## Результат прогона
*(Статус:* ***ПОДТВЕРЖДЁННАЯ ПРОВЕРКА****, 19 декабря 2026,* `mpmath`*, 30 знаков,* `/workspace/euler_vs_virasoro_check.py`*.)*
1. **Совпадение двух независимых вычислений (**$c = 1/2$**):**
    - При $\beta = 1$ ($\tau = i/(2\pi)$):
        - КМС-статсумма уровней Ландау $E_n = n + 1/2$: `2.27610815771497889922157254961`
        - Бесконечное произведение Эйлера $\phi(q)^2 / (\phi(q^{1/2})\,\phi(q^2))$: `2.27610815771497889922157254961`
        - Расхождение: `9.03 × 10⁻³⁶` (полное совпадение на всех 30 знаках).
    - **Коэффициенты Фурье (ряд по** $q$ **до порядка** $q^{20}$**, все 41 полуцелый член** $q^0, q^{1/2}, \dots, q^{20}$**):** максимальное расхождение между заполнением Паули по уровням Ландау и пентагональным рядом Эйлера равно `0.0` (точное совпадение: $q^0 \to 1$, $q^1 \to 0$, $q^2 \to 1$, $q^3 \to 1$, $q^4 \to 2$, $q^5 \to 2$, ..., $q^{10} \to 7$, ..., $q^{20} \to 46$).
2. $S$**-инвариантность** $\tau \to -1/\tau$ **(**$\beta \to 4\pi^2/\beta$**):** подтверждена для обоих выражений с точностью лучше `10⁻³⁰` (фактически до `1.8 × 10⁻³⁵` при $\beta = 1, 2, 4, 2\pi$).
3. **Вердикт:** мост между спектром уровней Ландау и характером Вирасоро при $c = 1/2$ подтверждён с двух независимых сторон — алгебраической (Эйлер) и спектральной (Ландау). Гипотеза страницы пройдена.
