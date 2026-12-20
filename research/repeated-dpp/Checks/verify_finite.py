#!/usr/bin/env python3
"""Finite-r pooled excess risk for the signed axes/square mixture in R^2.

Run with Python 3.9+ and the standard library. The response is 1/sqrt(beta)
on axes, zero elsewhere, so E z^2=1. Direct enumeration retains the signs
and inverts each pooled Gram matrix. The separate walk calculation integrates
out signs and pure-axis counts. Large-r results have rational enclosures.
"""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations
from math import comb

PREC = 10**24
BETAS = tuple(Q(a,b) for a,b in [(1,3), (1,2), (5,9), (3,5), (13,20),
                                 (2,3), (7,10), (3,4), (1,1)])


def signed_blocks(beta, limit):
    """Exact risks for 1..limit by convolution of all signed DPP bases."""
    p, q = beta.numerator, beta.denominator
    # Actual direction v/||v|| has probability w/(4q).
    atoms = [(i, j, p if i*j == 0 else q-p) for i in (-1,0,1)
             for j in (-1,0,1) if (i or j)]
    blocks = []
    for (i,j,w), (k,l,t) in combinations(atoms, 2):
        a, b = i*i+j*j, k*k+l*l
        # 4 det(u,v)^2 times the two probabilities, in units 1/(8q^2).
        weight, rem = divmod(2*w*t*(i*l-j*k)**2, a*b)
        assert rem == 0
        if not weight:
            continue
        # State = entries of 2 sum P and coordinates of sum u 1_axes.
        state = (2*i*i//a + 2*k*k//b, 2*i*j//a + 2*k*l//b,
                 2*j*j//a + 2*l*l//b, i*(a == 1) + k*(b == 1),
                 j*(a == 1) + l*(b == 1))
        blocks.append((state, weight))
    assert sum(t for s,t in blocks) == 8*q*q
    law = {(0,0,0,0,0): 1}
    for r in range(1, limit+1):
        new = defaultdict(int)
        for state, count in law.items():
            for base, weight in blocks:
                new[tuple(a+b for a,b in zip(state,base))] += count*weight
        law = new
        assert sum(law.values()) == (8*q*q)**r
        value = Q()
        for (xx,xy,yy,x,y), mass in law.items():
            det = xx*yy-xy*xy
            assert det > 0
            value += Q(2*mass*((yy*x-xy*y)**2+(xx*y-xy*x)**2), det**2)
        yield value/(beta*(8*q*q)**r)


def walks(r, exact=False):
    """Return H_c,J_c such that the conditional mean is (H_c + E[k|c] J_c)/beta.

    A mixed basis contributes one signed axis and one signed diagonal. Given
    the count c of mixed bases, the orientation differences a,b are independent
    simple walks of length c. The pooled matrix is rI + [[a,b],[b,-a]]/2.
    Averaging the independent row signs in the score gives conditional risk

       ((2k+c)(r^2 + (a^2+b^2)/4) - r a^2)
       / (2 beta (r^2 - (a^2+b^2)/4)^2).

    k=number of pure-axis bases. Floor each walk summand before averaging for
    the large-r calculation. The error of each H_c,J_c is in [0,1/PREC].
    """
    moments = []
    for c in range(r+1):
        squares = [((c-2*i)**2, comb(c,i)*(1 if 2*i == c else 2))
                   for i in range(c//2+1)]
        assert sum(w for x,w in squares) == 2**c
        h = j = 0
        for aa, ma in squares:
            for bb, mb in squares:
                plus = 4*r*r + aa + bb
                den = (4*r*r-aa-bb)**2
                u, v = 2*(c*plus-4*r*aa), 4*plus
                weight = ma*mb
                if exact:
                    h += weight*Q(u, den)
                    j += weight*Q(v, den)
                else:
                    h += weight*((PREC*u)//den)
                    j += weight*((PREC*v)//den)
        scale = 4**c*(1 if exact else PREC)
        moments.append((Q(h, scale), Q(j, scale)))
    return moments


def correction(moments, beta, exact=False, derivative=False):
    """Enclose r^2(R_r-1/r) or its beta derivative by exact rational bounds."""
    r = len(moments)-1
    x, d = 2*beta*(1-beta), beta**2+(1-beta)**2
    assert 0 < beta <= 1 and (not derivative or beta < 1)
    center = mass = lower = upper = Q()
    for c, (h,j) in enumerate(moments):
        prob = comb(r,c)*x**c*d**(r-c)
        mass += prob
        k = (r-c)*beta**2/d
        u, v = prob/beta, prob*k/beta
        if derivative:
            # u'/u, then k'. The distribution of the two walks is beta-free.
            slope = c*(2-4*beta)/x + (r-c)*(4*beta-2)/d - 1/beta
            dk = (r-c)*2*beta*(1-beta)/d**2
            u, v = u*slope, v*slope+u*dk
        center += u*h+v*j
        if not exact:
            lower += min(u,0)+min(v,0)
            upper += max(u,0)+max(v,0)
    assert mass == 1
    offset = 0 if derivative else r
    return tuple((center+err/PREC)*r*r-offset for err in (lower,upper))


def rounded(interval, digits=10):
    """Report a decimal only when both rational endpoints round identically."""
    lo, hi = interval
    assert 0 <= hi-lo < Q(1, 10**14)
    n = round(lo*10**digits)
    assert n == round(hi*10**digits)
    a, b = divmod(abs(n), 10**digits)
    return ("-" if n < 0 else "") + f"{a}.{b:0{digits}d}"


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    exact = [walks(r, True) for r in range(1,5)]
    for beta in BETAS:
        for r, risk in enumerate(signed_blocks(beta, 4), 1):
            scaled = r*r*risk-r
            assert correction(exact[r-1], beta, True) == (scaled, scaled)
            if r == 2:
                assert risk == (240+407*beta-430*beta**2+77*beta**3)/588
    star = Q(2,3)
    assert correction(exact[1], star, True, True) == (-Q(191,441),)*2
    assert correction(exact[1], Q(3,5), True) == (Q(2168,6125),)*2
    assert correction(exact[1], star, True) == (Q(1324,3969),)*2
    print("PASS: signed block enumeration vs walk law, r=1..4,", len(BETAS), "weights.")
    print("R_2(beta) = (240 + 407 beta - 430 beta^2 + 77 beta^3)/588")
    print("Maximizer on (0,1] at r=2: (430 - sqrt(90883))/231.")
    print("r^2 (R_r - 1/r) by beta. Last column: beta derivative at 2/3.")
    print("r", *(str(b).rjust(13) for b in BETAS), "     derivative", sep="  ")
    for r in (2,4,8,16,32,64,128):
        moments = walks(r)
        values = [correction(moments, b) for b in BETAS]
        if r <= 4:
            for b, (lo,hi) in zip(BETAS, values):
                assert lo <= correction(exact[r-1], b, True)[0] <= hi
        assert values[-1][0] <= 0 <= values[-1][1]
        slope = correction(moments, star, derivative=True)
        assert slope[1] < 0
        print(str(r).rjust(3), *(rounded(z).rjust(13) for z in values), rounded(slope).rjust(15))
    print("lim", *(rounded((Q(1,3)-3*(b-star)**2,)*2).rjust(13) for b in BETAS),
          rounded((Q(), Q())).rjust(15))
    print("All finite rows use rational intervals narrower than 1e-14.")
    print("Both endpoints round to the displayed value. The limit row uses the expansion.")
    print("The derivative test applies only to the listed finite r.")


if __name__ == "__main__":
    main()
