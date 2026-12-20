"""Exact checks for the conditional DPP trace bound, Python >=3.10.

All certificates use fractions. No transcendental or floating-point
evaluations are required. Run without -O to enable assertions.
"""
from fractions import Fraction as F
from itertools import combinations
from math import factorial

if not __debug__:
    raise RuntimeError("Run without -O so that assertions are enabled.")

# Matrix arithmetic for real 2 by 2 matrices in row-major order.
I = (F(1), F(0), F(0), F(1))
ZERO = (F(0),) * 4
ORDER = 26
GRID = 10**17


def add(*args):
    return tuple(map(sum, zip(*args))) if args else ZERO


def mul(A, B):
    a, b, c, d = A
    e, f, g, h = B
    return (a*e + b*g, a*f + b*h, c*e + d*g, c*f + d*h)


def scale(c, A):
    return tuple(c*x for x in A)


def exp_pair(A):
    """Loewner enclosure of exp(A), via polynomial and norm remainder.

    For symmetric A, u = max absolute row sum bounds the spectral norm.
    Bound the norm of the omitted tail by the first omitted term times
    a geometric series, then round each entry to a fixed rational grid.
    The spectral norm of the rounding error is at most 2/GRID.
    """
    a, b, c, d = A
    assert b == c
    u = max(abs(a)+abs(b), abs(c)+abs(d))
    assert u < ORDER+2
    T = I
    for j in range(ORDER, 0, -1):
        T = add(I, scale(F(1, j), mul(A, T)))
    r = u**(ORDER+1)/factorial(ORDER+1)/(1-u/(ORDER+2))
    T = tuple(F(x*GRID//1, GRID) for x in T)
    err = F((r*GRID//1)+3, GRID)
    return add(T, scale(-err, I)), add(T, scale(err, I))


def trace(A):
    return A[0]+A[3]


def tr_exp(A, end):
    return trace(exp_pair(A)[end])


def scalar_exp(x, end):
    return exp_pair(scale(F(x), I))[end][0]


def check_arrowhead():
    # All DPP bases contain both signs of one coordinate, one elsewhere.
    # For the invariant 2 by 2 block, store the squared off-diagonal.
    N = 31
    m = N+1
    a, b2, d = F(1), F(N*(N-1), m*m), F(N, m)
    assert F(1, m) == F(N, m)*F(1, N)  # isotropy of all coordinates
    low, high = F(1, m), F(2*N, m)
    assert low + high == a+d and low*high == a*d-b2
    wt = (high-a)/(high-low)
    assert wt == F(30, 61)
    assert wt*(1-3*low) > F(4, 9)
    assert 1+F(7, 8)+F(7, 8)**2/2 > F(9, 4)
    assert 1+3+F(9, 2) > 8
    left = wt*scalar_exp(-3*low, 0)+(1-wt)*scalar_exp(-3*high, 0)
    right = scalar_exp(scalar_exp(-3, 1)-1, 1)
    assert left > F(448, 1000) and right < F(39, 100)
    print("Loewner counterexample  m=32  t=3  lhs>0.448  rhs<0.39")


def det(A):
    if len(A) == 1:
        return A[0][0]
    return sum((-1)**j * x * det([r[:j]+r[j+1:] for r in A[1:]])
               for j, x in enumerate(A[0]))


def bases(rows):
    # Whiten the rows conceptually by (rows^t rows)^(-1/2).
    # The determinant of this change is common to all bases.
    p = len(rows[0])
    gram = [[sum(r[i]*r[j] for r in rows) for i in range(p)]
            for j in range(p)]
    w = {Q: det([rows[i] for i in Q])**2
         for Q in combinations(range(len(rows)), p)}
    assert sum(w.values()) == det(gram) > 0
    return {Q: v for Q, v in w.items() if v}


def projection(x, y):
    return scale(F(1, x*x+y*y), (x*x, x*y, x*y, y*y))


def check_case(rows, Y, C, tilt=None):
    # The ordered prefix is represented by its set. Conditional on it,
    # each compatible basis still has mass proportional to its weight.
    # The next point is uniform among that basis's remaining elements.
    W = bases(rows)
    n, p = len(rows), len(rows[0])
    assert len(Y) == n
    assert any(mul(C, A) != mul(A, C) for A in Y)
    assert any(mul(A, B) != mul(B, A) for A, B in combinations(Y, 2))
    V = [[add(T, scale(-1, I)) for T in exp_pair(A)] for A in Y]
    phi = {}
    steps = 0
    for j in range(p, -1, -1):
        for Q in combinations(range(n), j):
            compat = [(B, w) for B, w in W.items() if set(Q) <= set(B)]
            total = sum(w for B, w in compat)
            if not total:
                continue
            shares = {i: F(sum(w for B, w in compat if i in B), total)
                      for i in range(n) if i not in Q}
            assert sum(shares.values()) == p-j
            C0 = add(C, *(Y[i] for i in Q))
            # Lower and upper bounds transfer through the trace exponential
            # by eigenvalue monotonicity. No operator monotonicity is used.
            phi[Q] = tuple(tr_exp(add(C0, *(scale(v, V[i][end])
                                           for i, v in shares.items())), end)
                           for end in (0, 1))
            if j < p:
                after = sum(v*phi[tuple(sorted(Q+(i,)))][1]
                            for i, v in shares.items() if v)/(p-j)
                assert after < phi[Q][0]
                steps += 1
    lhs = sum(w*phi[B][1] for B, w in W.items())/sum(W.values())
    assert lhs < phi[()][0]
    if tilt is not None:
        # These four rows have isotropic point projectors with mean I/2.
        assert p == 2 and n == 4
        assert all(sum(w for B, w in W.items() if i in B)*2 == sum(W.values())
                   for i in range(n))
        assert add(*Y) == scale(2*tilt, I)
        assert all(mul(A, A) == scale(tilt, A) for A in Y)
        rhs = ((1+scalar_exp(tilt, 0))/2)**p * tr_exp(C, 0)
        assert lhs < rhs
    return len(W), steps


def main():
    check_arrowhead()
    rows2 = [(5, 0), (0, 5), (3, 4), (-4, 3)]
    rows3 = [(1, 0, 0), (0, 1, 0), (0, 0, 1),
             (1, 1, 0), (2, -1, 1), (0, 2, 1)]
    C = scale(F(1, 5), (1, 2, 2, -1))
    total = 0
    for t in [F(-3, 2), F(-1, 3), F(1, 3), F(1)]:
        Y = [scale(t, projection(*row)) for row in rows2]
        count, steps = check_case(rows2, Y, C, t)
        total += steps
        print(f"rank=2  tilt={str(t):>4}  bases={count}  conditional={steps}"
              "  trace and binomial bounds certified")
    for t in [F(-2, 3), F(2, 3)]:
        Y = [scale(t/5, (x-z, y+z, y+z, -x-2*y)) for x, y, z in rows3]
        count, steps = check_case(rows3, Y, C)
        total += steps
        print(f"rank=3  tilt={str(t):>4}  bases={count}  conditional={steps}"
              "  trace bound certified")
    print(f"Total conditional inequalities certified  {total}")


if __name__ == "__main__":
    main()
