# Round 48: Theorem H. Tree dynamic program for Z(F), F = Omega + Q, over a binary tree of
# variable subsets. State at a node A: a basis P_1..P_rho of the "row space" of the cut
# A | rest, and phi_A(J) = top_A( E(F_A) * prod_{j in J} P_j ) for all J.
import random, itertools, sys
def pmul(P,Q):
    out=set()
    for m in P:
        for q in Q:
            if m&q==0: out^={m|q}
    return out
def E(F):
    out={0}
    for m in F: out=out^pmul(out,{m})
    return out
class Basis:
    def __init__(s): s.piv=[]          # (pivot monomial, poly, coords over original basis)
    def reduce(s,poly):
        cur=set(poly); co=0
        for pm,p,c in s.piv:
            if pm in cur: cur^=p; co^=c
        return cur,co
    def add(s,poly):
        cur,co=s.reduce(poly)
        if cur:
            k=len(s.piv); s.piv.append((min(cur),frozenset(cur),co^(1<<k)))
            # keep the reduced vector as the basis element number k
    def elems(s): return [set(p) for _,p,_ in s.piv]
    def coords(s,poly):
        # coordinates w.r.t. elems(): reduced vectors are themselves the basis
        cur=set(poly); co=0
        for k,(pm,p,c) in enumerate(s.piv):
            if pm in cur: cur^=p; co^=(1<<k)
        assert not cur, 'not in span'
        return co
def cut_basis(F,A):
    cols={}
    for m in F:
        a=m&A; b=m&~A
        if a and b: cols.setdefault(b,set()).add(a)
    B=Basis()
    for b,poly in cols.items(): B.add(poly)
    return B
maxrho=[0]
def solve(F,A,parts):
    """parts: nested tuple tree of variable indices. returns (Basis, phi dict)"""
    B=cut_basis(F,A); rho=len(B.piv); maxrho[0]=max(maxrho[0],rho)
    if isinstance(parts,int):
        phi={0:0}
        if rho: phi[1]=1
        return B,phi
    def mask(t): return 1<<t if isinstance(t,int) else mask(t[0])|mask(t[1])
    A1=mask(parts[0]); A2=mask(parts[1])
    B1,phi1=solve(F,A1,parts[0]); B2,phi2=solve(F,A2,parts[1])
    r1=len(B1.piv); r2=len(B2.piv)
    def formal(poly):
        # poly in Lambda(A) -> formal polynomial in p_1..p_r1,q_1..q_r2 (bitmask monomials)
        out=set()
        pure1={m for m in poly if m&A2==0}; pure2={m for m in poly if m&A1==0}
        assert 0 not in poly
        c=B1.coords(pure1) if pure1 else 0
        for i in range(r1):
            if (c>>i)&1: out^={1<<i}
        c=B2.coords(pure2) if pure2 else 0
        for l in range(r2):
            if (c>>l)&1: out^={1<<(r1+l)}
        cols={}
        for m in poly:
            if m&A1 and m&A2: cols.setdefault(m&A2,set()).add(m&A1)
        S=[set() for _ in range(r1)]
        for m2,p in cols.items():
            c=B1.coords(p)
            for i in range(r1):
                if (c>>i)&1: S[i]^={m2}
        for i in range(r1):
            if S[i]:
                c=B2.coords(S[i])
                for l in range(r2):
                    if (c>>l)&1: out^={(1<<i)|(1<<(r1+l))}
        return out
    C12={m for m in F if m&A1 and m&A2 and m&~A==0}
    EC=E(formal(C12)) if C12 else {0}
    Pf=[formal(p) for p in B.elems()]
    phi={}
    m1=(1<<r1)-1
    def rec(j,J,cur):
        if j==rho:
            v=0
            for mm in cur: v^=phi1.get(mm&m1,0)&phi2.get(mm>>r1,0)
            phi[J]=v; return
        rec(j+1,J,cur); rec(j+1,J|(1<<j),pmul(cur,Pf[j]))
    rec(0,0,EC)
    return B,phi
def tree(vs):
    if len(vs)==1: return vs[0]
    h=len(vs)//2; return (tree(vs[:h]),tree(vs[h:]))
rng=random.Random(11); bad=0; tot=0; rhos=[]
for trial in range(14):
    N=rng.choice([8,10]); F=set()
    for c in itertools.combinations(range(N),2):
        if rng.random()<0.3: F.add(sum(1<<i for i in c))
    for c in itertools.combinations(range(N),4):
        if rng.random()<rng.choice([0.01,0.03]): F.add(sum(1<<i for i in c))
    full=(1<<N)-1; Zb=int(full in E(F))
    maxrho[0]=0
    B,phi=solve(F,full,tree(list(range(N))))
    tot+=1; bad+=(phi[0]!=Zb); rhos.append(maxrho[0])
print('tree DP vs brute force: mismatches',bad,'/',tot,' max cut ranks:',rhos)
# disjoint monomials: cover 2q, strength q, but cut rank 1 along the natural order
q=6; N=4*q; F={0b1111<<(4*t) for t in range(q)}; maxrho[0]=0
B,phi=solve(F,(1<<N)-1,tree(list(range(N)))); print('6 disjoint monomials N=24: Z =',phi[0],' max cut rank',maxrho[0])
