#!/usr/bin/env python3
"""Shared helpers for the p=11,n=36 remaining-row line-orbit pipeline.

Generic over the mask stabiliser: y/z label classes come from the mask.
All final decisions are exact Python integers; floats only propose.
"""
import sys, json, itertools, collections
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
PKG = HERE.parent
G3 = PKG / 'n36_g3lp'
NEXT = G3
ROW3152 = PKG / 'p11_row3152'
GEN = G3
for p in (G3, ROW3152, NEXT, str(HERE)):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

import gclib as G          # noqa: E402
import trisym              # noqa: E402
import symmetry            # noqa: E402
import core                # noqa: E402  (from p11_row3152)

NX, NY, NZ, N = 6, 8, 12, 576
ROWS_REMAIN = [0, 1, 42, 43, 44, 45, 84, 85, 87, 147, 148, 183, 258, 5811]
ALL_REMAIN15 = [0, 1, 42, 43, 44, 45, 84, 85, 87, 147, 148, 183, 258, 3152, 5811]


def load_allow():
    return np.load(G3 / 'allow36.npz')['allow']


def mask_of(row):
    return load_allow()[row].reshape(N)


def plane_classes(mask3):
    return symmetry.plane_classes(mask3)


def line_colors(row):
    """Return ycol, zcol lists (class ids) and class sizes for the yz action."""
    mask3 = mask_of(row).reshape(NX, NY, NZ)
    xg, yg, zg = plane_classes(mask3)
    ycol = [-1] * NY
    zcol = [-1] * NZ
    for ci, grp in enumerate(yg):
        for a in grp:
            ycol[a] = ci
    for ci, grp in enumerate(zg):
        for a in grp:
            zcol[a] = ci
    return ycol, zcol, [len(g) for g in yg], [len(g) for g in zg]


def group_size(row):
    mask3 = mask_of(row).reshape(NX, NY, NZ)
    xg, yg, zg = plane_classes(mask3)
    import math
    gx = math.prod(math.factorial(len(g)) for g in xg)
    gy = math.prod(math.factorial(len(g)) for g in yg)
    gz = math.prod(math.factorial(len(g)) for g in zg)
    return gx * gy * gz


def canonical_line_key(edges, ycol, zcol):
    """Canonical coloured-bipartite key for a set of yz edges under the
    product of symmetric groups inside the y- and z-label classes."""
    edges = list(edges)
    if not edges:
        return ((), ())
    usedy = sorted(set(y for y, z in edges))
    usedz = sorted(set(z for y, z in edges))
    sy = {y: ('Y', ycol[y], sum(1 for yy, z in edges if yy == y)) for y in usedy}
    sz = {z: ('Z', zcol[z], sum(1 for y, zz in edges if zz == z)) for z in usedz}
    # colour refinement (1-WL); signature groups are the only labels that can
    # be permuted by an automorphism fixing the colour classes.
    for _ in range(len(edges) + 2):
        ny = {y: (sy[y], tuple(sorted(sz[z] for yy, z in edges if yy == y))) for y in usedy}
        nz = {z: (sz[z], tuple(sorted(sy[y] for y, zz in edges if zz == z))) for z in usedz}
        if ny == sy and nz == sz:
            break
        sy, sz = ny, nz
    gy = collections.defaultdict(list)
    gz = collections.defaultdict(list)
    for y in usedy:
        gy[sy[y]].append(y)
    for z in usedz:
        gz[sz[z]].append(z)
    ykeys = sorted(gy.keys())
    zkeys = sorted(gz.keys())
    best = None
    ygroup_sizes = [len(gy[k]) for k in ykeys]
    zgroup_sizes = [len(gz[k]) for k in zkeys]
    ycolors = [ycol[gy[k][0]] for k in ykeys]
    zcolors = [zcol[gz[k][0]] for k in zkeys]

    def perms_of_groups(groups, keys):
        choices = [list(itertools.permutations(range(len(groups[k])))) for k in keys]
        for combo in itertools.product(*choices):
            mapping = {}
            for key, perm in zip(keys, combo):
                grp = groups[key]
                for a, b in zip(range(len(grp)), perm):
                    mapping[grp[a]] = b
            yield mapping

    for py in perms_of_groups(gy, ykeys):
        for pz in perms_of_groups(gz, zkeys):
            ypos = {y: py[y] for y in usedy}
            zpos = {z: pz[z] for z in usedz}
            canon = tuple(sorted((ykeys.index(sy[y]), ypos[y], zkeys.index(sz[z]), zpos[z])
                                 for y, z in edges))
            if best is None or canon < best:
                best = canon
    return (tuple(zip(ycolors, ygroup_sizes)), tuple(zip(zcolors, zgroup_sizes)), best)


def enumerate_line_orbits(edges, k, ycol, zcol, maxk=None, verbose=False):
    """Orbits of k-subsets of `edges` under the yz label-class group.
    Returns (representatives as sorted line lists, canonical key dict)."""
    edges = sorted(set(edges))
    maxk = k if maxk is None else maxk
    reps = {(): []}
    levels = [list(reps.values())]
    for step in range(k):
        new = {}
        for key, es in reps.items():
            eset = set(es)
            for e in edges:
                if e in eset:
                    continue
                ne = tuple(sorted(es + [e]))
                nk = canonical_line_key(ne, ycol, zcol)
                if nk not in new:
                    new[nk] = list(ne)
        reps = new
        levels.append(list(reps.values()))
        if verbose:
            print('  k', step + 1, 'orbits', len(reps), flush=True)
    return list(reps.values()), reps


def line_of(y, z):
    return y * NZ + z


def edge_of(l):
    return (l // NZ, l % NZ)


def lines_json(reps):
    return [sorted(line_of(y, z) for y, z in es) for es in reps]
