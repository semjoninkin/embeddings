"""
Mandatory 50-digit mpmath validation tests for the c = 1/2 KMS / Virasoro character
(bootstrap/validation/kms_character_check.md & artifacts/kms_landau_check.py).
"""
import mpmath as mp

WORKING_DPS = 65
TOL = mp.mpf("1e-50")


def _chi_ns(tau, n_max=600):
    q = mp.exp(2j * mp.pi * tau)
    prod = mp.mpf(1)
    cutoff = mp.mpf("1e-62")
    for n in range(n_max):
        term = q ** (mp.mpf(n) + mp.mpf("0.5"))
        if abs(term) < cutoff:
            break
        prod *= 1 + term
    return (q ** (mp.mpf(-1) / 48)) * prod


def test_car_relations_and_kms_condition_50_digits():
    with mp.workdps(WORKING_DPS):
        a = mp.matrix([[0, 1], [0, 0]])
        adag = mp.matrix([[0, 0], [1, 0]])

        assert mp.norm(a * adag + adag * a - mp.eye(2)) < TOL
        assert mp.norm(a * a) < TOL
        assert mp.norm(adag * adag) < TOL

        for b in [mp.mpf(1), mp.mpf(2), mp.mpf(4)]:
            max_err = mp.mpf(0)
            for n in range(10):
                en = mp.mpf(n) + mp.mpf("0.5")
                zn = 1 + mp.exp(-b * en)
                rho = mp.matrix([[1 / zn, 0], [0, mp.exp(-b * en) / zn]])
                alpha_ib_a = mp.exp(b * en) * a
                alpha_ib_adag = mp.exp(-b * en) * adag

                lhs1 = mp.fsum((rho * adag * alpha_ib_a)[i, i] for i in range(2))
                rhs1 = mp.fsum((rho * a * adag)[i, i] for i in range(2))
                lhs2 = mp.fsum((rho * a * alpha_ib_adag)[i, i] for i in range(2))
                rhs2 = mp.fsum((rho * adag * a)[i, i] for i in range(2))
                max_err = max(max_err, abs(lhs1 - rhs1), abs(lhs2 - rhs2))

            assert max_err < TOL, f"KMS error at beta={b}: {max_err}"


def test_occupation_numbers_and_tomita_takesaki_delta_50_digits():
    with mp.workdps(WORKING_DPS):
        a = mp.matrix([[0, 1], [0, 0]])
        adag = mp.matrix([[0, 0], [1, 0]])
        num_op = adag * a

        for b in [mp.mpf(1), mp.mpf(2), mp.mpf(4)]:
            for n in range(10):
                en = mp.mpf(n) + mp.mpf("0.5")
                zn = 1 + mp.exp(-b * en)
                rho = mp.matrix([[1 / zn, 0], [0, mp.exp(-b * en) / zn]])
                occ_trace = mp.fsum((rho * num_op)[i, i] for i in range(2))
                occ_fd = 1 / (mp.exp(b * en) + 1)
                assert abs(occ_trace - occ_fd) < TOL

        # Tomita-Takesaki modular operator Delta_0 at n = 0 (E_0 = 1/2), beta = 1
        e0 = mp.mpf("0.5")
        z0 = 1 + mp.exp(-e0)
        p0, p1 = 1 / z0, mp.exp(-e0) / z0
        expected = [mp.mpf(1), mp.exp(e0), mp.exp(-e0), mp.mpf(1)]
        ratios = [p0 / p0, p0 / p1, p1 / p0, p1 / p1]
        for got, exp_val in zip(ratios, expected):
            assert abs(got - exp_val) < TOL


def test_chi_ns_modular_s_and_t2_invariance_50_digits():
    with mp.workdps(WORKING_DPS):
        phase_t2 = mp.exp(-1j * mp.pi / 12)
        for b in [mp.mpf(1), mp.mpf(2), mp.mpf(4), 2 * mp.pi]:
            tau = 1j * b / (2 * mp.pi)
            z1 = _chi_ns(tau)
            zs = _chi_ns(-1 / tau)
            zt2 = _chi_ns(tau + 2)

            assert abs(z1 - zs) < TOL, f"S-invariance failed at beta={b}: {abs(z1 - zs)}"
            assert abs(abs(zt2) - abs(z1)) < TOL, f"|T^2| failed at beta={b}"
            assert abs(zt2 - phase_t2 * z1) < TOL, f"T^2 phase failed at beta={b}"
