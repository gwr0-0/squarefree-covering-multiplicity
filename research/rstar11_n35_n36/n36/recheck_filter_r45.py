#!/usr/bin/env python3
"""Independent exact re-check of the row-45 19-master true-bad classification.

Each master's exact big-integer arrays are recomputed from scratch in a fresh
worker (no derived data taken from the original filter run), and every one of
the 2232 candidate five-line orbits is classified bad/not-bad for that master.
The kept set is then recomputed as the intersection over all masters and
compared with true_broad_r45.json.
"""
import json, time, os
from multiprocessing import Pool

ROW = 45
BASE = 'bad_line_orbits_tuned_r45.json'
SAVED = 'true_broad_r45.json'
SUMMARY = 'true_broad_r45_summary.json'
MASTER_JOBS = None


def work_master(job):
    """Return bad flags for one master on all candidates."""
    wf, p, q, cand_path = job
    import fast_builder  # noqa: F401
    import filter_orbits as F
    t0 = time.time()
    cand = json.load(open(cand_path))
    C0, gls, b = F.master_arrays(ROW, wf, p, q)
    flags = []
    for L in cand:
        vals = (b + gls[:, L[0]] + gls[:, L[1]] + gls[:, L[2]]
                + gls[:, L[3]] + gls[:, L[4]])
        flags.append(bool(max(vals.tolist()) >= C0))
    return wf, p, q, flags, time.time() - t0


if __name__ == '__main__':
    os.environ.setdefault('OMP_NUM_THREADS', '1')
    os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
    os.environ.setdefault('MKL_NUM_THREADS', '1')
    t0 = time.time()
    summary = json.load(open(SUMMARY))
    masters = summary['masters']
    cand = json.load(open(BASE))
    saved = set(tuple(sorted(int(x) for x in L)) for L in json.load(open(SAVED)))
    assert len(cand) == 2232 and len(masters) == 19 and len(saved) == 60
    jobs = [(wf, int(p), int(q), BASE) for wf, p, q in masters]
    with Pool(2) as pool:
        results = []
        for res in pool.imap_unordered(work_master, jobs):
            results.append(res)
            print('master done', res[0], res[1], res[2], 'seconds', round(res[4], 1), flush=True)
    # preserve the summary master order
    by = {(wf, p, q): (flags, sec) for wf, p, q, flags, sec in results}
    per_counts = []
    flags_by_cand = [[] for _ in cand]
    for wf, p, q in masters:
        flags, sec = by[(wf, int(p), int(q))]
        per_counts.append(sum(flags))
        for i, f in enumerate(flags):
            flags_by_cand[i].append(f)
    calc = set()
    badflags = []
    for i, L in enumerate(cand):
        allbad = all(flags_by_cand[i])
        if allbad:
            calc.add(tuple(sorted(int(x) for x in L)))
        badflags.append(dict(L=L, per_master_bad=flags_by_cand[i]))
    out = dict(row=ROW, n_input=len(cand), n_masters=len(masters),
               per_master_true_bad=per_counts, n_keep_calc=len(calc),
               matches_saved=(calc == saved),
               matches_filter_summary=(per_counts == summary['master_true_bad']),
               seconds=time.time() - t0)
    json.dump(badflags, open('recheck_filter_r45_badflags.json', 'w'))
    json.dump(out, open('recheck_filter_r45_summary.json', 'w'), indent=1)
    print(json.dumps(out, indent=1))
    print('RECHECK FILTER ROW 45:', 'PASS' if out['matches_saved'] and out['matches_filter_summary'] else 'FAIL')
