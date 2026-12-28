#!/usr/bin/env python3
"""Run an exact multi-master true-bad filter on a base bad-line list."""
import sys, argparse, json
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import fast_builder  # noqa
import filter_orbits as F

BEST = {42:(11,4),44:(3,1),45:(8,3),84:(17,5),85:(19,8),147:(49,20),148:(99,40),258:(217,80)}

def masters_for(row, mode='broad'):
    wf=f'weights/w_ga_row{row}.npz'; rf=f'weights/w_raw_row{row}.npz'
    bp,bq=BEST[row]
    M=[]
    # generalallocation weight at several kappas
    for p,q in [(5,2),(12,5),(8,3),(9,4),(3,1),(7,2),(bp,bq)]:
        M.append((wf,p,q))
    tf=f'weights/w_tuned_row{row}.npz'
    for p,q in [(bp,bq),(5,2),(8,3)]:
        M.append((tf,p,q))
    # raw-gap weight at several kappas
    for p,q in [(5,2),(8,3),(9,4),(3,1),(7,2),(bp,bq)]:
        M.append((rf,p,q))
    # mixed weights at 8/3
    for k in [30,100,300,1000,3000,10000]:
        M.append((f'weights/w_mix_row{row}_{k}.npz',8,3))
    # dedupe
    out=[]
    for m in M:
        if m not in out: out.append(m)
    return out

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--row',type=int,required=True)
    ap.add_argument('--orbits',required=True)
    ap.add_argument('--out',required=True)
    ap.add_argument('--set',dest='which',default='broad')
    a=ap.parse_args()
    M=masters_for(a.row, a.which)
    print('row',a.row,'masters',len(M),flush=True)
    F.filter_list(a.row,M,a.orbits,a.out)
