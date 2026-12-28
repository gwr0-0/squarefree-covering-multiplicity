#!/usr/bin/env python3
import json, sys
row = int(sys.argv[1]); tag = sys.argv[2]; n = int(sys.argv[3]); b = int(sys.argv[4]) if len(sys.argv) > 4 else 61
recs = json.load(open(f'bad_orbit_results_{tag}.json'))
assert len(recs) == n and all(r.get('ok') for r in recs)
recs.sort(key=lambda r: r['rep_idx'])
for bi, start in enumerate(range(0, n, b)):
    sub = recs[start:start+b]
    assert [r['rep_idx'] for r in sub] == list(range(start, min(start+b, n)))
    json.dump(sub, open(f'results_r{row}_b{bi}.json', 'w'))
    print('batch', bi, 'indices', start, '-', start+len(sub)-1)
