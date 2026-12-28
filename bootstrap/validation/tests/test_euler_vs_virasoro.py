"""
Mandatory 50-digit mpmath cross-validation tests importing directly from
bootstrap/validation/artifacts/euler_vs_virasoro_check.py (single source of truth).
"""
import importlib.util
from pathlib import Path
import mpmath as mp

_SCRIPT = Path(__file__).resolve().parent.parent / "artifacts" / "euler_vs_virasoro_check.py"
_SPEC = importlib.util.spec_from_file_location("euler_vs_virasoro_check", _SCRIPT)
ev = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(ev)

WORKING_DPS = ev.WORKING_DPS
TOL = mp.mpf("1e-50")


def test_landau_vs_euler_numerical_agreement_50_digits():
    with mp.workdps(WORKING_DPS):
        for b in [mp.mpf(1), mp.mpf(2), mp.mpf(4), 2 * mp.pi]:
            val_landau = mp.re(ev.chi_landau(b))
            val_euler = mp.re(ev.chi_euler(b))
            diff = abs(val_landau - val_euler)
            assert diff < TOL, f"|Landau - Euler| at beta={b}: {diff}"


def test_q_series_coefficients_up_to_q20_exact():
    with mp.workdps(WORKING_DPS):
        c_landau = ev.fourier_coeffs_landau(20)
        c_euler = ev.fourier_coeffs_euler(20)
        assert len(c_landau) == 41 and len(c_euler) == 41
        for m, (cl, ce) in enumerate(zip(c_landau, c_euler)):
            assert abs(cl - ce) < TOL, f"Mismatch at t^{m} (q^{m/2}): {cl} vs {ce}"
            assert int(mp.nint(cl)) == int(mp.nint(ce))


def test_independent_s_invariance_both_representations_50_digits():
    with mp.workdps(WORKING_DPS):
        for b in [mp.mpf(1), mp.mpf(2), mp.mpf(4), 2 * mp.pi]:
            b_dual = 4 * (mp.pi ** 2) / b
            l1, l2 = mp.re(ev.chi_landau(b)), mp.re(ev.chi_landau(b_dual))
            e1, e2 = mp.re(ev.chi_euler(b)), mp.re(ev.chi_euler(b_dual))

            assert abs(l1 - l2) < TOL, f"Landau S-invariance failed at beta={b}"
            assert abs(e1 - e2) < TOL, f"Euler S-invariance failed at beta={b}"
            assert abs(l1 - e1) < TOL, f"Landau vs Euler mismatch at beta={b}"
            assert abs(l2 - e2) < TOL, f"Dual Landau vs Euler mismatch at beta={b}"
