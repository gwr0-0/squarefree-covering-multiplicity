"""Exact interval test for the scope of the older scalar relaxation.
Python 3.10+, standard library. No witnesses of actual extremal graphs are asserted.
"""
from fractions import Fraction as F
if not __debug__:
    raise SystemExit("Enable assertions")

def check():
    c0=F(11,40)
    leastD=leastE=F(1)
    intervals=0
    for i in range(275,1000):
        lo,hi=F(i,1000),F(i+1,1000)
        # s=t*(1-t)/c, c>=c0. Working on a larger rectangle is harmless.
        smax=hi*(1-lo)/c0
        hmin=1-smax
        assert hmin>0
        eta=c0*hmin/hi
        E=eta-(1-lo)*max(F(0),hi/2-eta)**2
        # h+A*r^2-L*r decreases in s at fixed t and r.
        A=1-hi+lo*smax/2
        L=hi*(1+3*smax)/4
        assert A>=0 and L>0
        r=F(1) if 2*A<=L else L/(2*A)
        D=hmin+A*r*r-L*r
        leastD=min(leastD,D)
        leastE=min(leastE,E)
        assert D>F(1,250) and E>F(1,50)
        intervals+=1
    assert intervals==725
    print('intervals',intervals)
    print('lower bound on B times the old scalar gap',leastD, float(leastD))
    print('lower bound on stability slack',leastE,float(leastE))
    print('OLD RELAXATION CHECK PASS')
if __name__=='__main__':
    check()
