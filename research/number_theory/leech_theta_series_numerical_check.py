import mpmath as mp

mp.mp.dps = 30

N_MAX = 11
N_FULL = 200

# 1) Computation of tau(n) from Delta(q) = q * prod_{k>=1} (1 - q^k)^24
coeffs = [0] * (N_FULL + 1)
coeffs[0] = 1
for k in range(1, N_FULL + 1):
    for _ in range(24):
        for i in range(N_FULL, k - 1, -1):
            coeffs[i] -= coeffs[i - k]

tau = {n: coeffs[n - 1] for n in range(1, N_FULL + 1)}

def sigma11(n):
    return sum(d**11 for d in range(1, n + 1) if n % d == 0)

# 2) Coefficients of the Leech theta series: N_{2n} = (65520/691) * (sigma_11(n) - tau(n))
N_leech = {0: 1}
for n in range(1, N_MAX + 1):
    num = 65520 * (sigma11(n) - tau[n])
    assert num % 691 == 0
    N_leech[n] = num // 691

# 3) Check of the L-identity at s = 14
s = mp.mpf(14)
lhs_10 = sum(mp.mpf(N_leech[n]) * mp.power(n, -s) for n in range(1, 11))
lhs_10_nz = sum(mp.mpf(N_leech[n]) * mp.power(n, -s) for n in range(2, 12))
rhs_10_trunc = sum(
    (mp.mpf(65520) / mp.mpf(691)) * (mp.mpf(sigma11(n)) - mp.mpf(tau[n])) * mp.power(n, -s)
    for n in range(1, 11)
)
L_delta_exact = sum(mp.mpf(tau[n]) * mp.power(n, -s) for n in range(1, N_FULL + 1))
rhs_exact = (mp.mpf(65520) / mp.mpf(691)) * (mp.zeta(s) * mp.zeta(s - 11) - L_delta_exact)
lhs_200 = sum(
    mp.mpf(65520 * (sigma11(n) - tau[n]) // 691) * mp.power(n, -s)
    for n in range(1, N_FULL + 1)
)

print("rhs_exact    =", mp.nstr(rhs_exact, 25))
print("lhs_10_nz    =", mp.nstr(lhs_10_nz, 25))
print("rel_err_10nz =", mp.nstr(abs(lhs_10_nz - rhs_exact) / abs(rhs_exact), 6))
print("lhs_200      =", mp.nstr(lhs_200, 25))
print("rel_err_200  =", mp.nstr(abs(lhs_200 - rhs_exact) / abs(rhs_exact), 6))
print("diff_n<=10   =", mp.nstr(abs(lhs_10 - rhs_10_trunc), 6))
