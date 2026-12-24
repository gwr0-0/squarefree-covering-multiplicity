#!/usr/bin/env python3
"""CP-SAT feasibility for a disjoint decision-tree box cover.

For each subset S of coordinates, N_S nodes (partial assignments) exist.
At each S (|S|>=2), up to r nodes may be leaves. Remaining nodes choose an
unqueried coordinate j and split into q_j children at S union {j}.
Flow variables x[S,j].
"""
import sys,time,json
from ortools.sat.python import cp_model

def solve(P,r=5,time_limit=60,workers=8,save=None,verbose=True):
    n=len(P);q=[p-r for p in P];Nmask=1<<n
    model=cp_model.CpModel()
    t0=time.time()
    # x indexed dict
    x={}
    # upper bound can be bounded dynamically? use 10^9
    for S in range(Nmask):
        for j in range(n):
            if not (S>>j&1):
                # root vars and others
                x[S,j]=model.NewIntVar(0,10**9,f'x_{S}_{j}')
    c={}
    for S in range(Nmask):
        if S.bit_count()>=2:
            c[S]=model.NewIntVar(0,r,f'c_{S}')
        else:
            c[S]=model.NewConstant(0)
    # root
    model.Add(sum(x[0,j] for j in range(n))==1)
    for S in range(1,Nmask):
        arr=[]
        for j in range(n):
            if S>>j&1:
                arr.append(q[j]*x[S^(1<<j),j])
        out=[x[S,j] for j in range(n) if not (S>>j&1)]
        model.Add(sum(arr)==c[S]+sum(out))
        # optional dominance prune: no point splitting if S full etc
    if verbose: print('model built n',n,'vars',len(x)+len(c),'time',round(time.time()-t0,1),flush=True)
    solver=cp_model.CpSolver();solver.parameters.max_time_in_seconds=time_limit
    solver.parameters.num_search_workers=workers
    # solver.parameters.log_search_progress=True
    status=solver.Solve(model)
    if verbose: print('status',solver.StatusName(status),'obj',solver.ObjectiveValue() if status in (cp_model.OPTIMAL,cp_model.FEASIBLE) else None,'time',round(time.time()-t0,1),flush=True)
    if status in (cp_model.OPTIMAL,cp_model.FEASIBLE):
        cs={S:solver.Value(c[S]) for S in c if solver.Value(c[S])>0}
        if verbose:
            print('leaves',sum(cs.values()),'by size',{k:sum(v for S,v in cs.items() if S.bit_count()==k) for k in range(2,n+1)})
        # extract x
        xs={(S,j):solver.Value(x[S,j]) for (S,j) in x if solver.Value(x[S,j])>0}
        if save:
            json.dump({'P':list(P),'r':r,'q':q,'c':{str(k):v for k,v in cs.items()},'x':{f'{S},{j}':v for (S,j),v in xs.items()}},open(save,'w'))
        return cs,xs
    return None

if __name__=='__main__':
    n=int(sys.argv[1]); tl=float(sys.argv[2]) if len(sys.argv)>2 else 60; workers=int(sys.argv[3]) if len(sys.argv)>3 else 8; save=sys.argv[4] if len(sys.argv)>4 else None
    ps=[11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89]
    P=ps[:n]
    print('P',P,'q',[p-5 for p in P])
    solve(P,5,tl,workers,save)
