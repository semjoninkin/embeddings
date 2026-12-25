import mpmath as mp

mp.mp.dps = 30

def burau3(t):
    S1 = mp.matrix([
        [1 - t, t, 0],
        [1,     0, 0],
        [0,     0, 1],
    ])
    S2 = mp.matrix([
        [1, 0,     0],
        [0, 1 - t, t],
        [0, 1,     0],
    ])
    return S1, S2

def reduced_burau3(t):
    B1 = mp.matrix([[-t, 1], [0, 1]])
    B2 = mp.matrix([[1, 0], [t, -t]])
    return B1, B2

print("1. Fox-calculus (Burau) of Artin action B_3 -> Aut(F_3) at arbitrary t:")
test_ts = [
    ("t = 1 (abelianization -> S_3)", mp.mpf(1)),
    ("t = sqrt(2)", mp.sqrt(2)),
    ("t = pi + e*i", mp.pi + mp.e * 1j),
    ("t = exp(0.7i)", mp.exp(mp.mpf('0.7') * 1j)),
    ("t = exp(2pi i/5) (k=3)", mp.exp(2j * mp.pi / 5)),
]
for label, t in test_ts:
    S1, S2 = burau3(t)
    B1, B2 = reduced_burau3(t)
    braid_err = mp.norm(S1 * S2 * S1 - S2 * S1 * S2)
    hecke_err = mp.norm((S1 - mp.eye(3)) * (S1 + t * mp.eye(3)))
    full_twist_err = mp.norm((B1 * B2)**3 - (t**3) * mp.eye(2))
    print(f"  {label:30s}: braid={mp.nstr(braid_err, 3)}, hecke={mp.nstr(hecke_err, 3)}, twist={mp.nstr(full_twist_err, 3)}")

print("\n2. Unitarity of reduced Burau for fixed n=3 (Squier Hermitian form H(theta)):")
for label, theta in [
    ("theta = pi/6 (k=10)", mp.pi/6),
    ("theta = 0.7 rad (irrational)", mp.mpf('0.7')),
    ("theta = 2pi/5 (k=3)", 2*mp.pi/5),
    ("theta = 2pi/4 (k=2)", 2*mp.pi/4),
    ("theta = 2pi/3 (k=1, boundary)", 2*mp.pi/3),
    ("theta = 3pi/4 (indefinite)", 3*mp.pi/4),
]:
    tt = mp.exp(1j * theta)
    st = mp.exp(1j * theta / 2)
    B1m = mp.matrix([[-tt, st], [0, 1]])
    B2m = mp.matrix([[1, 0], [st, -tt]])
    d = 2 * mp.cos(theta / 2)
    H = mp.matrix([[d, -1], [-1, d]])
    err = max(mp.norm(B1m.H * H * B1m - H), mp.norm(B2m.H * H * B2m - H))
    lam_min = d - 1
    print(f"  {label:30s}: lam_min={mp.nstr(lam_min, 6):>10s}, err={mp.nstr(err, 3)}")

print("\n3. Inductive tower B_2 c B_3 c ... c B_inf (Jones index / Wenzl positivity):")
for label, alpha in [
    ("k=1 (pi/3)", mp.pi/3),
    ("k=2 (pi/4)", mp.pi/4),
    ("k=3 (pi/5)", mp.pi/5),
    ("k=4 (pi/6)", mp.pi/6),
    ("non-quantized 0.70 rad", mp.mpf('0.70')),
    ("non-quantized pi/3.5", mp.pi/mp.mpf('3.5')),
]:
    dims = [mp.sin((m+1)*alpha)/mp.sin(alpha) for m in range(7)]
    first_zero = next((m+1 for m, v in enumerate(dims) if abs(v) < 1e-25), None)
    first_neg = next((m+1 for m, v in enumerate(dims) if v < -1e-25), None)
    verdict = f"truncates at [m]={first_zero}" if (first_zero and (not first_neg or first_zero < first_neg)) else f"FAILS at [m]={first_neg}"
    print(f"  {label:24s}: {[mp.nstr(v, 4) for v in dims[:6]]} -> {verdict}")
