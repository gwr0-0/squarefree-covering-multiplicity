"""Exact full-interval counting certificate. Python 3.10+, standard library."""
from fractions import Fraction as Q

if not __debug__:
    raise SystemExit("Enable assertions")

N, P = 32768, 10**9
c = Q(34,125)

def trial(j):
    # Integer bisection is only a proposal. Each used value is checked below.
    C, L = 34*j*j, 125*N*N
    Z = 2*P*P*L
    low, high = P, 2*P
    while low+1 < high:
        d = (low+high)//2
        Y = d*d*C
        E = Z+Y-2*P*d*125*N*(N-j)
        if E<=Y or ((d-P)*(2*P*L)-2*Y)*E*(P*L)+(P*L-d*C)*Y*Y >= 0:
            high = d
        else:
            low = d
    return high

def check():
    assert N>1
    # 0 to 1/N, using 1/R <= 1/(1-2*c*t**2).
    init = c/(N*N-2*c)
    units = 10**14
    total = count = 0
    for j in range(2,N+1):
        d = trial(j)
        B, t = Q(d,P), Q(j,N)
        assert 1 < B <= 2
        if B == 2:
            count += 1  # use the all-n harmonic bound directly
        else:
            w = c*t*t
            a, y = 1-B*w, B*B*w/2
            r = y/(1+y-B*(1-t))
            k = a*r*(2-r)
            assert 0 < r < 1 and 0 < a < 1 and 0 < k < 1
            assert w <= k*(2-k)
            assert 1+a*r*r+y*(2-k) <= B*(1+(1-t)*a*r*r)
        # log(j/(j-1)) <= 1/(j-1). Round up each cost.
        total += -(-units*(B-1)//(j-1))
    loss = init + Q(total,units)
    base = Q(409,500)
    x = (1-base)/(1+base)
    target = 2*sum(x**(2*i+1)/(2*i+1) for i in range(4))
    print('intervals',N,'using B=2',count)
    print('loss <=',loss,'target lower',target)
    assert loss < Q('.20089') < target
    print('PASS: 0.818')
if __name__ == '__main__':
    check()
