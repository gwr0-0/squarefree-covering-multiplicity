"""Exact rational checks for PROOF.md. Standard library only."""
from fractions import Fraction as Q

if not __debug__:
    raise SystemExit("Enable assertions")


def P(y):
    return 9*y**5 + 41*y**4 + 37*y**3 - y**2 - 9*y - 5


def F(y, B):
    return (1+y)*B**2 - (1+3*y+y*y)*B - 2*y**3


def critical_B(y):
    return 4*(2+y)*y**3/(1-y**3)


def log_bounds(z, N=16):
    """For z >= 1 use the power series for 2 atanh((z-1)/(z+1))."""
    assert 1 <= z <= 3
    u = (z-1)/(z+1)
    lo = sum(2*u**(2*j+1)/(2*j+1) for j in range(N))
    return lo, lo + 2*u**(2*N+1)/((2*N+1)*(1-u**2))


def check_coefficients():
    # Polynomial identities at more rational points than their degree.
    for i in range(12):
        y = Q(i, 13)
        B = critical_B(y)
        assert (1-y**3)**2*F(y, B) == 2*y**3*(1+y)*P(y)
        for b in (Q(0), Q(1), Q(2)):
            fy = b**2-(3+2*y)*b-6*y*y
            fb = 2*(1+y)*b-(1+3*y+y*y)
            assert (1+y)*(b*fb+2*y*fy)-(2+4*y)*F(y,b) == (1-y**3)*b-4*(2+y)*y**3
        assert y**3/((1+y)**2*(1+2*y)) == Q(1,2)-1/(1+y)+1/(1+y)**2-Q(1,2)/(1+2*y)
    z = Q(11,20)
    assert z/(1+z) < Q(2,5)
    assert Q(6,5)-Q(16,25)*z > Q(1,2)
    assert 3*(2+z)**2 > 8*(1+z)**2
    assert P(Q(1,2)) < 0 < P(z)
    assert F(Q(46,100),4*Q(46,100)) < 0 < F(Q(47,100),4*Q(47,100))
    assert (16*Q('0.26978904939721249')-1)**2 < 11 < (16*Q('0.26978904939721250')-1)**2


def main():
    check_coefficients()
    lo, hi = Q('0.5480198544393540366942'), Q('0.5480198544393540366943')
    assert P(lo) < 0 < P(hi)
    bl, bh = critical_B(lo), critical_B(hi)
    assert Q('2.00793263698202143') < bl < bh < Q('2.00793263698202144')
    cl, ch = 2*lo/bh**2, 2*hi/bl**2
    assert Q('0.27184916979702097') < cl < ch < Q('0.27184916979702098')
    assert Q('0.45414517962809438') < 1-2*hi/bl < 1-2*lo/bh < Q('0.45414517962809439')
    print("0.5480198544393540366942 < Y < 0.5480198544393540366943")
    print("2.00793263698202143 < B* < 2.00793263698202144")
    print("0.27184916979702097 < c* < 0.27184916979702098")
    print("0.26978904939721249 < c_half < 0.26978904939721250")
    # A shorter rational witness for the failure of the coarse B grid.
    b, c, r = Q(251,125), Q(271849,10**6), Q(177,500)
    a, y = 1-b*c, b*b*c/2
    k = a*r*(2-r)
    assert 0 < a < 1 and 0 < k < 1 and c < k*(2-k)
    assert (2*c)**3 + (2*c)**2 + 2*c > 1
    gap = b-1-a*r*r-y*(2-k)
    assert gap > 0
    print("rational witness slack =", gap)
    # Upper bound for the exact log loss, with deliberately coarser endpoints.
    y, b = Q('0.54802'), Q('2.00793')
    assert hi < y and bl > b > 1
    loss_hi = (17*y/16 + y/(8*(1+y)) - 5*log_bounds(1+y)[0]/8
               + 7*log_bounds(1+2*y)[1]/32 + 1-b + log_bounds(b)[1])
    target_lo = log_bounds(Q(200,163))[0]
    assert loss_hi < Q('0.204473') < Q('0.204567') < target_lo
    print("I < 0.204473 < 0.204567 < log(200/163)")
    print("PASS")


if __name__ == '__main__':
    main()
