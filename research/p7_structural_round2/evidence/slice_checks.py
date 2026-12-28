#!/usr/bin/env python3
"""Exact checks for the corrected slice-coupling note.

All arguments are finite arithmetic or tiny complete unions.  No solver,
sampling, or tracked-file modifications.
"""
from fractions import Fraction
from math import prod

q = (3, 7, 9, 13, 15, 19, 25, 27, 33, 37, 39, 43)
q11 = q[:11]
assert q11 == (3, 7, 9, 13, 15, 19, 25, 27, 33, 37, 39)


def remove_one(seq, i):
    return seq[:i] + seq[i + 1:]


# X_i: remaining eleven coordinate sizes after fixing coordinate i of Q12.
for i in range(12):
    xi = tuple(sorted(remove_one(q, i)))
    assert len(xi) == 11
    assert all(a >= b for a, b in zip(xi, q11)), (i + 1, xi, q11)
print('Coordinatewise domination X_i >= Q_11: PASS for i=1..12')
print('  X_1 =', tuple(sorted(remove_one(q, 0))))
print('  X_4 =', tuple(sorted(remove_one(q, 3))))

# First four coordinates: nonzero values are forced to be attained by a
# containing-coordinate box.  This is a box count, NOT a high-arity count.
first = q[:4]
tail = q[4:]
first_counts = [x - 1 for x in first]
assert first_counts == [2, 6, 8, 12]
assert list(tail) == [15, 19, 25, 27, 33, 37, 39, 43]
assert sum(first_counts) == 28 and sum(tail) == 238
assert sum(first_counts) + sum(tail) == 266
print('Forced containing-box counts through coordinates 1..4:', first_counts)
print('Forced containing-box counts through coordinates 5..12:', list(tail))
print('Total forced box-coordinate incidences:', sum(first_counts) + sum(tail))

# Local counterexample to any purely slice-local high-arity forcing:
# i=2, a!=0.  Three pair boxes of direction {1,2}, (x1,x2)=(0,a),(1,a),(2,a),
# project on x2=a to the three singleton directions {1} with values 0,1,2.
# They cover the whole X_2 slice because q_1=3.  No box has size >=3.
def covers_x2_slice(i, a, pairs):
    """Exact enumeration for the coordinates that can vary in this check.

    A box of direction {1,i} and pattern (v,a) covers exactly the X_i slice
    points with x_1=v.  The union of v=0,1,2 covers all x_1.  We check the
    complete 1*3 grid (x_1, x_i) restricted to x_i=a, with all other coords
    free, since the boxes do not constrain them.
    """
    assert i == 2
    uncovered = []
    for x1 in range(q[0]):
        x = {1: x1, 2: a}
        if not any(x[1] == v and x[2] == b for (v, b) in pairs):
            uncovered.append((x1, x[2]))
    return uncovered

for a in range(1, q[1]):
    pairs = [(0, a), (1, a), (2, a)]
    assert covers_x2_slice(2, a, pairs) == []
    # direction cap is 3 <= 4; all directions have size exactly 2
    assert len(pairs) <= 4
print('Local pair-only fully covering slice example: PASS for all nonzero a at i=2')

# The fractional uniform family has weight 4/prod(q_i,S) per pattern, total
# weight 4 in every direction, and point coverage C_n.  This is not an integer
# slice cover; it shows why average-capacity-only arguments are dead.
for name, seq in [('Q11 free', q11), ('Q12 free', q)]:
    C = 4 * (prod(1 + Fraction(1, s) for s in seq)
             - 1 - sum(Fraction(1, s) for s in seq))
    print(name, 'uniform fractional point coverage C =', C, '=', float(C), '> 1')
    assert C > 1
