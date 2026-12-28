#!/usr/bin/env python3
"""Faster equivalent residual symmetry structures.

The original trisym.build also builds, for every (xclass,yclass,zclass)
combination, complete line and point orbit partitions.  The residual
PointSym/PointLP evaluators only need the triple orbit representatives, and
the top-5 over point orbits is equivalent (for orbit-invariant weights) to
the top-5 over all 576 cells, which the exact big-integer verifier already
uses.  This module therefore keeps the same cell orbits, coordinate types
and triple representatives as trisym.build, but omits the line/point orbit
caches and evaluates the top-5 over all 576 cells directly.

No exact decision changes: verify_residual.py still recomputes the bracket
with core.triple_gains in Python big integers.  The fast code only proposes
arguments and floating-point pruning candidates.
"""
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
for _p in (HERE.parent / 'n36_g3lp', HERE.parent / 'p11_row3152', str(HERE)):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

import symmetry
import trisym
import point_robust_rem as PR
import gclib as G
from lp_kappa_del import threshold_num


def build_fast(mask_flat):
    S = symmetry.build(mask_flat)
    xg, yg, zg = S['xg'], S['yg'], S['zg']
    triples = []
    for o in range(S['NO']):
        v = int(S['orbit_cells'][o][0])
        xv, yv, zv = v // 96, (v % 96) // 12, v % 12
        for i in trisym._types(xg, xv):
            for j in trisym._types(yg, yv):
                for k in trisym._types(zg, zv):
                    triples.append(dict(v=v, i=int(i), j=int(j), k=int(k),
                                        cell_orbit=o))
    S['triples'] = triples
    return S


class FastPointSym(PR.PointSym):
    """Same attributes and interface, no per-triple point orbit tables."""

    def __init__(self, S, p=5, q=2, sched=None, Lam=None):
        self.S = S
        self.p = p
        self.q = q
        self.sched = G.get_sched('4') if sched is None else sched
        if Lam is None:
            Lam = threshold_num(p, q)
        self.Lam = int(Lam)
        A, B, C, F, H, Lam = G.coeffs(p, q, self.sched, self.Lam)
        self.Ai, self.Bi, self.Ci, self.Fi, self.Hi = A, B, C, F, H
        self.Af, self.Bf, self.Cf, self.Ff, self.Hf = map(float, (A, B, C, F, H))
        self.Lamf = float(Lam)
        self.CV = G.cv_matrix(p, q)
        self.CVf = self.CV.astype(float)
        self.co = S['cell_orbit']
        self.O = S['NO']
        self.osz = S['orbit_size'].astype(float)
        self.mask = S['mask'].reshape(PR.N)
        self.triples = S['triples']
        self.NT = len(self.triples)
        self.tv = np.array([t['v'] for t in self.triples], dtype=np.int64)
        self.ti = np.array([t['i'] for t in self.triples], dtype=np.int64)
        self.tj = np.array([t['j'] for t in self.triples], dtype=np.int64)
        self.tk = np.array([t['k'] for t in self.triples], dtype=np.int64)
        self.t_point_reps = None
        self.t_point_mult = None

    def eval_float(self, alpha, P=None, want_pieces=False):
        P = self.precompute(alpha) if P is None else P
        w = P['w']
        Jv = P['Jv']
        sx, sy, sz = P['px'], P['py'], P['pz']
        baseP = P['baseP']
        Af, Bf, Lamf = self.Af, self.Bf, self.Lamf
        nt = self.NT
        vals = np.empty(nt)
        chunk = 128 if nt > 20000 else 256
        for s in range(0, nt, chunk):
            e = min(nt, s + chunk)
            vs = self.tv[s:e]
            ii = self.ti[s:e]
            jj = self.tj[s:e]
            kk = self.tk[s:e]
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
                v = int(self.tv[t])
                i = int(self.ti[t])
                j = int(self.tj[t])
                k = int(self.tk[t])
                hp = baseP[v] - Bf * (
                    (PR.XP == i).astype(np.float64)
                    + (PR.YP == j) + (PR.ZP == k)) * w
                idx = np.argpartition(hp, -5)[-5:]
                gsel[t] = ([int(x) for x in idx],)
        return Gv, arg, vals, gsel, P


def patch():
    trisym.build = build_fast
    PR.PointSym = FastPointSym


patch()
