"""
K3 Surface numerical verification (mpmath, 30 digits):
  1) Yau-Zaslow generating function 1 / Delta(tau) = 1 / eta(tau)^24:
     - exact integer curve counts n_g (g = 0..10) from Euler pentagonal inversion,
     - modular S-transformation Delta(-1/tau) = tau^12 * Delta(tau) to 30+ digits.
  2) Elliptic genus of K3 & Mathieu Moonshine (M_24, c = 6 N = 4 SCFT):
     - Z_K3(tau, z) = 8 * sum_{i=2,3,4} (theta_i(tau, z) / theta_i(tau, 0))^2,
     - Euler characteristic Z_K3(tau, 0) = 24,
     - Extraction of mock modular form H(tau) = q^(-1/8)*(-2 + sum_{n>=1} A_n q^n)
       from Z_K3(tau, z) = 24 * ch_{1/4,0}(tau, z) + H(tau) * theta_1(tau, z)^2 / eta(tau)^3,
       verifying z-independence to 30+ digits and recovering the M_24 multiplicities
       A_1 = 90, A_2 = 462, A_3 = 1540, A_4 = 4554, A_5 = 11592.
"""
import mpmath as mp

mp.mp.dps = 40  # 40 internal digits, report 30 digits


def pentagonal_phi_series(N):
    c = [mp.mpf(0)] * (N + 1)
    k = 0
    while True:
        added = False
        for kk in ([0] if k == 0 else [k, -k]):
            e = kk * (3 * kk - 1) // 2
            if e <= N:
                c[e] += mp.mpf(-1) ** kk
                added = True
        if not added:
            break
        k += 1
    return c


def series_mul(a, b, N):
    out = [mp.mpf(0)] * (N + 1)
    for i in range(N + 1):
        if a[i] == 0:
            continue
        for j in range(N + 1 - i):
            out[i + j] += a[i] * b[j]
    return out


def series_pow(a, p, N):
    res = [mp.mpf(0)] * (N + 1)
    res[0] = mp.mpf(1)
    base = a[:]
    while p > 0:
        if p & 1:
            res = series_mul(res, base, N)
        p >>= 1
        if p:
            base = series_mul(base, base, N)
    return res


def series_inv(a, N):
    inv = [mp.mpf(0)] * (N + 1)
    inv[0] = mp.mpf(1) / a[0]
    for m in range(1, N + 1):
        s = mp.mpf(0)
        for k in range(1, m + 1):
            s += a[k] * inv[m - k]
        inv[m] = -s / a[0]
    return inv


def dedekind_eta(tau, k_max=300):
    q = mp.exp(2 * mp.pi * 1j * tau)
    prod = mp.mpc(1)
    qk = q
    for _ in range(1, k_max + 1):
        prod *= 1 - qk
        qk *= q
    return mp.exp(mp.pi * 1j * tau / 12) * prod


def z_k3(tau, z):
    """Elliptic genus of K3: 8 * sum_{i=2,3,4} (theta_i(pi*z, q_jac) / theta_i(0, q_jac))^2."""
    q_jac = mp.exp(mp.pi * 1j * tau)  # mpmath nome is exp(pi*i*tau)
    u = mp.pi * z
    t2 = mp.jtheta(2, u, q_jac) / mp.jtheta(2, 0, q_jac)
    t3 = mp.jtheta(3, u, q_jac) / mp.jtheta(3, 0, q_jac)
    t4 = mp.jtheta(4, u, q_jac) / mp.jtheta(4, 0, q_jac)
    return 8 * (t2 * t2 + t3 * t3 + t4 * t4)


def ch_massless_n4(tau, z, n_max=50):
    """Massless N=4 (c=6) R-tilde character (Eguchi-Taormina)."""
    q = mp.exp(2 * mp.pi * 1j * tau)
    q_jac = mp.exp(mp.pi * 1j * tau)
    y = mp.exp(2 * mp.pi * 1j * z)
    t1 = mp.jtheta(1, mp.pi * z, q_jac)
    eta3 = dedekind_eta(tau) ** 3
    s = mp.mpc(0)
    for n in range(-n_max, n_max + 1):
        s += ((-1) ** n) * (q ** (mp.mpf(n * (n + 1)) / 2)) * (y ** (n + mp.mpf("0.5"))) / (1 - y * (q ** n))
    return (-1j * t1 / eta3) * s


def mock_H(tau, z):
    q_jac = mp.exp(mp.pi * 1j * tau)
    t1 = mp.jtheta(1, mp.pi * z, q_jac)
    eta3 = dedekind_eta(tau) ** 3
    return (z_k3(tau, z) - 24 * ch_massless_n4(tau, z)) * eta3 / (t1 * t1)


if __name__ == "__main__":
    print("=== 1. Yau-Zaslow: 1 / Delta(tau) = 1 / eta(tau)^24 ===")
    phi = pentagonal_phi_series(10)
    phi24 = series_pow(phi, 24, 10)
    yz = series_inv(phi24, 10)
    for g, val in enumerate(yz):
        print(f"g={g:2d} (q^{g-1:2d}): n_g = {int(mp.nint(val))}")

    for tau in [mp.mpc(0, 1), mp.mpc(0, 2), mp.mpc("0.3", "1.2")]:
        d1 = dedekind_eta(tau) ** 24
        d2 = dedekind_eta(-1 / tau) ** 24
        err = abs(d2 - (tau ** 12) * d1) / abs(d2)
        print(f"S-check Delta(-1/tau) = tau^12 Delta(tau) at tau={tau}: rel_err = {mp.nstr(err, 6)}")

    print("\n=== 2. K3 Elliptic Genus & Mathieu Moonshine (M_24) ===")
    tau_test = mp.mpc(0, "1.3")
    print(f"Z_K3(tau=1.3i, z=0) = {mp.nstr(mp.re(z_k3(tau_test, 0)), 30)}")
    h_z1 = mock_H(tau_test, mp.mpf("0.17"))
    h_z2 = mock_H(tau_test, mp.mpf("0.31"))
    print(f"H(tau=1.3i) at z=0.17: {mp.nstr(mp.re(h_z1), 30)}")
    print(f"H(tau=1.3i) at z=0.31: {mp.nstr(mp.re(h_z2), 30)}")
    print(f"z-independence |H(z1)-H(z2)| = {mp.nstr(abs(h_z1 - h_z2), 6)}")

    y_im = mp.mpf("1.0")
    M_pts = 32
    for n in range(0, 6):
        acc = mp.mpc(0)
        for j in range(M_pts):
            x = mp.mpf(j) / M_pts
            tau_j = mp.mpc(x, y_im)
            val = mp.exp(mp.pi * 1j * tau_j / 4) * mock_H(tau_j, mp.mpf("0.23"))
            acc += val * mp.exp(-2 * mp.pi * 1j * n * x)
        c_n = (acc / M_pts) * mp.exp(2 * mp.pi * n * y_im)
        print(f"A_{n} = {mp.nstr(mp.re(c_n), 30)}  (nearest int: {int(mp.nint(mp.re(c_n)))}, imag: {mp.nstr(abs(mp.im(c_n)), 4)})")
