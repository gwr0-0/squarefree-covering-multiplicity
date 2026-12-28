#!/usr/bin/env python3
"""Cutting-plane LP for the coupled three-axis bound G3 over G-invariant
weights.  A G3 piece is linear in the orbit weights, so the LP has only the
cell-orbit weights, five epigraph statistics and one gap variable.  HiGHS is
proposal-only; any certificate is re-checked in exact big integers."""
import sys, time, json, hashlib
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix, csr_matrix, vstack
from scipy.optimize import linprog

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gclib as G
import trisym, g3sym

NX, NY, NZ, N = 6, 8, 12, 576
XP, YP, ZP = G.COORD[:, 0], G.COORD[:, 1], G.COORD[:, 2]


def orbit_agg(co, vec, O):
    return np.bincount(co, weights=vec, minlength=O)


def base_constraints(GS):
    """Return (A_ub sparse, b_ub) for the shared statistics epigraphs."""
    O = GS.O; co = GS.co; osz = GS.osz; S = GS.S
    X = GS.Ai;
    E, LX, LY, LZ, M = O, O + 1, O + 2, O + 3, O + 4
    rows = []; cols = []; vals = []
    rr = 0
    # M >= alpha_o
    for o in range(O):
        rows += [rr, rr]; cols += [o, M]; vals += [1.0, -1.0]; rr += 1
    # Lx: yz-lines
    for y in range(NY):
        for z in range(NZ):
            cells = np.array([x * 96 + y * 12 + z for x in range(NX)])
            agg = orbit_agg(co, np.ones(cells.size), O) if False else np.bincount(co[cells], minlength=O).astype(float)
            nz = np.nonzero(agg)[0]
            rows += [rr] * (len(nz) + 1); cols += list(nz) + [LX]; vals += list(agg[nz]) + [-1.0]; rr += 1
    # Ly: xz-lines
    for x in range(NX):
        for z in range(NZ):
            cells = np.array([x * 96 + y * 12 + z for y in range(NY)])
            agg = np.bincount(co[cells], minlength=O).astype(float)
            nz = np.nonzero(agg)[0]
            rows += [rr] * (len(nz) + 1); cols += list(nz) + [LY]; vals += list(agg[nz]) + [-1.0]; rr += 1
    # Lz: xy-lines
    for x in range(NX):
        for y in range(NY):
            cells = np.array([x * 96 + y * 12 + z for z in range(NZ)])
            agg = np.bincount(co[cells], minlength=O).astype(float)
            nz = np.nonzero(agg)[0]
            rows += [rr] * (len(nz) + 1); cols += list(nz) + [LZ]; vals += list(agg[nz]) + [-1.0]; rr += 1
    # E rows at orbit reps of v
    for o in range(O):
        v = S['orbit_cells'][o][0]
        xv, yv, zv = v // 96, (v % 96) // 12, v % 12
        base = (((XP == xv) & (YP == yv)).astype(float)
                + ((XP == xv) & (ZP == zv))
                + ((YP == yv) & (ZP == zv)))
        base[v] -= 1.0
        agg = orbit_agg(co, base, O)
        nz = np.nonzero(agg)[0]
        rows += [rr] * (len(nz) + 1); cols += list(nz) + [E]; vals += list(agg[nz]) + [-1.0]; rr += 1
    A = csr_matrix((np.array(vals, dtype=float), (np.array(rows), np.array(cols))), shape=(rr, O + 6))
    return A


class LP:
    def __init__(self, GS, scale=None):
        self.GS = GS
        self.O = GS.O
        self.NV = GS.O + 6
        self.E, self.LX, self.LY, self.LZ, self.M, self.HC = (GS.O, GS.O + 1, GS.O + 2, GS.O + 3, GS.O + 4, GS.O + 5)
        self.scale = float(GS.p * GS.q * GS.sched['D']) if scale is None else float(scale)
        self.base = base_constraints(GS)
        self.pieces = {}
        self.Aeq = csr_matrix((GS.osz.astype(float), (np.zeros(GS.O, dtype=int), np.arange(GS.O))), shape=(1, self.NV))
        self.beq = np.array([1.0])
        c = np.zeros(self.NV)
        c[:GS.O] = -GS.Af / self.scale * GS.osz
        c[self.E] = GS.Cf / self.scale
        c[self.LX] = GS.Ff / self.scale
        c[self.LY] = GS.Ff / self.scale
        c[self.LZ] = GS.Ff / self.scale
        c[self.M] = (GS.Ff + GS.Hf) / self.scale
        c[self.HC] = 1.0
        self.c = c
        self.lb = np.zeros(self.NV); self.ub = np.full(self.NV, np.inf)
        self.ub[:GS.O] = 1.0
        orb_ok = np.array([bool(GS.mask[GS.S['orbit_cells'][o][0]]) for o in range(GS.O)])
        self.ub[:GS.O] = orb_ok.astype(float)
        self.lb[self.HC] = -np.inf

    def add_piece(self, key, coef_o):
        if key not in self.pieces:
            self.pieces[key] = np.asarray(coef_o, dtype=float)
            return True
        return False

    def add_pieces_from(self, alpha, topk=40, min_bracket_frac=0.0):
        G_float, arg, vals, gsel, P = self.GS.eval_float(alpha, want_pieces=True)
        order = np.argsort(-vals)[:topk]
        if min_bracket_frac > 0:
            thr = float(vals.max()) - min_bracket_frac
            order = [t for t in order if vals[t] >= thr]
        added = 0
        for t in order:
            Lsel, Psel = gsel[t]
            key = (int(t), tuple(sorted(Lsel)), tuple(sorted(Psel)))
            coef = self.GS.piece_coefs(int(t), Lsel, Psel) / self.scale
            if self.add_piece(key, coef):
                added += 1
        return G_float, int(arg), vals, P, added

    def solve(self):
        rows = [self.base]
        if self.pieces:
            P = np.vstack([np.concatenate([v, [0.0, 0.0, 0.0, 0.0, 0.0, -1.0]]) for v in self.pieces.values()])
            rows.append(csr_matrix(P))
        A_ub = vstack(rows, format='csr')
        b_ub = np.zeros(A_ub.shape[0])
        res = linprog(self.c, A_ub=A_ub, b_ub=b_ub, A_eq=self.Aeq, b_eq=self.beq,
                      bounds=list(zip(self.lb, self.ub)), method='highs')
        return res

    def eval_alpha(self, x):
        alpha = np.asarray(x[:self.O], dtype=float)
        return alpha


def solve_row(row, p, q, S, allow, init_w=None, Lam=None, scales=(10**7, 10**9, 10**10, 10**11, 10**12),
              maxit=40, add_top=60, sep_topk=200, verbose=True, tag='', stop_gap=1e-10):
    """Cutting-plane solve.  Returns record with LP history, best exact candidate."""
    GS = g3sym.G3Sym(S, p, q, Lam=Lam)
    lp = LP(GS)
    # initial pieces
    if init_w is not None:
        w, ai, L = GS.sym_integer(init_w)
        alpha0 = ai / L
    else:
        # uniform on allowed orbits
        ok = np.array([bool(GS.mask[S['orbit_cells'][o][0]]) for o in range(GS.O)], dtype=float)
        alpha0 = ok / np.sum(GS.osz * ok)
    gf0, arg0, vals0, P0, added = lp.add_pieces_from(alpha0, topk=add_top)
    hist = []
    best = None   # (float G3, scale, w)
    last_lp = None
    t0 = time.time()
    for it in range(maxit):
        res = lp.solve()
        if not res.success:
            return dict(row=row, ok=False, msg=str(res.message), family='G3', p=p, q=q, iters=it,
                        ncol=lp.NV, nrow=lp.base.shape[0] + len(lp.pieces), hist=hist,
                        time=time.time() - t0)
        alpha = res.x[:GS.O]
        lpval = float(-res.fun)   # = -restricted max G3/(pq D)
        last_lp = lpval
        # evaluation at LP solution
        Gtrue, arg, vals, gsel, P = GS.eval_float(alpha, want_pieces=True)
        norm_true = Gtrue / lp.scale if False else Gtrue
        # NOTE eval_float returns G3 in integer-coefficient units for weight sum 1,
        # while lpval is G3/(pq D).  Convert:
        norm_true = Gtrue / lp.scale
        if verbose:
            print(f'  [{tag} row {row} k={p}/{q}] it {it} lp={lpval:.6g} true={norm_true:.6g} '
                  f'pieces={len(lp.pieces)} ubgap={lpval-norm_true:.3g} t={time.time()-t0:.1f}', flush=True)
        hist.append(dict(it=it, lpval=lpval, true_norm=norm_true, npieces=len(lp.pieces),
                         arg=int(arg)))
        # record / test rounded candidates at LP alpha
        if norm_true > 0:
            for sc in scales:
                ai_int = np.round(alpha * sc).astype(np.int64)
                if ai_int.sum() == 0:
                    continue
                w = ai_int[GS.co]
                ar = ai_int.astype(float) / float(sc)
                gf = GS.eval_float(ar)[0] / lp.scale
                # scale: eval on w/sc gives G3(w)/sc ; normalize by pqD
                if best is None or gf > best[0]:
                    best = (float(gf), int(sc), w.copy(), None)
                if gf > 0:
                    # exact check on integer weight
                    import c3_true
                    ge, arge, nl = c3_true.c3_true(w, p, q, Lam)
                    gf_exact = ge / (GS.p * GS.q * GS.sched['D'] * float(w.sum()))
                    if gf_exact > 0:
                        rec = dict(row=row, ok=True, family='G3', p=p, q=q, Lam=int(GS.Lam),
                                   scale=int(sc), weight_sum=int(w.sum()), G3=int(ge), arg=[int(a) for a in arge],
                                   norm=float(gf_exact), leaves=int(nl), iters=it + 1,
                                   nrow=lp.base.shape[0] + len(lp.pieces), lpval=lpval,
                                   w=w.tolist(), time=time.time() - t0, hist=hist,
                                   weight_sha256=hashlib.sha256(w.tobytes()).hexdigest())
                        return rec
        # stopping: restricted LP says no positive gap, and true eval consistent
        if lpval <= stop_gap:
            break
        # add violated pieces (top triples at LP alpha)
        G2, arg2, vals2, gsel2, added2 = lp.add_pieces_from(alpha, topk=min(add_top, sep_topk))
        if added2 == 0:
            # add second-best based on all triples? stop
            break
    # final evaluation at last LP solution and rounded candidates diagnostics
    rec = dict(row=row, ok=False, family='G3', p=p, q=q, Lam=int(GS.Lam), iters=len(hist),
               lpval=last_lp, nrow=lp.base.shape[0] + len(lp.pieces),
               ncol=lp.NV, hist=hist, time=time.time() - t0)
    if best is not None:
        rec.update(bestfloat=best[0], bestscale=best[1])
    return rec
