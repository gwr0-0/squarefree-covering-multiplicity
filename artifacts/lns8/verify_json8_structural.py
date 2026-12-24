#!/usr/bin/env python3
"""Structural/CRT verifier for n=8 full-box family JSON plus consistency with init8."""
import json, sys
P=[5,7,11,13,17,19,23,29]; q=[p-3 for p in P]
fam=json.load(open(sys.argv[1]))
# init8
ini={}
for line in open(sys.argv[2]):
    t=[int(x) for x in line.split()]; ini[t[0]]=t[1:]
assert len(fam)==255, len(fam)
sing=[row for row in fam if row[0]&(row[0]-1)==0]
assert len(sing)==8
for i in range(8):
    row=[r for r in sing if r[0]==(1<<i)][0]
    assert row==[1<<i,P[i],[0,1,2]], row
ns=[row for row in fam if row[0]&(row[0]-1)!=0]
assert len(ns)==247, len(ns)
total_boxes=0; maxtotal=0
for S,m,cls in ns:
    idx=[i for i in range(8) if S>>i&1]
    assert len(idx)>=2
    mm=1
    for i in idx: mm*=P[i]
    assert m==mm, (S,m,mm)
    assert 1<=len(cls)<=3, (S,len(cls))
    total_boxes+=len(cls); maxtotal=max(maxtotal,len(cls))
    # reconstruct init8 box ids
    got=[]
    for a in cls:
        crt=0; bid=0; mult=1
        for i in range(8):
            if S>>i&1:
                r=a%P[i]
                assert r>=3, ("non-singleton box meets B\\F",S,a,i,r)
                Mi=m//P[i]; inv=pow(Mi,-1,P[i]); crt=(crt+r*Mi*inv)%m
                bid+=(r-3)*mult; mult*=q[i]
        assert crt==a, (S,a,crt)
        got.append(bid)
    assert len(set(got))==len(got)
    old=ini.get(S,[])
    oldnon=[b for b in old if b>=0]
    assert sorted(got)==sorted(oldnon), (S,got,old)
assert total_boxes==741
print("JSON rows=%d singletons=8 non-singleton dirs=%d total non-singleton boxes=%d max_per_dir=%d"%(len(fam),len(ns),total_boxes,maxtotal))
print("all non-singleton residues >=3 (inside F'); CRT classes consistent and match best_family8.init8")
print("OK structural/CRT JSON verification")
