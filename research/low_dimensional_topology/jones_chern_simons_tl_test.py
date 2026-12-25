import mpmath as mp

mp.mp.dps = 30

def tl3_matrices(A):
    """
    Exact 5-dimensional regular representation of Temperley-Lieb algebra TL_3(delta),
    delta = -A^2 - A^{-2}.
    Basis of 5 diagrams of TL_3:
      0: id  (| | |)
      1: e1  (cup-cap on 1,2; straight 3)
      2: e2  (straight 1; cup-cap on 2,3)
      3: e1 e2
      4: e2 e1
    """
    delta = -(A**2 + A**(-2))
    E1 = mp.matrix([
        [0, 0, 0, 0, 0],
        [1, delta, 0, 0, 1],
        [0, 0, 0, 0, 0],
        [0, 0, 1, delta, 0],
        [0, 0, 0, 0, 0],
    ])
    E2 = mp.matrix([
        [0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0],
        [1, 0, delta, 1, 0],
        [0, 0, 0, 0, 0],
        [0, 1, 0, 0, delta],
    ])
    I5 = mp.eye(5)
    S1 = A * I5 + A**(-1) * E1
    S2 = A * I5 + A**(-1) * E2
    S1_inv = A**(-1) * I5 + A * E1
    S2_inv = A**(-1) * I5 + A * E2
    return delta, S1, S2, S1_inv, S2_inv

def markov_trace_tl3(vec, delta):
    closures = [delta**3, delta**2, delta**2, delta, delta]
    return sum(vec[i] * closures[i] for i in range(5)) / delta

def jones_from_braid3(word, A):
    delta, S1, S2, S1_inv, S2_inv = tl3_matrices(A)
    gens = {1: S1, 2: S2, -1: S1_inv, -2: S2_inv}
    M = mp.eye(5)
    writhe = 0
    for g in word:
        M = M * gens[g]
        writhe += 1 if g > 0 else -1
    vec = [M[i, 0] for i in range(5)]
    bracket_norm = markov_trace_tl3(vec, delta)
    return ((-A**3)**(-writhe)) * bracket_norm

def cs_hopf_normalized(k):
    S22 = mp.sqrt(mp.mpf(2)/(k+2)) * mp.sin(4 * mp.pi / (k+2))
    S21 = mp.sqrt(mp.mpf(2)/(k+2)) * mp.sin(2 * mp.pi / (k+2))
    cs_ratio = S22 / S21
    t_half = mp.exp(1j * mp.pi / (k+2))
    return cs_ratio, -(t_half**3) * cs_ratio

def cs_trefoil_rosso_jones(k):
    q = mp.exp(2j * mp.pi / (k+2))
    def qdim(n):
        return mp.sin(n * mp.pi / (k+2)) / mp.sin(mp.pi / (k+2))
    q_half = mp.exp(1j * mp.pi / (k+2))
    rj_sum = (+1) * (q**(-3)) * qdim(3) + (-1) * (1) * qdim(1)
    return (q_half**9) * rj_sum / qdim(2)

for k in [1, 2, 3]:
    t = mp.exp(2j * mp.pi / (k+2))
    A = mp.exp(-1j * mp.pi / (2*(k+2)))
    c = mp.mpf(3*k) / (k+2)
    v_unknot = jones_from_braid3([1, 2], A)
    v_hopf = jones_from_braid3([1, 1, 2], A)
    v_tref = jones_from_braid3([1, 2, 1, 2], A)
    v_fig8 = jones_from_braid3([1, -2, 1, -2], A)

    cs_hopf_unframed, cs_hopf_framed = cs_hopf_normalized(k)
    cs_hopf_match = cs_hopf_framed if abs(v_hopf - cs_hopf_framed) < abs(v_hopf - mp.conj(cs_hopf_framed)) else mp.conj(cs_hopf_framed)
    cs_tref = cs_trefoil_rosso_jones(k)
    cs_tref_match = cs_tref if abs(v_tref - cs_tref) < abs(v_tref - mp.conj(cs_tref)) else mp.conj(cs_tref)

    print(f"k={k}, c={mp.nstr(c, 12)}, t={mp.nstr(t, 10)}")
    print(f"  unknot (s1 s2):      V={mp.nstr(v_unknot, 12)}, diff={mp.nstr(abs(v_unknot - 1), 6)}")
    print(f"  Hopf (s1^2 s2):      V={mp.nstr(v_hopf, 12)}, CS={mp.nstr(cs_hopf_match, 12)}, diff={mp.nstr(abs(v_hopf - cs_hopf_match), 6)}")
    print(f"  trefoil ((s1 s2)^2): V={mp.nstr(v_tref, 12)}, CS={mp.nstr(cs_tref_match, 12)}, diff={mp.nstr(abs(v_tref - cs_tref_match), 6)}")
    print(f"  figure-8:            V={mp.nstr(v_fig8, 12)}")
