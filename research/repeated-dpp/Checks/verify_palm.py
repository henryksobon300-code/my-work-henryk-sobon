#!/usr/bin/env python3
"""Exact checks of the tagged-axis moments and finite risk counterexamples.

Python 3.10 or later, standard library only. Run with assertions enabled.
For m=2,3,4 we enumerate projection DPP bases from determinants, condition
on the first coordinate axis, and pool two independent blocks. Antipodes
give the same projector and cannot both be selected, so we combine them.
The two m=18 certificates use moment formulas, without enumerating bases.
"""
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, permutations, product
from math import comb, lcm, prod


def beta_star(m):
    return Q(m + 6, 3*(m + 2))


def conditional_moments(m, ell):
    """Diagonal entries of B, B^2, B^3 given the tagged axis and ell cube points."""
    return (Q(ell, m),
            Q(ell**2 + (m - 1)*ell, m**2),
            Q(ell**3 + (2*m - 5)*ell**2 + (m*m - 3*m + 4)*ell, m**3))


def moments(m, beta):
    """Tagged moments a,b,d, ordinary moments v,w, and pooled cubic increment j."""
    t = 1 - beta
    probs = [comb(m-1, ell)*t**ell*beta**(m-1-ell) for ell in range(m)]
    assert sum(probs) == 1
    a, b, d = [sum(p*conditional_moments(m, ell)[k] for ell, p in enumerate(probs))
               for k in range(3)]
    assert a == t*(m-1)/m
    kappa, lam = [(1 + (m-1)*beta**i + comb(m, 2)*(2*t/m)**i)/m for i in (2, 3)]
    v, w = 1-kappa, 1-3*kappa+2*lam
    j = w + 2*a*v + t*(beta*a - v/m)
    return a, b, d, v, w, j


def raw_moments(m, r, beta):
    """First three diagonal entries of powers of the pooled sum S at the tag."""
    a, b, d, v, _, j = moments(m, beta)
    mu2, mu3 = b + (r-1)*v, d + (r-1)*j
    return r+a, r**2+2*r*a+mu2, r**3+3*r*r*a+3*r*mu2+mu3


def multiply(p, q):
    result = [0]*(len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            result[i+j] += a*b
    return result


def cubic(A, B):
    """Verify 1-x^2 p(x) = (1+2Ax/B)(x^2-Ax+B)^2/B^2 identically."""
    assert A > 0 and B > 0
    p = [Q(c, B**3) for c in (3*A*A*B-2*B*B, -2*A*(B+A*A), 4*A*A-B, -2*A)]
    factors = multiply([Q(1, B**2), Q(2*A, B**3)], multiply([B, -A, 1], [B, -A, 1]))
    assert [1, 0] + [-c for c in p] == factors
    return p


def bound(r, raw, A, B):
    return r*sum(c*y for c, y in zip(cubic(A, B), (1,) + raw))


@lru_cache(None)
def signed_permutations(n):
    return [(p, (-1)**sum(p[i] > p[j] for i, j in combinations(range(n), 2)))
            for p in permutations(range(n))]


def det(rows):
    return sum(sign*prod(row[j] for row, j in zip(rows, p))
               for p, sign in signed_permutations(len(rows)))


def powers11(X):
    """For integer symmetric X return entries (X^k)[0,0] for k=1,2,3."""
    y = X[0]
    return y[0], sum(i*i for i in y), sum(i*j*a for i, row in zip(y, X)
                                           for j, a in zip(y, row))


def inv2_11(X):
    """Exact first diagonal of X^{-2}, by cofactors of row zero."""
    denom = det(X)
    assert denom > 0
    return Q(sum(det([row[:j] + row[j+1:] for row in X[1:]])**2
                 for j in range(len(X))), denom**2)


def enumerate_bases(m, beta):
    """Enumerate unordered bases. Each pair is (integer weight, m times Gram)."""
    indices = range(m)
    axes = [tuple(int(i == j) for i in indices) for j in indices]
    cubes = [(1,) + tail for tail in product((-1, 1), repeat=m-1)]
    vectors = axes + cubes
    # For raw vectors v the subset probability is det(v)^2 prod(m*p_v/||v||^2).
    weights = [beta]*m + [(1-beta)/len(cubes)]*len(cubes)
    scale = lcm(*(w.denominator for w in weights))
    nums = [int(w*scale) for w in weights]
    blocks = []
    tagged = []
    axis_masses = defaultdict(int)
    strata = [[0]*3 for _ in indices]
    mean_tagged = [[0]*m for _ in indices]
    ordinary = [0]*3
    square11 = 0
    total = scale**m
    for subset in combinations(range(len(vectors)), m):
        w = det([vectors[i] for i in subset])**2 * prod(nums[i] for i in subset)
        if not w:
            continue
        selected = tuple(i for i in subset if i < m)
        ell = m - len(selected)
        axis_masses[selected] += w
        gram = [[sum((m if h < m else 1)*vectors[h][i]*vectors[h][j] for h in subset)
                 for j in indices] for i in indices]
        D = [[gram[i][j] - m*(i == j) for j in indices] for i in indices]
        y = powers11(D)
        blocks.append((w, gram))
        square11 += w*D[0][0]**2
        for k in range(3):
            ordinary[k] += w*y[k]
        if 0 in selected:
            tagged.append((w, gram))
            for k in range(3):
                strata[ell][k] += w*y[k]
            for i, j in product(indices, repeat=2):
                mean_tagged[i][j] += w*D[i][j]
    assert sum(w for w, _ in blocks) == total
    tagged_mass = sum(w for w, _ in tagged)
    assert Q(tagged_mass, total) == beta
    for size in range(m+1):
        for selected in combinations(indices, size):
            assert Q(axis_masses[selected], total) == beta**size * (1-beta)**(m-size)
    a, b, d, v, w3, _ = moments(m, beta)
    assert tuple(Q(n, total*m**k) for k, n in enumerate(ordinary, 1)) == (0, v, w3)
    assert Q(square11, total*m*m) == beta*a
    for i, j in product(indices, repeat=2):
        assert Q(mean_tagged[i][j], tagged_mass*m) == (1-beta)*(
            int(i == j == 0) - Q(int(i == j), m))
    for ell, row in enumerate(strata):
        prob = comb(m-1, ell)*(1-beta)**ell*beta**(m-1-ell)
        assert tuple(Q(n, tagged_mass*m**k)/prob for k, n in enumerate(row, 1)
                     ) == conditional_moments(m, ell)
    assert tuple(Q(sum(row[k-1] for row in strata), tagged_mass*m**k)
                 for k in range(1, 4)) == (a, b, d)

    # Pool every ordered pair with the tag in the first block. Direct inverses
    # test the cubic on actual pooled fits, independently of the moment formula.
    pair_moments = [0]*3
    risk = Q()
    for (w, X), (u, Y) in product(tagged, blocks):
        S = [[X[i][j]+Y[i][j] for j in indices] for i in indices]  # m S
        for k, n in enumerate(powers11(S)):
            pair_moments[k] += w*u*n
        risk += w*u*inv2_11(S)
    denom = tagged_mass*total
    risk *= Q(2*m*m, denom)
    raw = tuple(Q(t, denom*m**k) for k, t in enumerate(pair_moments, 1))
    assert raw == raw_moments(m, 2, beta)
    assert 0 < risk and risk >= bound(2, raw, 4, 4)
    print('m', m, 'beta', beta, 'bases', len(blocks), 'tagged', len(tagged),
          'ordered pairs', len(tagged)*len(blocks), 'strata', len(strata))
    return len(tagged)*len(blocks)


def certificate(r, A, B, expected):
    m = 18
    beta = beta_star(m)
    raw = raw_moments(m, r, beta)
    lower = bound(r, raw, A, B)
    excess = lower - Q(1, r-1)
    assert lower == expected and excess > 0
    if (A, B) == (2*r, r*r):
        a, b, d, v, _, j = moments(m, beta)
        assert lower == (1-2*a/r+3*(b+(r-1)*v)/r**2-4*(d+(r-1)*j)/r**3)/r
    print('m', m, 'beta', beta, 'r', r, 'A', A, 'B', B)
    print('  E[(S^k)_11 | tag], k=1,2,3 =', *raw)
    print('  risk lower bound =', lower, '>', Q(1, r-1), 'by', excess)


def main():
    if not __debug__:
        raise RuntimeError('Run with assertions enabled.')
    pairs = sum(enumerate_bases(m, beta_star(m)) for m in (2, 3, 4))
    print('Total enumerated ordered pairs =', pairs)
    print('m 18 moments a b d v w j =', *moments(18, beta_star(18)))
    certificate(28, 57, 792, Q(31049957407, 838338336000))
    certificate(50, 100, 2500, Q(645757439, 31640625000))
    print('PASS. Exact finite enumerations and two cubic certificates.')


if __name__ == '__main__':
    main()
