#!/usr/bin/env python3
r"""Compact exact formulation of the forgoing-tree feasibility problem.

Replace the O(n 3^{n-1}) leaf-assignment variables y[S,p,U] by an
O(n^2 2^n) integral flow on the subset lattice.

Variables
  x[S,p]  : internal nodes of type (S,p), p notin S
  f[S,p]  : number of leaf children produced by those nodes  (0 <= f <= p x)
  w[p,U]  : total leaves of direction U u {p} that come from all
            types (S,p) with S superseteq U
  g[p,S,j]: flow on the lattice edge S -> S\{j}  (j in S, p notin S)

Constraints
  root            sum_p x[empty,p]=1
  flow T          sum_{p notin T} x[T,p] = sum_{p in T}(p x[T\p,p] - f[T\p,p])
  type            f[S,p] <= p x[S,p]
  direction D     sum_{p in D} w[p, D\p] <= 4
  lattice (p,S)   f[S,p] + sum_{j notin S, j!=p} g[p,S+{j},j]
                        = w[p,S] + sum_{j in S} g[p,S,j]

A flow g decomposes into paths S -> ... -> U (U subset S); each such path is
the leaf assignment y[S,p,U].  Conversely any y routes along chains.  Thus the
projection onto (x,f,w) is exactly the y-formulation's projection, both for
integers and for the LP relaxation.
"""
import numpy as np
from scipy.sparse import coo_matrix

PRIMES = [7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,
          107,109,113,127,131,137,139,149]

def submasks_desc(mask):
    u = mask; out = [u]
    while u:
        u = (u-1) & mask; out.append(u)
    return out

def build(P, card=True, xub=None):
    n = len(P); N = 1 << n
    Pnp = np.array(P, dtype=np.int64)
    # types / x: S asc then p asc
    x_idx = -np.ones((N, n), dtype=np.int64)
    xs = []; xp = []
    for S in range(N):
        for p in range(n):
            if not (S >> p) & 1:
                x_idx[S, p] = len(xs); xs.append(S); xp.append(p)
    xs = np.array(xs, dtype=np.int64); xp = np.array(xp, dtype=np.int64)
    nx = len(xs)
    # f: same type order, index nx + i
    # w[p,U] and conservation rows c[p,U] (U subset P\p), order p asc then U asc
    w_idx = -np.ones((N, n), dtype=np.int64)
    c_row = -np.ones((N, n), dtype=np.int64)
    # offsets
    w_off = np.zeros(n + 1, dtype=np.int64)
    # count subsets of P\p is 2^{n-1} for every p
    for p in range(n):
        w_off[p + 1] = w_off[p] + (1 << (n - 1))
    nw = int(w_off[n])
    # assign w indices and c-ranks
    for p in range(n):
        k = 0
        for S in range(N):
            if (S >> p) & 1: continue
            w_idx[S, p] = w_off[p] + k
            c_row[S, p] = k   # rank within p block
            k += 1
        assert k == (1 << (n - 1))
    # g: loop p, S subset P\p ascending, j in S ascending
    gp = []; gS = []; gj = []
    for p in range(n):
        for S in range(N):
            if (S >> p) & 1: continue
            for j in range(n):
                if (S >> j) & 1:
                    gp.append(p); gS.append(S); gj.append(j)
    gp = np.array(gp, dtype=np.int64); gS = np.array(gS, dtype=np.int64); gj = np.array(gj, dtype=np.int64)
    ng = len(gp)
    # variable layout: x [0,nx), f [nx,2nx), w [2nx,2nx+nw), g [2nx+nw, ...)
    f0 = nx; w0 = 2 * nx; g0 = 2 * nx + nw
    nv = g0 + ng
    pmin = int(P[0])
    nmax = (4 * (N - 1) - 1) // (pmin - 1)   # from sum p x - I + 1 = L <= 4(2^n-1)
    if xub is None: xub = nmax
    # row layout
    root = 0
    flow0 = 1                 # T -> flow0 + T - 1
    type0 = flow0 + (N - 1)   # strengthened type rows i -> type0 + i
    type20 = type0 + nx       # original type rows  f_i <= p x_i
    dir0 = type20 + nx        # D -> dir0 + D - 1
    cons0 = dir0 + (N - 1)    # (p,S) -> cons0 + p*2^{n-1} + rank
    cardrow = cons0 + n * (1 << (n - 1))
    nr = cardrow + (1 if card else 0)

    R = []; C = []; V = []
    def add(r, c, v):
        R.append(np.asarray(r, dtype=np.int64)); C.append(np.asarray(c, dtype=np.int64))
        V.append(np.asarray(v, dtype=np.float64))
    # root
    add(np.zeros(n), x_idx[0, :], np.ones(n))
    # flow rows: for each x i=(S,p): +1 row S (if S!=0), -p row S u {p}
    nz = xs != 0
    add(flow0 + xs[nz] - 1, np.arange(nx)[nz], np.ones(nz.sum()))
    T = xs | (1 << xp)
    add(flow0 + T - 1, np.arange(nx), -Pnp[xp].astype(float))
    # + f[S,p] in flow row S u {p}
    add(flow0 + T - 1, f0 + np.arange(nx), np.ones(nx))
    # type rows.  Stronger (still exact for integer trees) terminal-capacity
    # inequality: a terminal node of type (S,p) uses p distinct direction
    # slots inside B(S,p) (|B|=2^|S|, total capacity 4*2^|S|), so at most
    # q=floor(4*2^|S|/p) nodes of the type can be terminal.  If x nodes of the
    # type exist, at least x-q have an internal child, hence
    #   p x - f = #internal children >= x-q    <=>   f - (p-1)x <= q.
    popall = np.array([bin(s).count('1') for s in range(N)], dtype=np.int64)
    qvec = (4 * (1 << popall[xs])) // Pnp[xp]
    tc = -(Pnp[xp] - 1).astype(float)
    add(type0 + np.arange(nx), np.arange(nx), tc)
    add(type0 + np.arange(nx), f0 + np.arange(nx), np.ones(nx))
    type_ub = qvec.astype(float)
    # original type inequality, retained: f[S,p] <= p x[S,p]
    add(type20 + np.arange(nx), np.arange(nx), -Pnp[xp].astype(float))
    add(type20 + np.arange(nx), f0 + np.arange(nx), np.ones(nx))
    # direction rows: w[p, D\p] for p in D
    # build via p,D loop vectorised: w_idx[D without p, p]
    for p in range(n):
        Ds = np.arange(N)
        Ds = Ds[((Ds >> p) & 1).astype(bool)]
        U = Ds & ~(1 << p)
        add(dir0 + Ds - 1, w0 + w_idx[U, p], np.ones(len(Ds)))
    # conservation rows: f + inflow - w - outflow = 0
    cidx = cons0 + gp * (1 << (n - 1)) + c_row[gS, gp]  # source row
    # w: -w in row (p,U)
    pp = np.repeat(np.arange(n), 1 << (n - 1))
    # enumerate U for each p
    Us = []; 
    for p in range(n):
        Us.append(np.arange(N)[c_row[:, p] >= 0])  # all U with p notin U, ascending
    Uall = np.concatenate(Us)
    add(cons0 + pp * (1 << (n - 1)) + c_row[Uall, pp], w0 + w_idx[Uall, pp], -np.ones(len(Uall)))
    # f: +f in row (p,S)
    add(cons0 + xp * (1 << (n - 1)) + c_row[xs, xp], f0 + np.arange(nx), np.ones(nx))
    # g: -1 at source row (p,S), +1 at dest row (p, S\{j})
    add(cons0 + gp * (1 << (n - 1)) + c_row[gS, gp], g0 + np.arange(ng), -np.ones(ng))
    Sdest = gS & ~(1 << gj)
    add(cons0 + gp * (1 << (n - 1)) + c_row[Sdest, gp], g0 + np.arange(ng), np.ones(ng))
    # cardinality
    if card:
        add(np.full(nx, cardrow), np.arange(nx), np.ones(nx))

    A = coo_matrix((np.concatenate(V), (np.concatenate(R), np.concatenate(C))),
                   shape=(nr, nv)).tocsc()
    lb = np.full(nr, -np.inf); ub = np.zeros(nr)
    ub[type0:type0 + nx] = type_ub
    lb[root] = 1.0; ub[root] = 1.0
    lb[flow0:flow0 + N - 1] = 0.0       # ub already 0
    lb[type0:type0 + nx] = -np.inf      # ub qvec
    lb[type20:type20 + nx] = -np.inf    # ub 0
    lb[dir0:dir0 + N - 1] = -np.inf; ub[dir0:dir0 + N - 1] = 4.0
    lb[cons0:cons0 + n * (1 << (n - 1))] = 0.0  # ub 0
    if card:
        lb[cardrow] = -np.inf; ub[cardrow] = nmax
    # variable bounds
    lo = np.zeros(nv); hi = np.empty(nv)
    hi[:nx] = xub
    # f bounds: 4*2^|S| and p*x
    fs = np.zeros(nx, dtype=np.int64); fp = np.zeros(nx, dtype=np.int64)
    # compute per-type |S|
    pop = np.array([bin(s).count('1') for s in range(N)], dtype=np.int64)
    fhi = np.minimum(4 * (1 << pop[xs]), Pnp[xp] * xub)
    hi[nx:2 * nx] = fhi
    hi[2 * nx:2 * nx + nw] = 4.0
    hi[g0:] = 4 * (N - 1)
    return dict(A=A, lb=lb, ub=ub, lo=lo, hi=hi, nx=nx, nw=nw, ng=ng, nv=nv, n=n, P=P,
                nr=nr, x_idx=x_idx, xs=xs, xp=xp, w_idx=w_idx, nx_types=nx,
                w0=w0, f0=f0, g0=g0, nmax=nmax, cardrow=cardrow, cons0=cons0,
                dir0=dir0, type0=type0, type20=type20, flow0=flow0)

if __name__ == '__main__':
    import sys
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    d = build(PRIMES[:n])
    print('n', n, 'rows', d['nr'], 'cols', d['nv'], 'nx', d['nx'], 'nw', d['nw'], 'ng', d['ng'],
          'nnz', d['A'].nnz, 'nmax', d['nmax'])


def add_saturation(d, maxM=None):
    """Append minimal-tree saturation implications to a built compact model.

    Extra variables
      z[S,p] in {0,1}: 1 if type (S,p) has at least one internal child
      b[D]   in {0,1}: 1 may be set only if usage(D)=4
    Constraints
      p x[S,p] - f[S,p] <= M z[S,p]                       (t>0 => z=1)
      4 b[D] <= usage(D) = sum_{p in D} w[p,D\\p]           (b=1 => usage=4)
      sum_{D in B(S,p)} b[D] >= 2^|S| z[S,p]               (z=1 => all saturated)
    Valid for integer trees that minimise the number of internal nodes.
    """
    import numpy as np
    from scipy.sparse import coo_matrix, vstack, csc_matrix
    n=d['n']; N=1<<n; nx=d['nx']; P=d['P']; Pnp=np.array(P,dtype=np.int64)
    xs=d['xs']; xp=d['xp']; nr0=d['nr']; nv0=d['nv']
    z0=nv0; b0=nv0+nx; nv2=nv0+nx+(N-1)
    R=[];C=[];V=[]
    def add(r,c,v):
        R.append(np.asarray(r,dtype=np.int64)); C.append(np.asarray(c,dtype=np.int64)); V.append(np.asarray(v,dtype=np.float64))
    pop=np.array([bin(s).count('1') for s in range(N)],dtype=np.int64)
    # big-M: t = p x - f <= nmax (t counts internal nodes, <= total internal nodes)
    M = int(d['nmax']) if maxM is None else int(maxM)
    # (a) p x - f - M z <= 0
    rows=nr0+np.arange(nx)
    add(rows, np.arange(nx), Pnp[xp].astype(float))
    add(rows, nx+np.arange(nx), -np.ones(nx))
    add(rows, z0+np.arange(nx), -np.full(nx, float(M)))
    nextrow=nr0+nx
    # (b) 2^|S| z - sum_{D in B(S,p)} b[D] <= 0
    allD=[]; allz=[]; allval=[]
    for i in range(nx):
        S=int(xs[i]); p=int(xp[i]); k=1<<int(pop[S])
        u=S
        while True:
            D=u|(1<<p)
            allD.append(b0+(D-1)); allz.append(nextrow+i); allval.append(-1.0)
            if u==0: break
            u=(u-1)&S
        add(np.array([nextrow+i]), np.array([z0+i]), np.array([float(k)]))
    add(np.array(allz,dtype=np.int64), np.array(allD,dtype=np.int64), np.array(allval))
    nextrow+=nx
    # (c) 4 b_D - usage(D) <= 0
    # build (c) directly: one row per D
    from scipy.sparse import coo_matrix as _coo
    rr=[]; cc=[]; vv=[]
    for p in range(n):
        Ds=np.arange(N); Ds=Ds[((Ds>>p)&1).astype(bool)]
        U=Ds & ~(1<<p)
        rr.append(nextrow+(Ds-1)); cc.append(d['w0']+d['w_idx'][U,p]); vv.append(-np.ones(len(Ds)))
    # FIX: add each b[D] term exactly once (the original loop added it |D| times)
    rr.append(nextrow+np.arange(N-1)); cc.append(b0+np.arange(N-1)); vv.append(4*np.ones(N-1))
    add(np.concatenate(rr), np.concatenate(cc), np.concatenate(vv))
    nr=nr0+nx+nx+(N-1)
    A0=d['A'].tocoo()
    A=coo_matrix((np.concatenate([A0.data,np.concatenate(V)]),
                  (np.concatenate([A0.row,np.concatenate(R)]),
                   np.concatenate([A0.col,np.concatenate(C)]))),shape=(nr,nv2)).tocsc()
    lb=np.concatenate([d['lb'], np.full(nr-nr0,-np.inf)])
    ub=np.concatenate([d['ub'], np.zeros(nr-nr0)])
    lo=np.concatenate([d['lo'], np.zeros(nx+(N-1))])
    hi=np.concatenate([d['hi'], np.ones(nx+(N-1))])
    d2=dict(d); d2.update(A=A,lb=lb,ub=ub,lo=lo,hi=hi,nv=nv2,nr=nr,z0=z0,b0=b0)
    return d2
