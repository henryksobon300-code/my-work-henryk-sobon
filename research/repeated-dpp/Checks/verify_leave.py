"""Rational checks of the matrix leave-out bound. Run python3 verify_leave.py."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from verify_pooled import CUT, M, MU, REF, ZERO, add, convolve, det, dot, law, low, moments, solve

if not __debug__:
    raise RuntimeError("Run without -O.")


def mul(c, A):
    return tuple(c*x for x in A)


def inverse(A):
    a, b, c = A
    assert a > 0 and det(A) > 0
    return mul(1/det(A), (c, -b, a))


def trprod(A, B):
    return dot((A[0], 2*A[1], A[2]), B)


def power16(A):
    assert not low(A, 0)
    for _ in range(4):
        a, b, c = A
        A = (a*a+b*b, b*(a+c), b*b+c*c)
    return A


def spectral_bounds(A):
    """(I+X/16)^16 <= exp(X) <= (I-X/16)^(-16) by spectral calculus."""
    I = (F(1), F(0), F(1))
    lower = power16(add(I, mul(F(1, 16), A)))
    upper = power16(inverse(add(I, mul(-F(1, 16), A))))
    return lower, upper


def test(t, q):
    a, b = F(2*t, t*t+1), F(t*t-1, t*t+1)
    rows = ((F(1), a, b), (F(1), -a, -b), (F(0), b, -a))
    p = law(rows, q)
    kap = F(M, q)
    lev = [x*x+y*y for x, y, _ in rows]
    rho = [kap*x*u+(1-kap)*v for x, u, v in zip(lev, MU, REF)]
    wt = [u/v/q for u, v in zip(MU, rho)]
    L = M*max(x*w for x, w in zip(lev, wt))
    H = {s: moments(rows, s, wt)[:3] for s in p}
    V = {s: inverse(A) for s, A in H.items()}
    J = tuple(sum(p[s]*V[s][i] for s in p) for i in range(3))
    assert not low(mul(-1, J), -M/kap)
    # Recover the inverse by DPP cofactor integration on the core.
    core = law(rows, 2)
    core_mean = tuple(sum(core[s]*inverse(moments(rows, s, wt)[:3])[i]
                          for s in core) for i in range(3))
    assert not low(add(core_mean, mul(-1, J)), 0)
    cf = ZERO
    for i, j in product(range(3), repeat=2):
        x, y = rows[i][:2]
        z, w = rows[j][:2]
        u = (y*y, -x*y, x*x)
        v = (w*w, -z*w, z*z)
        gram = add(mul(2*wt[i], (x*x, x*y, y*y)), mul(2*wt[j], (z*z, z*w, w*w)))
        term = mul(MU[i]*MU[j], add(mul(1/wt[j], u), mul(1/wt[i], v)))
        if i != j:
            assert term == mul(2*(x*w-y*z)**2*MU[i]*MU[j], inverse(gram))
        cf = add(cf, term)
    assert cf == (M/kap, 0, M/kap)
    assert not low(add(cf, mul(-1, core_mean)), 0)
    count = active = 0
    for r in (3, 4, 5):
        # At t0=1/2, enclose each trace without evaluating exponentials.
        # t0 need not be the analytically optimal tilt.
        k = r-2
        rest = {ZERO: F(1)}
        for _ in range(k):
            rest = convolve(rest, p)
        a0 = k*(1-CUT)
        bounds = {}
        trace = F(0)
        for u, prob in rest.items():
            T = moments(rows, u, wt)[:3]
            X = mul(F(1, 2), add((a0, 0, a0), mul(-1, T)))
            lo, hi = spectral_bounds(X)
            trace += prob*(hi[0]+hi[2])
            for s in p:
                bounds[s, u] = trprod(V[s], lo)
        x = k*CUT**2/(2*L)
        assert trace <= M*(1-x/256)**256
        for tup in combinations_with_replacement(p, r):
            pooled = tuple(map(sum, zip(*tup)))
            S = moments(rows, pooled, wt)[:3]
            fail = low(S, (r-1)*(1-CUT))
            for i in set(tup):
                count += 1
                others = list(tup)
                others.remove(i)
                u = add(pooled, mul(-1, i))
                rhs = sum(bounds[j, add(u, mul(-1, j))] for j in others)/(r-1)**2
                # Checking S >= I/rhs avoids a rounded eigenvalue.
                assert rhs > 0
                if fail:
                    active += 1
                    assert not low(S, 1/rhs)
    assert active > 0
    print(f"t={t} q={q} matrix_inverse_ok leave_tests={count} active={active}")
    return count, active


if __name__ == "__main__":
    totals = (0, 0)
    for u, q in product((10, 100), (2, 3)):
        totals = add(totals, test(u, q))
    print("verified: leave_tests=%d active=%d tilt=1/2 r=3,4,5" % totals)
