#!/usr/bin/env python3
import sys,time,json,warnings
warnings.filterwarnings('ignore')
from ortools.sat.python import cp_model

def solve(q,r=5,time_limit=60,workers=8,save=None,verbose=True):
    n=len(q);Nmask=1<<n
    model=cp_model.CpModel();t0=time.time()
    x={}
    for S in range(Nmask):
        for j in range(n):
            if not (S>>j&1):
                x[S,j]=model.new_int_var(0,10**9,f'x_{S}_{j}')
    c={}
    for S in range(Nmask):
        if S.bit_count()>=2:
            c[S]=model.new_int_var(0,r,f'c_{S}')
        else:
            c[S]=model.new_constant(0)
    model.add(sum(x[0,j] for j in range(n))==1)
    for S in range(1,Nmask):
        arr=[q[j]*x[S^(1<<j),j] for j in range(n) if S>>j&1]
        out=[x[S,j] for j in range(n) if not S>>j&1]
        model.add(sum(arr)==c[S]+sum(out))
    if verbose: print('model built n',n,'vars',len(x)+len(c),'time',round(time.time()-t0,1),flush=True)
    solver=cp_model.CpSolver();solver.parameters.max_time_in_seconds=time_limit
    solver.parameters.num_search_workers=workers
    status=solver.solve(model)
    if verbose: print('status',solver.status_name(status),'time',round(time.time()-t0,1),flush=True)
    if status in (cp_model.OPTIMAL,cp_model.FEASIBLE):
        cs={S:solver.value(c[S]) for S in c if solver.value(c[S])>0}
        xs={(S,j):solver.value(x[S,j]) for (S,j) in x if solver.value(x[S,j])>0}
        if verbose: print('leaves',sum(cs.values()),'by size',{k:sum(v for S,v in cs.items() if S.bit_count()==k) for k in range(2,n+1)})
        if save: json.dump({'q':q,'r':r,'c':{str(k):v for k,v in cs.items()},'x':{f'{S},{j}':v for (S,j),v in xs.items()}},open(save,'w'))
        return cs,xs
    return None

if __name__=='__main__':
    n=int(sys.argv[1]);tl=float(sys.argv[2]) if len(sys.argv)>2 else 60;workers=int(sys.argv[3]) if len(sys.argv)>3 else 8;save=sys.argv[4] if len(sys.argv)>4 else None
    ps=[11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89]
    q=[p-5 for p in ps[:n]]
    print('q',q)
    solve(q,5,tl,workers,save)
