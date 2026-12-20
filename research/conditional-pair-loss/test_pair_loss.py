"""Check conditional pair counts against direct ranks on small stabilizer codes."""

import unittest
from collections import Counter
from itertools import combinations
from math import comb

import numpy as np

from pair_loss import pair_loss_histogram

# Same qubit ordering as research/test_erasure.py in the QEC Challenge.
STEANE = np.array([[1, 1, 1, 1, 0, 0, 0], [1, 1, 0, 0, 1, 1, 0], [1, 0, 1, 0, 1, 0, 1]], dtype=np.int8)
FIVE_X = np.array([[1, 0, 0, 1, 0], [0, 1, 0, 0, 1], [1, 0, 1, 0, 0], [0, 1, 0, 1, 0]], dtype=np.int8)
FIVE_Z = np.array([[0, 1, 1, 0, 0], [0, 0, 1, 1, 0], [0, 0, 0, 1, 1], [1, 0, 0, 0, 1]], dtype=np.int8)


def _stabilizer(kind, a, b):
    if kind == "CSS":
        return np.vstack((a, np.zeros_like(b))), np.vstack((np.zeros_like(a), b))
    return a, b


def _restricted_rank(x, z, sites):
    """Compute the binary rank by counting the distinct projected row sums."""
    rows = np.hstack((x[:, sites], z[:, sites]))
    span = {0}
    for row in rows:
        word = sum(int(bit) << i for i, bit in enumerate(row))
        span |= {word ^ v for v in span}
    return len(span).bit_length() - 1


def _direct_loss(x, z, erased):
    """Subtract the dimension of supported stabilizers from that of supported commuting Paulis."""
    all_sites = list(range(x.shape[1]))
    other = sorted(set(all_sites) - set(erased))
    commuting = 2 * len(erased) - _restricted_rank(x, z, list(erased))
    supported = _restricted_rank(x, z, all_sites) - _restricted_rank(x, z, other)
    return commuting - supported


def _direct_histogram(kind, a, b, erased):
    x, z = _stabilizer(kind, a, b)
    survivors = sorted(set(range(a.shape[1])) - set(erased))
    return dict(Counter(_direct_loss(x, z, tuple(erased) + pair) for pair in combinations(survivors, 2)))


class TestPairLoss(unittest.TestCase):
    def check_case(self, kind, a, b, erased):
        expected = _direct_histogram(kind, a, b, erased)
        actual = pair_loss_histogram(kind, a, b, erased)
        self.assertEqual(actual, expected)
        self.assertEqual(sum(actual.values()), comb(a.shape[1] - len(erased), 2))
        self.assertTrue(all(count > 0 for count in actual.values()))

    def test_steane_fixed_erasure(self):
        x, z = _stabilizer("CSS", STEANE, STEANE)
        for i in range(1, 7):
            self.assertEqual(_direct_loss(x, z, [0, i]), 0)
        losses = {(i, j): _direct_loss(x, z, [0, i, j]) for i, j in combinations(range(1, 7), 2)}
        self.assertEqual({p: v for p, v in losses.items() if v}, {(1, 6): 2, (2, 5): 2, (3, 4): 2})
        self.assertEqual(pair_loss_histogram("CSS", STEANE, STEANE), {0: 21})
        self.assertEqual(pair_loss_histogram("CSS", STEANE, STEANE, [0]), {0: 12, 2: 3})

    def test_steane_catalogue_order(self):
        # QEC Challenge codes/7-1-3.json uses a different ordering from its test fixture.
        # https://github.com/unitaryfoundation/qldpc-challenge/blob/23c0df27049ab73183bd8b6ae10dc68608561fa0/codes/7-1-3.json
        h = np.array([[int(k >> i) & 1 for k in range(1, 8)] for i in (2, 1, 0)], dtype=np.int8)
        x, z = _stabilizer("CSS", h, h)
        losses = {(i, j): _direct_loss(x, z, [0, i, j]) for i, j in combinations(range(1, 7), 2)}
        self.assertEqual({p: v for p, v in losses.items() if v}, {(1, 2): 2, (3, 4): 2, (5, 6): 2})
        self.assertEqual(pair_loss_histogram("CSS", h, h, [0]), {0: 12, 2: 3})

    def test_absolute_dimension_on_an_uncorrectable_background(self):
        self.assertEqual(pair_loss_histogram("stabilizer", FIVE_X, FIVE_Z, [0]), {2: 6})
        self.assertEqual(_direct_loss(FIVE_X, FIVE_Z, [0, 1, 2]), 2)
        # The last pair adds zero dimensions, but the absolute loss remains two.
        self.assertEqual(pair_loss_histogram("stabilizer", FIVE_X, FIVE_Z, [0, 1, 2]), {2: 1})

    def test_five_bins_and_redundant_checks(self):
        # Two fixed sites, two with a shared parity check, and two unprotected sites.
        hx = np.zeros((0, 6), dtype=np.int8)
        hz = np.array([[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 1, 0, 0]], dtype=np.int8)
        expected = {0: 1, 1: 4, 2: 5, 3: 4, 4: 1}
        self.assertEqual(pair_loss_histogram("CSS", hx, hz), expected)
        self.assertEqual(pair_loss_histogram("CSS", hx, np.vstack((hz, hz[0], hz[1] ^ hz[2]))), expected)
        self.assertEqual(pair_loss_histogram("CSS", hx, hx, [0]), {6: 10})
        self.assertEqual(pair_loss_histogram("CSS", hx, np.eye(6, dtype=np.int8)), {0: 15})

    def test_all_backgrounds(self):
        four = np.ones((1, 4), dtype=np.int8)
        for kind, a, b in (("CSS", STEANE, STEANE), ("CSS", four, four), ("stabilizer", FIVE_X, FIVE_Z)):
            sites = range(a.shape[1])
            for size in range(len(sites) + 1):
                for erased in combinations(sites, size):
                    with self.subTest(n=len(sites), erased=erased):
                        self.check_case(kind, a, b, erased)

    def test_empty_and_single_site(self):
        for n in (0, 1):
            empty = np.empty((0, n), dtype=bool)
            for kind in ("CSS", "stabilizer"):
                self.assertEqual(pair_loss_histogram(kind, empty, empty), {})

    def test_checks_spanning_multiple_machine_words(self):
        # Seventeen independent five-qubit blocks, with one erasure in each.
        # Only pairs from the same block erase a triple and expose a logical.
        blocks = np.eye(17, dtype=np.int8)
        x, z = np.kron(blocks, FIVE_X), np.kron(blocks, FIVE_Z)
        result = pair_loss_histogram("stabilizer", x, z, range(0, 85, 5))
        self.assertEqual(result, {0: comb(68, 2) - 17 * 6, 2: 17 * 6})

    def test_random_css_checks(self):
        rng = np.random.default_rng(20261221)
        for n in range(2, 10):
            for r in range(n + 1):
                # [I A] and [A.T I] have orthogonal rows across the two sectors.
                a = rng.integers(0, 2, (r, n - r), dtype=np.int8)
                hx = np.hstack((np.eye(r, dtype=np.int8), a))
                hz = np.hstack((a.T, np.eye(n - r, dtype=np.int8)))[: (n - r) // 2]
                erased = rng.choice(n, size=int(rng.integers(n - 1)), replace=False)
                with self.subTest(n=n, r=r, erased=erased):
                    self.check_case("CSS", hx, hz, erased)

    def test_random_commuting_checks(self):
        rng = np.random.default_rng(20261220)
        for n in range(2, 10):
            for r in range(n + 1):
                # Symmetric A makes [B | BA] commute, including when B is rank deficient.
                a = rng.integers(0, 2, (n, n), dtype=np.int8)
                a = np.triu(a) ^ np.triu(a, 1).T
                x = rng.integers(0, 2, (r, n), dtype=np.int8)
                z = (x @ a) % 2
                erased = rng.choice(n, size=int(rng.integers(n - 1)), replace=False)
                with self.subTest(n=n, r=r, erased=erased):
                    self.check_case("stabilizer", x, z, erased)

    def test_invalid_inputs(self):
        bad = np.array([[1, 0, 0]], dtype=np.int8)
        for args in (
            ("unknown", STEANE, STEANE),
            ("CSS", STEANE, STEANE[:, :-1]),
            ("stabilizer", FIVE_X, FIVE_Z[:-1]),
            ("CSS", STEANE, STEANE * 2),
            ("CSS", bad, bad),
            ("stabilizer", np.vstack((bad, 0 * bad)), np.vstack((0 * bad, bad))),
            ("CSS", STEANE, STEANE, [0, 0]),
            ("CSS", STEANE, STEANE, [-1]),
            ("CSS", STEANE, STEANE, [7]),
            ("CSS", STEANE, STEANE, [True]),
            ("CSS", STEANE, STEANE, [1.5]),
        ):
            with self.subTest(args=args), self.assertRaises(ValueError):
                pair_loss_histogram(*args)


if __name__ == "__main__":
    unittest.main()
