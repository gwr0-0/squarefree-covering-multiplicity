#!/usr/bin/env python3
"""Symmetry-compressed float G3 evaluator and linear-piece generator.

Weights are constant on cell orbits of the mask stabiliser.  Triple orbits
(v,i,j,k) are represented once; the top-5 line and point brackets are taken
over the stabiliser orbits with multiplicities.  Exact decisions never use
this module: final certificates are checked by c3_true/c3_exact.
"""
import numpy as np
import gclib as G

NX, NY, NZ, N = 6, 8, 12, 576
I = G.I; J = G.J; KZ = G.KZ
XP, YP, ZP = G.COORD[:, 0].copy(), G.COORD[:, 1].copy(), G.COORD[:, 2].copy()
L_Y = np.arange(96) // NZ
L_Z = np.arange(96) % NZ


def top5_from_orbits(vals, mults):
    """Return (top5 sum, list of (rep_index, count_taken))."""
    order = np.argsort(-vals)
    rem = 5
    tot = 0.0
    picks = []
    for idx in order:
        if rem <= 0:
            break
        take = int(min(int(mults[idx]), rem))
        if take <= 0:
            continue
        tot += float(vals[idx]) * take
        picks.append((int(idx), take))
        rem -= take
    return tot, picks


class G3Sym:
    def __init__(self, S, p, q, sched=None, Lam=None):
        self.S = S
        self.p, self.q = p, q
        self.sched = G.get_sched('4') if sched is None else sched
        if Lam is None:
            Lam = G.threshold_fast(p, q, self.sched)
        self.Lam = int(Lam)
        A, B, C, F, H, Lam = G.coeffs(p, q, self.sched, Lam)
        self.Ai, self.Bi, self.Ci, self.Fi, self.Hi = A, B, C, F, H
        self.Af, self.Bf, self.Cf, self.Ff, self.Hf = map(float, (A, B, C, F, H))
        self.Lamf = float(Lam)
        self.CV = G.cv_matrix(p, q)
        self.CVf = self.CV.astype(float)
        self.co = S['cell_orbit']
        self.O = S['NO']
        self.osz = S['orbit_size'].astype(float)
        self.mask = S['mask'].reshape(N)
        self.triples = S['triples']
        self.NT = len(self.triples)
        # precompute stabiliser arrays
        self.t_line_reps = [np.array([r for r, m, e in t['lines']], dtype=np.int64) for t in self.triples]
        self.t_line_mult = [np.array([m for r, m, e in t['lines']], dtype=np.float64) for t in self.triples]
        self.t_point_reps = [np.array([r for r, m, e in t['points']], dtype=np.int64) for t in self.triples]
        self.t_point_mult = [np.array([m for r, m, e in t['points']], dtype=np.float64) for t in self.triples]
        self.tv = np.array([t['v'] for t in self.triples], dtype=np.int64)
        self.ti = np.array([t['i'] for t in self.triples], dtype=np.int64)
        self.tj = np.array([t['j'] for t in self.triples], dtype=np.int64)
        self.tk = np.array([t['k'] for t in self.triples], dtype=np.int64)
        # orbit-aggregation helper: matrices over O
        self._orbit_maps = {}

    # ---------- weights ----------
    def expand(self, alpha):
        return np.asarray(alpha, dtype=float)[self.co]

    def orbit_average(self, w):
        w = np.asarray(w, dtype=float).reshape(N)
        s = np.bincount(self.co, weights=w, minlength=self.O)
        return s / self.osz

    def lcm_size(self):
        import math
        L = 1
        for z in self.osz.astype(int):
            L = L * int(z) // math.gcd(L, int(z))
        return L

    def sym_integer(self, w):
        """Return an integer G-invariant weight close to orbit-averaged w."""
        L = self.lcm_size()
        a = self.orbit_average(w)
        ai = np.round(a * L).astype(np.int64)
        return ai[self.co], ai, L

    # ---------- statistics shared by all pieces ----------
    def precompute(self, alpha):
        w = self.expand(alpha)
        w3 = w.reshape(NX, NY, NZ)
        W = float(w.sum())
        cl = w3.sum(axis=0).reshape(96)
        px = w3.sum(axis=(1, 2)); py = w3.sum(axis=(0, 2)); pz = w3.sum(axis=(0, 1))
        lxy = w3.sum(axis=2); lxz = w3.sum(axis=1); lyz = w3.sum(axis=0)
        E = lxy[:, :, None] + lxz[:, None, :] + lyz[None, :, :] - w3
        Lx = float(lyz.max()); Ly = float(lxz.max()); Lz = float(lxy.max())
        M = float(w.max())
        Ev = float(E.max())
        C0 = self.Af * W - self.Cf * Ev - self.Ff * (Lx + Ly + Lz + M) - self.Hf * M
        line_cv = (self.CVf.reshape(N, 6, 96) * w3.reshape(1, 6, 96)).sum(axis=1)  # (N,96)
        baseL = self.Af * cl[None, :] - self.Lamf * line_cv
        baseP = (self.Af - self.Lamf * self.CVf) * w[None, :]
        Jv = self.CVf @ w
        return dict(w=w, w3=w3, W=W, cl=cl, px=px.astype(float), py=py.astype(float),
                    pz=pz.astype(float), C0=float(C0), Lx=Lx, Ly=Ly, Lz=Lz, M=M, Ev=Ev,
                    baseL=baseL, baseP=baseP, Jv=Jv)

    # ---------- float evaluation ----------
    def eval_float(self, alpha, P=None, want_pieces=False, topk=None):
        P = self.precompute(alpha) if P is None else P
        Af, Bf, Lamf = self.Af, self.Bf, self.Lamf
        baseL, baseP, w, cl = P['baseL'], P['baseP'], P['w'], P['cl']
        sx, sy, sz = P['px'], P['py'], P['pz']
        Jv = P['Jv']
        vals = np.empty(self.NT)
        gsel = [None] * self.NT if want_pieces else None
        for t in range(self.NT):
            v = int(self.tv[t]); i = int(self.ti[t]); j = int(self.tj[t]); k = int(self.tk[t])
            lr = self.t_line_reps[t]
            gl = baseL[v, lr] - Bf * (w[i * 96 + lr] + (L_Y[lr] == j) * cl[lr] + (L_Z[lr] == k) * cl[lr])
            t5l, pl = top5_from_orbits(gl, self.t_line_mult[t])
            pr = self.t_point_reps[t]
            pen = (XP[pr] == i).astype(float) + (YP[pr] == j) + (ZP[pr] == k)
            hp = baseP[v, pr] - Bf * pen * w[pr]
            t5p, pp = top5_from_orbits(hp, self.t_point_mult[t])
            vals[t] = Lamf * Jv[v] + Bf * (sx[i] + sy[j] + sz[k]) + t5l + t5p
            if want_pieces:
                # selected actual line and point indices
                Lsel = []
                for oi, cnt in pl:
                    Lsel.extend(self.triples[t]['lines'][oi][2][:cnt])
                Psel = []
                for oi, cnt in pp:
                    Psel.extend(self.triples[t]['points'][oi][2][:cnt])
                gsel[t] = (Lsel, Psel)
        G = P['C0'] - float(vals.max())
        arg = int(vals.argmax())
        if want_pieces and topk is not None:
            order = np.argsort(-vals)[:topk]
            pieces = [(int(t), float(vals[t]), gsel[t]) for t in order]
            return G, arg, vals, pieces, P
        return G, arg, vals, gsel, P

    # ---------- linear piece for a triple and top5 selection ----------
    def piece_coefs(self, t, Lsel, Psel):
        """Coefficients over cell orbits of the linear bracket piece."""
        tr = self.triples[t]
        v, i, j, k = tr['v'], tr['i'], tr['j'], tr['k']
        cv = self.CVf[v]
        coef = self.Lamf * cv + self.Bf * ((XP == i).astype(float) + (YP == j) + (ZP == k))
        # selected points
        pts = np.asarray(Psel, dtype=np.int64)
        coef[pts] += (self.Af - self.Lamf * cv[pts]
                      - self.Bf * ((XP[pts] == i) + (YP[pts] == j) + (ZP[pts] == k)))
        # selected lines
        for l in Lsel:
            cells = np.arange(6) * 96 + l
            coef[cells] += (self.Af - self.Lamf * cv[cells]
                            - self.Bf * ((L_Y[l] == j) + (L_Z[l] == k)))
            coef[i * 96 + l] -= self.Bf
        return np.bincount(self.co, weights=coef, minlength=self.O)

    def piece_value(self, coef_o, alpha):
        return float(np.dot(coef_o, alpha))


def build(row, allow, p, q, S=None, **kw):
    import trisym
    if S is None:
        S = trisym.build(allow[row].reshape(N))
    return G3Sym(S, p, q, **kw)
