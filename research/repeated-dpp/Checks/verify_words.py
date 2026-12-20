"""Exact finite checks for the contraction lemma and the three pairings.
Python 3.10 or later, standard library. All expectations are signed.
"""
from fractions import Fraction as F
from itertools import product,combinations,permutations
from math import prod, factorial
if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

def words(n):
    if n==0:
        yield ()
    else:
        for w in words(n-1):
            for i in range(min(max(w,default=-1)+2,4)):
                yield w+(i,)

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

def mv(A,v):
    return tuple(dot(row,v) for row in A)

def run(Q,d):
    m=len(Q)
    N=2*m
    rows=[tuple(d*int(i==j) for j in range(m)) for i in range(m)]+Q
    assert all(dot(x,y)==d*d*int(i==j) for i,x in enumerate(Q) for j,y in enumerate(Q))
    kseed=tuple(range(1,m+1))
    z=[-dot(x,kseed) for x in zip(*Q)]+[d*i for i in kseed]
    assert all(dot(col,z)==0 for col in zip(*rows))
    inn=[[dot(x,y) for x in rows] for y in rows]
    L=F(dot(z,z),N)
    cases=abs_fail=0
    for size in range(1,6):
        for w in words(size):
            s=max(w)+1
            path=list(zip(w,w[1:]))
            cycle=[(i,(i+1)%s) for i in range(s)]
            for edge in ([],cycle,cycle*2,list(combinations(range(s),2))):
                es=path+edge
                acc=mod=0
                for ind in product(range(N),repeat=s):
                    v=z[ind[w[0]]]*z[ind[w[-1]]]*prod(inn[ind[i]][ind[j]] for i,j in es)
                    acc+=v
                    mod+=abs(v)
                den=N**s*d**(2*len(es))
                assert abs(acc)*m**(s-1)<=L*den
                abs_fail+=int(mod*m**(s-1)>L*den)
                cases+=1
    def det(U):
        return sum((-1)**sum(a>b for i,a in enumerate(p) for b in p[i+1:])
                   *prod(U[i][p[i]] for i in range(m)) for p in permutations(range(m)))
    dist=[]
    for ids in combinations(range(N),m):
        mass=F(det([rows[i] for i in ids])**2,(2*d*d)**m)
        if mass==0: continue
        # Integer arrays represent d^2 times the block deviation and
        # d sqrt(m) times the block score.
        D=tuple(tuple(sum(rows[i][j]*rows[i][k] for i in ids)-d*d*int(j==k)
                      for k in range(m)) for j in range(m))
        b=tuple(sum(rows[i][j]*z[i] for i in ids) for j in range(m))
        dist.append((mass,D,b))
    assert sum(p for p,A,b in dist)==1
    coef=F(1,m*d*d)
    a0=sum(p*dot(b,b) for p,A,b in dist)*coef
    assert a0==L-F(m*sum(z[i]*z[j]*inn[i][j]**3 for i in range(N) for j in range(N)),N*N*d**6)
    a1=sum(p*dot(b,mv(A,b)) for p,A,b in dist)*coef/d**2
    same=sum(p*dot(mv(A,b),mv(A,b)) for p,A,b in dist)*coef/d**4
    terms=[F(0)]*3
    for (p,A,b),(q,C,c) in product(dist,repeat=2):
        terms[0]+=p*q*dot(mv(C,b),mv(C,b))
        terms[1]+=p*q*dot(mv(A,b),mv(C,c))
        terms[2]+=p*q*dot(mv(C,b),mv(A,c))
    a2=sum(terms)*coef/d**4
    for r in (1,2,3):
        raw=[F() for k in range(3)]
        for obs in product(dist,repeat=r):
            p=prod(v[0] for v in obs)
            u=tuple(sum(v[2][j] for v in obs) for j in range(m))
            t=tuple(sum(mv(v[1],u)[j] for v in obs) for j in range(m))
            for j,x in enumerate((dot(u,u),dot(u,t),dot(t,t))):
                raw[j]+=p*x
        B=[v*coef/(r**(j+2)*d**(2*j)) for j,v in enumerate(raw)]
        assert B==[a0/r,a1/r**2,(same+(r-1)*a2)/r**3]
    print('m',m,'word checks',cases,'abs-inside failures',abs_fail,
          'risk coefficients',a0,3*a2-2*a1,'pool identities OK')
    return abs_fail

bad=run([(3,4),(-4,3)],5)
bad+=run([(1,-2,-2),(-2,1,-2),(-2,-2,1)],3)
assert bad>0
print('PASS. The absolute value cannot in general be moved inside the word expectation.')
