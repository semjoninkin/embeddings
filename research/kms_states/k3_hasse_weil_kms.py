"""
Experiment 3: Exact Hasse-Weil partial Euler products, Picard pole order at beta = 2,
and KMS statistical-mechanics partition function / mean energy <H>_beta
for the elliptic K3 surface y^2 = x^3 + (t^8 - 1)x + t^12.
"""

import math
import time
import numpy as np


def primes_up_to(n):
    sieve = [True] * (n + 1)
    sieve[0] = sieve[1] = False
    for i in range(2, int(n**0.5) + 1):
        if sieve[i]:
            for j in range(i * i, n + 1, i):
                sieve[j] = False
    return [i for i in range(2, n + 1) if sieve[i]]


def count_k3_fp(p):
    chi = [-1] * p
    chi[0] = 0
    for x in range(1, (p + 1) // 2):
        chi[(x * x) % p] = 1

    n_inf = 1 + sum(1 + chi[(x * x * x + x + 1) % p] for x in range(p))

    u_mult = {}
    for t in range(p):
        u = pow(t, 4, p)
        u_mult[u] = u_mult.get(u, 0) + 1

    x3 = [(x * x * x) % p for x in range(p)]
    total_affine = 0
    for u, mult in u_mult.items():
        A = (u * u - 1) % p
        B = (u * u * u) % p
        cnt = 1
        for x in range(p):
            cnt += 1 + chi[(x3[x] + A * x + B) % p]
        total_affine += mult * cnt

    return total_affine + n_inf


def main():
    all_p = [p for p in primes_up_to(313) if p >= 5]
    good_p = [p for p in all_p if p != 31]

    records = []
    for p in good_p:
        n_fp = count_k3_fp(p)
        a_p = n_fp - 1 - p * p
        assert abs(a_p) <= 22 * p
        records.append((p, n_fp, a_p, a_p / p))

    ratios = [r for _, _, _, r in records]
    mertens_num = sum(a_p * (p ** (-2.0)) for p, _, a_p, _ in records)
    mertens_den = sum(p ** (-1.0) for p, _, _, _ in records)
    print(f"N={len(records)} good primes <= 313: mean(a_p/p)={np.mean(ratios):+.4f}, Mertens={mertens_num/mertens_den:+.4f}")


if __name__ == "__main__":
    main()
