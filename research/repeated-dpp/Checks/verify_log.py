"""Certify the conditional matrix-log comparison on finite DPPs.

Python 3.10+, standard library only, no floating point. Run with assertions.
The matrices are genuinely complex Hermitian of order two. All operations
use integers scaled by GRID and an explicit spectral-norm error radius.
The DPP is computed from the full basis law, independently of the
residual projection formula.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations
from math import factorial

if not __debug__:
    raise RuntimeError("Run without -O so that assertions are enabled.")

GRID = 10**24
EXP = 36
LOG = 80
I = (GRID, 0, 0, 0, 0)
ZERO = (0, 0, 0, 0, 0)

# A=(t,x,y,z,e) encloses the Hermitian matrix
#     [[t+z, x-iy], [x+iy, t-z]] / GRID
# plus a Hermitian error of spectral norm at most e/GRID.
# Each Pauli basis element has norm one. Rounding all four coefficients
# down to the grid therefore costs at most 4/GRID in operator norm.


def exact(t, x, y, z):
    """Each argument is an integer number of thousandths."""
    return (t*(GRID//1000), x*(GRID//1000), y*(GRID//1000), z*(GRID//1000), 0)


def norm_center(A):
    return sum(map(abs, A[:4]))


def add(*args):
    return tuple(map(sum, zip(*args))) if args else ZERO


def times(n, A):
    return (n*A[0], n*A[1], n*A[2], n*A[3], abs(n)*A[4])


def over(A, n):
    assert n > 0
    return (*(v//n for v in A[:4]), (A[4]+n-1)//n + 4)


def jordan(A, B):
    """Bound (AB+BA)/2, of norm at most ||A|| ||B||.

    For the exact powers in each series the factors commute. The
    Jordan product also keeps the rounded matrices Hermitian.
    """
    a, x, y, z, e = A
    b, u, v, w, f = B
    err = e*norm_center(B) + f*norm_center(A) + e*f
    return ((a*b+x*u+y*v+z*w)//GRID, (a*u+b*x)//GRID,
            (a*v+b*y)//GRID, (a*w+b*z)//GRID,
            (err+GRID-1)//GRID + 4)


def padded(A):
    return (*A[:4], A[4]+1)


# For ||A||<=2, the exponential remainder starts at degree EXP+1;
# successive terms have ratio <=2/(EXP+2). It is below one grid unit.
assert GRID*2**(EXP+1)*(EXP+2) < factorial(EXP+1)*EXP


def expm(A):
    assert norm_center(A)+A[4] <= 2*GRID
    B = I
    for j in range(EXP, 0, -1):
        B = add(I, over(jordan(A, B), j))
    return padded(B)


# For ||A-I||<=1/2, the log remainder after LOG terms is bounded by
# sum_{j>LOG} (1/2)^j/(LOG+1) = 1/(2^LOG (LOG+1)).
assert GRID < (LOG+1)*2**LOG


def logm(A):
    R = add(A, times(-1, I))
    assert 2*(norm_center(R)+R[4]) <= GRID
    B = ZERO
    for j in range(LOG, 0, -1):
        B = jordan(R, add(over(I, j), times(-1, B)))
    return padded(B)


def noncommuting(A, B):
    """Certify a nonzero Pauli cross product, allowing both radii."""
    err = A[4]*norm_center(B) + B[4]*norm_center(A) + A[4]*B[4]
    return any(abs(A[i]*B[j]-A[j]*B[i]) > err
               for i, j in ((1, 2), (1, 3), (2, 3)))


def det(rows):
    if len(rows) == 1:
        return rows[0][0]
    return sum((-1)**i * v * det([r[:i]+r[i+1:] for r in rows[1:]])
               for i, v in enumerate(rows[0]))


def basis_law(rows):
    """Projection DPP from the column space, before normalizing weights."""
    rank = len(rows[0])
    weights = {frozenset(B): det([rows[x] for x in B])**2
               for B in combinations(range(len(rows)), rank)}
    gram = [[sum(row[a]*row[b] for row in rows) for a in range(rank)]
            for b in range(rank)]
    assert sum(weights.values()) == det(gram) > 0
    return {B: w for B, w in weights.items() if w}


def next_weights(bases, prefix, k):
    """An ordered prefix leaves the compatible bases weighted as before.

    Among a compatible basis's k remaining points, each has probability
    1/k to be next. Counting compatible mass gives integer weights.
    """
    used = set(prefix)
    weights = Counter()
    mass = 0
    for B, w in bases.items():
        if used <= B:
            mass += w
            for x in B-used:
                weights[x] += w
    assert sum(weights.values()) == k*mass
    return weights


def mean(W, A):
    return over(add(*(times(w, A[x]) for x, w in W.items())), sum(W.values()))


def predictable(prefix, support):
    """Use the ORDERED past to choose the whole field before revealing x."""
    h = 17
    for y in prefix:
        h = (19*h+y+1) % 10007
    C = exact(h % 53-26, 90+h % 31, -85+h % 23, 55-h % 97)
    Y = {x: exact((7*h+13*x) % 55-27, 60+h % 21,
                  13+7*x, (h*(x+2)+31*x*x) % 99-49) for x in support}
    # Every pair of distinct fields has different y/x, and C has y/x<0.
    assert all(noncommuting(C, H) for H in Y.values())
    assert all(noncommuting(F, G) for F, G in combinations(Y.values(), 2))
    return C, Y


def test_prefix(bases, prefix, k, W, counts):
    C, Y = predictable(prefix, W)
    A = {x: expm(H) for x, H in Y.items()}
    M = mean(W, A)
    denom = times(-k, logm(M))
    rhs = expm(C)
    lhs = ZERO
    for x, prob in W.items():
        delta = add(Y[x], denom)
        if k > 1:
            W2 = next_weights(bases, prefix+(x,), k-1)
            # Reuse the same field A. Recomputing it with a longer prefix
            # would not test the stated conditional inequality.
            Mprime = mean(W2, A)
            delta = add(delta, times(k-1, logm(Mprime)))
            counts["pairs"] += 1
            if noncommuting(M, Mprime):
                counts["noncommuting"] += 1
        lhs = add(lhs, times(prob, expm(add(C, delta))))
        counts["outcomes"] += 1
    lhs = over(lhs, sum(W.values()))
    # The normalized trace (half the trace) is the identity coefficient.
    # Both bounds are inclusive even when the exact gap is zero.
    slack = rhs[0]-rhs[4] - (lhs[0]+lhs[4])
    assert slack > 0, (prefix, k, slack)
    counts["prefixes"] += 1
    counts[k] += 1
    return slack


def negative_controls():
    # If A_i = a_i I then Y_i = log(a_i) I, so exp(delta_x) has
    # scalar multiplier a_x * (M'_x)^(k-1) / M^k. All values are exact.
    def scalar_mean(W, aa):
        return sum(aa[i]*w for i, w in W.items())/sum(W.values())

    B = basis_law([(1, 0, 0), (0, 1, 0), (0, 0, 1)])
    aa = [Fraction(1, 4), Fraction(1), Fraction(1)]
    stale = scalar_mean(next_weights(B, (), 3), aa)
    W = next_weights(B, (0,), 2)
    assert scalar_mean(W, aa) == 1
    for x in W:
        mp = scalar_mean(next_weights(B, (0, x), 1), aa)
        assert mp == 1 and aa[x]*mp/stale**2 == Fraction(16, 9)
    print("Invalid stale denominator, trace multiplier 16/9")

    B = basis_law([(5, 0), (0, 5), (3, 4), (-4, 3)])
    W = next_weights(B, (), 2)
    for x in W:
        aa = [Fraction(1+(y == x)) for y in range(4)]  # uses future x
        m = scalar_mean(W, aa)
        mp = scalar_mean(next_weights(B, (x,), 1), aa)
        assert m == Fraction(5, 4) and mp == 1
        assert aa[x]*mp/m**2 == Fraction(32, 25)
    print("Invalid choice after revealing x, trace multiplier 32/25")


def main():
    frames = [
        [(5, 0), (0, 5), (3, 4), (-4, 3)],
        [(1, 0, 0), (0, 1, 0), (0, 0, 1),
         (1, 1, 0), (2, -1, 1), (0, 2, 1)],
        [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1),
         (1, 1, 0, 0), (2, 0, 1, 1), (0, 2, 1, -1)],
        [(1, t, t*t, t**3, t**4) for t in range(-3, 4)],
    ]
    total = Counter()
    min_slack = GRID
    for rows in frames:
        rank = len(rows[0])
        B = basis_law(rows)
        counts = Counter()
        for j in range(rank):
            for prefix in permutations(range(len(rows)), j):
                W = next_weights(B, prefix, rank-j)
                if W:
                    slack = test_prefix(B, prefix, rank-j, W, counts)
                    min_slack = min(min_slack, slack)
        total.update(counts)
        print(f"rank={rank}  bases={len(B)}  ordered prefixes={counts['prefixes']}"
              f"  next outcomes={counts['outcomes']}")
    print("Conditional inequalities certified", total["prefixes"])
    print("Prefixes by residual rank", {j: total[j] for j in range(1, 6)})
    print("Next outcomes checked", total["outcomes"])
    print("Noncommuting M and Mprime certified",
          total["noncommuting"], "of", total["pairs"], "pairs")
    print("Minimum full trace gap at least", Fraction(2*min_slack, GRID))
    negative_controls()


if __name__ == "__main__":
    main()
