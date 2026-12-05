#!/usr/bin/env python3
"""Second AI audit, run 45: independent checks for proofs/R034_GENERALIZATION_02/03/04.md.
Exterior algebra over F2 = squarefree commutative algebra; a form is a set of bitmask monomials.
Variables x_a, y_b, z_c, w_d (a,b,c,d in F_p). T_a = sum_b y_b z_{a+b} w_{a+lam b}."""
import sys, itertools, random
from math import comb
from collections import Counter

def mk(p):
    X=lambda a:1<<(a%p); Y=lambda b:1<<(p+b%p); Z=lambda c:1<<(2*p+c%p); W=lambda d:1<<(3*p+d%p)
    return X,Y,Z,W
def mul(A,B):
    r=set()
    for a in A:
        for b in B:
            if a&b==0: r^={a|b}
    return r
def add(*Fs):
    r=set()
    for F in Fs: r^=set(F)
    return r
def row(p,lam,a):
    X,Y,Z,W=mk(p); return {X(a)|Y(b)|Z(a+b)|W(a+lam*b) for b in range(p)}
def Trow(p,lam,a):
    X,Y,Z,W=mk(p); return {Y(b)|Z(a+b)|W(a+lam*b) for b in range(p)}

def t_lb39():
    for p in (3,5,7,11,13,17):
        X,Y,Z,W=mk(p); h=pow(2,-1,p)
        for r in range(p):
            for s in range(1,p):
                x0,x1=X(r),X(r+s); y=lambda b:Y(s*b); z=lambda c:Z(r+s*c); w=lambda d:W(r+s*d)
                S=set()
                for b in range(p):
                    A={y(b)|w(2*b), x0|z(b+h), x1|y(b-h)}
                    B={w(2*b)|z(b+h), x0|z(b), x1|y(b)}
                    S^=mul(A,B)
                assert S==add(row(p,2,r),row(p,2,r+s)),(p,r,s)
    print("LB39 two-row identity (lambda=2): OK for p=3..17, all ordered pairs of distinct rows")

def t_tworow():
    for p in (5,7,11):
        X,Y,Z,W=mk(p)
        J={W(d)|W(d+1) for d in range(p)}
        for lam in range(2,p):
            for r in range(p):
                S=set()
                for b in range(p):
                    A={Y(b)|Z(r+b), X(r+1)|W(r+1+lam*b)}
                    B={Y(b)|Z(r+1+b), Z(r+b)|W(r+1+lam*b), X(r)|W(r+lam*b)}
                    S^=mul(A,B)
                assert S==add(row(p,lam,r),row(p,lam,r+1),mul({X(r)|X(r+1)},J)),(p,lam,r)
    print("03 sec 2 two-row gadget with correction x_r x_{r+1} J: OK for p=5,7,11, all lambda != 0,1, all r")

def t_threerow():
    for p in (5,7,11,13):
        X,Y,Z,W=mk(p)
        J={W(d)|W(d+1) for d in range(p)}
        Yh=lambda h:{Y(b)|W(2*b+h) for b in range(p)}
        for c in range(p):
            S=set()
            for b in range(p):
                A={Y(b)|Z(c+b), X(c-1)|Y(b+1), X(c+1)|W(c+1+2*b)}
                B={Y(b)|Z(c+1+b), Z(c+b)|W(c+1+2*b), X(c-1)|Y(b-1), X(c)|W(c+2*b)}
                S^=mul(A,B)
            tgt=add(row(p,2,c-1),row(p,2,c),row(p,2,c+1),
                    mul({X(c-1)|X(c)},Yh(c-2)),mul({X(c-1)|X(c+1)},Yh(c+3)),mul({X(c)|X(c+1)},J))
            assert S==tgt,(p,c,len(S^tgt))
    print("03 sec 2 three-row harmonic gadget with the three stated corrections: OK for p=5,7,11,13, all c")

class Elim:
    def __init__(s): s.piv={}; s.idx={}
    def vec(s,F):
        v=0
        for m in F:
            if m not in s.idx: s.idx[m]=len(s.idx)
            v|=1<<s.idx[m]
        return v
    def red(s,v):
        while v:
            h=v.bit_length()-1
            if h not in s.piv: return v
            v^=s.piv[h]
        return 0
    def ins(s,F):
        v=s.red(s.vec(F))
        if v: s.piv[v.bit_length()-1]=v
    def has(s,F): return s.red(s.vec(F))==0

def image(p,lam,F,G):
    """span of Tr(m F), Tr(m G), m a y,z,w variable; tau_b shifts labels by (b,b,lam b)."""
    def tr(P):
        r=set()
        for m in P:
            for b in range(p):
                mm=0
                for i in range(p,4*p):
                    if m>>i&1:
                        g=(i//p); l=i%p
                        l=(l+(b if g<3 else lam*b))%p
                        mm|=1<<(g*p+l)
                r^={mm}
        return r
    E=Elim()
    for i in range(p,4*p):
        E.ins(tr(mul({1<<i},F))); E.ins(tr(mul({1<<i},G)))
    return E
def t_cover():
    for p in (5,7,11,13):
        X,Y,Z,W=mk(p)
        for lam in range(2,p):
            for t in range(p):
                F={Y(0)|Z(0)}; G={Y(0)|Z(1), Z(0)|W(t)}
                E=image(p,lam,F,G)
                got={a for a in range(p) if E.has(Trow(p,lam,a))}
                exp={0}|({1} if t%p==1 else set())|({p-1} if t%p==(lam-1)%p else set())
                assert got==exp,(p,lam,t,got,exp)
                assert len(E.piv)==6*p-4,(p,lam,t,len(E.piv))
    print("03 sec 1 exact statement (covered labels) and image rank 6p-4: OK for p=5,7,11,13, ALL lambda != 0,1, all t")
    for p in (11,13):
        X,Y,Z,W=mk(p)
        E=image(p,2,{Y(0)|Z(1)},{Y(0)|Z(2),Z(1)|W(2)})
        print("02 fixed seed p=%d: image dim %d, admissible rows %s"%(p,len(E.piv),[a for a in range(p) if E.has(Trow(p,2,a))]))

def t_anharm():
    for p in (7,11,13):
        def code(lam): return frozenset((a,b,(a+b)%p,(a+lam*b)%p) for a in range(p) for b in range(p))
        cls={}
        for lam in range(2,p):
            C=code(lam); eq=set()
            for perm in itertools.permutations((1,2,3)):
                for sc in itertools.product(range(1,p),repeat=3):   # scale x by 1 wlog (codes are linear)
                    img=frozenset((v[0],sc[0]*v[perm[0]]%p,sc[1]*v[perm[1]]%p,sc[2]*v[perm[2]]%p) for v in C)
                    # img is a 2-dim code; it is some code(lam') iff generated by (1,0,1,1),(0,1,1,lam')
                    for l2 in range(2,p):
                        if l2 not in eq and img==code(l2): eq.add(l2)
            orb={lam,pow(lam,-1,p),(1-lam)%p,pow(1-lam,-1,p),lam*pow(lam-1,-1,p)%p,(lam-1)*pow(lam,-1,p)%p}
            assert eq==orb,(p,lam,eq,orb)
            cls[frozenset(orb)]=1
        print("anharmonic classes p=%d (group permutations + scalings, x fixed): %s"%(p,sorted(sorted(c) for c in cls)))

def heights(p,lam,k):
    rows=[sorted(row(p,lam,a)) for a in range(k)]
    cur=Counter({0:1}); hs=0
    # gamma_j = sum over j-sets of pairwise disjoint monomials; a j-set uses j distinct rows
    best=0
    def gam(j):
        tot=Counter()
        for sub in itertools.combinations(range(k),j):
            lay={0:1}
            for a in sub:
                nl={}
                for m,c in lay.items():
                    for mon in rows[a]:
                        if m&mon==0:
                            nl[m|mon]=(nl.get(m|mon,0)+c)&1
                lay={m:c for m,c in nl.items() if c}
            for m in lay: tot[m]^=1
        return any(tot.values())
    return max([j for j in range(1,k+1) if gam(j)] or [0])
def t_heights():
    for p,ks in ((5,range(1,6)),(7,range(1,7))):
        for lam in (2,3,4):
            print("h_gamma(R_k) p=%d lambda=%d k=%s: %s"%(p,lam,list(ks),[heights(p,lam,k) for k in ks]))

def t_counts():
    for p in (11,13):
        n=4*p-2; q=(p-1)//2
        c=[n, comb(n,2)+q, comb(n,3)+q*n, comb(n,4)+q*comb(n,2)+comb(q,2)]
        print("LB38 counts p=%d: %s total %d"%(p,c,sum(c)))
    print("3*(sum p11 + sum p13) =",3*(128843+258846))

def t_lb22(trials=300):
    """gamma_{t-2}(Q) A B C = 0 for A,B,C in the support of a rank-2t lift when gamma_{t-1}(Q)=0; t=3,4, n=9."""
    random.seed(1); n=9; ok=0
    quad=[(1<<i)|(1<<j) for i in range(n) for j in range(i)]
    def rq(k): return set(random.sample(quad,k))
    def gamma(prods,j):
        r=set()
        for sub in itertools.combinations(prods,j):
            P={0}
            for q in sub: P=mul(P,q)
            r^=P
        return r
    for t in (3,4):
        cnt=0
        while cnt<trials//2:
            v={1<<random.randrange(n)}
            # products with gamma_{t-1}=0 forced by a common vector in all but possibly one A_i
            As=[mul(v,{1<<random.randrange(n),1<<random.randrange(n)} ) if i else rq(3) for i in range(t)]
            Bs=[rq(3) for i in range(t)]
            if any(not a for a in As): continue
            prods=[mul(a,b) for a,b in zip(As,Bs)]
            if gamma(prods,t-1): continue
            g=gamma(prods,t-2); S=As+Bs
            for A,B,C in itertools.product(S,repeat=3):
                assert not mul(mul(mul(g,A),B),C)
            cnt+=1
        ok+=cnt
    print("generalized LB22 trilinear identity: %d random instances (t=3,4), no violation (independence of the 2t factors not tested)"%ok)

if __name__=="__main__":
    t_lb39(); t_tworow(); t_threerow(); t_counts(); t_cover(); t_anharm(); t_heights(); t_lb22()
