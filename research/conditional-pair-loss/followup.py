"""Conditional loss profiles: reproducible follow-up to QEC Challenge issue #12684.

Credit: Henryk Sobon proposed the fixed-background pair-loss diagnostic;
Lucas-Fonzo found the eight-qubit separation and catalogue-relative minimum.
Source: https://github.com/Lucas-Fonzo/conditional-erasure-profiles
Catalogue: Cross & Vandeth, arXiv:2501.17447; Qiskit-QEC commit
0dff1fd32da4a9a0e3c6cff8a0d00bb0445c6e25 (see DIGESTS).

This follow-up uses a different projection-rank calculation and the complete
single-location conditional profiles, not just the two-additional-loss
histogram. It also demonstrates a parity-trade example in coherent Boolean
failure systems. Combinatorial trades and joint component importance are
established topics; no priority or physical-network claim is made.
Substantial ChatGPT assistance in derivation, computation, and drafting.

Run with Python 3.10+, no third-party dependencies by default:
    python followup.py
Optional full pinned catalogue check (the four JSON files from Lucas's
fetch_cv.py, after checking its code, or download from pinned Qiskit-QEC):
    python followup.py --catalogue-dir /path/to/catalogue
Optional regression test: put the original public pair_loss.py from issue
#12684 in the same folder, install NumPy, and run:
    python followup.py --check-prototype
Assertions must remain enabled. No automatic downloads or file writes.
"""
import hashlib,json,re
from pathlib import Path
from collections import Counter,defaultdict
from math import factorial,prod
from fractions import Fraction

DIGESTS={
5:'c905dc1a7366a9c4d20cc011d37a61a0b037e2f7f42619f3fac581a00873feab',
6:'a331ff3997d9abcf8a458d25c215849377d739125ebc90114b577948d09879bc',
7:'9c56b221c1c6e8cc27078f1bbfc3a5a27e517823bfb6572038a8a63095f7c09c',
8:'f0e3e0ada44812e1c7d9b80d952f530b50108dd63c463ff80af8d6634d405d5d'}
def rank(rows):
    b={}
    for x in rows:
        while x:
            k=x.bit_length()
            if k not in b: b[k]=x; break
            x^=b[k]
    return len(b)

def sparse(s,n):
    a=0
    for c,i in re.findall(r'([XYZ])(\d+)',s):
        i=int(i)
        if c in 'XY': a|=1<<i
        if c in 'ZY': a|=1<<(n+i)
    return a

def compute(n,gs):
    M=(1<<n)-1
    assert rank(gs)==n-1
    assert all((((u&M)&(v>>n))^((v&M)&(u>>n))).bit_count()%2==0 for u in gs for v in gs)
    masks=range(M+1)
    by=[[m for m in masks if m.bit_count()==b] for b in range(n+1)]
    pr=[rank([g&(m|(m<<n)) for g in gs]) for m in masks]
    j=[2*m.bit_count()-pr[m]-(n-1)+pr[M^m] for m in masks]
    assert all(0<=j[m]<=2 and j[m]+j[M^m]==2 for m in masks)
    # Cross-check independent support count formula on every erasure.
    S=[0]
    for g in gs: S+= [x^g for x in S]
    ws=Counter(((s|s>>n)&M) for s in S)
    z=[ws[m] for m in masks]
    for i in range(n):
        for m in masks:
            if m>>i&1: z[m]+=z[m^(1<<i)]
    assert all(j[m]==2*m.bit_count()-(n-1)+z[M^m].bit_length()-z[m].bit_length() for m in masks)
    weights=tuple(sum(v for m,v in ws.items() if m.bit_count()==w) for w in range(n+1))
    d=min(m.bit_count() for m in masks if j[m])
    def hist(ms):
        c=Counter(j[m] for m in ms)
        return tuple(c[i] for i in range(3))
    G=tuple(hist(ms) for ms in by)
    def H(b):return tuple(sorted(hist(B|P for P in by[2] if not B&P) for B in by[b] if not j[B]))
    hf=tuple(sorted(tuple(hist(m for m in ms if m&B==B) for ms in by) for B in by[1]))
    return d,weights,G,H(1),H(2),H(3),hf

def audit_catalogue(directory):
    groups_total=0
    for n in range(5,9):
        f=(Path(directory)/f'codes_n_{n}_k_1.json').read_bytes()
        assert hashlib.sha256(f).hexdigest()==DIGESTS[n]
        rows=json.loads(f).values()
        base,full=defaultdict(list),defaultdict(list)
        mass=count=0
        for row in rows:
            i=row['index']
            d,w,G,h1,h2,h3,hf=compute(n,[sparse(s,n) for s in row['isotropic_generators']])
            assert d==row['d'] and list(w)==row['weight_enumerator']
            v=6**n*factorial(n)
            assert v%row['aut_group_size']==0
            mass+=v//row['aut_group_size']
            if d!=3: continue
            count+=1
            r2=tuple(sorted(b+c for a,b,c in h2))
            base[G,h1].append((i,r2))
            full[G,w,hf].append((i,r2))
            if n==8 and i in (810,925,926):
                mu=Fraction(sum(r2),len(r2))
                var=sum((x-mu)**2 for x in r2)/len(r2)
                print('example',i,'risk',dict(sorted(Counter(r2).items())), 'mean',mu,'variance counts',var,'risk variance',var/225)
        assert mass==prod(4**i-1 for i in range(2,n+1))//prod(2**i-1 for i in range(1,n))
        def splits(g):
            return [[i for i,r in v] for v in g.values() if len({r for i,r in v})>1]
        a,b=splits(base),splits(full)
        print(n,'classes',len(rows),'distance 3',count,'groups',len(base),'mass',mass,'ties',[[i for i,r in v] for v in base.values() if len(v)>1],'r2 splits',a,'FULL singleton + weights splits',b)
        if n<8: assert not a and not b
        else:
            assert len(a)==3 and len(b)==3
            assert [810,925,926] in b
        groups_total+=len(rows)
    print('PASS',groups_total,'representatives')



from collections import Counter
from itertools import product
from random import Random
from math import prod

def build(r):
    n=2*r+2
    a,z=1<<(2*r),1<<(2*r+1)
    T=[set(),set()]
    for bits in product((0,1), repeat=r):
        T[sum(bits)%2].add(a|sum(1<<(2*i+b) for i,b in enumerate(bits)))
    common=z|sum(1<<(2*i) for i in range(r))
    return n,a,z,[t|{common} for t in T]

def check(r):
    n,a,z,T=build(r)
    N=1<<n
    m=r+1
    fail=lambda E,k: E.bit_count()>m or E in T[k]
    F=[[int(fail(E,k)) for E in range(N)] for k in (0,1)]
    # Check monotonicity on every cover relation.
    covers=0
    for k in (0,1):
        for E in range(N):
            for i in range(n):
                if not E>>i&1:
                    assert F[k][E]<=F[k][E|1<<i]
                    covers+=1
    # Independent direct subset counts at the nontrivial layer, then
    # compare every labeled conditional count below order r. All other
    # layers agree pointwise by construction.
    C=[[0]*N for k in (0,1)]
    for k in (0,1):
        for E in range(N):
            if E.bit_count()==m and F[k][E]:
                for B in range(N):
                    if B&E==B: C[k][B]+=1
    low=0
    for B in range(N):
        if B.bit_count()<r:
            assert C[0][B]==C[1][B]
            low+=1
    risk=[Counter(C[k][B] for B in range(N) if B.bit_count()==r) for k in (0,1)]
    assert max(risk[0])==2 and max(risk[1])==1
    # Exact probability numerators with denominator 11^n, direct
    # enumeration vs factored formula, including controlled zero.
    rnd=Random(12021+r); nz=0; zero=0
    for trial in range(24):
        p=[rnd.randrange(1,11) for i in range(n)]
        if trial%3==0: p[1]=p[0]
        else:
            for i in range(r):
                if p[2*i]==p[2*i+1]: p[2*i+1]=1+p[2*i+1]%10
        diff=sum((F[0][E]-F[1][E])*prod(p[i] if E>>i&1 else 11-p[i] for i in range(n)) for E in range(N) if F[0][E]!=F[1][E])
        expected=11**r*p[2*r]*(11-p[2*r+1])*prod(p[2*i]-p[2*i+1] for i in range(r))
        assert diff==expected
        if trial%3==0:
            assert diff==0; zero+=1
        else:
            assert diff!=0; nz+=1
    return dict(r=r,n=n,states=2*N,covers=covers,low=low,risk=[dict(sorted(x.items())) for x in risk],zero=zero,nonzero=nz)


def examples(check_prototype=False):
    rows={
        810: "X0Z6Z7 X0X3Z4 X1X2Z4Z6 Z1Z2X5Z7 Z0Z1Z3X6 Y0Y3Z5X7 Z0Y2X4Y7",
        925: "X0Z6Z7 X1Z5Z6 X0X2X3Z5 Z2Y3Y4Z6 Z1Z3X4X5 Z0Y2X4Y7 Z1X2X6X7",
        926: "X1Z5Z6 X2Z4Z5 X3Z4Z6Z7 Z1Z2X5Z7 Z0X4X5X6 Z0X2Z3X7 X0Z2Z3X4Z6",
    }
    expected={
        810: {9:2,10:4,11:1,12:6,13:5,14:8,15:2},
        925: {8:2,10:3,11:2,12:3,13:10,14:6,15:2},
        926: {8:2,10:3,11:2,12:2,13:12,14:5,15:2},
    }
    ref=None
    total_backgrounds=total_pairs=0
    for i,s in rows.items():
        gs=[sparse(x,8) for x in s.split()]
        d,w,G,h1,h2,h3,hf=compute(8,gs)
        assert d==3 and G[4]==(12,46,12)
        joint=(w,G,h1,hf)
        if ref is None: ref=joint
        else: assert joint==ref
        risks=Counter(b+c for a,b,c in h2)
        assert risks==expected[i]
        print("class",i,"R2",dict(sorted(risks.items())))
        if check_prototype:
            from pair_loss import pair_loss_histogram
            x=[[g>>q&1 for q in range(8)] for g in gs]
            z=[[g>>(q+8)&1 for q in range(8)] for g in gs]
            def j(E):
                F=255^E
                return (2*E.bit_count()
                    -rank([g&(E|(E<<8)) for g in gs])-7
                    +rank([g&(F|(F<<8)) for g in gs]))
            for B in range(256):
                rest=[q for q in range(8) if not (B>>q&1)]
                wanted=Counter(j(B|1<<u|1<<v) for u,v in combinations(rest,2))
                got=pair_loss_histogram("stabilizer",x,z,[q for q in range(8) if B>>q&1])
                assert got==dict(wanted),(i,B,got,wanted)
                total_backgrounds+=1
                total_pairs+=sum(wanted.values())
    print("PASS: identical full singleton profile; different R2")
    if check_prototype:
        assert (total_backgrounds,total_pairs)==(768,5376)
        print("PASS: original prototype vs direct ranks:",total_backgrounds,"backgrounds,",total_pairs,"pairs")

if __name__=="__main__":
    import argparse
    from itertools import combinations
    if not __debug__: raise RuntimeError("Run without -O")
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--catalogue-dir")
    p.add_argument("--check-prototype",action="store_true")
    args=p.parse_args()
    examples(args.check_prototype)
    for r in range(2,7): print(check(r),flush=True)
    if args.catalogue_dir: audit_catalogue(args.catalogue_dir)
