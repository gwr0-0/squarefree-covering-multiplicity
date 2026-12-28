#!/usr/bin/env python3
"""Solve the point-deletion-robust residual LP for each bad line orbit of a
row.  The saved integer orbit weights are proposals; exact verification is
done separately by verify_residual.py."""
import sys, json, time, os, argparse, traceback
import fast_builder  # lightweight equivalent structures + vectorized float evaluator
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))


def work(args):
    idx, L, row, p, q, maxit = args
    import point_robust_rem
    try:
        r = point_robust_rem.solve_line_set(row, L, p=p, q=q, maxit=maxit, verbose=False)
        r['rep_idx'] = idx
        return r
    except Exception:
        return dict(rep_idx=idx, Lsel=L, ok=False, error=traceback.format_exc())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--row', type=int, required=True)
    ap.add_argument('--tag', type=str, required=True)
    ap.add_argument('--p', type=int, default=5)
    ap.add_argument('--q', type=int, default=2)
    ap.add_argument('--maxit', type=int, default=30)
    ap.add_argument('--workers', type=int, default=4)
    ap.add_argument('--start', type=int, default=0)
    ap.add_argument('--stop', type=int, default=-1)
    ap.add_argument('--out', type=str, default='')
    a = ap.parse_args()
    reps = json.load(open(HERE / f'bad_line_orbits_{a.tag}.json'))
    outname = a.out or f'bad_orbit_results_{a.tag}.json'
    done = {}
    if (HERE / outname).exists():
        for r in json.load(open(HERE / outname)):
            done[r.get('rep_idx')] = r
    items = [(i, L, a.row, a.p, a.q, a.maxit) for i, L in enumerate(reps)]
    items = [x for x in items if x[0] not in done]
    if a.stop >= 0:
        items = [x for x in items if a.start <= x[0] < a.stop]
    elif a.start:
        items = [x for x in items if x[0] >= a.start]
    print('solving', len(items), 'of', len(reps), 'with workers', a.workers, flush=True)
    from multiprocessing import Pool
    out = list(done.values())
    t0 = time.time()
    with Pool(a.workers) as pool:
        for k, r in enumerate(pool.imap_unordered(work, items)):
            out.append(r)
            if (k + 1) % 10 == 0 or k == 0:
                json.dump(out, open(HERE / outname, 'w'), indent=1)
                print('done', k + 1, '/', len(items), 'idx', r.get('rep_idx'), 'ok', r.get('ok'),
                      'norm', r.get('norm'), 'iters', r.get('iters'),
                      'err', (r.get('error') or '')[:80], 'elapsed', round(time.time() - t0, 1), flush=True)
    out.sort(key=lambda x: x.get('rep_idx', -1))
    json.dump(out, open(HERE / outname, 'w'), indent=1)
    print('positive', sum(1 for r in out if r.get('ok')), 'of', len(out), flush=True)


if __name__ == '__main__':
    main()
