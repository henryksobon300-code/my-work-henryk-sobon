#!/usr/bin/env python3
"""Exact finite checks for the second-order projection DPP risk envelope.

Run with Python 3.9+ and the standard library. Each row is (p,v,q), meaning
u = v/sqrt(s), z = q sqrt(s), s = v.v. Thus P, uz and z^2 are rational.
One route enumerates every unordered projection DPP block from determinants.
A second route uses just population sums over individual atoms. All tensor
indices are ordered. No floating-point tolerances or random draws are used.
"""
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import lcm, prod


def norm2(v):
    return sum(a*a for a in v)


def axes_cube(m, beta):
    """Uniform signed axes with mass beta, uniform cube otherwise. z=1 on axes."""
    for j, sign in product(range(m), (-1, 1)):
        yield beta/(2*m), tuple(sign*int(i == j) for i in range(m)), Q(1)
    if beta < 1:
        for v in product((-1, 1), repeat=m):
            yield (1-beta)/2**m, v, Q(0)


def asymmetric():
    """Unequally weighted oriented orthogonal bases, with a projected response."""
    bases = [
        (Q(1, 2), [(1, 0, 0), (0, 1, 0), (0, 0, 1)]),
        (Q(1, 3), [(6, -2, -3), (-2, 3, -6), (-3, -6, -2)]),
        (Q(1, 6), [(3, 4, 0), (-4, 3, 0), (0, 0, 5)])]
    signal = [2, -1, 4, -2, 0, 1, 1, 1, -3]
    raw = [(w/3, v, Q(signal[3*j+k])) for j, (w, rows) in enumerate(bases)
           for k, v in enumerate(rows)]
    fit = [3*sum(p*q*v[i] for p, v, q in raw) for i in range(3)]
    for p, v, q in raw:
        yield p, v, q - sum(a*b for a, b in zip(fit, v))/norm2(v)


def enumerate_blocks(m, atoms, direct_pairs=False):
    """Accumulate integer numerators, using a common scale for each moment."""
    R = range(m)
    ij = list(product(R, repeat=2))
    ijk = list(product(R, repeat=3))
    # For unordered blocks the mass is det(v_1,...,v_m)^2 prod_i(m p_i/s_i).
    # Repeated atoms have determinant zero, so combinations suffice.
    h = lcm(*(norm2(v) for p, v, q in atoms))        # scale of D
    g = lcm(*(q.denominator for p, v, q in atoms))  # scale of sqrt(m)b
    w = lcm(*((m*p/norm2(v)).denominator for p, v, q in atoms))
    rows = []
    for p, v, q in atoms:
        s = norm2(v)
        weight, score = w*m*p/s, g*q
        assert weight.denominator == score.denominator == 1
        rows.append((v, int(weight), {(i,j): (h//s)*v[i]*v[j] for i,j in ij},
                     [int(score)*x for x in v]))
    perms = [(a, (-1)**sum(a[i] > a[j] for i,j in combinations(R, 2)))
             for a in permutations(R)]
    mass = count = a1_num = 0
    mean_d, dd, bb = [dict.fromkeys(ij, 0) for _ in range(3)]
    mean_b = [0]*m
    db = dict.fromkeys(ijk, 0)
    saved = []
    for block in combinations(rows, m):
        det = sum(sign*prod(block[i][0][a[i]] for i in R) for a, sign in perms)
        if not det:
            continue
        t = det**2 * prod(row[1] for row in block)
        d = {(i,j): sum(row[2][i,j] for row in block) - h*(i == j) for i,j in ij}
        b = [sum(row[3][k] for row in block) for k in R]
        mass += t
        count += 1
        a1_num += t*sum(b[i]*d[i,j]*b[j] for i,j in ij)
        for i in R:
            mean_b[i] += t*b[i]
        for i,j in ij:
            mean_d[i,j] += t*d[i,j]
            dd[i,j] += t*sum(d[i,k]*d[k,j] for k in R)
            bb[i,j] += t*b[i]*b[j]
        for i,j,k in ijk:
            db[i,j,k] += t*d[i,j]*b[k]
        if direct_pairs:
            saved.append((t, d, b))
    assert mass == w**m and not any(mean_b) and not any(mean_d.values())
    a0 = Q(sum(bb[i,i] for i in R), mass*m*g*g)
    a1 = Q(a1_num, mass*m*g*g*h)
    denom = mass**2*m*g*g*h*h
    terms = (Q(sum(bb[i,j]*dd[i,j] for i,j in ij), denom),
             Q(sum(sum(db[i,j,j] for j in R)**2 for i in R), denom),
             Q(sum(db[i,j,k]*db[k,j,i] for i,j,k in ijk), denom))
    if direct_pairs:
        # Independent check of the three pairings by explicit block pairs.
        def mul(a, x):
            return [sum(a[i,j]*x[j] for j in R) for i in R]

        def dot(x, y):
            return sum(a*b for a, b in zip(x, y))

        nums = [0, 0, 0]
        for (t, d, b), (tp, dp, bp) in product(saved, repeat=2):
            nums[0] += t*tp*norm2(mul(dp, b))
            nums[1] += t*tp*dot(mul(d, b), mul(dp, bp))
            nums[2] += t*tp*dot(mul(dp, b), mul(d, bp))
        assert terms == tuple(Q(x, denom) for x in nums)
    mixed = {a: Q(db[a], mass*h*g) for a in ijk}  # sqrt(m) E[D tensor b]
    return count, a0, a1, terms, mixed


def population(m, atoms):
    """Compute J=M/sqrt(m) and K=N/sqrt(m) to keep entries rational."""
    R = range(m)
    ij = list(product(R, repeat=2))
    ijk = list(product(R, repeat=3))
    assert sum(p for p,v,q in atoms) == 1 and all(p > 0 for p,v,q in atoms)
    assert all(sum(p*q*v[i] for p,v,q in atoms) == 0 for i in R)
    assert all(m*sum(p*v[i]*v[j]/norm2(v) for p,v,q in atoms) == (i == j)
               for i,j in ij)
    loss = sum(p*q*q*norm2(v) for p,v,q in atoms)
    J = {a: sum(p*q*prod(v[i] for i in a)/norm2(v) for p,v,q in atoms) for a in ijk}
    T = {a: m*sum(p*prod(v[i] for i in a)/norm2(v)**2 for p,v,q in atoms)
         for a in product(R, repeat=4)}
    C = {(i,j): sum(T[a+(i,)]*T[a+(j,)] for a in ijk) for i,j in ij}
    FJ = {(i,j,k): sum(T[i,j,a,b]*J[a,b,k] for a,b in ij) for i,j,k in ijk}
    K = {a: J[a]-FJ[a] for a in ijk}
    delta = m*norm2(J.values())
    fm = m*sum(J[a]*FJ[a] for a in ijk)
    cm = m*sum(J[i,j,k]*C[i,b]*J[b,j,k] for i,j,k in ijk for b in R)
    tstar = m*sum(sum(T[a+(i,)]*J[a] for a in ijk)**2 for i in R)
    perm = m*sum(K[i,j,k]*K[k,j,i] for i,j,k in ijk)
    assert 0 <= tstar <= fm <= delta and 0 <= cm <= delta
    assert abs(perm) <= m*norm2(K.values()) <= delta-fm
    tau_bar = kappa_bar = gap = Q()
    peak = Q(m+8, 3*(m+2))
    bound = Q(4*(m-1), 3*(m+2))
    for p,v,q in atoms:
        s = norm2(v)
        tv = {a: sum(T[a+(j,)]*v[j] for j in R) for a in ijk}
        tau = sum(tv[a]*prod(v[j] for j in a) for a in ijk)/s**2
        kappa = norm2(tv.values())/s
        slack = kappa - tau**2 - 3*(1-tau)**2/(m-1)
        assert slack >= 0
        deficit = 3*slack + Q(3*(m+2), m-1)*(tau-peak)**2
        assert 1+2*tau-3*kappa == bound-deficit
        tau_bar += p*q*q*s*tau
        kappa_bar += p*q*q*s*kappa
        gap += p*q*q*s*deficit
    a1 = loss-tau_bar-2*delta+2*fm
    terms = (loss-kappa_bar-delta+cm, tstar, perm)
    second = 3*sum(terms)-2*a1
    base = loss+2*tau_bar-3*kappa_bar
    assert base == bound*loss-gap
    assert second <= base+7*delta-4*fm <= bound*loss+10*delta
    return (loss-delta, a1, terms, {a: m*K[a] for a in ijk}), (
        loss, delta, gap, fm, m*norm2(K.values()))


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    print("m case atoms blocks L_z Delta a0 a1 a2 (3a2-2a1)/L_z")
    total = entries = cases = 0
    for m in (2, 3, 4):
        opt = Q(m+6, 3*(m+2))
        for name, beta in (("sharp", opt), ("below", opt/2), ("above", (1+opt)/2),
                           ("axes", Q(1)), ("asym", None)):
            if beta is None and m != 3:
                continue
            atoms = list(axes_cube(m, beta) if beta is not None else asymmetric())
            count, a0, a1, terms, mixed = enumerate_blocks(m, atoms, beta is None)
            target, (loss, delta, gap, fm, n2) = population(m, atoms)
            assert (a0, a1, terms, mixed) == target
            a2 = sum(terms)
            ratio = (3*a2-2*a1)/loss
            print(m, name, len(atoms), count, loss, delta, a0, a1, a2, ratio)
            if beta is not None:
                assert loss == beta and delta == 0 and terms[1:] == (0, 0)
                assert ratio == Q(4*(m-1), 3*(m+2))-Q(3*(m+2)*(m-1), m*m)*(beta-opt)**2
                assert (gap == 0) == (name == "sharp")
                if name == "axes":
                    assert a1 == a2 == 0
            else:
                # Negative controls: omitting the F correction or the second
                # pairing, or replacing the transposition by identity, must fail.
                assert delta > 0 and fm > 0 and terms[1] > 0 and terms[2] != n2
                assert a1 != target[1]-2*fm
                assert a2 != target[2][0]+target[2][2]
                assert a2 != target[2][0]+target[2][1]+n2
                print("  asymmetric ordered block pairs =", count**2)
                print("  a2 summands =", *terms)
                print("  <M,F12 M> =", fm, "  ||N||^2 =", n2)
            total += count
            cases += 1
            entries += m**3
    print("PASS:", cases, "laws,", total, "positive blocks,", entries, "mixed entries.")
    print("Finite exact checks only. No inverse-tail or remainder estimate is tested.")


if __name__ == "__main__":
    main()
