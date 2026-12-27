import mpmath as mp

mp.mp.dps = 30

# 1. Occupation numbers for n = 0..9 at beta = 1, 2, 4 (E_n = n + 1/2, hbar*omega = 1)
betas = [mp.mpf(1), mp.mpf(2), mp.mpf(4)]
print("1. Occupation numbers omega_beta(a_n^dag a_n) = 1 / (exp(beta*E_n) + 1):")
for n in range(10):
    En = mp.mpf(n) + mp.mpf('0.5')
    vals = [1 / (mp.exp(b * En) + 1) for b in betas]
    print(f"  n={n:2d}, E_n={mp.nstr(En, 4):>4s}: " + " | ".join(f"b={int(b)}:{mp.nstr(v, 14)}" for b, v in zip(betas, vals)))

# 2. CAR operators and KMS condition omega_beta(A * alpha_{i*beta}(B)) == omega_beta(B * A)
a = mp.matrix([[0, 1], [0, 0]])
adag = mp.matrix([[0, 0], [1, 0]])
print("\n2. CAR check ||{a, a^dag} - I|| =", mp.nstr(mp.norm(a * adag + adag * a - mp.eye(2)), 6))

for b in betas:
    max_err = mp.mpf(0)
    for n in range(10):
        En = mp.mpf(n) + mp.mpf('0.5')
        Zn = 1 + mp.exp(-b * En)
        rho = mp.matrix([[1 / Zn, 0], [0, mp.exp(-b * En) / Zn]])
        alpha_ib_a = mp.exp(b * En) * a
        alpha_ib_adag = mp.exp(-b * En) * adag
        lhs1 = mp.fsum((rho * adag * alpha_ib_a)[i, i] for i in range(2))
        rhs1 = mp.fsum((rho * a * adag)[i, i] for i in range(2))
        lhs2 = mp.fsum((rho * a * alpha_ib_adag)[i, i] for i in range(2))
        rhs2 = mp.fsum((rho * adag * a)[i, i] for i in range(2))
        max_err = max(max_err, abs(lhs1 - rhs1), abs(lhs2 - rhs2))
    print(f"  beta={int(b)}: max KMS error (n=0..9) = {mp.nstr(max_err, 6)}")

Delta_0 = mp.diag([1, mp.exp(mp.mpf('0.5')), mp.exp(mp.mpf('-0.5')), 1])
print("  Tomita-Takesaki Delta_0 (n=0, beta=1) diag =", [mp.nstr(Delta_0[i, i], 10) for i in range(4)])

# 3. KMS partition function chi_NS(tau) = q^{-1/48} * prod_{n>=0} (1 + q^{n+1/2}), Virasoro c = 1/2
def chi_NS(tau, N=400):
    q = mp.exp(2j * mp.pi * tau)
    prod = mp.mpf(1)
    for n in range(N):
        term = q**(n + mp.mpf('0.5'))
        if abs(term) < mp.mpf('1e-35'):
            break
        prod *= (1 + term)
    return (q**(mp.mpf('-1')/48)) * prod

print("\n3. S-invariance chi_NS(tau) == chi_NS(-1/tau) for tau = i*beta/(2*pi):")
for b in [mp.mpf(1), mp.mpf(2), mp.mpf(4), 2 * mp.pi]:
    tau = 1j * b / (2 * mp.pi)
    z1 = chi_NS(tau)
    zS = chi_NS(-1 / tau)
    zT2 = chi_NS(tau + 2)
    print(f"  beta={mp.nstr(b, 6):>8s}: chi(tau)={mp.nstr(z1.real, 18)}, |S-diff|={mp.nstr(abs(z1 - zS), 6)}, ||T^2|-|id||={mp.nstr(abs(abs(zT2) - abs(z1)), 6)}")
