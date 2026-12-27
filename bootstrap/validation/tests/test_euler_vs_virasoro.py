"""
Mandatory 50-digit mpmath cross-validation tests: Landau-level KMS partition function
versus Euler infinite product / pentagonal series for the c = 1/2 NS fermion character
(bootstrap/validation/euler_vs_virasoro_check.md & artifacts/euler_vs_virasoro_check.py).
"""
import mpmath as mp

WORKING_DPS = 65
TOL = mp.mpf("1e-50")


def _chi_landau(beta, n_max=300):
    tau = mp.mpc(0, beta) / (2 * mp.pi)
    q = mp.exp(2 * mp.pi * 1j * tau)
    prod_val = mp.mpf(1)
    for n in range(n_max + 1):
        prod_val *= 1 + q ** (mp.mpf(n) + mp.mpf("0.5"))
    return (q ** (mp.mpf(-1) / 48)) * prod_val


def _euler_phi(q, k_max=500):
    res = mp.mpf(1)
    qk = q
    for _ in range(1, k_max + 1):
        res *= 1 - qk
        qk *= q
    return res


def _chi_euler(beta, k_max=500):
    tau = mp.mpc(0, beta) / (2 * mp.pi)
    q = mp.exp(2 * mp.pi * 1j * tau)
    return (q ** (mp.mpf(-1) / 48)) * (_euler_phi(q, k_max) ** 2) / (
        _euler_phi(mp.sqrt(q), k_max) * _euler_phi(q * q, k_max)
    )


def _fourier_coeffs_landau(max_q_power=20):
    m_max = 2 * max_q_power
    dp = [mp.mpf(0)] * (m_max + 1)
    dp[0] = mp.mpf(1)
    for n in range(max_q_power + 1):
        step = 2 * n + 1
        if step > m_max:
            break
        for m in range(m_max, step - 1, -1):
            dp[m] += dp[m - step]
    return dp


def _pentagonal_phi_series(m_max, scale=1):
    coeffs = [mp.mpf(0)] * (m_max + 1)
    k = 0
    while True:
        added = False
        for kk in ([0] if k == 0 else [k, -k]):
            exp_t = scale * (kk * (3 * kk - 1) // 2)
            if exp_t <= m_max:
                coeffs[exp_t] += mp.mpf(-1) ** kk
                added = True
        if not added:
            break
        k += 1
    return coeffs


def _series_mul(a, b, m_max):
    out = [mp.mpf(0)] * (m_max + 1)
    for i in range(m_max + 1):
        if a[i] == 0:
            continue
        for j in range(m_max + 1 - i):
            out[i + j] += a[i] * b[j]
    return out


def _series_inv(a, m_max):
    inv = [mp.mpf(0)] * (m_max + 1)
    inv[0] = mp.mpf(1) / a[0]
    for m in range(1, m_max + 1):
        s = mp.mpf(0)
        for k in range(1, m + 1):
            s += a[k] * inv[m - k]
        inv[m] = -s / a[0]
    return inv


def _fourier_coeffs_euler(max_q_power=20):
    m_max = 2 * max_q_power
    phi_t1 = _pentagonal_phi_series(m_max, scale=1)
    phi_t2 = _pentagonal_phi_series(m_max, scale=2)
    phi_t4 = _pentagonal_phi_series(m_max, scale=4)
    num = _series_mul(phi_t2, phi_t2, m_max)
    den = _series_mul(phi_t1, phi_t4, m_max)
    return _series_mul(num, _series_inv(den, m_max), m_max)


def test_landau_vs_euler_numerical_agreement_50_digits():
    with mp.workdps(WORKING_DPS):
        for b in [mp.mpf(1), mp.mpf(2), mp.mpf(4), 2 * mp.pi]:
            val_landau = mp.re(_chi_landau(b))
            val_euler = mp.re(_chi_euler(b))
            diff = abs(val_landau - val_euler)
            assert diff < TOL, f"|Landau - Euler| at beta={b}: {diff}"


def test_q_series_coefficients_up_to_q20_exact():
    with mp.workdps(WORKING_DPS):
        c_landau = _fourier_coeffs_landau(20)
        c_euler = _fourier_coeffs_euler(20)
        assert len(c_landau) == 41 and len(c_euler) == 41
        for m, (cl, ce) in enumerate(zip(c_landau, c_euler)):
            assert abs(cl - ce) < TOL, f"Mismatch at t^{m} (q^{m/2}): {cl} vs {ce}"
            assert int(mp.nint(cl)) == int(mp.nint(ce))


def test_independent_s_invariance_both_representations_50_digits():
    with mp.workdps(WORKING_DPS):
        for b in [mp.mpf(1), mp.mpf(2), mp.mpf(4), 2 * mp.pi]:
            b_dual = 4 * (mp.pi ** 2) / b
            l1, l2 = mp.re(_chi_landau(b)), mp.re(_chi_landau(b_dual))
            e1, e2 = mp.re(_chi_euler(b)), mp.re(_chi_euler(b_dual))

            assert abs(l1 - l2) < TOL, f"Landau S-invariance failed at beta={b}"
            assert abs(e1 - e2) < TOL, f"Euler S-invariance failed at beta={b}"
            assert abs(l1 - e1) < TOL, f"Landau vs Euler mismatch at beta={b}"
            assert abs(l2 - e2) < TOL, f"Dual Landau vs Euler mismatch at beta={b}"
