from fractions import Fraction
from math import prod

def poisson_binom(ps):
    """distribution of number of successes; ps list of Fractions"""
    dist=[Fraction(1)]
    for p in ps:
        new=[Fraction(0)]*(len(dist)+1)
        for k,v in enumerate(dist):
            new[k]+=v*(1-p)
            new[k+1]+=v*p
        dist=new
    return dist

def coeffs_from_tail(r, q, k, exact=True):
    """q,k are tail sequences. Returns D,H,A,B,C (and intermediate)."""
    d=[qq-r*((1<<kk)-1) for qq,kk in zip(q,k)]
    assert all(x>0 for x in d)
    D=1
    for x in d: D*=x
    H=A=B=C=Fraction(0)
    ps_so_far=[]
    for j,(qq,kk,dj) in enumerate(zip(q,k,d)):
        dist=poisson_binom(ps_so_far) if ps_so_far else [Fraction(1)]
        t=1<<kk
        Hj=Aj=Bj=Cj=Fraction(0)
        for s,pr in enumerate(dist):
            m=1<<s
            if m-t>0: Hj+=pr*(m-t)
            if m>=t: Aj+=pr*m
            if 2*m==t: Bj+=pr*m
            if 4*m==t: Cj+=pr*m
            if 8*m==t: pass  # need bound if occurs
        H+=Fraction(r,dj)*Hj
        A+=Fraction(r,dj)*Aj
        B+=Fraction(r,dj)*Bj
        C+=Fraction(r,dj)*Cj
        ps_so_far.append(Fraction(1,dj))
    return D,H,A,B,C

if __name__=='__main__':
    # verify r=4,p=7,n=11 reproduction
    qt=(13,15,19,25,27,33,37,39)
    kt=(1,1,1,2,2,2,2,3)
    D,H,A,B,C=coeffs_from_tail(4,qt,kt)
    print('r4 verify',D,H,A,B,C)
    print('expected',1672295625,33853384,652763096,2641729924,1463333760)
    # now r=5,p=11,n=28 with given schedule
    q=(14,18,24,26,32,36,38,42,48,54,56,62,66,68,74,78,84,92,96,98,102,104,108,122,126)
    k=(1,1,1,1,1,2,2,2,2,2,2,3,3,3,3,3,3,3,3,3,3,4,4,4,4)
    assert len(q)==len(k)==25
    D,H,A,B,C=coeffs_from_tail(5,q,k)
    print('r5 n28 D=',D)
    print('H=',H, 'H/D=',float(H/D))
    print('A=',A, 'A/D=',float(A/D))
    print('B=',B, 'B/D=',float(B/D))
    print('C=',C, 'C/D=',float(C/D))
    print('D-H/A',float((D-H)/A))
