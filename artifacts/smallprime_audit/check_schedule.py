"""Exact checks for the schedule used in spcert.py."""
from fractions import Fraction as F
import spcert

N = 100000
ps = spcert.primes_from_11(N)
rows = spcert.schedule_rows(ps)
assert len(rows) == N
for i, row in enumerate(rows):
    q, k, capped, den, pn, pd, dn, dd, _ = row
    assert q == ps[i] - 4 and q >= 7
    assert den == q - 4 * ((1 << k) - 1) and den > 0
    if k > 0:
        assert 15 * (1 << k) <= 2 * q
    assert 15 * (1 << (k + 1)) > 2 * q
    # admissible c' and probability
    assert 1 <= F(pn, pd) * q <= q
    assert F(pn, pd) * q <= F(7, 3)
    cp = F(pn, pd) * q
    assert F(dn, dd) == 1 - 1 / cp
print('PASS schedule rows', N)

# Exact distribution DP and exact U_n for the first 20 primes, compared to the
# directed upper interval from spcert.
def exact_U(prefix):
    dist = {0: F(1)}  # P(K=k)
    U = F(0)
    for row in spcert.schedule_rows(prefix):
        q, k, capped, den, pn, pd, dn, dd, _ = row
        p = F(pn, pd)
        for K, prob in list(dist.items()):
            if capped:
                w = F(4 * (7 * ((1 << K) - 1) - q), 3 * q)
            else:
                w = F(4 * ((1 << K) - (1 << k)), den)
            if w > 0:
                U += prob * w
        # advance K distribution
        nd = {}
        for K, prob in dist.items():
            nd[K] = nd.get(K, F(0)) + prob * (1 - p)
            nd[K + 1] = nd.get(K + 1, F(0)) + prob * p
        dist = nd
    return U

for n in [1, 2, 5, 10, 20]:
    ex = exact_U(ps[:n])
    up, S = spcert.interval_U_upper(ps[:n], Kmax=80)
    lo, S2 = spcert.interval_U_lower(ps[:n], Kmax=80)
    assert F(lo, S) <= ex <= F(up, S), (n, float(ex), float(F(up, S)), float(F(lo, S)))
    print('PASS exact prefix', n, 'U=', float(ex), 'interval width=', float(F(up-lo, S)))
print('ALL SCHEDULE/INTERVAL CHECKS PASS')
