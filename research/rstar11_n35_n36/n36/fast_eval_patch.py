#!/usr/bin/env python3
"""Monkeypatch point_robust_rem.PointSym.eval_float with a vectorized float
evaluator.  The mathematics is identical: hp_t(u) = (A - Lam*CV[v_t,u]
- B*pen_t(u))*w(u) for all 576 cells u, and Top5 is the sum of the five
largest values (zeros outside the support included).  Only proposals change;
all final decisions use verify_residual.py with exact big integers."""
import numpy as np
import point_robust_rem as PR


def fast_eval_float(self, alpha, P=None, want_pieces=False):
    P = self.precompute(alpha) if P is None else P
    w = P['w']; Jv = P['Jv']; sx, sy, sz = P['px'], P['py'], P['pz']
    baseP = P['baseP']
    Af, Bf, Lamf = self.Af, self.Bf, self.Lamf
    nt = self.NT
    vals = np.empty(nt)
    chunk = 128 if nt > 20000 else 256
    for s in range(0, nt, chunk):
        e = min(nt, s + chunk)
        vs = self.tv[s:e]; ii = self.ti[s:e]; jj = self.tj[s:e]; kk = self.tk[s:e]
        pen = ((PR.XP[None, :] == ii[:, None]).astype(np.float64)
               + (PR.YP[None, :] == jj[:, None])
               + (PR.ZP[None, :] == kk[:, None]))
        H = baseP[vs] - Bf * pen * w[None, :]
        part = np.argpartition(H, -5, axis=1)[:, -5:]
        top = np.take_along_axis(H, part, axis=1).sum(axis=1)
        vals[s:e] = Lamf * Jv[vs] + Bf * (sx[ii] + sy[jj] + sz[kk]) + top
    arg = int(vals.argmax())
    Gv = P['C0'] - float(vals.max())
    gsel = None
    if want_pieces:
        order = np.argsort(-vals)[:200]
        gsel = [None] * nt
        for t in order:
            t = int(t)
            v = int(self.tv[t]); i = int(self.ti[t]); j = int(self.tj[t]); k = int(self.tk[t])
            hp = baseP[v] - Bf * (
                (PR.XP == i).astype(np.float64) + (PR.YP == j) + (PR.ZP == k)) * w
            idx = np.argpartition(hp, -5)[-5:]
            gsel[t] = ([int(x) for x in idx],)
    return Gv, arg, vals, gsel, P


PR.PointSym.eval_float = fast_eval_float


if __name__ == '__main__':
    import sys, json, time
    row = 87
    recs = json.load(open('bad_orbit_results_r87_true132.json'))
    L = recs[0]['Lsel']
    import common
    from common import trisym
    m = PR.mask_after_lines(row, L)
    S = trisym.build(m.reshape(common.N))
    GW = PR.PointSym(S, 5, 2)
    # random invariant alpha
    rng = np.random.default_rng(1)
    a = rng.random(GW.O)
    a = a / a.sum() * 0.001
    import importlib
    orig = importlib.import_module('point_robust_rem')
    # compare against the original implementation, saved before patching? module is patched;
    # original formula computed directly here for a few triples
    P = GW.precompute(a)
    t0 = time.time(); Gf, arg, vals, gsel, P2 = GW.eval_float(a, want_pieces=True); tf = time.time() - t0
    print('fast time', tf, 'G', Gf, 'arg', arg, 'nt', GW.NT)
    # independent direct check for a few triples over all 576 cells
    w = P['w']; baseP = P['baseP']; Af, Bf, Lamf = GW.Af, GW.Bf, GW.Lamf
    for t in [0, 1, NT//2, NT-1] if False else [0, 1, GW.NT // 2, GW.NT - 1]:
        v = int(GW.tv[t]); i = int(GW.ti[t]); j = int(GW.tj[t]); k = int(GW.tk[t])
        hp = baseP[v] - Bf * ((PR.XP == i).astype(float) + (PR.YP == j) + (PR.ZP == k)) * w
        top = np.sort(hp)[-5:].sum()
        val = Lamf * P['Jv'][v] + Bf * (P['px'][i] + P['py'][j] + P['pz'][k]) + top
        print('t', t, 'fast', vals[t], 'direct', val, 'diff', vals[t] - val)
