#!/usr/bin/env python3
import sys,itertools,time,warnings
warnings.filterwarnings('ignore')
from ortools.sat.python import cp_model

def solve(q,r,must_dirs=False,tl=30):
 n=len(q);Q=[1]
 for v in q:Q.append(Q[-1]*v)
 N=Q[-1];m=cp_model.CpModel();vars={}; bydir={}
 for S in range(1,1<<n):
  if S.bit_count()<2:continue
  # boxes values product q_i
  T=[i for i in range(n) if S>>i&1]
  st=1;strd=[]
  for i in T:strd.append(st);st*=q[i]
  vs=[]
  for b in range(st):
   y=m.new_bool_var(f'y_{S}_{b}');vars[S,b]=y;vs.append(y)
  bydir[S]=vs
  if must_dirs:m.add(sum(vs)>=1)
  m.add(sum(vs)<=r)
 # coverage point x: for each S, b=x projection
 for x in range(N):
  digs=[]
  for i in range(n):digs.append((x//Q[i])%q[i])
  terms=[]
  for S in range(1,1<<n):
   if S.bit_count()<2:continue
   T=[i for i in range(n) if S>>i&1]
   st=1;b=0
   for i in T:b+=digs[i]*st;st*=q[i]
   terms.append(vars[S,b])
  m.add_bool_or(terms)
 sol=cp_model.CpSolver();sol.parameters.max_time_in_seconds=tl;sol.parameters.num_search_workers=8
 st=sol.solve(m);print('q',q,'r',r,'N',N,'status',sol.status_name(st),'time',round(sol.wall_time,2))
 if st in (cp_model.OPTIMAL,cp_model.FEASIBLE):
  print('boxes',sum(sol.value(v) for v in vars.values()))
 return st,sol,vars

if __name__=='__main__':
 solve([2,2,2,2],1,False,10)
 solve([3,3,3,3],2,False,10)
