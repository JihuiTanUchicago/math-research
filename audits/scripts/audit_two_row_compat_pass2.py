#!/usr/bin/env python3
"""Audit run 302, pass 2 of proofs/R034_TWO_ROW_COMPATIBILITY_02.md (LB40, LB41). Standard library only.
 A. LB41, one local product, brute force: all A = ua + x0 al + x1 al' + s x0x1, B = ud + x0 be + x1 be' + t x0x1
    with al, al', be, be' arbitrary linear forms in u, a, b, c, d and one extra variable e, such that the x0
    coefficient of AB is exactly uab and the x1 coefficient exactly ucd.  Checked on every solution:
    al, be+b, al'+c, be' in span(u,a,d); coefficient of bc in the x0x1 part is 1; every monomial of the x0x1
    part is a pair inside {u,a,b}, inside {u,c,d}, or in {a,b} x {c,d}.
 B. LB40, "projected rank 2 rho - 2p": push-forward of a nondegenerate alternating bivector along S -> S/K,
    K isotropic of dimension k, has rank 2p - 2k (random tests over F2).
 C. Status section: for lambda = 1/2 the relabelled LB39 products (swap z, w; y index scaled by 2) multiply to
    the two-row form of the code (b, a+b, a+lambda b), rows 0 and 1, with p products; lambda = -1 likewise by
    search over affine relabelings of the three moving groups (existence test).
"""
import itertools, random, sys
# ---------- A
names='uabcde'; U,A_,B_,C_,D_,E_=[1<<i for i in range(6)]
pairs=[(i,j) for i in range(6) for j in range(i+1,6)]; pidx={pq:k for k,pq in enumerate(pairs)}
def mul(l1,l2):
    q=0
    for i in range(6):
        if l1>>i&1:
            for j in range(6):
                if l2>>j&1 and i!=j: q^=1<<pidx[(min(i,j),max(i,j))]
    return q
MUL=[[mul(x,y) for y in range(64)] for x in range(64)]
noU=sum(1<<k for k,(i,j) in enumerate(pairs) if i!=0)
P=lambda x,y: 1<<pidx[(min(x,y),max(x,y))]
ab=P(1,2); cd=P(3,4); bc=P(2,3); ud=P(0,4); ua=P(0,1)
S0=[(al,be) for al in range(64) for be in range(64) if (MUL[D_][al]^MUL[A_][be]^ab)&noU==0]
S1=[(al,be) for al in range(64) for be in range(64) if (MUL[D_][al]^MUL[A_][be]^cd)&noU==0]
allowed=0
for (i,j) in pairs:
    s={i,j}
    if s<={0,1,2} or s<={0,3,4} or (len(s&{1,2})==1 and len(s&{3,4})==1): allowed|=1<<pidx[(i,j)]
span=U|A_|D_
bad_span=bad_bc=bad_supp=0; n=0
for (al,be) in S0:
    if al&~span or (be^B_)&~span: bad_span+=1
for (al1,be1) in S1:
    if (al1^C_)&~span or be1&~span: bad_span+=1
for (al,be) in S0:
    for (al1,be1) in S1:
        q0=MUL[al][be1]^MUL[al1][be]
        for s in (0,1):
            for t in (0,1):
                q=q0^(ud if s else 0)^(ua if t else 0); n+=1
                if not q&bc: bad_bc+=1
                if q&~allowed: bad_supp+=1
print("A. LB41 local product: solutions (al,be): %d, (al',be'): %d; products checked: %d; outside span(u,a,d): %d; "
      "bc coefficient 0: %d; x0x1 part with a forbidden monomial: %d"%(len(S0),len(S1),n,bad_span,bad_bc,bad_supp))
# ---------- B
def rank(rows):
    piv={}; r=0
    for v in rows:
        while v:
            h=v.bit_length()-1
            if h not in piv: piv[h]=v; r+=1; break
            v^=piv[h]
    return r
random.seed(302); fails=0; tests=0
for p in (2,3,4,5):
    for trial in range(300):
        N=2*p
        # random symplectic basis: random invertible matrix g; omega = sum g(e_{2i}) ^ g(e_{2i+1})
        while True:
            g=[random.getrandbits(N) for _ in range(N)]
            if rank(g)==N: break
        k=random.randint(0,p)
        # isotropic K: span of g(e_0), g(e_2), ..., mixed by adding multiples keeps isotropy; then quotient map
        Kb=[g[2*i] for i in range(k)]
        # linear map S -> S/K: choose random matrix with kernel exactly K: complete K to a basis, send complement to basis
        while True:
            comp=[random.getrandbits(N) for _ in range(N-k)]
            if rank(Kb+comp)==N: break
        basis=Kb+comp
        def coords(v):
            # solve v = sum c_i basis_i ; return coordinates on the complement part
            aug=[(basis[i],1<<i) for i in range(N)]; piv={}
            for bv,tag in aug:
                while bv:
                    h=bv.bit_length()-1
                    if h not in piv: piv[h]=(bv,tag); break
                    bv^=piv[h][0]; tag^=piv[h][1]
            c=0
            while v:
                h=v.bit_length()-1; bv,tag=piv[h]; v^=bv; c^=tag
            return c>>k
        img=[coords(x) for x in g]
        M=[0]*(N-k)   # matrix of the pushed bivector, alternating (N-k) x (N-k)
        for i in range(p):
            x,y=img[2*i],img[2*i+1]
            for r_ in range(N-k):
                if x>>r_&1: M[r_]^=y
                if y>>r_&1: M[r_]^=x
        tests+=1
        if rank(M)!=2*p-2*k: fails+=1
print("B. push-forward rank = 2p - 2k: %d random tests, failures: %d"%(tests,fails))
# ---------- C
def twoform(p,lam):
    """rows 0 and 1 of the code: x_a y_b z_{a+b} w_{a+lam b}; monomials as frozensets of names"""
    return {frozenset([('x',a),('y',b),('z',(a+b)%p),('w',(a+lam*b)%p)]) for a in (0,1) for b in range(p)}
def prod(Aq,Bq):
    r=set()
    for m in Aq:
        for n_ in Bq:
            if m&n_: continue
            r^={m|n_}
    return r
def lb39(p):
    h=pow(2,-1,p); out=[]
    for b in range(p):
        A=[frozenset([('y',b),('w',2*b%p)]),frozenset([('x',0),('z',(b+h)%p)]),frozenset([('x',1),('y',(b-h)%p)])]
        B=[frozenset([('w',2*b%p),('z',(b+h)%p)]),frozenset([('x',0),('z',b)]),frozenset([('x',1),('y',b)])]
        out.append((A,B))
    return out
okC=[]
for p in (5,7,11,13):
    base=lb39(p)
    tot=set()
    for A,B in base: tot^=prod(A,B)
    assert tot==twoform(p,2)
    for lam,label in ((pow(2,-1,p),'1/2'),(p-1,'-1')):
        target=twoform(p,lam); found=None
        # affine relabelings: moving groups permuted, labels l -> s_g l + t_g, x fixed or swapped
        for perm in itertools.permutations('yzw'):
            for sc in itertools.product(range(1,p),repeat=3):
                for xs in (0,1):
                    for tr in ([(0,0,0)] if True else []):
                        mp=dict(zip('yzw',zip(perm,sc)))
                        def R(v):
                            if v[0]=='x': return ('x',v[1]^xs)
                            g,s=mp[v[0]]; return (g,(s*v[1])%p)
                        tot=set()
                        for A,B in base:
                            tot^=prod([frozenset(R(v) for v in m) for m in A],[frozenset(R(v) for v in m) for m in B])
                        if tot==target: found=(perm,sc,xs); break
                    if found: break
                if found: break
            if found: break
        okC.append((p,label,found))
        print("C. p=%d lambda=%s (=%d): relabelled LB39 gives the two-row form with %d products: %s"%(p,label,lam,p,found))
