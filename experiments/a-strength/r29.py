# Independent numerical test of the "product-ideal quotient compression" lemma from the pasted ChatGPT round.
# Setting: V = D + X over F2.  R_j in Lambda^2(D).  I_R = sum_j R_j ^ Lambda^2(V).
# Given T = sum_i L_i M_i + sum_j R_j S_j with L_i, M_i in Lambda^2(D_H), dim D_H small:
#   X0 = minimal X-support of T modulo I_R;  rho = id_D + projection X -> X0.
# Claim: T + sum_i rho(L_i) rho(M_i) lies in I_R, and X0 is inside pr_X(D_H).
from dc import *
import random, itertools
rng=random.Random(29)
def wedge(A,B):
    out=set()
    for a in A:
        for b in B:
            if a&b==0: out^={a|b}
    return out
def rand_form(vecs,deg,rng,n):
    # random element of Lambda^deg(span vecs): random sum of wedge products of the given vectors
    out=set()
    for c in itertools.combinations(range(len(vecs)),deg):
        if rng.random()<0.5:
            t={0}
            for i in c: t=mul_lin(t,vecs[i])
            out^=t
    return out
def span_reduce(vectors):
    # row-reduce a list of ints (bit vectors); return basis dict pivot->vec
    piv={}
    for v in vectors:
        while v:
            h=v.bit_length()-1
            if h in piv: v^=piv[h]
            else: piv[h]=v; break
    return piv
def in_span(v,piv):
    while v:
        h=v.bit_length()-1
        if h in piv: v^=piv[h]
        else: return False
    return True
def run(n,dD,r_a,r_b,dH):
    # coordinates: D = first dD coords, X = the rest
    Dv=[1<<i for i in range(dD)]; N=n
    mon4=[sum(1<<i for i in c) for c in itertools.combinations(range(N),4)]; idx={m:i for i,m in enumerate(mon4)}
    def vec(T):
        v=0
        for m in T: v|=1<<idx[m]
        return v
    Rs=[]
    while len(Rs)<r_b:
        R=rand_form(Dv,2,rng,N)
        if R: Rs.append(R)
    # hidden low-dimensional space D_H (random vectors of V)
    DH=[rng.randrange(1,1<<N) for _ in range(dH)]
    Ls=[rand_form(DH,2,rng,N) for _ in range(r_a)]; Ms=[rand_form(DH,2,rng,N) for _ in range(r_a)]
    mon2=[(1<<i)|(1<<j) for i in range(N) for j in range(i)]
    Ss=[{m for m in mon2 if rng.random()<0.5} for _ in range(r_b)]
    T=set()
    for L,M in zip(Ls,Ms): T^=wedge(L,M)
    for R,S in zip(Rs,Ss): T^=wedge(R,S)
    # ideal I_R as span of R_j ^ (basis 2-monomials)
    ideal=span_reduce([vec(wedge(R,{m})) for R in Rs for m in mon2])
    # reduce T modulo the ideal to a canonical representative, then X-support of the class:
    # minimal X0 such that class has a representative in Lambda(D + X0).  Compute as: smallest X0 with
    # T in I_R + Lambda^4(D+X0).  Search by eliminating X-directions via contractions on the quotient:
    # X-support = span of all vectors obtained by contracting the class with 3 dual vectors... we use a direct method:
    # for a candidate subspace, test membership. Start from X and greedily try to drop to the support computed
    # from contraction of the class representative family {T + I_R}: support = intersection over representatives is
    # hard in general, so we compute it exactly by linear algebra on the graded pieces.
    Xc=list(range(dD,N)); xm=sum(1<<i for i in Xc); dm=(1<<dD)-1
    # graded pieces: write T = sum over x-monomials mu of c_mu (x) mu, c_mu in Lambda^{4-|mu|}(D).
    # modulo I_R the coefficient spaces are Lambda^j(D)/J_j.  A class is determined by the images of c_mu.
    def Jspan(j):
        if j<2: return {}
        monD=[sum(1<<i for i in c) for c in itertools.combinations(range(dD),j-2)]
        gens=[]
        for R in Rs:
            for m in monD:
                w=wedge(R,{m})
                if w: gens.append(w)
        monj=[sum(1<<i for i in c) for c in itertools.combinations(range(dD),j)]; ij={m:i for i,m in enumerate(monj)}
        return span_reduce([sum(1<<ij[m] for m in g) for g in gens]),ij
    Js={j:Jspan(j) for j in range(5)}
    def coeff_class(c,j):
        # canonical form of c in Lambda^j(D)/J_j as an int
        if j<2:
            return tuple(sorted(c))
        piv,ij=Js[j]; v=0
        for m in c: v^=1<<ij[m]
        while True:
            ch=False
            for h in sorted(piv,reverse=True):
                if v>>h&1: v^=piv[h]; ch=True
            if not ch: break
        return v
    # for each coefficient-degree j, T_j = sum_mu c_mu (x) mu is an element of (Lambda^j D / J_j) (x) Lambda^{4-j}(X).
    # Its X-support: choose a basis of the coefficient quotient, expand, take supports of the resulting X-forms.
    comps={}
    for m in T:
        comps.setdefault(m&xm,set()).symmetric_difference_update({m&dm})
    supp=[]
    def add(v):
        for b in supp: v=min(v,v^b)
        if v: supp.append(v)
    for j in range(5):
        # collect x-monomials of degree 4-j with their coefficient class
        forms={}   # key: basis functional index -> X-form (set of x-monomials)
        for mu,c in comps.items():
            if pc(mu)!=4-j: continue
            cl=coeff_class(c,j)
            if j<2:
                for dmon in cl: forms.setdefault(('m',dmon),set()).add(mu)
            else:
                b=0
                while cl:
                    if cl&1: forms.setdefault(('q',b),set()).add(mu)
                    cl>>=1; b+=1
        for f in forms.values():
            f2={m>>dD for m in f}
            if 4-j==0: continue
            for v in support(f2,N-dD): add(v<<dD)
    X0=supp
    XH=rank_basis([v&xm for v in DH if v&xm])
    inside=len(rank_basis(XH+X0))==len(XH)
    # projection rho: identity on D + X0, kills a complement of X0 in X
    B=complete([1<<i for i in range(dD)]+X0,N); L=inverse_coords(B,N); k0=dD+len(X0)
    def rho_vec(j):
        # image of e_j: coordinates in basis B, drop the complement part, map back
        c=L[j]; g=0
        for t in range(k0):
            if c>>t&1: g^=B[t]
        return g
    rho=[rho_vec(j) for j in range(N)]
    T2=set(T)
    for Lf,Mf in zip(Ls,Ms): T2^=wedge(transform(Lf,rho),transform(Mf,rho))
    ok=in_span(vec(T2),ideal)
    return ok,inside,len(X0),len(XH)
res=[]
for trial in range(60):
    n=rng.choice([9,10,11]); dD=rng.choice([3,4,5]); ra=rng.choice([1,2]); rb=rng.choice([1,2]); dH=rng.choice([3,4])
    res.append(run(n,dD,ra,rb,dH))
print("trials",len(res),"compressed identity holds:",sum(r[0] for r in res),"X0 inside pr_X(D_H):",sum(r[1] for r in res))
print("dim X0 vs dim pr_X(D_H), first 12:",[(r[2],r[3]) for r in res[:12]])
