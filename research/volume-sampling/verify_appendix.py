# BEGIN
from fractions import Fraction as F
from itertools import combinations as choose, combinations_with_replacement as reps
from itertools import product
from math import comb as C

m = 5
R = tuple(range(m))
groups = [list(choose(R,s)) for s in range(2,m+1)]
probes = list(choose(R,1)) + list(choose(R,2))
n = hits = seen = 0

def stats(S):
    a = sum(X[i][0]**2 for i in S)
    b = sum(X[i][0]*X[i][1] for i in S)
    c = sum(X[i][1]**2 for i in S)
    return a*c-b*b, (c,-b,a)

def loss(S,w,A):
    p,q = (sum(X[i][j] for i in S if i in Y) for j in (0,1))
    h = sum(i in Y for i in S)
    c,b,a = A
    u,v = c*p+b*q, b*p+a*q
    if w:
        return h-F(p*u+q*v,w), (F(u,w),F(v,w))
    return h-F(p*p+q*q,a+c or 1), None

for X in reps(product((-1,0,1),repeat=2),m):
    D,B = stats(R)
    if not D:
        continue
    n += 1
    flats = {tuple(i for i,(x,y) in enumerate(X) if a*y==b*x)
             for a,b in X if a or b}
    for sets in groups:
        s = len(sets[0])
        T = [(S,*stats(S)) for S in sets]
        Z = D*C(m-2,s-2)
        seen += len(T)
        hits += sum(w==0 for S,w,A in T)
        assert sum(w for S,w,A in T)==Z
        for Y in probes:
            L,f = loss(R,D,B)
            U = [(*loss(S,w,A),w,A) for S,w,A in T]
            V = [(loss(H,*stats(H))[0],stats(H)[1],len(H))
                 for H in flats if len(H)>=s]
            for k,(i,j) in enumerate(((0,0),(0,1),(1,1))):
                inv = sum(A[k] for l,g,w,A in U if w)
                gap = sum(l*A[k] for l,g,w,A in U if not w)
                assert inv+sum(C(h-1,s-1)*A[k] for l,A,h in V)==C(m-1,s-1)*B[k]
                assert gap==sum(C(h-2,s-2)*l*A[k] for l,A,h in V)
                M = sum(w*(g[i]-f[i])*(g[j]-f[j]) for l,g,w,A in U if w)
                assert M+sum(l*A[k] for l,g,w,A in U)==F(Z,D)*L*B[k]
print(n,seen,hits,n*len(groups)*len(probes))
# END
