#!/usr/bin/env python3
"""Symmetry structures of the n=36 allow masks under independent label
permutations inside identical x/y/z planes.  Also line/point orbits under
the stabiliser of each (v,i) pair orbit."""
import collections
import numpy as np


def plane_classes(mask3):
    """mask3 shape (nx,ny,nz). Return lists of label groups with identical planes."""
    nx, ny, nz = mask3.shape
    px = [mask3[i].tobytes() for i in range(nx)]
    py = [mask3[:, j, :].tobytes() for j in range(ny)]
    pz = [mask3[:, :, k].tobytes() for k in range(nz)]

    def classes(keys):
        d = collections.OrderedDict()
        for i, key in enumerate(keys):
            d.setdefault(key, []).append(i)
        return list(d.values())

    return classes(px), classes(py), classes(pz)


def label_orbit_partition(n, groups, fixed):
    ids = [-1] * n
    res = []
    for grp in groups:
        for a in grp:
            if a in fixed:
                ids[a] = len(res)
                res.append([a])
        rem = [a for a in grp if a not in fixed]
        if rem:
            idx = len(res)
            res.append(rem)
            for a in rem:
                ids[a] = idx
    assert all(v >= 0 for v in ids), (ids, groups, fixed)
    return ids, res


def build(mask_flat):
    mask = np.asarray(mask_flat).reshape(6, 8, 12).astype(bool)
    xg, yg, zg = plane_classes(mask)
    # cell orbit index
    xcls = [-1] * 6; ycls = [-1] * 8; zcls = [-1] * 12
    for ci, grp in enumerate(xg):
        for a in grp: xcls[a] = ci
    for ci, grp in enumerate(yg):
        for a in grp: ycls[a] = ci
    for ci, grp in enumerate(zg):
        for a in grp: zcls[a] = ci
    nxc, nyc, nzc = len(xg), len(yg), len(zg)
    NO = nxc * nyc * nzc
    cell_orbit = np.empty(576, dtype=np.int64)
    orbit_cells = [[] for _ in range(NO)]
    orbit_size = np.zeros(NO, dtype=np.int64)
    for u in range(576):
        x, y, z = u // 96, (u % 96) // 12, u % 12
        o = (xcls[x] * nyc + ycls[y]) * nzc + zcls[z]
        cell_orbit[u] = o
        orbit_cells[o].append(u)
    for o in range(NO):
        orbit_size[o] = len(orbit_cells[o])
    # pair orbits (v,i): enumerate combinatorially and assign ids
    pair_orbits = []
    pair_orbit_of = {}
    for xc_i, grp in enumerate(xg):
        for yc_i in range(nyc):
            for zc_i in range(nzc):
                o = (xc_i * nyc + yc_i) * nzc + zc_i
                # representative cell in this orbit
                vrep = orbit_cells[o][0]
                xv = vrep // 96; yv = (vrep % 96) // 12; zv = vrep % 12
                for ic, igrp in enumerate(xg):
                    if ic == xc_i:
                        # diagonal and off-diagonal if class size >= 2
                        types = [(xv, 'diag')]
                        if len(igrp) >= 2:
                            i2 = next(a for a in igrp if a != xv)
                            types.append((i2, 'offdiag'))
                    else:
                        types = [(igrp[0], 'cross')]
                    for i, typ in types:
                        pid = len(pair_orbits)
                        pair_orbits.append(dict(v=int(vrep), i=int(i), typ=typ,
                                                cell_orbit=int(o), xclass=xc_i,
                                                yclass=yc_i, zclass=zc_i,
                                                xclass_i=ic))
                        pair_orbit_of[(int(vrep), int(i))] = pid
    # map any (v,i) to pair orbit id without knowing vrep: derive signature
    def pair_signature(v, i):
        x, y, z = v // 96, (v % 96) // 12, v % 12
        xc = xcls[x]; yc = ycls[y]; zc = zcls[z]
        ic = xcls[i]
        o = (xc * nyc + yc) * nzc + zc
        if ic == xc:
            typ = 'diag' if i == x else 'offdiag'
        else:
            typ = 'cross'
        return (o, ic, typ)
    sig_to_pid = {}
    for pid, rec in enumerate(pair_orbits):
        o = rec['cell_orbit']; ic = rec['xclass_i']; typ = rec['typ']
        sig_to_pid[(o, ic, typ)] = pid

    def pair_id(v, i):
        return sig_to_pid[pair_signature(v, i)]

    # For each pair orbit rep, compute H-stabiliser label orbits and
    # line/point orbit partitions (representatives and multiplicities)
    for pid, rec in enumerate(pair_orbits):
        v, i = rec['v'], rec['i']
        xv = v // 96; yv = (v % 96) // 12; zv = v % 12
        hx_ids, hx_orb = label_orbit_partition(6, xg, {xv, i})
        hy_ids, hy_orb = label_orbit_partition(8, yg, {yv})
        hz_ids, hz_orb = label_orbit_partition(12, zg, {zv})
        # line orbits: product of y/z label orbits
        line_groups = collections.OrderedDict()
        for y in range(8):
            for z in range(12):
                key = (hy_ids[y], hz_ids[z])
                line_groups.setdefault(key, []).append(y * 12 + z)
        point_groups = collections.OrderedDict()
        for u in range(576):
            x, y, z = u // 96, (u % 96) // 12, u % 12
            key = (hx_ids[x], hy_ids[y], hz_ids[z])
            point_groups.setdefault(key, []).append(u)
        rec['line_orbits'] = [dict(rep=ls[0], mult=len(ls), elems=ls) for ls in line_groups.values()]
        rec['point_orbits'] = [dict(rep=ps[0], mult=len(ps), elems=ps) for ps in point_groups.values()]
        # also the orbit of (v,i) under G as explicit list via signature check
    rec = dict(mask=mask, xg=xg, yg=yg, zg=zg, nxc=nxc, nyc=nyc, nzc=nzc,
               xcls=xcls, ycls=ycls, zcls=zcls, NO=NO,
               cell_orbit=cell_orbit, orbit_cells=orbit_cells, orbit_size=orbit_size,
               pair_orbits=pair_orbits, pair_id=pair_id, pair_signature=pair_signature,
               sig_to_pid=sig_to_pid)
    return rec


if __name__ == '__main__':
    import json, time
    A = np.load('allow36.npz')['allow'].astype(bool)
    rows = [183, 189, 192, 193, 237, 238, 239, 245, 249, 253, 258, 259]
    for r in rows:
        t = time.time(); S = build(A[r])
        print('row', r, 'orbits cells', S['NO'], 'pair orbits', len(S['pair_orbits']),
              'x,y,z classes', S['nxc'], S['nyc'], S['nzc'],
              'line orbits range', min(len(p['line_orbits']) for p in S['pair_orbits']),
              max(len(p['line_orbits']) for p in S['pair_orbits']),
              'point orbits range', min(len(p['point_orbits']) for p in S['pair_orbits']),
              max(len(p['point_orbits']) for p in S['pair_orbits']),
              't', round(time.time() - t, 2))
        # validate pair orbits: every (v,i) maps and invariants
        for v in range(576):
            for i in range(6):
                pid = S['pair_id'](v, i)
                assert 0 <= pid < len(S['pair_orbits'])
