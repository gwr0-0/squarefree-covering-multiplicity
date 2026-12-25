"""Recheck the three finite diagnostics. Only the finite LLL check uses exact arithmetic throughout."""
from bisect import bisect_left,bisect_right
from math import isqrt,prod,exp,log,floor,ceil
from fractions import Fraction as F

def two_bits():
    # All cylinder events on two independent bits, omitting only the full space.
    events = [(m,b) for m in (1,2,3) for b in range(4) if (m&b)==b]
    assert len(events)==8
    weights=[F(n,20) for n in (1,2,4,6,8,10,12,14,16,18,19)]
    n=tests=0
    for chosen in range(1<<len(events)):
        family=[e for i,e in enumerate(events) if (chosen>>i)&1]
        for x in weights:
            if not all(F(1,2**m.bit_count()) <= x*(1-x)**sum(bool(m&l) for l,c in family if (m,b)!=(l,c))
                       for m,b in family):
                continue
            n+=1
            allowed=[a for a in range(4) if all(a&m!=b for m,b in family)]
            assert allowed
            for m,b in events:
                lhs=F(sum(a&m==b for a in allowed),len(allowed))
                rhs=F(1,2**m.bit_count())/(1-x)**sum(bool(m&l) for l,c in family)
                assert lhs<=rhs
                tests+=1
    print('two-bit families x weights passing hypotheses:',n,'exact comparisons:',tests)

def construction():
    # Numerical diagnostics only. Generate extra primes for the far end of the last interval.
    limit=2_000_000
    end=2*limit
    flags=bytearray([1])*(end+1)
    for q in range(2,isqrt(end)+1):
        if flags[q]:
            flags[q*q::q]=bytes((end-q*q)//q+1)
    primes=[q for q in range(2,end+1) if flags[q]]
    first=last=0
    tested=skipped=0
    for i,p in enumerate(primes):
        if p>limit:
            break
        g=floor(p/(8*log(p)))
        h=floor(3*p/(32*log(p)**2))
        if not g or not h:
            skipped+=1
            continue
        tested+=1
        assert p+g<=end
        ok=bisect_right(primes,p+g)-i>=h+1 and h*((2*g+h-1)//h)**2 < p-g
        if ok and not first:
            first=p
        if not ok:
            last=p
    print('numerical scan through',limit,'tested',tested,'skipped zero g or h',skipped,'first success',first,'last failure',last)

def exponents():
    for L in [3,4,5,10,50]:
        k=floor(L)
        a=1.25-(k-1.25)*2/L+k*log(8)/exp(L)
        print('numerical diagnostic L',L,'exponent',a)

if __name__=='__main__':
    two_bits()
    construction()
    exponents()
