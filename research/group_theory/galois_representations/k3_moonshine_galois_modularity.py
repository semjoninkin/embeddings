"""
Experiment 5: Monstrous / Mathieu Moonshine to Galois Representations on
the elliptic K3 surface y^2 = x^3 + (t^8 - 1)x + t^12.
"""

import cmath
import math


def primes_up_to(n):
    sieve = [True] * (n + 1)
    sieve[0] = sieve[1] = False
    for i in range(2, int(n**0.5) + 1):
        if sieve[i]:
            for j in range(i * i, n + 1, i):
                sieve[j] = False
    return [i for i in range(2, n + 1) if sieve[i]]


def twisted_traces_mod_p(p):
    factors, m, d = [], p - 1, 2
    while d * d <= m:
        if m % d == 0:
            factors.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        factors.append(m)
    g = 2
    while any(pow(g, (p - 1) // q, p) == 1 for q in factors):
        g += 1

    chi = [-1] * p
    chi[0] = 0
    for x in range(1, (p + 1) // 2):
        chi[(x * x) % p] = 1
    x3 = [(x * x * x) % p for x in range(p)]

    n_inf_even = 1 + sum(1 + chi[(x3[x] + x + 1) % p] for x in range(p))
    n_inf_odd = 2 * (p + 1) - n_inf_even

    u_mult = {}
    for T in range(p):
        u = pow(T, 4, p)
        u_mult[u] = u_mult.get(u, 0) + 1

    g_inv = pow(g, p - 2, p)
    traces = []
    for k in range(8):
        w = pow(g_inv, k, p)
        w3 = (w * w * w) % p
        total_aff = 0
        for u, mult in u_mult.items():
            A = (w * ((w * u * u - 1) % p)) % p
            B = (w3 * ((u * u * u) % p)) % p
            cnt = 1
            for x in range(p):
                cnt += 1 + chi[(x3[x] + A * x + B) % p]
            total_aff += mult * cnt
        n_fix = total_aff + (n_inf_even if k % 2 == 0 else n_inf_odd)
        traces.append(n_fix - 1 - p * p)

    zeta8 = cmath.exp(1j * cmath.pi / 4.0)
    vj = [sum(traces[k] * (zeta8 ** (-k * j)) for k in range(8)) / 8.0 for j in range(8)]
    return traces, vj
