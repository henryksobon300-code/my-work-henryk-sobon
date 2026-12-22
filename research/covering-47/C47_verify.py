"""C(47,7,2) = 54 and the number of exact halvings of a 94-point covering.

Run with Python 3.9+ using only the standard library. No network or input files.
The checks validate this finite certificate. No claim of priority is made.

47-point design adapted and relabelled for Henryk Soboń's research project.
AI assistance was used in the investigation and in preparing this verifier.
Source: Arhan Canli, Quantavane, copyright 2026, CC BY 4.0.
https://creativecommons.org/licenses/by/4.0/
https://github.com/arhancanli/quantavane-covering-records/blob/299c92a6d799faedc99d72c3ae83e010c586da05/coverings/C_94_14_2_54.txt
SEED reproduces the public data. BLOCKS restricts each row to SIDE and
relabels the retained points in increasing order. The adapted block table
is supplied with the same credit and CC BY 4.0 license.
"""
from collections import Counter
from itertools import combinations
from math import comb

SEED = """2 14 19 24 39 40 45 47 63 71 73 78 84 87
1 4 6 16 27 29 30 40 48 50 53 55 58 81
6 9 10 14 31 35 36 37 50 67 71 79 85 91
12 14 15 17 28 30 42 55 61 64 71 75 77 80
3 8 20 24 29 37 38 53 59 64 67 73 83 94
15 17 24 25 29 47 51 53 56 60 73 78 85 91
1 18 27 33 35 36 38 47 52 54 72 77 78 80
1 9 11 21 27 32 43 56 60 62 63 64 79 92
3 9 20 25 28 30 33 39 42 44 45 55 79 89
2 13 30 32 35 36 38 49 51 55 62 65 82 87
5 7 18 24 30 41 43 46 54 55 73 76 90 92
5 6 22 23 44 47 49 50 64 65 66 76 78 89
8 19 22 23 30 34 52 55 56 57 59 60 72 84
8 14 16 18 32 44 54 58 59 62 71 85 89 91
1 8 15 17 26 27 39 45 49 59 65 69 70 74
4 14 22 23 25 38 43 69 71 74 81 88 92 93
6 25 33 35 36 38 40 48 50 51 63 64 66 75
13 16 28 34 42 43 47 57 58 78 82 83 92 94
2 8 10 12 29 31 33 43 53 59 61 66 87 92
1 2 22 23 27 28 37 41 42 67 85 87 90 91
1 12 13 24 27 44 61 68 73 82 86 88 89 93
3 20 40 43 49 52 65 68 72 75 85 86 91 92
9 12 18 22 23 40 51 54 61 69 74 79 83 94
11 18 19 21 28 29 42 49 53 54 65 84 88 93
3 4 12 20 26 32 41 47 61 62 70 78 81 90
4 9 10 24 31 34 49 57 65 73 77 79 80 81
4 13 18 37 39 45 54 56 60 66 67 75 81 82
3 6 12 19 20 35 36 50 56 60 61 84 88 93
11 16 21 22 23 24 26 33 35 36 58 70 73 75
1 3 7 11 14 20 21 27 34 46 51 57 66 71
5 11 12 21 34 38 39 45 48 57 61 76 85 91
1 5 10 19 25 27 31 32 62 75 76 83 84 94
9 15 16 17 19 38 41 58 66 68 79 84 86 90
7 10 26 28 31 38 40 42 44 46 56 60 70 89
29 34 35 36 41 44 53 57 63 69 74 75 89 90
10 16 31 39 41 45 51 52 58 64 72 88 90 93
4 7 13 19 33 46 64 69 74 81 82 84 85 91
10 11 21 30 31 37 47 55 67 68 69 74 78 86
19 26 37 43 44 48 51 67 70 77 80 84 89 92
6 24 28 32 42 48 50 52 62 66 69 72 73 74
2 6 18 25 26 34 50 54 57 64 68 70 86 87
6 8 11 13 21 25 40 41 50 59 77 80 82 90
2 4 11 15 17 21 44 52 72 81 83 87 89 94
3 10 13 15 17 18 20 22 23 31 48 54 63 82
5 15 17 32 33 34 37 40 57 62 67 76 88 93
7 22 23 29 32 39 45 46 53 62 68 77 80 86
5 9 13 14 26 29 52 53 70 71 72 76 79 82
4 5 8 28 35 36 42 51 59 63 68 76 81 86
2 3 5 16 20 56 58 60 69 74 76 77 80 87
6 7 15 17 35 36 39 43 45 46 50 83 92 94
26 30 55 63 66 70 77 80 83 85 88 91 93 94
14 33 41 48 49 56 60 65 68 71 83 86 90 94
2 7 8 9 46 47 48 59 75 78 79 87 88 93
7 12 16 25 37 46 49 52 58 61 63 65 67 72"""
BLOCKS = """2 13 17 19 30 31 35
1 4 15 23 24 31 36
8 9 13 27 28 29 46
11 13 14 22 24 40 44
3 7 19 23 29 40 45
14 19 20 23 35 39 46
1 16 27 28 35 38 44
1 8 10 25 33 39 40
3 8 20 22 24 30 34
2 12 24 25 27 28 37
5 6 16 19 24 32 33
5 18 34 35 37 40 41
7 17 18 24 26 38 39
7 13 15 16 25 34 46
1 7 14 21 30 37 43
4 13 18 20 33 43 47
20 27 28 31 36 40 41
12 15 22 26 33 35 45
2 7 9 11 23 33 41
1 2 18 22 29 32 46
1 11 12 19 34 42 47
3 31 33 37 38 42 46
8 11 16 18 31 43 45
10 16 17 22 23 37 47
3 4 11 21 25 32 35
4 8 9 19 26 37 44
4 12 16 29 30 39 41
3 11 17 27 28 39 47
10 15 18 19 21 27 28
1 3 6 10 13 26 41
5 10 11 26 30 36 46
1 5 9 17 20 25 45
8 14 15 17 32 41 42
6 9 21 22 31 34 39
23 26 27 28 32 34 43
9 15 30 32 38 40 47
4 6 12 17 40 43 46
9 10 24 29 35 42 43
17 21 29 33 34 36 44
19 22 25 36 38 41 43
2 16 20 21 26 40 42
7 10 12 20 31 32 44
2 4 10 14 34 38 45
3 9 12 14 16 18 36
5 14 25 26 29 31 47
6 18 23 25 30 42 44
5 8 12 13 21 23 38
4 5 7 22 27 28 42
2 3 5 15 39 43 44
6 14 27 28 30 33 45
21 24 41 44 45 46 47
13 32 36 37 39 42 45
2 6 7 8 35 36 47
6 11 15 20 29 37 38"""
SIDE = [1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,18,19,22,24,25,26,28,29,30,
        32,34,35,36,37,39,40,41,43,44,47,48,49,52,56,64,66,68,69,77,83,85,88]


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def rows(text):
    return [tuple(map(int, line.split())) for line in text.splitlines()]


def coverage(table, v, k):
    require(len(table) == 54, "wrong block count")
    found = set()
    pairs = Counter()
    for row in table:
        require(len(row) == k and len(set(row)) == k, "invalid block")
        require(1 <= min(row) and max(row) <= v, "invalid label")
        key = tuple(sorted(row))
        require(key not in found, "repeated block")
        found.add(key)
        pairs.update(combinations(key, 2))
    require(len(pairs) == comb(v, 2), "uncovered pair")
    return pairs


def odd_determinant(matrix):
    # Exact Gaussian elimination modulo two, encoding each row as bits.
    n = len(matrix)
    require(all(len(row) == n for row in matrix), "non-square minor")
    bits = [sum(b << i for i, b in enumerate(row)) for row in matrix]
    for j in range(n):
        pivot = next((i for i in range(j, n) if (bits[i] >> j) & 1), None)
        if pivot is None:
            return False
        bits[j], bits[pivot] = bits[pivot], bits[j]
        for i in range(j+1, n):
            if (bits[i] >> j) & 1:
                bits[i] ^= bits[j]
    return True


def verify():
    blocks, seed = rows(BLOCKS), rows(SEED)
    counts = coverage(blocks, 47, 7)
    require(Counter(counts.values()) == {1:1035, 2:45, 9:1}, "pair profile")
    require(counts[(27,28)] == 9, "distinguished pair")
    degrees = Counter(v for row in blocks for v in row)
    require(Counter(degrees.values()) == {8:45, 9:2}, "degrees")
    lower = (47*((46+5)//6)+6)//7
    require(lower == len(blocks), "lower bound not attained")
    print("C(47,7,2) = 54. Exactly 1081 covered pairs.")
    losses = [sum(counts[q] == 1 for q in combinations(sorted(row),2)) for row in blocks]
    require(Counter(losses) == {15:4, 19:25, 20:25}, "deletion controls")
    bad = blocks.copy()
    bad[0] = (1,) + blocks[0][1:]
    try:
        coverage(bad, 47, 7)
    except ValueError as exc:
        require(str(exc) == "uncovered pair", "unexpected rejection")
    else:
        raise ValueError("undetected corruption")
    print("Each single deletion loses 15, 19 or 20 pairs. A changed label was detected.")

    coverage(seed, 94, 14)
    side = set(SIDE)
    require(len(side)==47 and side <= set(range(1,95)), "invalid half")
    for half in [side, set(range(1,95))-side]:
        mapping = {p:i+1 for i,p in enumerate(sorted(half))}
        out = [tuple(sorted(mapping[p] for p in r if p in half)) for r in seed]
        coverage(out, 47, 7)
        if half == side:
            require(out == blocks, "relabelled table differs")
    signatures = {}
    for i in range(1,95):
        col = tuple(int(i in r) for r in seed)
        signatures.setdefault(col, []).append(i)
    groups = list(signatures.values())
    require(Counter(map(len,groups)) == {1:10,2:42}, "class sizes")
    reps = [g[0] for g in groups]
    cols = [c for c,g in signatures.items() if g[0] != 75]
    minor = [list(row) for i,row in enumerate(zip(*cols),1) if i not in (46,49,54)]
    require(len(minor)==51 and odd_determinant(minor), "minor is singular mod 2")
    diff = [2*len(side.intersection(g))-len(g) for g in groups]
    require(all(sum(x*y for x,y in zip(row,diff))==0 for row in zip(*signatures)),
            "kernel witness")
    require(any(diff), "halves give the same counts")
    require(75 in reps and groups[reps.index(75)]==[75], "singleton")
    # A singleton fixes the position on the affine line, leaving two count
    # vectors, interchanged by complementation. Count sides with 75 absent.
    require(75 not in side, "wrong orientation")
    ways = 1
    for g in groups:
        ways *= comb(len(g),len(side.intersection(g)))
    require(ways == 2**40, "bipartition count")
    print("Rank 51 over the rationals. Unordered splits of the labelled seed:", ways)


if __name__ == "__main__":
    verify()
