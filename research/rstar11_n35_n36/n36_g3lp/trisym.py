#!/usr/bin/env python3
"""Symmetry structures for G3: cell orbits and triple orbits (v,i,j,k) with
stabiliser line/point orbit partitions.  Reuses symmetry.plane_classes.
The per-triple partitions are cached; label partitions only depend on the
class/type of (coordinate, index)."""
import collections
import numpy as np
import symmetry

NX, NY, NZ, N = 6, 8, 12, 576


def _types(classes, fixed0):
    reps = []
    grp = next(g for g in classes if fixed0 in g)
    reps.append(fixed0)
    if len(grp) >= 2:
        reps.append(next(a for a in grp if a != fixed0))
    for g in classes:
        if g is grp:
            continue
        reps.append(g[0])
    return reps


def _partitions_for_axis(classes, n):
    """All stabiliser label partitions for fixing a coordinate plus an index."""
    cache = {}
    for ci, grp in enumerate(classes):
        x = grp[0]
        # diag: only x fixed
        ids, orb = symmetry.label_orbit_partition(n, classes, {x})
        cache[(ci, 'diag')] = (ids, orb, x)
        if len(grp) >= 2:
            i2 = next(a for a in grp if a != x)
            ids, orb = symmetry.label_orbit_partition(n, classes, {x, i2})
            cache[(ci, 'offdiag')] = (ids, orb, x)
        for cj, g2 in enumerate(classes):
            if cj == ci:
                continue
            i = g2[0]
            ids, orb = symmetry.label_orbit_partition(n, classes, {x, i})
            cache[(ci, 'cross', cj)] = (ids, orb, x)
    return cache


def build(mask_flat):
    S = symmetry.build(mask_flat)
    xg, yg, zg = S['xg'], S['yg'], S['zg']
    nxc, nyc, nzc = len(xg), len(yg), len(zg)
    xcls = S['xcls']; ycls = S['ycls']; zcls = S['zcls']
    xparts = _partitions_for_axis(xg, NX)
    yparts = _partitions_for_axis(yg, NY)
    zparts = _partitions_for_axis(zg, NZ)
    line_cache = {}
    point_cache = {}
    triples = []
    for o in range(S['NO']):
        v = S['orbit_cells'][o][0]
        xv, yv, zv = v // 96, (v % 96) // 12, v % 12
        xc, yc, zc = xcls[xv], ycls[yv], zcls[zv]
        for i in _types(xg, xv):
            ic = xcls[i]
            if ic == xc:
                typ = 'diag' if i == xv else 'offdiag'
                xkey = (xc, typ)
            else:
                xkey = (xc, 'cross', ic)
            xid, xorb, _ = xparts[xkey]
            for j in _types(yg, yv):
                jc = ycls[j]
                if jc == yc:
                    typ = 'diag' if j == yv else 'offdiag'
                    ykey = (yc, typ)
                else:
                    ykey = (yc, 'cross', jc)
                yid, yorb, _ = yparts[ykey]
                for k in _types(zg, zv):
                    kc = zcls[k]
                    if kc == zc:
                        typ = 'diag' if k == zv else 'offdiag'
                        zkey = (zc, typ)
                    else:
                        zkey = (zc, 'cross', kc)
                    zid, zorb, _ = zparts[zkey]
                    lkey = (ykey, zkey)
                    if lkey not in line_cache:
                        lg = collections.OrderedDict()
                        for y in range(NY):
                            for z in range(NZ):
                                lg.setdefault((yid[y], zid[z]), []).append(y * NZ + z)
                        line_cache[lkey] = [(ls[0], len(ls), ls) for ls in lg.values()]
                    lines = line_cache[lkey]
                    pkey = (xkey, ykey, zkey)
                    if pkey not in point_cache:
                        pg = collections.OrderedDict()
                        for u in range(N):
                            x, y, z = u // 96, (u % 96) // 12, u % 12
                            pg.setdefault((xid[x], yid[y], zid[z]), []).append(u)
                        point_cache[pkey] = [(ps[0], len(ps), ps) for ps in pg.values()]
                    points = point_cache[pkey]
                    triples.append(dict(v=int(v), i=int(i), j=int(j), k=int(k),
                                        xorb=list(xorb), yorb=list(yorb), zorb=list(zorb),
                                        lines=lines, points=points,
                                        KL=len(lines), KP=len(points),
                                        cell_orbit=int(o)))
    S['triples'] = triples
    S['xparts'] = xparts; S['yparts'] = yparts; S['zparts'] = zparts
    return S


def count_triples(S):
    return len(S['triples'])
