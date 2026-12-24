"""Explore (not a replacement certificate) sharper variants of the analytic tail bound."""
from fractions import Fraction as F
from decimal import Decimal, Context, ROUND_CEILING, localcontext
import math, time
import spcert, sptail
from sptail import F as FF, THETA, isub, imul, idiv, iadd, sqrt_interval, u0_bounds, exp_upper

N=100000
ps=spcert.primes_from_11(N)
rows=spcert.schedule_rows(ps)

def tail_general(ps,N, C, alpha, PN_exact=False, prec=130):
    # C is bound c_i<=C for i>N; alpha=C*(2^{1+theta}-1)
    P0=ps[N-1]; qN=P0-4
    a_lo,a_hi=sptail.alpha_bounds_from if False else (alpha,alpha)
    u_lo,u_hi=u0_bounds(P0)
    delta0=F(4,15)-F(4,qN); gamma=delta0/4
    scale=10**sptail.SQRT2_SCALE_DIGITS; m2=sptail.isqrt(2*scale*scale); sqrt2_hi=F(m2+1,scale)
    sq_gamma=sqrt_interval(gamma)
    C0_hi=4*sptail.CAP*(2*sqrt2_hi)/(gamma*sq_gamma[0])
    x=F(P0,P0-4); sx=sqrt_interval(x)
    rho_lo=x*x*sx[0]; rho_hi=x*x*sx[1]
    rhop_lo=x*x*x*sx[0]; rhop_hi=x*x*x*sx[1]
    alpha_iv=(a_lo,a_hi); uu=(u_lo,u_hi); rho=(rho_lo,rho_hi); rhop=(rhop_lo,rhop_hi)
    T1=(1+THETA,1+THETA); T2=(THETA,THETA)
    part1=isub(imul(T1,rhop),imul(T2,rho))
    am1=(a_lo-1,a_hi-1)
    prod=imul(imul(T1,rhop),am1); ninv=1/THETA; prod=(prod[0]*ninv,prod[1]*ninv)
    num=isub(prod,imul(alpha_iv,rho)); part2=idiv(num,uu); Phi=iadd(part1,part2); Phi_hi=Phi[1]
    # PN
    if PN_exact:
        # product over i<=N of (1+kappa/D_i), kappa=2^{1+theta}-1=4sqrt2-1
        kappa_hi=4*sqrt2_hi-1
        prodPN=1.0
        # use Decimal directed rational? float for exploration
        for row in rows:
            q,k,capped,den,pn,pd,dn,dd,_=row
            assert not capped
            prodPN *= (1.0 + float(kappa_hi)/den)
        PN_hi=F(prodPN)
    else:
        CU=Context(prec=130,rounding=ROUND_CEILING)
        a=CU.divide(Decimal(a_hi.numerator),Decimal(a_hi.denominator)); P=Decimal(1); one=Decimal(1)
        for row in rows:
            q=row[0]
            P=CU.multiply(P,CU.add(one,CU.divide(a,Decimal(q))))
        PN_hi=F(P)
    E_hi=a_hi/(u_lo*u_lo)+7*a_hi/P0-THETA*u_lo
    exp_hi=exp_upper(E_hi)
    T=C0_hi*PN_hi*(sptail.C_PI/THETA)*Phi_hi*exp_hi/u_lo
    return T, float(PN_hi), float(Phi_hi)

theta=1.5
kapp=2**(1+theta)-1
for C in [F(7,3),F(15,7),F(1)]:
    alpha=F(C*kapp)
    for exact in [False,True]:
        T,pn,ph=tail_general(ps,N,C,alpha,PN_exact=exact)
        print(f"C={C} alpha={float(alpha):.4f} PN_exact={exact}: tail={float(T):.6g} PN={pn:.6g} Phi={ph:.6g}")
