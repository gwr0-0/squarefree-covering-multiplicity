"""Exact finite diagnostics for (11), Lemma 4(3), and the discarded summand
in Proposition 5. Uses the Python 3.11+ standard library. Run without -O.
"""
from fractions import Fraction as Q
from itertools import combinations_with_replacement, product


def capped(z,k):
    return z//1+(z%1)**k


def split_cases():
    count = equality = 0
    for row in combinations_with_replacement(range(13),5):
        if sum(row)>12:
            continue
        for s in map(Q, ('1', '5/3', '2', '5/2', '4', '29/5')):
            for k in (2,3,5):
                x=sum(min(1,(d/s)**k) for d in row)
                y=capped(sum(row)/s,k)
                assert x <= y
                equality += x == y
                count += 1
    print('degree partitions:', count, 'equality:', equality)


def check_prime_powers():
    # Families on u^2 x v^2. Three uv classes sharing one residue, one
    # other uv class, and four classes for each other exponent vector.
    # A pair (a,b) means a mod u^i, b mod v^j. Values are residues,
    # with the pure classes 0 mod u, -1 mod u^2 and similarly at v deleted.
    u,v,r=5,7,4
    base={(1,1):[(1,1),(1,2),(1,3),(2,2)],
          (1,2):[(1,1),(2,9),(2,3),(3,29)],
          (2,1):[(1,4),(6,3),(7,3),(23,5)],
          (2,2):[(1,1),(6,2),(17,12),(23,9)]}
    assert all(len(set(row))==r for row in base.values())
    U={a for a in range(u*u-1) if a%u}
    V={b for b in range(v*v-1) if b%v}
    rules=[]
    for (i,j),row in base.items():
        for a,b in row:
            A={x for x in U if x%(u**i)==a}
            B={y for y in V if y%(v**j)==b}
            assert A and B
            rules.append(((i,j),a,A,B))
    d={a:sum(t==(1,1) and a==b for t,b,_,_ in rules) for a in range(u)}
    examined = clashes = mixed = unaries = tests = 0
    for s in map(Q,('2','5/2','3','7/2')):
        cut={a for a in d if d[a]>=s}
        # Positions violating a unary cannot be used. For every other
        # position the full set of blocked values must be unchanged.
        kept=[t for t in rules if t[0]!=(1,1) or t[1] not in cut]
        for x in U:
            if x%u not in cut:
                def blocked(seq):
                    return set().union(*(B for _,_,A,B in seq if x in A))
                assert blocked(kept)==blocked(rules)
        unaries += len(cut)
        for k in (2,3,4):
            unary=sum(Q(sum(x%u==a for x in U),u) for a in cut)
            ordinary=other=Q(0)
            for seq in product(kept,repeat=k):
                examined += 1
                common=set.intersection(*(A for _,_,A,_ in seq))
                if not common:
                    clashes += 1
                    continue
                load=Q(len(common),u)
                for t,_,A,B in seq:
                    load *= Q(len(B),v)/s
                if all(t==(1,1) for t,_,_,_ in seq):
                    ordinary += load
                else:
                    mixed += 1
                    other += load
            assert ordinary and other
            assert ordinary+unary <= sum(min(1,(z/s)**k) for z in d.values()) <= capped(r/s,k)
            # Finite majorant with exponents only 1 and 2, without using O(1/p).
            c=1+Q(2**k-1,u)
            b=1+Q(1,v)
            assert other <= (r/s)**k*(b**k*c-1)
            tests+=1
    assert unaries and clashes and mixed
    print('mixed-exponent tests:',tests,'ordered tuples:',examined,
          'conflicts:',clashes,'compatible with higher powers:',mixed)


def discard():
    tests=0
    # The actual largest reciprocal need not have index zero.
    x=[0,2,6,8]
    different=0
    for h in product((Q(1,2),Q(2),Q(5),Q(7),Q(11)),repeat=4):
        r=7
        G=max(a+sum(r/b for j,b in enumerate(h) if i!=j)-x[i]
              for i,a in enumerate(h))
        T=sum(r/a for a in h)-max(r/a for a in h)
        A=G-T
        assert A>0 and all(a<=A+t for a,t in zip(h,x))
        assert T>=sum(r/(A+t) for t in x[1:])
        different+=h[0]!=min(h)
        tests+=1
    print('weight tuples:',tests,'largest reciprocal away from first:',different)


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Run without -O.')
    split_cases()
    check_prime_powers()
    discard()
    print("PASS: finite checks only")
