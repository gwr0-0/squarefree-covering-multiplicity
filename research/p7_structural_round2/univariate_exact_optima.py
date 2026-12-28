#!/usr/bin/env python3
"""Exact optima of the two assignment relaxations.

1. Integer-capacity LP:
      max sum_T (1/Q_T) x_T
      0 <= x_T <= 1,
      sum_i y_{T,i} = x_T,  sum_{T ni i} y_{T,i} <= c_i = floor((q_i-1)/4).
   Its network matrix is integral, so the LP optimum is attained with
   x_T in {0,1} and integral y.  It is the maximum-weight basis of the
   transversal matroid with c_i slots of coordinate i.

2. Rational-capacity relaxation:
      same but 4 sum_{T ni i} y_{T,i} <= q_i  (i.e. capacities q_i/4).
   Scaling all flows by 4 turns this into a max-cost flow with integer
   capacities q_i and 0 <= x'_T <= 4.  Its optimum is integral in the
   scaled variables.  Equivalently, take four copies of each direction and
   capacities q_i; the optimum is one quarter of the maximum-weight basis
   of that transversal matroid.

Both optima are certified exactly by the matroid greedy theorem.  No
floating point solver is used for the final values.
"""
import argparse
import json
from fractions import Fraction
from itertools import combinations
from math import prod
from pathlib import Path

from univariate_common import caps_univariate, q_sequence


class MultiMatcher:
    def __init__(self, caps):
        self.caps = list(caps)
        self.n = len(caps)
        self.ranges = []
        z = 0
        for c in caps:
            self.ranges.append(range(z, z + c))
            z += c
        self.nslots = z
        self.match = {}
        self.adj = {}
        self.next_id = 0

    def try_add(self, T):
        eid = self.next_id
        self.next_id += 1
        self.adj[eid] = T

        def dfs(u):
            for i in self.adj[u]:
                for slot in self.ranges[i - 1]:
                    old = self.match.get(slot)
                    if old == u:
                        continue
                    if old is None:
                        self.match[slot] = u
                        return True
                    if old in self._seen:
                        continue
                    self._seen.add(old)
                    if dfs(old):
                        self.match[slot] = u
                        return True
            return False

        self._seen = {eid}
        if dfs(eid):
            return True
        self.adj.pop(eid, None)
        self.next_id -= 1
        return False

    def selected_by_direction(self):
        counts = {}
        for u in self.match.values():
            T = self.adj[u]
            counts[T] = counts.get(T, 0) + 1
        return counts


def sorted_directions(n, K, q):
    rows = []
    for k in range(2, min(K, n) + 1):
        for T in combinations(range(1, n + 1), k):
            rows.append((prod(q[i - 1] for i in T), T))
    rows.sort(key=lambda z: z[0])
    return [T for _, T in rows]


def solve_multiset(n, q, caps, mult, K):
    """Greedy maximum-weight basis with `mult` copies of every direction."""
    matcher = MultiMatcher(caps)
    target = sum(caps)
    total = Fraction(0)
    chosen_copies = 0
    order = sorted_directions(n, K, q)
    for T in order:
        w = Fraction(1, prod(q[i - 1] for i in T))
        for _ in range(mult):
            if chosen_copies == target:
                break
            if not matcher.try_add(T):
                break
            chosen_copies += 1
            total += w
        if chosen_copies == target:
            break
    counts = matcher.selected_by_direction()
    min_selected = min((Fraction(1, prod(q[i - 1] for i in T)) for T, cnt in counts.items() if cnt), default=None)
    return {
        "W_scaled": total,
        "copies": chosen_copies,
        "target": target,
        "counts": counts,
        "min_selected": min_selected,
        "directions_scanned": len(order),
    }


def find_truncation(n, q, caps, mult, maxK=8):
    for K in range(2, min(n, maxK) + 1):
        r = solve_multiset(n, q, caps, mult, K)
        if r["copies"] < r["target"]:
            continue
        tail = Fraction(1, prod(q[: K + 1])) if K < n else Fraction(0)
        if r["min_selected"] is not None and tail < r["min_selected"]:
            r["K"] = K
            return r
    raise RuntimeError("need larger K or full enumeration")


def fmt(fr):
    return "%s = %.17g" % (fr, float(fr))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ns", default="13,14")
    ap.add_argument("--maxK", type=int, default=8)
    ap.add_argument("--save", default="exact_optima.json")
    args = ap.parse_args()
    ns = [int(z) for z in args.ns.split(",") if z]
    out = {}
    for n in ns:
        q = q_sequence(n)
        c = caps_univariate(q)
        print("n=%d q=%s" % (n, q))
        print("  c=floor((q-1)/4)=%s  C=%d  sum q_i=%d" % (c, sum(c), sum(q)))

        # Integer-capacity LP / binary support problem (one copy per direction).
        rI = find_truncation(n, q, c, 1, args.maxK)
        WI = rI["W_scaled"]
        print("  [integer capacities] K=%d scanned=%d copies=%d/%d" % (
            rI["K"], rI["directions_scanned"], rI["copies"], rI["target"]))
        print("    exact optimum W_I = %s" % fmt(WI))
        print("    4*W_I = %s" % fmt(4 * WI))
        out.setdefault(n, {})["W_I"] = str(WI)
        out[n]["c"] = c
        out[n]["q"] = q

        # Rational-capacity relaxation: four copies per direction, capacities q_i.
        rR = find_truncation(n, q, q, 4, args.maxK)
        WR = rR["W_scaled"] / 4
        print("  [rational capacities q_i/4] K=%d scanned=%d copies=%d/%d" % (
            rR["K"], rR["directions_scanned"], rR["copies"], rR["target"]))
        print("    exact optimum W_R = %s" % fmt(WR))
        print("    4*W_R = %s" % fmt(4 * WR))
        print("    gap W_R-W_I = %s" % fmt(WR - WI))
        out[n]["W_R"] = str(WR)
        # Save support counts for the rational optimum (x_T = count/4).
        out[n]["rational_multiset"] = {
            ",".join(map(str, T)): cnt for T, cnt in sorted(rR["counts"].items(), key=lambda z: z[0])
        }
        out[n]["integer_support"] = [list(T) for T in sorted(rI["counts"])]
        out[n]["integer_assignment_counts"] = {
            ",".join(map(str, T)): cnt for T, cnt in sorted(rI["counts"].items())
        }

    Path(args.save).write_text(json.dumps(out, indent=1))
    print("wrote", args.save)


if __name__ == "__main__":
    main()
