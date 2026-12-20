"""Exact spherical single-block moments for the uniform pooled risk expansion.

Python 3.10+, standard library. Enumerate equality patterns of row indices.
Integrate each resulting factorial density by determinant expansion. Each
inner product is expanded coordinate by coordinate. No floating point.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import permutations, product
from math import prod


def patterns(n):
    """Restricted growth sequences, one for each partition of n positions."""
    if n == 0:
        yield ()
    else:
        for start in patterns(n - 1):
            for i in range(max(start, default=-1) + 2):
                yield start + (i,)


def check(m, polynomial):
    # A monomial is a tuple of coordinate indices with repetitions.
    @lru_cache(None)
    def average(indices):
        if len(indices) % 2:
            return F()
        counts = [indices.count(k) for k in range(m)]
        if any(x % 2 for x in counts):
            return F()
        return F(prod(prod(range(1, x, 2)) for x in counts),
                 prod(range(m, m + len(indices), 2)))

    @lru_cache(None)
    def integral(indices, degree):
        if not degree:
            return average(indices)
        return sum(a * integral(tuple(sorted(indices + u)), degree - 1)
                   for u, a in polynomial.items())

    def block(positions, edges, free=(), responses=()):
        """Sum over indices of rows in one DPP block.

        edges = inner products between rows. free = prescribed coordinates.
        responses = positions carrying factors h. All rows distinct after
        quotient by an equality pattern. Use det K with the diagonal 1.
        """
        total = F()
        for idx in patterns(positions):
            n = max(idx) + 1
            if n > m:
                continue
            powers = [sum(idx[s] == i for s in responses) for i in range(n)]
            bare = [[] for _ in range(n)]
            for s, a in free:
                bare[idx[s]].append(a)
            for p in permutations(range(n)):
                inv = sum(x > y for j, x in enumerate(p) for y in p[j + 1:])
                links = [(idx[i], idx[j]) for i, j in edges] + list(enumerate(p))
                links = [(i, j) for i, j in links if i != j]
                factor = (-1) ** inv * m ** n
                for coords in product(range(m), repeat=len(links)):
                    mono = [a.copy() for a in bare]
                    for (i, j), c in zip(links, coords):
                        mono[i].append(c)
                        mono[j].append(c)
                    total += factor * prod(integral(tuple(sorted(a)), k)
                                           for a, k in zip(mono, powers))
        return total

    assert all(not integral((k,), 1) for k in range(m))
    loss = integral((), 2)
    keys = list(product(range(m), repeat=3))
    M = {k: integral(k, 1) for k in keys}
    delta = m * sum(x*x for x in M.values())
    w = F(m, m + 2)
    v = F(m - 1, m + 2)
    var_A = block(2, ((0, 1), (1, 0))) / m - 1
    B0 = block(2, ((0, 1),), responses=(0, 1)) / m
    B1 = block(3, ((0, 1), (1, 2)), responses=(0, 2)) / m - B0
    # C = sqrt(m) E[D tensor b]. E b=0 since the residual is orthogonal.
    C = {(a, b, c): block(2, (), ((0, a), (0, b), (1, c)), (1,))
         for a, b, c in keys}
    assert var_A == v
    assert B0 == loss - delta
    assert B1 == v * loss - 2 * w * delta
    assert all(C[k] == m * w * M[k] for k in keys)
    pair1 = var_A * B0
    pair2 = sum(sum(C[a, b, b] for b in range(m))**2 for a in range(m)) / m
    pair3 = sum(C[a, b, c] * C[c, b, a] for a, b, c in keys) / m
    assert pair2 == 0 and pair3 == w*w*delta
    second = -2 * B1 + 3 * (pair1 + pair2 + pair3)
    assert second == v * loss + (4*w - 3*v + 3*w*w)*delta
    return loss, delta, B0, second


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    count = entries = 0
    print("m case E[h^2] Delta coefficient_1 coefficient_2")
    for m in range(2, 6):
        tests = {
            "constant": {(): 1},
            "quadratic": {(0, 1): 1},
            "cubic": {(0, 0, 0): 1, (0,): F(-3, m + 2)},
            "mixed": {(): 1, (0, 1): 3, (0, 0, 0): -2, (0,): F(6, m + 2)},
            "quintic": {(0,)*5: 1, (0,): F(-15, (m + 2)*(m + 4))}
        }
        if m >= 3:
            tests["xyz"] = {(0, 1, 2): 1}
        for name, poly in tests.items():
            print(m, name, *check(m, poly))
            count += 1
            entries += m ** 3
    print("PASS:", count, "cases,", entries, "mixed tensor entries")
    print("These finite checks do not bound the remainder or test inverse tails.")


if __name__ == "__main__":
    main()
