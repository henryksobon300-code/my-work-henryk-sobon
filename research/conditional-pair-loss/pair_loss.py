"""Exact counts of logical Pauli dimensions after two further erasures.

This module uses only NumPy and the Python standard library. The counting
stage implements the simultaneous-intersection method of Theorem 7.1 in
"Pairwise erasure interactions in quantum codes". All ranks are over GF(2).
"""

from collections import Counter
from numbers import Integral

import numpy as np


def _matrix(data):
    mat = np.asarray(data)
    if mat.ndim != 2 or mat.dtype.kind not in "biuf" or not ((mat == 0) | (mat == 1)).all():
        raise ValueError("checks must be two-dimensional binary matrices")
    return mat.astype(np.uint8, copy=False)


def _pack(mat):
    """One Python integer per binary row, with column zero at the low bit."""
    return [int.from_bytes(row.tobytes(), "little") for row in np.packbits(mat, axis=1, bitorder="little")]


def _combine(mask, vectors):
    result = 0
    while mask:
        i = mask.bit_length() - 1
        result ^= vectors[i]
        mask ^= 1 << i
    return result


def _basis(rows):
    pivots = {}
    for row in rows:
        while row:
            i = row.bit_length() - 1
            if i not in pivots:
                pivots[i] = row
                break
            row ^= pivots[i]
    return pivots


def _quotient_units(width, pivots):
    """Images of standard basis vectors modulo the row space.

    A pivot row expresses its leading unit as a sum of lower units in
    the quotient. Processing columns in ascending order resolves each once.
    """
    images = []
    for i in range(width):
        unit = 1 << i
        images.append(_combine(pivots[i] ^ unit, images) if i in pivots else unit)
    return images


def _checks(kind, first, second):
    """Return n, an independent check basis, and all single-Pauli syndromes."""
    x, z = _matrix(first), _matrix(second)
    n = x.shape[1]
    if kind == "CSS":
        if z.shape[1] != n:
            raise ValueError("CSS check matrices must have the same number of columns")
        rows = _pack(x) + [v << n for v in _pack(z)]
        syndromes = [v << len(x) for v in _pack(z.T)] + _pack(x.T)
    elif kind == "stabilizer":
        if x.shape != z.shape:
            raise ValueError("stabilizer halves must have identical shapes")
        rows = [a | (b << n) for a, b in zip(_pack(x), _pack(z))]
        syndromes = _pack(z.T) + _pack(x.T)
    else:
        raise ValueError("kind must be 'CSS' or 'stabilizer'")
    if any(_combine(row, syndromes) for row in rows):
        raise ValueError("stabilizer checks must commute")
    return n, _basis(rows), syndromes


def _subspaces(x, z, ids):
    """Dimension and distinct subspaces of span(x,z), keyed by nonzero vector IDs."""
    def intern(v):
        return ids.setdefault(v, len(ids))

    if not (x or z):
        return 0, ((),)
    if not x or not z or x == z:
        return 1, ((), (intern(x or z),))
    a, b, c = sorted((intern(x), intern(z), intern(x ^ z)))
    return 2, ((), (a,), (b,), (c,), (a, b, c))


def _count(labels, initial):
    # An intersection of dimension r contains Z[a,r] subspaces of dimension a.
    # The rows of Z are (1,1,1), (0,1,3), (0,0,1). For each mark sum w,
    # the shared-key counts satisfy M = Z N Z^T for the true pair counts N.
    inverse = ((1, -1, 2), (0, 1, -3), (0, 0, 1))
    moments = [[[0] * 3 for _ in range(3)] for _ in range(5)]
    seen = {}
    u_ids, d_ids = {}, {}
    for ux, uz, dx, dz in labels:
        udim, us = _subspaces(ux, uz, u_ids)
        ddim, ds = _subspaces(dx, dz, d_ids)
        mark = ddim - udim
        for u in us:
            a = len(u).bit_length()  # 0, 1, 3 nonzero vectors give dimensions 0, 1, 2
            for d in ds:
                b = len(d).bit_length()
                key = (u, d)
                counts = seen.get(key)
                if counts is None:
                    counts = seen[key] = [0, 0, 0]
                else:
                    for previous, count in enumerate(counts):
                        moments[mark + previous][a][b] += count
                counts[mark] += 1

    result = Counter()
    for w, matrix in enumerate(moments):
        for r, left in enumerate(inverse):
            for s, right in enumerate(inverse):
                pairs = sum(left[a] * matrix[a][b] * right[b] for a in range(3) for b in range(3))
                if pairs:
                    result[initial + w + r - s] += pairs
    return dict(sorted(result.items()))


def pair_loss_histogram(kind, M1, M2, erased=()):
    """Count unordered pairs of surviving qubits by final supported logical dimension.

    Use kind="CSS" for X and Z check matrices, or kind="stabilizer" for
    the X and Z halves of the same generator rows. Redundant rows are allowed.
    The initial erasures are distinct zero-based indices. No recovery takes
    place between these erasures and the two additional ones.

    A key j is the absolute binary dimension of logical Pauli classes
    supported on the final erased set, not the number of lost logical qubits.
    Zero denotes correctability. Only occupied bins are returned.

    Example: after erasure 0 in the seven-qubit Steane code, 12 of 15 pairs
    preserve correctability and 3 expose two independent logical classes.

    >>> H = [[1, 1, 1, 1, 0, 0, 0], [1, 1, 0, 0, 1, 1, 0], [1, 0, 1, 0, 1, 0, 1]]
    >>> pair_loss_histogram("CSS", H, H, [0])
    {0: 12, 2: 3}

    At most 25 records per survivor are counted. With compact vector IDs and
    unit-cost arithmetic and hashing, counting takes expected linear time and
    linear space. Validation, elimination and long-vector interning cost extra.
    """
    n, checks, syndromes = _checks(kind, M1, M2)
    lost = set()
    for i in erased:
        if not isinstance(i, Integral) or isinstance(i, bool) or not 0 <= i < n or i in lost:
            raise ValueError("erased must contain distinct integer indices in range")
        lost.add(int(i))
    if n - len(lost) < 2:
        return {}

    # D is the survivor coordinate space modulo the projected stabilizers.
    # Q is the syndrome space modulo syndromes generated by erased qubits.
    mask = sum(1 << i for i in lost)
    keep = ~(mask | (mask << n))
    projected = _basis(row & keep for row in checks.values())
    background = _basis(syndromes[j] for i in lost for j in (i, i + n))
    initial = 2 * len(lost) - len(background) - len(checks) + len(projected)
    d = _quotient_units(2 * n, projected)
    width = max((v.bit_length() for v in syndromes), default=0)
    quotient = _quotient_units(width, background)

    def labels():
        for i in range(n):
            if i not in lost:
                ux = _combine(syndromes[i], quotient)
                uz = _combine(syndromes[i + n], quotient)
                yield ux, uz, d[i], d[i + n]

    return _count(labels(), initial)
