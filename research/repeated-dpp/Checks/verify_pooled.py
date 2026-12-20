"""Exact checks of pooled least-squares risk for repeated volume samples.

Run python3 verify_pooled.py. Python >=3.10, standard library, no data files.
All decisions and the averaged risks use integers and fractions. Displayed
decimal values alone are rounded. No Monte Carlo or eigenvalue rounding.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod

if not __debug__:
    raise RuntimeError("Run without -O: these checks require assertions.")

ZERO = (0, 0, 0)
MU = (F(1, 4), F(1, 4), F(1, 2))
REF = (F(1, 6), F(1, 3), F(1, 2))
M = 2
CUT = F(1, 2)


def add(a, b):
    return tuple(x + y for x, y in zip(a, b, strict=True))


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def det(A):
    a, b, c = A
    return a*c - b*b


def low(A, threshold):
    """Strict comparison lambda_min(A)<threshold by principal minors."""
    a, b, c = A
    a -= threshold
    c -= threshold
    return a < 0 or c < 0 or a*c < b*b


def trace_inv(A):
    assert A[0] > 0 and det(A) > 0
    return (A[0]+A[2])/det(A)


def solve(A, z):
    a, b, c = A
    u, v = z
    return ((c*u-b*v)/det(A), (a*v-b*u)/det(A))


def moments(rows, counts, weights):
    """Gram, score, and residual second moment with the supplied weights."""
    t = [n*w for n, w in zip(counts, weights, strict=True)]
    return tuple(sum(2*w*r[i]*r[j] for w, r in zip(t, rows, strict=True))
                 for i, j in ((0, 0), (0, 1), (1, 1), (0, 2), (1, 2), (2, 2)))


def law(rows, q):
    """Two independent constructions of the unordered block law."""
    # Direct determinant tilt of the ordered iid reference law.
    direct = defaultdict(F)
    weights = [p/v for p, v in zip(MU, REF)]
    for s in product(range(3), repeat=q):
        t = tuple(s.count(i) for i in range(3))
        gram = moments(rows, t, weights)[:3]
        mass = prod(REF[i] for i in s)*det(gram)/(q*(q-1))
        assert mass >= 0
        if mass:
            direct[t] += mass
    # DPP law on pairs by squared minors, then q-2 independent draws.
    decomp = defaultdict(F)
    for i, j in combinations(range(3), 2):
        x, y = rows[i][:2]
        z, w = rows[j][:2]
        mass = 4*(x*w-y*z)**2*MU[i]*MU[j]
        for extra in product(range(3), repeat=q-2):
            s = (i, j) + extra
            decomp[tuple(s.count(k) for k in range(3))] += (
                mass*prod(REF[k] for k in extra))
    assert direct == decomp and sum(direct.values()) == 1
    assert len(direct) == comb(q+2, 2)-3
    return dict(direct)


def convolve(p, q):
    result = defaultdict(F)
    for s, a in p.items():
        for t, b in q.items():
            result[add(s, t)] += a*b
    assert sum(result.values()) == 1
    return dict(result)


def tail_lower(k, L, q):
    """Rational lower bound for min(1, m exp(-q k D((1-CUT)p || p))).

    At the optimizing tilt a in (0,1) the exponential equals
    (1-p+p*a)^(q*k) / a^(k*(1-CUT)/L). Round the denominator
    exponent down to give a lower certificate, avoiding real powers.
    """
    p = 1/(q*L)
    x = (1-CUT)*p
    a = x*(1-p)/(p*(1-x))
    assert 0 < x < p < 1 and 0 < a < 1
    n = k*q
    return min(F(1), M*(1-p+p*a)**n/a**int(n*x))


def is_nonvacuous(k, L, q):
    """Determine whether the actual optimized expression is strictly below one.

    Raising to an integer power allows rounding of the exponent in
    opposite directions to certify the sign of the comparison.
    """
    p = 1/(q*L)
    x = (1-CUT)*p
    a = x*(1-p)/(p*(1-x))
    n = k*q
    base = M*(1-p+p*a)**n
    for power in (1, 4, 16, 64, 256, 1024):
        exponent = n*x*power
        if base**power < a**(-(-exponent//1)):
            return True
        if base**power >= a**int(exponent):
            return False
    raise AssertionError("comparison failed to separate")


def design(t, q):
    a, b = F(2*t, t*t+1), F(t*t-1, t*t+1)
    rows = ((F(1), a, b), (F(1), -a, -b), (F(0), b, -a))
    assert moments(rows, (1, 1, 1), MU) == (1, 0, 1, 0, 0, 1)
    p = law(rows, q)
    kappa = F(M, q)
    lev = [u*u+v*v for u, v, _ in rows]
    pi = [w*l for w, l in zip(MU, lev)]
    rho = [kappa*x+(1-kappa)*y for x, y in zip(pi, REF)]
    assert rho == [sum(w*s[i] for s, w in p.items())/q for i in range(3)]
    weights = [u/v for u, v in zip(MU, rho)]
    g = [x*y for x, y in zip(lev, weights)]
    B = max(g)
    L = kappa*B
    assert L <= 1 and sum(x/y for x, y in zip(pi, g)) == 1
    S = sum(x*y*y*2 for x, (_, _, y) in zip([g[i]*MU[i] for i in range(3)], rows))
    assert S <= B
    # Negatives: fitting with original reference weights gives a nonzero
    # population score and a nonzero asymptotic excess, even after pooling.
    wrong = moments(rows, rho, [x/y for x, y in zip(MU, REF)])
    beta = solve(wrong[:3], wrong[3:5])
    wrong_excess = dot(beta, beta)
    assert wrong[:3] != (1, 0, 1) and wrong_excess > 0

    def stats(s):
        return moments(rows, s, [w/sum(s) for w in weights])

    parts = {s: stats(s) for s in p}
    assert tuple(sum(p[s]*v[i] for s, v in parts.items()) for i in range(6)) == (
        1, 0, 1, 0, 0, 1)
    assert any((A[0]-A[2])*D[1] != (D[0]-D[2])*A[1]
               for A, D in combinations(parts.values(), 2))
    var = sum(p[s]*dot(v[3:5], v[3:5]) for s, v in parts.items())
    tr = sum(p[s]*trace_inv(v[:3]) for s, v in parts.items())
    assert var <= kappa*S <= L
    # DPP core cofactor bound before adding the remaining q-2 rows.
    core = law(rows, 2)
    core_trace = sum(w*trace_inv(moments(rows, s, [x/2 for x in weights])[:3])
                     for s, w in core.items())
    cofactor = F(0)
    for i, j in product(range(3), repeat=2):
        term = 2*pi[i]*pi[j]*(1/g[i]+1/g[j])
        if i != j:
            mask = tuple(int(k in (i, j)) for k in range(3))
            mat = moments(rows, mask, [x/2 for x in weights])[:3]
            assert term == core[mask]*trace_inv(mat)/2
        cofactor += term
    assert tr <= core_trace/kappa and core_trace < cofactor == M*M
    # A rational floor for lambda_min of each auxiliary Gram, then
    # the two-block AM-GM step, without assuming commutation.
    for A in parts.values():
        T = trace_inv(A[:3])
        assert not low(A[:3], 1/T)
        assert dot(A[3:5], solve(A[:3], A[3:5])) <= A[5]
        for D in parts.values():
            U = trace_inv(D[:3])
            assert not low(add(A[:3], D[:3]), 1/T + 1/U)
            assert 4 <= (1/T + 1/U)**2*T*U

    print(f"t={t} q={q} block_types={len(p)} B={B} Etr_inv={float(tr):.9f}"
          f" wrong_weight_limit_excess={float(wrong_excess):.9g}")
    print("r states  E_excess     P_bad          bad_excess")
    summaries = {0: ({ZERO: F(1)}, F(0))}
    all_states = laws = sharp = tested = 0
    for r in range(1, 25):
        dist = convolve(summaries[r-1][0], p)
        # Joint sample has no more than r(q-1) occurrences of any atom.
        assert len(dist) == comb(r*q+2, 2)-3*comb(r+1, 2)
        all_states += len(dist)
        laws += 1
        full = r in (2, 3, 4, 5, 8, 12, 16, 24)
        dvals = [d for d in (1, 2, 3) if r > d and r >= 3 and full]
        bad = {d: [F(0), F(0)] for d in dvals}
        score2 = excess = tail = accepted_loss = F(0)
        for s, prob in dist.items():
            vals = stats(s)
            A, z, c = vals[:3], vals[3:5], vals[5]
            fail = low(A, 1-CUT)
            if fail:
                tail += prob
            if not full:
                continue
            bfit = solve(A, z)
            e = dot(bfit, bfit)
            pop = sum(2*w*(h-x*bfit[0]-y*bfit[1])**2
                      for w, (x, y, h) in zip(MU, rows))
            assert pop == 1+e and dot(bfit, z) <= c
            assert e <= trace_inv(A)*dot(bfit, z)
            if not fail:
                accepted_loss += prob*e
                assert e*(1-CUT)**2 <= dot(z, z)
            excess += prob*e
            score2 += prob*dot(z, z)
            for d in dvals:
                cut = F(r-d, r)*(1-CUT)
                if low(A, cut):
                    bad[d][0] += prob
                    bad[d][1] += prob*e
                else:
                    assert e*cut**2 <= dot(z, z)
        summaries[r] = (dist, tail)
        assert 0 < tail < 1 and tail <= tail_lower(r, L, q)
        sharp += int(is_nonvacuous(r, L, q))
        if not full:
            continue
        tested += len(dist)
        assert score2 == var/r and accepted_loss <= score2/(1-CUT)**2
        assert 0 < excess <= F(r, r-1)*tr <= F(r, r-1)*M*M/kappa
        line = f"{r:2} {len(dist):5}  {float(excess):.8g}"
        for d in dvals:
            if d == 1:
                # Trace-exponential bound. tail_lower(...), defined above,
                # is a rational lower certificate for the exponential prefactor.
                pbad, ebad = bad[d]
                cut = F(r-1, r)*(1-CUT)
                assert 0 < pbad < 1 and 0 < ebad <= excess
                certified = F(r, r-1)*(M/kappa)*tail_lower(r-2, L, q)
                assert ebad <= certified
                assert excess-ebad <= score2/cut**2
                assert excess <= L/r/cut**2+certified
                line += f"   {float(pbad):.7g}   {float(ebad):.7g}"
                continue
            # Two additional, weaker controls use literal containment of
            # the bad event under removal of d=2 or 3 whole blocks.
            rest, prest = summaries[r-d]
            pbad, ebad = bad[d]
            assert 0 < pbad <= prest < 1 and 0 < ebad <= excess
            # Every pooled outcome is a row-count sum of independent
            # reserved and remaining blocks. Test set inclusion exactly.
            reserve = summaries[d][0]
            assert convolve(rest, reserve) == dist
            cut = F(r-d, r)*(1-CUT)
            exposed = {s for s in rest if not low(stats(s)[:3], 1-CUT)}
            bad_keys = {s for s in dist if low(stats(s)[:3], cut)}
            assert not any(add(u, v) in bad_keys for u in exposed for v in reserve)
            good = score2/cut**2
            assert excess-ebad <= good
            if d == 3:
                # Original score plus two inverse reserves.
                aux = F(r*r, 4)*var*tr*tr
                coarse = F(r*r, 4)*L*(M*M/kappa)**2
            else:
                # Schur/projection energy and one inverse reserve.
                aux = r*tr
                coarse = r*M*M/kappa
            assert ebad <= aux*prest <= coarse*tail_lower(r-d, L, q)
            assert excess <= good+aux*prest <= L/r/cut**2+coarse*tail_lower(r-d, L, q)
        print(line)
    # Negative: pooling r copies of the same bad block gives no decay.
    assert all(stats(mul) == parts[s] for s in p for mul in [tuple(24*x for x in s)])
    worst = parts[(q-1, 1, 0)]
    u = solve(worst[:3], worst[3:5])
    assert dot(u, u) == b*b/(a*a)
    # Averaged inverse-square moment is not uniformly bounded as a -> 0.
    inv2_atom = core[(1, 1, 0)]*(1+a*a)**2/(4*a**4)
    assert inv2_atom >= 1/(4*a*a)
    print(f"single_DPP_inverse_square_lower={float(inv2_atom):.8g}"
          f" one_bad_fit_excess={float(dot(u, u)):.8g}")
    return laws, all_states, tested, sharp


def sign_control():
    """m=4: normalized coefficient is half the mean sign at each axis."""
    for r in range(1, 25):
        err = sum(F(comb(r, k), 2**r)*F(2*k-r, 2*r)**2 for k in range(r+1))
        assert 1 + 4*err == 1 + F(1, r)
    print("signed_axis_m=4 r=1..24 exact_risk=1+1/r")


def main():
    counts = (0, 0, 0, 0)
    for t in (10, 100):
        for q in (2, 3):
            counts = add(counts, design(t, q))
    sign_control()
    print("verified: laws=%d pooled_histograms=%d risk_histograms=%d"
          " nonvacuous_tail_certificates=%d" % counts)


if __name__ == "__main__":
    main()
