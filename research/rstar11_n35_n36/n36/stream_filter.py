#!/usr/bin/env python3
"""Streaming exact multi-master filter split across two workers.

Each worker independently filters the input orbit list by its assigned
masters, one master at a time (low memory).  The final true-bad set is the
intersection of the two worker outputs, equivalently all input orbits bad for
every master.  All decisions use exact Python big integers via
filter_orbits.master_arrays.
"""
import sys, json, time, argparse
from multiprocessing import Pool
HERE = __import__('pathlib').Path(__file__).resolve().parent


def work_subset(args):
    row, jobs = args
    import fast_builder  # noqa
    import filter_orbits as F
    alpha = None


def _subset_worker(payload):
    row, jobs, cand = payload
    import fast_builder  # noqa
    import filter_orbits as F
    cur = [list(map(int, L)) for L in cand]
    counts = []
    t0 = time.time()
    for wf, p, q in jobs:
        ts = time.time()
        C0, gls, b = F.master_arrays(row, wf, int(p), int(q))
        kept = []
        for L in cur:
            vals = (b + gls[:, L[0]] + gls[:, L[1]] + gls[:, L[2]]
                    + gls[:, L[3]] + gls[:, L[4]])
            if max(vals.tolist()) >= C0:
                kept.append(L)
        print('subset master', wf, p, q, 'kept', len(kept), 'of', len(cur),
              'master_s', round(time.time() - ts, 1), flush=True)
        counts.append(len(kept))
        cur = kept
        if not cur:
            break
    return cur, counts, time.time() - t0


def stream_filter(row, jobs, cand, workers=2):
    if workers <= 1:
        return _subset_worker((row, jobs, cand))
    # split jobs round-robin so both halves have similar work
    halves = [jobs[0::2], jobs[1::2]]
    payloads = [(row, h, cand) for h in halves if h]
    with Pool(len(payloads)) as pool:
        res = pool.map(_subset_worker, payloads)
    finals = [set(tuple(sorted(int(x) for x in L)) for L in r[0]) for r in res]
    inter = set.intersection(*finals) if finals else set()
    return [list(x) for x in sorted(inter)], [r[1] for r in res], sum(r[2] for r in res)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--row', type=int, required=True)
    ap.add_argument('--input', required=True)
    ap.add_argument('--masters', required=True, help='JSON list of [weight_file,p,q]')
    ap.add_argument('--out', required=True)
    ap.add_argument('--workers', type=int, default=2)
    a = ap.parse_args()
    jobs = json.load(open(HERE / a.masters))
    cand = json.load(open(HERE / a.input))
    t0 = time.time()
    kept, counts, secs = stream_filter(a.row, jobs, cand, a.workers)
    json.dump(kept, open(HERE / a.out, 'w'))
    meta = dict(row=a.row, input=a.input, out=a.out, n_input=len(cand),
                n_keep=len(kept), n_masters=len(jobs), masters=jobs,
                per_worker_counts=counts, seconds=time.time() - t0)
    import pathlib
    meta_name = pathlib.Path(a.out).stem + '_summary.json'
    json.dump(meta, open(HERE / meta_name, 'w'), indent=1)
    print(json.dumps({k: meta[k] for k in ['row','n_input','n_keep','n_masters','seconds']}, indent=1))
    print('STREAM FILTER DONE', len(kept), 'kept')
