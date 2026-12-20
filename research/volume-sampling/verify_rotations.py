"""Exact finite checks for Soboń, Covariance limits in volume-sampled least squares.

Sections 9 and 10. Run with Python 3.10+ and assertions enabled.
The predictions are limits. The enumeration computes ordinary volume sampling
at nonzero rational scales by solving normal equations on every supported set.
It does not use the jump formula to evaluate the sampled covariance.
"""

from fractions import Fraction as F
from itertools import combinations
from math import comb

D = 4
R = range(D)
I = [[F(i == j) for j in R] for i in R]
Y = [F(2)] + [F(0)] * 7


def solve(matrix, rhs):
    """Return determinant and solution by pivoted Gauss-Jordan elimination."""
    rows = [row + [v] for row, v in zip(matrix, rhs)]
    det = F(1)
    for j in R:
        k = next((k for k in range(j, D) if rows[k][j]), None)
        if k is None:
            return F(0), None
        if k != j:
            rows[k], rows[j] = rows[j], rows[k]
            det = -det
        pivot = rows[j][j]
        det *= pivot
        rows[j] = [x / pivot for x in rows[j]]
        for k in R:
            if k != j:
                a = rows[k][j]
                rows[k] = [x - a * y for x, y in zip(rows[k], rows[j])]
    return det, [row[-1] for row in rows]


def design(path, t):
    # Using [I; Q] and y = 2 e_1 scales the paper's X and y by sqrt(2).
    K = [[F(0)] * D for _ in R]
    for i, j in combinations(R, 2):
        a = 1
        if path == "block":
            a = int((i, j) in [(0, 1), (2, 3)])
        elif path == "maximum":
            a = int(i == 0)
        elif path == "mixed" and i == 0:
            a = j - 1
        K[i][j], K[j][i] = F(a), F(-a)
    left = [[I[i][j] - t * K[i][j] / 2 for j in R] for i in R]
    cols = [solve(left, [I[i][j] + t * K[i][j] / 2 for i in R])[1] for j in R]
    assert [[sum(a*b for a, b in zip(u, v)) for v in cols] for u in cols] == I
    return I + list(zip(*cols))


def covariance(X, s):
    M = [[F(0)] * D for _ in R]
    total = supported = 0
    for S in combinations(range(8), s):
        G = [[sum(X[k][i]*X[k][j] for k in S) for j in R] for i in R]
        rhs = [sum(X[k][i]*Y[k] for k in S) for i in R]
        weight, fit = solve(G, rhs)
        assert weight >= 0
        if not weight:
            continue
        total += weight
        supported += 1
        error = [fit[i] - I[0][i] for i in R]  # full fit is e_1
        for i in R:
            for j in R:
                M[i][j] += weight * error[i] * error[j]
    assert total == 16 * comb(4, s - 4)
    return [[x / total for x in row] for row in M], supported


def main():
    if not __debug__:
        raise RuntimeError("Run without -O so that all assertions are checked.")
    print("s  path     scale     supported   trace (rounded)  limit")
    for s in (5, 6, 7):
        k = s - 4
        base = F(4 - k, 4)
        c = F(comb(2, k), comb(4, k))
        block = {5: F(5, 4), 6: F(2, 3), 7: F(1, 4)}[s]
        for path in ("original", "block", "mean", "maximum", "mixed"):
            for scale in ([0] if path == "original" else [3, 6]):
                t = F(1, 10**scale) if scale else F(0)
                M, count = covariance(design(path, t), s)
                trace = sum(M[i][i] for i in R)
                if path == "block":
                    limit = block
                    assert trace == limit
                else:
                    factors = {"original": [0]*3,
                               "mean": [F(1, k+1)]*3,
                               "maximum": [1]*3,
                               "mixed": [F(b*b, b*b+k) for b in (0, 1, 2)]}
                    diag = [base] + [c*x for x in factors[path]]
                    limit = sum(diag)
                    err = max(abs(M[i][j] - I[i][j]*diag[i]) for i in R for j in R)
                    assert err <= t * F(2, 5)
                print(f"{s}  {path:8} {str(t):10} {count:2}/{comb(8,s):2}       "
                      f"{float(trace):.10f}     {limit}")


if __name__ == "__main__":
    main()
