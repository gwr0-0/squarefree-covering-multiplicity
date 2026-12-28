#!/usr/bin/env python3
"""Independent exact recheck of the full row chain:

  base over-cover --(initial M0 masters)--> T0 --(greedy masters)--> empty.

All filter decisions are recomputed from scratch with exact big integers.
"""
import sys, json, hashlib, time, argparse
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import fast_builder  # noqa: F401
import filter_orbits as F


def apply_master(row, wf, p, q, cur):
    C0, gls, b = F.master_arrays(row, wf, int(p), int(q))
    kept = []
    for L in cur:
        vals = (b + gls[:, L[0]] + gls[:, L[1]] + gls[:, L[2]]
                + gls[:, L[3]] + gls[:, L[4]])
        if max(vals.tolist()) >= C0:
            kept.append(L)
    return kept


def key(L):
    return tuple(sorted(int(x) for x in L))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--row', type=int, required=True)
    a = ap.parse_args()
    row = a.row
    t0 = time.time()
    mask = np.load(HERE.parent / 'n36_g3lp' / 'allow36.npz')['allow'][row].reshape(576).astype(bool)
    fs = json.load(open(HERE / f'true_broad_r{row}_summary.json'))
    base_file = fs.get('orbit_file') or fs.get('input')
    base = [[int(x) for x in L] for L in json.load(open(HERE / base_file))]
    T0 = [[int(x) for x in L] for L in json.load(open(HERE / f'true_broad_r{row}.json'))]
    st = json.load(open(HERE / f'greedy_state_cg_r{row}.json'))
    M0 = fs['masters']
    G = st['masters']
    hist = st['history']
    print('row', row, 'base', len(base), 'M0', len(M0), 'T0', len(T0), 'G', len(G), flush=True)

    # Validate every greedy weight exactly: nonnegative integer, support inside R0,
    # sum and hash agree with the recorded history.
    for i, (wf, p, q) in enumerate(G):
        w = np.load(HERE / wf)['w'].astype(np.int64)
        assert w.shape == (576,) and np.all(w >= 0) and np.all(w[~mask] == 0)
        assert int(w.sum()) == hist[i]['weight_sum']
        sha = hashlib.sha256(w.tobytes()).hexdigest()
        assert sha == hist[i]['weight_sha256']
    # Validate initial master support (nonnegative, inside R0).
    for wf, p, q in M0:
        w = np.load(HERE / wf)['w'].astype(np.int64)
        assert w.shape == (576,) and np.all(w >= 0) and np.all(w[~mask] == 0)

    # 1. Base over-cover filtered by initial 22 masters must reproduce T0.
    cur = base
    init_counts = []
    for j, (wf, p, q) in enumerate(M0):
        cur = apply_master(row, wf, p, q, cur)
        init_counts.append(len(cur))
        if (j + 1) % 5 == 0:
            print('M0', j + 1, '/', len(M0), 'kept', len(cur), 't', round(time.time() - t0, 1), flush=True)
    matches_T0 = (len(cur) == len(T0) and {key(x) for x in cur} == {key(x) for x in T0})
    print('T0 match', matches_T0, 'recomputed', len(cur), 'saved', len(T0), flush=True)

    # 2. T0 filtered sequentially by greedy masters must reach empty, with the
    #    recorded per-step killed/remaining counts.
    cur = T0
    step_counts = []
    step_ok = []
    for i, (wf, p, q) in enumerate(G):
        before = len(cur)
        cur = apply_master(row, wf, p, q, cur)
        killed = before - len(cur)
        rec = hist[i]
        good = (killed == rec['killed'] and len(cur) == rec['remaining'])
        step_ok.append(good)
        step_counts.append(len(cur))
        if (i + 1) % 10 == 0 or i == len(G) - 1:
            print('G', i + 1, '/', len(G), 'kept', len(cur), 'killed', killed,
                  'recorded', rec['killed'], 'ok', good, 't', round(time.time() - t0, 1), flush=True)

    out = dict(row=row, base_file=base_file, n_base=len(base), n_initial_masters=len(M0),
               n_T0=len(T0), recomputed_T0=len(cur) if False else None,
               matches_saved_T0=matches_T0, n_greedy_masters=len(G),
               all_step_counts_match=all(step_ok), final_remaining=len(cur),
               initial_counts=init_counts, greedy_counts=step_counts,
               seconds=time.time() - t0)
    # recomputed_T0 not retained above; use initial count list last value
    out['recomputed_T0'] = init_counts[-1] if init_counts else len(base)
    out['pass'] = bool(matches_T0 and all(step_ok) and len(cur) == 0 and
                       sum(h['killed'] for h in hist) == len(T0))
    json.dump(out, open(HERE / f'recheck_greedy_r{row}_summary.json', 'w'), indent=1)
    print(json.dumps({k: out[k] for k in ['row','n_base','n_initial_masters','n_T0','recomputed_T0',
                                          'matches_saved_T0','n_greedy_masters','all_step_counts_match',
                                          'final_remaining','seconds','pass']}, indent=1), flush=True)
    print('RECHECK GREEDY CHAIN ROW', row, ':', 'PASS' if out['pass'] else 'FAIL', flush=True)


if __name__ == '__main__':
    main()
