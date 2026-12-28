#!/usr/bin/env python3
import json
recs = []
for b in range(6):
    recs += json.load(open(f'verified_r85_b{b}.json'))
recs.sort(key=lambda x: x['idx'])
assert len(recs) == 366
assert [x['idx'] for x in recs] == list(range(366))
assert all(x.get('ok') and x.get('support_ok') and x.get('pruned_ok') for x in recs)
json.dump(recs, open('verified_r85_true366.json', 'w'), indent=1)
print('assembled', len(recs), 'records')
print('min norm', min(x['norm'] for x in recs), 'min margin ratio', min(x['margin_ratio'] for x in recs))
