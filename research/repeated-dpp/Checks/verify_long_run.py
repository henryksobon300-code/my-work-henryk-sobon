"""A non-vacuous repeated projection risk bound. Run python3 verify_long_run.py."""
from math import comb
from fractions import Fraction as F
from verify_pooled import MU, M, CUT, ZERO, convolve, law, dot, low, moments, solve

if not __debug__:
    raise RuntimeError("Run without -O.")


def balanced_sum(xs):
    while len(xs) > 1:
        xs = [a+b for a, b in zip(xs[::2], xs[1::2])] + (xs[-1:] if len(xs)%2 else [])
    return xs[0] if xs else F(0)


def closed(p, r):
    """Each projection pair misses just one row. Enumerate all multinomial counts."""
    x, y, z = (p[t] for t in ((0, 1, 1), (1, 0, 1), (1, 1, 0)))
    assert x == y
    for k in range(r+1):
        base = comb(r, k)*x**(r-k)*z**k
        for i in range(r-k+1):
            j = r-i-k
            yield (r-i, r-j, r-k), comb(r-k, i)*base


def main():
    r = 144
    a, b = F(20, 101), F(99, 101)
    rows = ((F(1), a, b), (F(1), -a, -b), (F(0), b, -a))
    weights = [1/(x*x+y*y)/(2*r) for x, y, _ in rows]
    p = law(rows, 2)
    check = {ZERO: F(1)}
    for _ in range(4):
        check = convolve(check, p)
    assert dict(closed(p, 4)) == check
    terms, prob, bad = [], F(0), {1: []}
    for s, mass in closed(p, r):
        v = moments(rows, s, weights)
        coeff = solve(v[:3], v[3:5])
        error = dot(coeff, coeff)
        assert 1+error == sum(2*w*(h-x*coeff[0]-y*coeff[1])**2
                              for w, (x, y, h) in zip(MU, rows))
        terms.append(mass*error)
        prob += mass
        for d in bad:
            if low(v[:3], (1-CUT)*F(r-d, r)):
                bad[d].append(mass*error)
    assert prob == 1 and len(terms) == comb(r+2, 2)
    risk = 1 + balanced_sum(terms)
    assert 1 < risk < F(101, 100)
    print(f"q=2 r={r} histograms={len(terms)} risk={float(risk):.12f}")
    for d in bad:
        # At q=2 and delta=1/2 the optimized binomial bound is rational.
        kl = F(2,3)**(2*(r-2))*3**((r-2)//2)
        assert (r-2)%2 == 0
        # exp(-x) <= (1+x/N)^(-N) by log(1+t) <= t.
        x = (r-2)*CUT**2/2
        upper = 1/(1+x/4096)**4096
        lower = (1-x/4096)**4096
        aux = F(r*M*M, r-1)
        ebad = balanced_sum(bad[d])
        good = F(1, r)/(F(r-d, r)*(1-CUT))**2
        assert 0 < ebad <= aux*kl <= aux*lower and risk-1-ebad <= good
        assert risk <= 1+good+aux*lower <= 1+good+aux*upper < F(1029, 1000)
        print(f"threshold_offset={d} bad_histograms={len(bad[d])} bad_excess={float(ebad):.9g}"
              f" upper_bound_rounded={float(1+good+aux*upper):.12f}")


if __name__ == "__main__":
    main()
