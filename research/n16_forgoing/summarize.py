#!/usr/bin/env python3
"""Summarize n=16 HiGHS runs in this directory (read-only)."""
import glob, os, re, sys
P = [7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67]
def parse(logf, tfile):
    txt = open(logf, errors='replace').read().splitlines()
    d = dict(log=os.path.basename(logf), root=None, prime=None, label=None,
             cuts='', status='INCOMPLETE/RUNNING', solve=None, total=None,
             nodes=None, iters=None, rss=None, real=None, note='', build='',
             lastprog=None, mipstart=None, count=0)
    m = re.match(r'log_base_r(\d+)_(.*)\.log$', os.path.basename(logf))
    if m:
        d['root'] = int(m.group(1)); d['label'] = m.group(2)
        d['prime'] = P[d['root']] if d['root'] < len(P) else None
    for i, l in enumerate(txt):
        if l.startswith('BUILD '):
            d['build'] = l
            mm = re.search(r'cuts=(\[.*?\])', l); d['cuts'] = mm.group(1) if mm else ''
        elif l.startswith('RESULT '):
            mm = re.search(r'name=(\S+)', l); d['status'] = mm.group(1) if mm else '?'
            mm = re.search(r'time=([\d.]+)s total=([\d.]+)s', l)
            if mm: d['solve'] = float(mm.group(1)); d['total'] = float(mm.group(2))
        elif l.startswith('info:'):
            mm = re.search(r'obj=\s*(\S+)\s+nodes=\s*(\d+)\s+lp_iters=\s*(\d+)', l)
            if mm:
                d['obj'] = mm.group(1); d['nodes'] = int(mm.group(2)); d['iters'] = int(mm.group(3))
        elif l.startswith('KILLED_MANUALLY'):
            d['note'] = l
        elif 'maximum resident set size' in l and False:
            pass
    # last progress line
    prog=[]
    for l in txt:
        m = re.match(r'^\s+(\d+)\s+(\d+)\s+(\d+)\s+([\d.]+)%\s+(\S+)\s+(\S+)\s+(\S+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+([\d.]+)s', l)
        if m: prog.append((m.group(1),m.group(4),m.group(5),m.group(6),m.group(11),m.group(12)))
    if prog: d['lastprog'] = prog[-1]; d['count']=len(prog)
    for i,l in enumerate(txt):
        if l.strip().startswith('Solving MIP model with:'):
            d['mipstart'] = '\n'.join(txt[i:i+6])
    if tfile and os.path.exists(tfile):
        tt = open(tfile, errors='replace').read()
        mm = re.search(r'^\s*([\d.]+) real', tt, re.M)
        if mm: d['real'] = float(mm.group(1))
        mm = re.search(r'^\s*(\d+)\s+maximum resident set size', tt, re.M)
        if mm: d['rss_gib'] = int(mm.group(1))/2**30
    if d['status'] == 'INCOMPLETE/RUNNING' and d['note']:
        d['status'] = 'KILLED_NO_STATUS'
    return d
if __name__ == '__main__':
    pat = sys.argv[1] if len(sys.argv)>1 else 'log_base_r*_*.log'
    rows=[]
    for lf in sorted(glob.glob(pat), key=lambda s: (int(re.search(r'r(\d+)_', s).group(1)), s)):
        m = re.match(r'log_base_r(\d+)_(.*)\.log$', os.path.basename(lf))
        if not m: continue
        tf = 'time_r%s_%s.log' % (m.group(1), m.group(2))
        rows.append(parse(lf, tf))
    for d in rows:
        if d['label']=='validate_pool57': continue
        print('| %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |' % (
            d['root'], d['prime'], d['label'],
            d['status'],
            ('%.1f'%d['solve']) if d['solve'] is not None else '-',
            ('%.1f'%d['total']) if d['total'] is not None else '-',
            d['nodes'] if d['nodes'] is not None else '-',
            d['iters'] if d['iters'] is not None else '-',
            ('%.2f'%d['rss_gib']) if d.get('rss_gib') is not None else ('%.1f'%d['real'] if d['real'] is not None else '-'),
            (d['lastprog'][5]+'s node0' if d['lastprog'] else '-'),
            d['note'][:70]))
    print()
    for d in rows:
        if d['status'] not in ('kInfeasible','kOptimal'):
            print('DETAIL', d['root'], d['label'], 'real=',d['real'],'rss=',d.get('rss_gib'),'lastprog=',d['lastprog'],'count=',d['count'],'note=',d['note'])
