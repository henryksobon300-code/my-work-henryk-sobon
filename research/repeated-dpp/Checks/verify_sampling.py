"""Exact finite checks for repeated volume sampling. Python 3.10+, no dependencies.

Run python3 verify_sampling.py with assertions on. No randomness. Atom labels
remain distinct even when the associated projectors agree. Only a common
positive denominator is cleared during the two enumerations and PSD tests.
This file verifies finite cases, not a general theorem or a continuous law.
"""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from collections import Counter
from math import comb, factorial, lcm, perm, prod

if not __debug__:
    raise SystemExit("Assertions must be enabled.")


def det(a):
    """Bareiss elimination with row swaps, exact integer arithmetic."""
    b = [list(row) for row in a]
    d, sign, n = 1, 1, len(b)
    for j in range(n - 1):
        t = next((i for i in range(j, n) if b[i][j]), None)
        if t is None:
            return 0
        if t != j:
            b[t], b[j] = b[j], b[t]
            sign = -sign
        v = b[j][j]
        for i in range(j + 1, n):
            for k in range(j + 1, n):
                x = v * b[i][k] - b[i][j] * b[j][k]
                assert x % d == 0
                b[i][k] = x // d
        d = v
    return sign * b[-1][-1]


def outer(x):
    return [[a * b for b in x] for a in x]


def project(x):
    d = sum(v * v for v in x)
    return tuple(tuple(F(z, d) for z in row) for row in outer(x))


def identity(m):
    return [[int(i == j) for j in range(m)] for i in range(m)]


def house(v):
    # Each row has the same norm, proportional to a Householder reflection.
    d = sum(x*x for x in v)
    return [[d*int(i == j)-2*a*b for j,b in enumerate(v)]
            for i,a in enumerate(v)]


def mix(*parts):
    return [(v, F(weight, len(frame))) for frame, weight in parts for v in frame]


def frames(m):
    e = identity(m)
    c = [(1,)+t for t in product((-1,1), repeat=m-1)]
    h = house(range(1,m+1))
    g = house([1]+[2]*(m-1))
    yield "axes", mix((e,1))
    yield "cube", mix((c,1))
    yield "sharp", mix((e,F(2,m+2)),(c,F(m,m+2)))
    yield "mixed", mix((e,F(1,3)),(h,F(2,3)))
    yield "asymmetric", mix((e,F(1,7)),(h,F(2,7)),(g,F(4,7)))
    yield "duplicate", mix((e,F(1,4)),(e,F(1,5)),(h,F(11,20)))


def scale(frame):
    projs = [project(v) for v,p in frame]
    prob = [p for v,p in frame]
    assert sum(prob) == 1 and min(prob) > 0
    D = lcm(*(x.denominator for P in projs for row in P for x in row))
    B = lcm(*(p.denominator for p in prob))
    W = [int(p*B) for p in prob]
    P = [[[int(x*D) for x in row] for row in M] for M in projs]
    return P, W, D, B


def gram(P, S, m):
    return [[sum(P[t][i][j] for t in S) for j in range(m)] for i in range(m)]


def multinomial(S):
    return factorial(len(S))//prod(factorial(k) for k in Counter(S).values())


def symmetric_payload(A):
    # All independent entries of A followed by all independent entries of A^2.
    m = len(A)
    return ([A[i][j] for i in range(m) for j in range(i,m)]+
            [sum(x*y for x,y in zip(A[i],A[j]))
             for i in range(m) for j in range(i,m)])


def accumulate(total, A, weight):
    for h,v in enumerate(symmetric_payload(A)):
        total[h] += weight*v


def normalize(total, m, denom, scale_factor):
    r = range(m)
    mean = [[0]*m for _ in r]
    moment = [[0]*m for _ in r]
    z = iter(total)
    for j, target in enumerate((mean,moment), 1):
        for i in r:
            for k in range(i,m):
                target[i][k] = target[k][i] = F(next(z),denom)*scale_factor**j
    assert mean == identity(m)
    return moment


def dpp_enumeration(m, P, W, D, B, count):
    n = len(P)
    norm = (D*B)**m
    singles = [0]*n
    pairs = Counter()
    dpp = {}
    total = [0]*(m*(m+1))
    for S in combinations(range(n),m):
        count["DPP subsets"] += 1
        A = gram(P,S,m)
        w = m**m * prod(W[a] for a in S) * det(A)
        assert w >= 0
        if not w:
            continue
        count["DPP positive subsets"] += 1
        dpp[S] = w
        accumulate(total,A,w)
        for a in S:
            singles[a] += w
        for ab in combinations(S,2):
            pairs[ab] += w
    assert sum(dpp.values()) == norm
    assert all(singles[i]*B == norm*m*W[i] for i in range(n))
    count["one-point masses"] += n
    for i,j in combinations_with_replacement(range(n),2):
        cross = sum(x*y for a,b in zip(P[i],P[j]) for x,y in zip(a,b))
        assert pairs[i,j]*B**2*D**2 == norm*m*m*W[i]*W[j]*(D**2-cross)
        count["two-point masses (unordered incl. diagonal)"] += 1
        if cross not in (0,D**2):
            count["noncommuting projector pairs"] += 1
    return normalize(total,m,norm,F(1,D)), dpp, norm


def iid_enumeration(m, P, W, D, B, count):
    n = len(P)
    total = [0]*(m*(m+1))
    norm = 0
    for S in combinations_with_replacement(range(n),m):
        count["IID multisets"] += 1
        w = multinomial(S)*prod(W[i] for i in S)
        norm += w
        accumulate(total,gram(P,S,m),w)
    assert norm == B**m
    return normalize(total,m,norm,F(1,D))


def tensor_checks(m, P, W, D, B, Md, Mi, count):
    """Compute the fourth tensor independently of the sample laws."""
    r = range(m)
    T = {}
    for i,j,k,l in product(r, repeat=4):
        T[i,j,k,l] = F(m*sum(w*x[i][j]*x[k][l] for w,x in zip(W,P)), B*D**2)
    for i,j in product(r, repeat=2):
        assert sum(T[i,k,k,j] for k in r) == int(i==j)
    U = {(i,j,k,l): F(int(i==j and k==l)+int(i==k and j==l)+int(i==l and j==k),m+2)
         for i,j,k,l in product(r,repeat=4)}
    residual = [[0]*m for _ in r]
    for i,j in product(r,repeat=2):
        dot = rem = F(0)
        for t in product(r,repeat=3):
            a,b = t+(i,),t+(j,)
            dot += T[a]*T[b]
            rem += (T[a]-U[a])*(T[b]-U[b])
        v = int(i==j)
        assert Mi[i][j] == (2-F(1,m))*v
        assert Md[i][j] == 2*v-dot
        residual[i][j] = (2-F(3,m+2))*v-Md[i][j]
        assert residual[i][j] == rem
        assert Mi[i][j]-Md[i][j] == rem + F(2*(m-1),m*(m+2))*v
        count["second-moment ordered entries"] += 1
    # A separate PSD check using all principal minors, not just the diagonal.
    L = lcm(*(a.denominator for row in residual for a in row))
    for size in range(1,m+1):
        for S in combinations(r,size):
            assert det([[int(L*residual[i][j]) for j in S] for i in S]) >= 0
            count["PSD principal minors"] += 1
    equality = all(a==0 for row in residual for a in row)
    assert equality == (T==U)
    if equality:
        count["sharp equality frames"] += 1
    if any(Md[i][j] for i in r for j in r if i!=j):
        count["nondiagonal DPP second moments"] += 1
    return equality


def generalized(m, q, P, W, D, B, dpp, norm, Md, Mi, count):
    """Direct determinant-weighted q-multisets versus DPP plus iid extras."""
    n = len(P)
    total_i = [0]*(m*(m+1))
    total_v = [0]*(m*(m+1))
    iz, vz = B**q, B**q * D**m * perm(q,m)
    expanded = Counter()
    for U in combinations_with_replacement(range(n),q-m):
        w = multinomial(U)*prod(W[a] for a in U)
        for V, weight in dpp.items():
            expanded[tuple(sorted(U+V))] += w*weight
    assert sum(expanded.values()) == norm*B**(q-m)
    full = []
    for S in combinations_with_replacement(range(n),q):
        A = gram(P,S,m)
        w = multinomial(S)*prod(W[i] for i in S)
        v = w*m**m*det(A)
        assert v == expanded[S]*perm(q,m)
        count["generalized q-multisets"] += 1
        accumulate(total_i,A,w)
        accumulate(total_v,A,v)
        full.append((A,w,v))
    assert sum(w for _,w,_ in full)==iz and sum(v for _,_,v in full)==vz
    Ii = normalize(total_i,m,iz,F(m,q*D))
    Vv = normalize(total_v,m,vz,F(m,q*D))
    assert all(Ii[i][j]-Vv[i][j]==F(m,q)**2*(Mi[i][j]-Md[i][j])
               for i,j in product(range(m),repeat=2))
    # Find an actual scalar crossing. Thresholds are midpoints of consecutive
    # atoms of a quadratic form. An exponential is not evaluated numerically.
    for z in product((0,1,-1),repeat=m):
        if not any(z):
            continue
        diff = Counter()
        for A,w,v in full:
            val = sum(x*y*A[i][j] for i,x in enumerate(z) for j,y in enumerate(z))
            diff[val] += v-w*(vz//iz)
        if not any(diff.values()):
            continue
        assert sum(diff.values())==sum(a*b for a,b in diff.items())==0
        lo,hi = None,None
        c = 0
        vals = sorted(diff)
        for a,b in zip(vals,vals[1:]):
            c += diff[a]
            if c>0:
                hi=F(a+b,2)
            if c<0:
                lo=F(a+b,2)
        assert lo is not None and hi is not None
        count["two-sided scalar crossings"] += 1
        if q==m:
            # r=2m, epsilon=1/4. Choose L so the threshold separates every
            # atom. Check by Sylvester's criterion using exact rational data.
            zz = sum(x*x for x in z)
            r = 2*m
            threshold = F(1,4) + hi/(D*r*zz)
            assert threshold<1
            L = 2*D*r*zz+2
            delta = 0
            for A,w,v in full:
                R = [[int((F(A[i][j],D*r)+(F(1,4)-threshold)*int(i==j)+
                         L*(int(i==j)-F(z[i]*z[j],zz)))*(4*D*r*zz))
                      for j in range(m)] for i in range(m)]
                pd = all(det([row[:k] for row in R[:k]])>0 for k in range(1,m+1))
                a = sum(x*y*A[i][j] for i,x in enumerate(z) for j,y in enumerate(z))
                assert pd==(a>hi)
                if not pd:
                    delta += v-w*(vz//iz)
            assert delta>0
            count["matrix reciprocal-tail reversals"] += 1
        break
    else:
        raise AssertionError("no separating direction")
    count["generalized comparisons incl. q=m"] += 1


def two_atoms():
    for q in range(2,65):
        iid = [F(comb(q,k),2**q) for k in range(q+1)]
        vol = [p*F(4*k*(q-k),q*(q-1)) for k,p in enumerate(iid)]
        assert sum(iid)==sum(vol)==1
        # Functions of the first diagonal count k, computed exactly.
        def compare(f):
            return tuple(sum(p*f(k) for k,p in enumerate(law)) for law in (vol,iid))
        if q==2:
            assert compare(lambda k:k<F(3,2))==(1,F(3,4))
            assert compare(lambda k:1/min(F(1,8)+F(k,2),1+F(2-k,2))>F(4,3))==(1,F(3,4))
            assert compare(lambda k:1+min(F(1,2**k),F(1,2)))==(F(3,2),F(23,16))
            print("two atoms: (5.1) 1 vs 3/4; (5.2) 1 vs 3/4; (5.3) 3/2 vs 23/16")
        assert compare(lambda k:F(2*k,q)<2-F(1,q))==(1,1-F(1,2**q))
    print("two atoms: (5.4) 1 vs 1-2^(-q) for every q=2,...,64")


def weighted(m, q):
    """One DPP block (r=1), with either no extras or one non-leverage draw.
    Use mu=leverage and phi=sqrt(m) x/||x||. Choose residual h=c ||x||,
    so all moments are rational after removing a common sqrt(m) from scores.
    """
    frame = dict(frames(m))["mixed"]
    P,W,D,B = scale(frame)
    _,law,norm = dpp_enumeration(m,P,W,D,B,Counter())
    mu = [p for x,p in frame]
    nu = [(v+int(i==0))/2 for i,v in enumerate(mu)]
    kappa = F(m,q)
    rho = [kappa*u+(1-kappa)*v for u,v in zip(mu,nu)]
    g = [u/r for u,r in zip(mu,rho)]
    L = kappa*max(g)
    assert L <= kappa/(kappa+(1-kappa)/2)
    r = range(m)
    n = range(2*m)
    J = list(product(r,r))
    E = [F(int(i==j)) for i,j in J]
    H = [[kappa*g[a]*F(P[a][i][j],D) for i,j in J] for a in n]

    def combine(w,vec):
        return [sum(c*x for c,x in zip(w,col)) for col in zip(*vec)]

    def square(A):
        return [sum(A[i*m+k]*A[k*m+j] for k in r) for i,j in J]

    def scaled(A):
        denom = lcm(*(v.denominator for v in A))
        return [[int(A[i*m+j]*denom) for j in r] for i in r], denom

    def psd(A):
        M,_ = scaled(A)
        return all(det([[M[i][j] for j in S] for i in S])>=0
                   for k in range(1,m+1) for S in combinations(r,k))

    # Direct matrix variance from all DPP subsets versus the factorial formula.
    mass = [F(w,norm) for w in law.values()]
    blocks = [[sum(H[a][t] for a in S) for t in range(m*m)] for S in law]
    avg = combine(mass, blocks)
    assert psd([L*x-y for x,y in zip(E,avg)])
    lhs = combine((1,-1),[combine(mass,[square(X) for X in blocks]),square(avg)])
    terms = [square(combine([mu[a]*F(P[a][i][j],D) for a in n],H)) for i,j in J]
    rhs = combine([m]+[-m*m]*len(J),[combine(mu,[square(X) for X in H])]+terms)
    assert lhs == rhs and psd([L*x-y for x,y in zip(avg,lhs)])

    # f is orthogonal to every feature, so the full fit equals zero.
    X = [x for x,w in frame]
    c = [0]*m + list(range(1,m+1))
    for i in r:
        c[i] = -sum(mu[a]*X[a][i]*c[a] for a in range(m,2*m))/mu[i]
    assert all(sum(mu[a]*X[a][i]*c[a] for a in n)==0 for i in r)
    loss = sum(mu[a]*c[a]**2*sum(x*x for x in X[a]) for a in n)
    Gmean = [F(0)]*(m*m)
    bmean = [F(0)]*m
    total = accepted = excess = variance = F(0)
    checks = 0
    for S,w in zip(law,mass):
        for U in combinations_with_replacement(n,q-m):
            T = S+U
            p = w*multinomial(U)*prod(nu[i] for i in U)
            G = [sum(H[a][t] for a in T) for t in range(m*m)]
            b = [sum(g[a]*c[a]*X[a][i] for a in T)/q for i in r]
            Gmean = combine((1,p),(Gmean,G))
            bmean = combine((1,p),(bmean,b))
            variance += p*m*sum(bi*bi for bi in b)
            total += p
            checks += 1
            if psd([x-y/2 for x,y in zip(G,E)]):
                accepted += p
                M,denom = scaled(G)
                for j in r:
                    h = lcm(*(v.denominator for v in b))
                    R = [row.copy() for row in M]
                    for i in r:
                        R[i][j] = int(b[i]*h)
                    beta = F(denom*det(R),h*det(M))
                    excess += p*m*beta*beta
    assert Gmean==E and not any(bmean) and total==1
    assert variance<=L*loss and accepted>0
    assert 1+excess/(accepted*loss) <= 1+4*L/accepted
    return checks


def weighted_tests():
    mu = (F(1,2),F(1,2))
    nu = (F(3,4),F(1,4))
    old = tuple(u/v for u,v in zip(mu,nu))
    corrected = tuple(u/v for u,v in zip(mu,mu))
    assert old==(F(2,3),2) and corrected==(1,1)
    print("biased reference: old diagonal (2/3,2), corrected (1,1)")
    runs = [weighted(m,q) for m in (2,3,4) for q in (m,m+1)]
    print("weighted checks: 6 noncommuting cases, r=1, m=2,3,4, q=m or m+1, delta=1/2")
    print("weighted enumeration: positive block + extra outcomes",sum(runs))
    print("centering, matrix variance identity and conditional risk bounds passed")


def main():
    count = Counter()
    two_atoms()
    weighted_tests()
    for m in range(2,6):
        for label,frame in frames(m):
            P,W,D,B = scale(frame)
            n = len(frame)
            assert all(m*sum(w*x[i][j] for w,x in zip(W,P))==B*D*int(i==j)
                       for i,j in product(range(m),repeat=2))
            before = count["noncommuting projector pairs"]
            Md,dpp,norm = dpp_enumeration(m,P,W,D,B,count)
            Mi = iid_enumeration(m,P,W,D,B,count)
            eq = tensor_checks(m,P,W,D,B,Md,Mi,count)
            assert eq==(label=="sharp")
            noncomm = count["noncommuting projector pairs"]>before
            qlist = []
            if n<=9:
                for q in (m,m+1,m+2):
                    generalized(m,q,P,W,D,B,dpp,norm,Md,Mi,count)
                    qlist.append(q)
            print(f"m={m} {label:10s} N={n:2} noncommuting={int(noncomm)}"
                  f" sharp={int(eq)} generalized={qlist}")
            count["frames"] += 1
            count["noncommuting frames"] += int(noncomm)
    for k,v in sorted(count.items()):
        print(k, v)
    print("PASS. Exact integer and rational arithmetic, no floating-point tolerance.")
    print("Scope: finite real frames only. No proof of universal or continuous-law claims.")


if __name__=="__main__":
    main()
