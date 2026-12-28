#!/usr/bin/env python3
"""Greedy master generation from residual robust LP weights.

Start from an exact true-bad orbit list.  Repeatedly pick a surviving orbit
S, solve its residual point-deletion-robust LP on R0\\S, and use the returned
integer weight as a new full-row master.  Exact G_{S'} evaluation over all
surviving orbits then removes every S' with G_{S'}>0.  State is checkpointed
after every step.
"""
import sys, json, time, argparse, hashlib, traceback
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import fast_builder  # patches trisym.build / PR.PointSym with equivalent fast forms
import point_robust_rem as PR
import filter_orbits as F
from common import trisym

N = 576


def eval_master(row, wfile, p, q, remaining):
    C0, gls, b = F.master_arrays(row, wfile, p, q)
    kept = []
    for L in remaining:
        vals = (b + gls[:, L[0]] + gls[:, L[1]] + gls[:, L[2]]
                + gls[:, L[3]] + gls[:, L[4]])
        if max(vals.tolist()) >= C0:
            kept.append(L)
    return kept, len(remaining) - len(kept)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--row', type=int, required=True)
    ap.add_argument('--start', required=True)
    ap.add_argument('--steps', type=int, default=1000)
    ap.add_argument('--p', type=int, default=5)
    ap.add_argument('--q', type=int, default=2)
    ap.add_argument('--maxit', type=int, default=40)
    ap.add_argument('--tag', default='cg')
    a = ap.parse_args()
    state_path = HERE / f'greedy_state_{a.tag}_r{a.row}.json'
    if state_path.exists():
        state = json.load(open(state_path))
    else:
        rem = json.load(open(HERE / a.start))
        rem = [[int(x) for x in L] for L in rem]
        state = dict(row=a.row, p=a.p, q=a.q, start=a.start, remaining=rem,
                     masters=[], history=[], failed=[], seconds=0.0)
    start_step = len(state['masters'])
    t_all = time.time()
    for step in range(start_step, start_step + a.steps):
        rem = state['remaining']
        if not rem:
            print('EMPTY after', step, 'masters', flush=True)
            break
        L = rem[0]
        t0 = time.time()
        try:
            r = PR.solve_line_set(a.row, L, p=a.p, q=a.q, maxit=a.maxit, verbose=False)
        except Exception:
            r = dict(ok=False, error=traceback.format_exc())
        if not r.get('ok'):
            state['failed'].append(dict(step=step, L=L, result={k: v for k, v in r.items() if k not in ('hist', 'alpha_int')}))
            print('step', step, 'FAILED LP for', L, r.get('error') or r.get('msg'), flush=True)
            json.dump(state, open(state_path, 'w'))
            # try next surviving orbit next step by rotating
            state['remaining'] = rem[1:] + [rem[0]]
            continue
        # reconstruct full-row weight from orbit alphas on the residual mask
        mask = PR.mask_after_lines(a.row, L).reshape(N)
        S = trisym.build(mask)
        alpha = np.asarray(r['alpha_int'], dtype=np.int64)
        assert len(alpha) == S['NO']
        w = alpha[S['cell_orbit']].astype(np.int64)
        assert np.all(w >= 0) and np.any(w > 0) and np.all(w[~mask] == 0)
        wname = f'weights/w_cg_{a.tag}_r{a.row}_{step}.npz'
        np.savez(HERE / wname, w=w)
        kept, killed = eval_master(a.row, wname, a.p, a.q, rem)
        # the picked orbit itself must be killed by its own residual master
        assert all(L != K for K in kept), 'picked orbit not killed by own residual master'
        state['masters'].append([wname, a.p, a.q])
        state['remaining'] = kept
        rec = dict(step=step, L=L, killed=killed, remaining=len(kept), lp_norm=r.get('norm'),
                   O=r.get('O'), NT=r.get('NT'), iters=r.get('iters'),
                   weight_sum=int(w.sum()), weight_sha256=hashlib.sha256(w.tobytes()).hexdigest(),
                   seconds=round(time.time() - t0, 2))
        state['history'].append(rec)
        state['seconds'] += time.time() - t0
        json.dump(state, open(state_path, 'w'))
        print('step', step, 'killed', killed, 'remaining', len(kept), 'lp_norm', r.get('norm'),
              'w_sum', int(w.sum()), 'sec', rec['seconds'], flush=True)
    json.dump(state, open(state_path, 'w'))
    print('DONE row', a.row, 'masters', len(state['masters']), 'remaining', len(state['remaining']),
          'seconds', round(time.time() - t_all, 1), flush=True)


if __name__ == '__main__':
    main()
