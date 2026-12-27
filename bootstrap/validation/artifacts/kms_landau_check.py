"""
Primary check: KMS states of Landau levels and the c = 1/2 free NS fermion
Virasoro character, evaluated at 50-digit precision (mp.dps = 65 internal).
"""
import mpmath as mp

WORKING_DPS = 65


def car_operators():
    """Return 2x2 matrix representation (a, a^dag) of a single-mode CAR algebra."""
    a = mp.matrix([[0, 1], [0, 0]])
    adag = mp.matrix([[0, 0], [1, 0]])
    return a, adag


def occupation_number(beta, n):
    """Fermi-Dirac occupation number omega_beta(a_n^dag a_n) for E_n = n + 1/2."""
    en = mp.mpf(n) + mp.mpf("0.5")
    return 1 / (mp.exp(beta * en) + 1)


def single_mode_rho(beta, n):
    """Gibbs / KMS density matrix rho_{beta, n} for Landau level E_n = n + 1/2."""
    en = mp.mpf(n) + mp.mpf("0.5")
    zn = 1 + mp.exp(-beta * en)
    return mp.matrix([[1 / zn, 0], [0, mp.exp(-beta * en) / zn]])


def kms_max_error(beta, n_levels=10):
    """Max |omega_beta(A * alpha_{i*beta}(B)) - omega_beta(B * A)| over n = 0..n_levels-1."""
    a, adag = car_operators()
    max_err = mp.mpf(0)
    for n in range(n_levels):
        en = mp.mpf(n) + mp.mpf("0.5")
        rho = single_mode_rho(beta, n)
        alpha_ib_a = mp.exp(beta * en) * a
        alpha_ib_adag = mp.exp(-beta * en) * adag
        lhs1 = mp.fsum((rho * adag * alpha_ib_a)[i, i] for i in range(2))
        rhs1 = mp.fsum((rho * a * adag)[i, i] for i in range(2))
        lhs2 = mp.fsum((rho * a * alpha_ib_adag)[i, i] for i in range(2))
        rhs2 = mp.fsum((rho * adag * a)[i, i] for i in range(2))
        max_err = max(max_err, abs(lhs1 - rhs1), abs(lhs2 - rhs2))
    return max_err


def tomita_takesaki_delta_diag(beta, n=0):
    """Diagonal of the Tomita-Takesaki modular operator Delta_n = rho otimes rho^{-1}."""
    rho = single_mode_rho(beta, n)
    p0, p1 = rho[0, 0], rho[1, 1]
    return [p0 / p0, p0 / p1, p1 / p0, p1 / p1]


def chi_NS(tau, N=600):
    """
    Free NS fermion Virasoro character (c = 1/2):
      chi_NS(tau) = exp(-2*pi*i*tau / 48) * prod_{n>=0} (1 + exp(2*pi*i*tau*(n + 1/2))).
    Uses the analytic prefactor exp(-2*pi*i*tau / 48) so T^2: tau -> tau + 2
    preserves the exact phase exp(-i*pi / 12).
    """
    prod = mp.mpf(1)
    cutoff = mp.mpf("1e-62")
    for n in range(N):
        term = mp.exp(2j * mp.pi * tau * (mp.mpf(n) + mp.mpf("0.5")))
        if abs(term) < cutoff:
            break
        prod *= 1 + term
    return mp.exp(-2j * mp.pi * tau / 48) * prod


def main():
    with mp.workdps(WORKING_DPS):
        betas = [mp.mpf(1), mp.mpf(2), mp.mpf(4)]
        print("1. Occupation numbers omega_beta(a_n^dag a_n) = 1 / (exp(beta*E_n) + 1):")
        for n in range(10):
            en = mp.mpf(n) + mp.mpf("0.5")
            vals = [occupation_number(b, n) for b in betas]
            print(
                f"  n={n:2d}, E_n={mp.nstr(en, 4):>4s}: "
                + " | ".join(f"b={int(b)}:{mp.nstr(v, 14)}" for b, v in zip(betas, vals))
            )

        a, adag = car_operators()
        print("\n2. CAR check ||{a, a^dag} - I|| =", mp.nstr(mp.norm(a * adag + adag * a - mp.eye(2)), 6))
        for b in betas:
            print(f"  beta={int(b)}: max KMS error (n=0..9) = {mp.nstr(kms_max_error(b, 10), 6)}")

        delta_0 = tomita_takesaki_delta_diag(mp.mpf(1), n=0)
        print("  Tomita-Takesaki Delta_0 (n=0, beta=1) diag =", [mp.nstr(x, 10) for x in delta_0])

        print("\n3. S-invariance & T^2 phase for tau = i*beta/(2*pi) (50-digit check):")
        phase_t2 = mp.exp(-1j * mp.pi / 12)
        for b in [mp.mpf(1), mp.mpf(2), mp.mpf(4), 2 * mp.pi]:
            tau = 1j * b / (2 * mp.pi)
            z1 = chi_NS(tau)
            zs = chi_NS(-1 / tau)
            zt2 = chi_NS(tau + 2)
            print(
                f"  beta={mp.nstr(b, 6):>8s}: chi(tau)={mp.nstr(z1.real, 50)}, "
                f"|S-diff|={mp.nstr(abs(z1 - zs), 6)}, "
                f"|T^2-phase-diff|={mp.nstr(abs(zt2 - phase_t2 * z1), 6)}"
            )


if __name__ == "__main__":
    main()
