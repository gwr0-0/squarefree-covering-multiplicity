#!/usr/bin/env python3
"""Accounting for p11-rem8: all eight remaining rows closed."""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
PREV_CLOSED = 37250
TOTAL = 37258
PREV_UNRESOLVED = [42, 44, 45, 84, 85, 147, 148, 258]
NEW = [42, 44, 45, 84, 85, 147, 148, 258]
UNRESOLVED = [r for r in PREV_UNRESOLVED if r not in NEW]
v45 = json.load(open(HERE / 'verified_r45_true60.json'))
v85 = json.load(open(HERE / 'verified_r85_true366.json'))
t45 = json.load(open(HERE / 'true_broad_r45.json'))
t85 = json.load(open(HERE / 'true_broad_r85.json'))
for ver, tl, n, row in [(v45, t45, 60, 45), (v85, t85, 366, 85)]:
    assert len(ver) == n and len(tl) == n
    assert all(x['ok'] and x['support_ok'] and x['pruned_ok'] for x in ver)
    assert all(int(x['exact_gap']) > 0 for x in ver)
    assert sorted(x['idx'] for x in ver) == list(range(n))
    assert all(sorted(int(a) for a in x['Lsel']) == sorted(int(a) for a in tl[x['idx']]) for x in ver)
    assert all(x['row'] == row and (x['p'], x['q']) == (5, 2) for x in ver)
greedy = {}
for row, nbase, nt0, ng in [(42, 5048, 1213, 79), (44, 8384, 1012, 49), (84, 4306, 1737, 92),
                            (147, 6231, 1333, 92), (148, 2688, 1093, 70), (258, 7018, 526, 31)]:
    rc = json.load(open(HERE / f'recheck_greedy_r{row}_summary.json'))
    st = json.load(open(HERE / f'greedy_state_cg_r{row}.json'))
    fs = json.load(open(HERE / f'true_broad_r{row}_summary.json'))
    assert rc['row'] == row and rc['n_base'] == nbase and rc['n_T0'] == nt0
    assert rc['recomputed_T0'] == nt0 and rc['matches_saved_T0'] is True
    assert rc['n_greedy_masters'] == ng and rc['all_step_counts_match'] is True
    assert rc['final_remaining'] == 0 and rc['pass'] is True
    assert len(st['masters']) == ng and st['remaining'] == []
    assert sum(h['killed'] for h in st['history']) == nt0 and st['history'][-1]['remaining'] == 0
    assert fs['n_input'] == nbase and fs['n_keep'] == nt0 and len(fs['masters']) == (20 if row == 44 else 22)
    greedy[str(row)] = dict(base_over_cover=nbase, initial_masters=len(fs['masters']), T0_true_bad=nt0,
                            greedy_masters=ng, final_remaining=0,
                            independent_chain_recheck='PASS', residual_certificates_needed=0)
fs45 = json.load(open(HERE / 'true_broad_r45_summary.json'))
fs85 = json.load(open(HERE / 'true_broad_r85_summary.json'))
out = dict(
    date='2026-12-28', agent='p11-rem8',
    baseline=dict(closed=PREV_CLOSED, total=TOTAL, unresolved=PREV_UNRESOLVED,
                  source='.work/p11_rem10/REPORT.md'),
    new_closed_rows=NEW, new_closed_count=len(NEW),
    closed_total=PREV_CLOSED + len(NEW), unresolved_rows=UNRESOLVED,
    unresolved_count=len(UNRESOLVED), n36_excluded=True, all_n_closed=False,
    method_summary=('Rows 45 and 85 closed by finite multi-master filters (19/22 masters) '
                    'leaving 60 and 366 true-bad orbits, each with an exact big-integer '
                    'residual certificate. Rows 42,44,84,147,148,258 closed by initial '
                    '22-master (20 distinct for row44) filters followed by greedy '
                    'residual-weight masters that filter the true-bad set to zero '
                    '(79,49,92,92,70,31 masters), independently rechecked exactly.'),
    row45=dict(base_overcover=2232, filter_masters=len(fs45['masters']), true_bad=fs45['n_keep'],
               dropped=fs45['n_drop'], residual_verified=len(v45), residual_kappa='5/2',
               min_exact_gap_norm=min(v['norm'] for v in v45),
               min_margin_ratio=min(v['margin_ratio'] for v in v45)),
    row85=dict(base_overcover=3442, filter_masters=len(fs85['masters']), true_bad=fs85['n_keep'],
               dropped=fs85['n_input'] - fs85['n_keep'], residual_verified=len(v85), residual_kappa='5/2',
               min_exact_gap_norm=min(v['norm'] for v in v85),
               min_margin_ratio=min(v['margin_ratio'] for v in v85)),
    greedy_rows=greedy,
)
json.dump(out, open(HERE / 'SUMMARY.json', 'w'), indent=1)
print(json.dumps(out, indent=1))
print('PASS accounting:', out['closed_total'], 'of', TOTAL, 'closed;', len(UNRESOLVED), 'unresolved')
