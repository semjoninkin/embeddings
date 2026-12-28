"""
Mandatory 50-digit mpmath validation tests importing directly from
bootstrap/validation/artifacts/kms_landau_check.py (single source of truth).
"""
import importlib.util
from pathlib import Path
import mpmath as mp

_SCRIPT = Path(__file__).resolve().parent.parent / "artifacts" / "kms_landau_check.py"
_SPEC = importlib.util.spec_from_file_location("kms_landau_check", _SCRIPT)
kms = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(kms)

WORKING_DPS = kms.WORKING_DPS
TOL = mp.mpf("1e-50")


def test_car_relations_and_kms_condition_50_digits():
    with mp.workdps(WORKING_DPS):
        a, adag = kms.car_operators()
        assert mp.norm(a * adag + adag * a - mp.eye(2)) < TOL
        assert mp.norm(a * a) < TOL
        assert mp.norm(adag * adag) < TOL

        for b in [mp.mpf(1), mp.mpf(2), mp.mpf(4)]:
            err = kms.kms_max_error(b, n_levels=10)
            assert err < TOL, f"KMS error at beta={b}: {err}"


def test_occupation_numbers_and_tomita_takesaki_delta_50_digits():
    with mp.workdps(WORKING_DPS):
        a, adag = kms.car_operators()
        num_op = adag * a

        for b in [mp.mpf(1), mp.mpf(2), mp.mpf(4)]:
            for n in range(10):
                rho = kms.single_mode_rho(b, n)
                occ_trace = mp.fsum((rho * num_op)[i, i] for i in range(2))
                occ_fd = kms.occupation_number(b, n)
                assert abs(occ_trace - occ_fd) < TOL

        e0 = mp.mpf("0.5")
        expected = [mp.mpf(1), mp.exp(e0), mp.exp(-e0), mp.mpf(1)]
        for got, exp_val in zip(kms.tomita_takesaki_delta_diag(mp.mpf(1), n=0), expected):
            assert abs(got - exp_val) < TOL


def test_chi_ns_modular_s_and_t2_invariance_50_digits():
    with mp.workdps(WORKING_DPS):
        phase_t2 = mp.exp(-1j * mp.pi / 12)
        for b in [mp.mpf(1), mp.mpf(2), mp.mpf(4), 2 * mp.pi]:
            tau = 1j * b / (2 * mp.pi)
            z1 = kms.chi_NS(tau)
            zs = kms.chi_NS(-1 / tau)
            zt2 = kms.chi_NS(tau + 2)

            assert abs(z1 - zs) < TOL, f"S-invariance failed at beta={b}: {abs(z1 - zs)}"
            assert abs(abs(zt2) - abs(z1)) < TOL, f"|T^2| failed at beta={b}"
            assert abs(zt2 - phase_t2 * z1) < TOL, f"T^2 phase failed at beta={b}"
