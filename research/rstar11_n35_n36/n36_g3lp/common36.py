#!/usr/bin/env python3
"""Self-contained exact arithmetic for the n=36, p=11, r=5, K=4 schedule.

All certificate decisions use Python big integers.  NumPy int64 is used only
for statistics that are far below 2^63 for the weights in this work; every
gap is assembled in Python ints.
"""
from pathlib import Path
import json
import numpy as np

HERE = Path(__file__).resolve().parent
SETUP = json.load(open(HERE / 'n36_setup.json'))['4']
D = int(SETUP['D'])
HS = int(SETUP['HS'])
AS = int(SETUP['AS'])
BS = int(SETUP['BS'])
CS = int(SETUP['CS'])
F2 = int(SETUP['F2'])
A2 = 2 * (D - HS)
CC = 2 * AS - F2
DD = 2 * (BS - F2)
EE = F2
FF = 2 * (AS + BS)
GG = 8 * CS
assert D > HS > 0 and A2 > 0 and CC > 0 and DD > 0 and EE > 0 and FF > 0 and GG > 0

NX, NY, NZ, N = 6, 8, 12, 576
I = np.repeat(np.arange(NX), NY * NZ)
J = np.tile(np.repeat(np.arange(NY), NZ), NX)
K = np.tile(np.arange(NZ), NX * NY)
COORD = np.array([(x, y, z) for x in range(NX) for y in range(NY) for z in range(NZ)])


def coord_matrix():
    """c_v(u) = s_v(u) + 2 (s_v(u)-1)_+ in {0,1,4,7}, shape (576,576)."""
    C = np.empty((N, N), dtype=np.int64)
    for v in range(N):
        s = ((COORD[:, 0] == COORD[v, 0]).astype(np.int64)
             + (COORD[:, 1] == COORD[v, 1])
             + (COORD[:, 2] == COORD[v, 2]))
        C[v] = s + 2 * np.maximum(s - 1, 0)
    return C


CV = coord_matrix()


def top5(vals):
    return sum(sorted(map(int, vals))[-5:])


def stats_from_w(w):
    """Exact statistics of one weight row w (576 or (6,8,12))."""
    w = np.asarray(w, dtype=np.int64).reshape(NX, NY, NZ)
    Wv = int(w.sum())
    M = int(w.max())
    px = w.sum(axis=(1, 2))
    py = w.sum(axis=(0, 2))
    pz = w.sum(axis=(0, 1))
    lxy = w.sum(axis=2)
    lxz = w.sum(axis=1)
    lyz = w.sum(axis=0)
    Ev = lxy[:, :, None] + lxz[:, None, :] + lyz[None, :, :] - w
    Pv = px[:, None, None] + py[None, :, None] + pz[None, None, :]
    return dict(
        w=w, W=Wv, M=M,
        px=px, py=py, pz=pz, Px=int(px.max()), Py=int(py.max()), Pz=int(pz.max()),
        Lx=int(lyz.max()), Ly=int(lxz.max()), Lz=int(lxy.max()),
        lxy=lxy, lxz=lxz, lyz=lyz, Ev=Ev, Pv=Pv,
        E=int(Ev.max()), J2=int((Pv + 2 * Ev).max()),
    )


def gaps_full(w, want_coupled=False):
    """Exact valid lower bounds G_del, G_joint2, G_simple, G_coupled.

    Each returned integer, when strictly positive, certifies that no cover has
    the given prefix shape.  All are valid under the inherited kappa=2
    sharp-allocation joint inequality at this n=36 schedule.
    """
    st = stats_from_w(w)
    w = st['w']
    Wv, M = st['W'], st['M']
    Px, Py, Pz = st['Px'], st['Py'], st['Pz']
    Lx, Ly, Lz = st['Lx'], st['Ly'], st['Lz']
    E, J2 = st['E'], st['J2']
    sx = st['px']
    py, pz = st['py'], st['pz']
    flat = [int(v) for v in w.reshape(N)]
    cl = [int(v) for v in w.sum(axis=0).reshape(NY * NZ)]
    sig5 = np.sort(w.reshape(6, 96), axis=1)[:, :5].sum(axis=1)
    Qx = int((sx - sig5).max())
    rest = DD * E + EE * J2 + FF * (Lx + Ly + Lz + M) + GG * M
    G_old = A2 * (Wv - 5 * Lx - 5 * M) - CC * (Px + Py + Pz) - rest
    G_del = A2 * (Wv - 5 * Lx - 5 * M) - CC * (Qx + Py + Pz) - rest

    # G_joint2
    best2 = None
    for i in range(NX):
        wi = w[i].reshape(96)
        lc = [A2 * cl[l] - CC * int(wi[l]) for l in range(96)]
        pc = [(A2 - (CC if p // 96 == i else 0)) * flat[p] for p in range(N)]
        val = CC * int(sx[i]) + top5(lc) + top5(pc)
        if best2 is None or val > best2:
            best2 = val
    # C0 for the centre-deletion bounds must NOT contain -e J2: the per-centre
    # maximum in Q supplies that term (and J2v <= J2).
    C0 = A2 * Wv - CC * (Py + Pz) - DD * E - FF * (Lx + Ly + Lz + M) - GG * M
    G_joint2 = C0 - EE * J2 - best2

    # G_simple: Jlb_v = J2v - max(5 smallest line costs, 5 smallest point costs)
    R = w.reshape(1, N) * CV  # (1,576)
    linecost = R.reshape(N, NX, 96).sum(axis=1)  # (576,96)
    p5 = np.partition(R, 4, axis=1)[:, :5].sum(axis=1)
    l5 = np.partition(linecost, 4, axis=1)[:, :5].sum(axis=1)
    lb = np.maximum(p5, l5)
    Jlb = int((R.sum(axis=1) - lb).max())
    G_simple = C0 - EE * Jlb - best2

    G_coupled = None
    bestc = None
    argc = None
    if want_coupled:
      # G_coupled: max over (v,i) of e J2v + c s_i + top5 line gains + top5 point gains
      cw = w.reshape(N)  # weights per cell
      # line sums of w*c_v: reshape (576,6,96) -> sum over x
      line_cv = (R.reshape(N, NX, 96)).sum(axis=1)  # (576,96)
      for v in range(N):
        cv = CV[v]
        J2v = int((cw * cv).sum())
        # line gains: A2*c_l - e*sum_x w c_v - c*w(i,l)
        line_base = A2 * np.array(cl, dtype=object) - EE * line_cv[v].astype(object)
        point_val = (A2 - EE * cv.astype(object)) * cw
        for i in range(NX):
            lc = line_base - CC * w[i].reshape(96).astype(object)
            pc = point_val.astype(object) - CC * (cw * (IXI == i)).astype(object)
            val = int(EE * J2v + CC * int(sx[i]) + top5(lc) + top5(pc))
            if bestc is None or val > bestc:
                bestc = val
                argc = (v, i)
      G_coupled = C0 - bestc
    return dict(G_old=int(G_old), G_del=int(G_del), G_joint2=int(G_joint2),
                G_simple=int(G_simple),
                G_coupled=(int(G_coupled) if G_coupled is not None else None),
                H2=int(best2), Jlb=Jlb,
                bestc=(int(bestc) if bestc is not None else None), argc=argc,
                Qx=Qx, stats=st)


IXI = I.copy()


def batch_stats(Wmat):
    """Vectorised exact integer statistics for many weight rows."""
    m = Wmat.shape[0]
    out = {k: [] for k in ('W', 'M', 'Px', 'Py', 'Pz', 'Lx', 'Ly', 'Lz', 'E', 'J2', 'Qx', 'sx', 'py', 'pz')}
    CH = 1000
    for s in range(0, m, CH):
        w = Wmat[s:s + CH].astype(np.int64).reshape(-1, NX, NY, NZ)
        Wm = w.sum(axis=(1, 2, 3))
        M = w.max(axis=(1, 2, 3))
        px = w.sum(axis=(2, 3)); py = w.sum(axis=(1, 3)); pz = w.sum(axis=(1, 2))
        lxy = w.sum(axis=3); lxz = w.sum(axis=2); lyz = w.sum(axis=1)
        Px = px.max(axis=1); Py = py.max(axis=1); Pz = pz.max(axis=1)
        Lx = lyz.max(axis=(1, 2)); Ly = lxz.max(axis=(1, 2)); Lz = lxy.max(axis=(1, 2))
        Ev = lyz[:, None, :, :] + lxz[:, :, None, :] + lxy[:, :, :, None] - w
        E = Ev.max(axis=(1, 2, 3))
        Pv = px[:, :, None, None] + py[:, None, :, None] + pz[:, None, None, :]
        J2 = (Pv + 2 * Ev).max(axis=(1, 2, 3))
        sig5 = np.sort(w.reshape(-1, NX, NY * NZ), axis=2)[:, :, :5].sum(axis=2)
        Qx = (px - sig5).max(axis=1)
        for k, v in [('W', Wm), ('M', M), ('Px', Px), ('Py', Py), ('Pz', Pz),
                     ('Lx', Lx), ('Ly', Ly), ('Lz', Lz), ('E', E), ('J2', J2), ('Qx', Qx)]:
            out[k].extend(int(z) for z in v)
        for t in range(w.shape[0]):
            out['sx'].append(px[t].astype(np.int64).copy())
            out['py'].append(py[t].astype(np.int64).copy())
            out['pz'].append(pz[t].astype(np.int64).copy())
    return out
