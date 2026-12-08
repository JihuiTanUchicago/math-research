"""Round 1502: cubic analogue of MIXED-PIVOT. For a cubic form C = sum c_ijk x_i x_j x_k over F2 on n variables and a
   s-random set T, let M_T = sum_{i in T} C_i (C_i the slice matrix (c_ijk)_jk) restricted to T, X_T = rank(M_T)/2
   (this is the quantity in R512 (ii) with h = indicator of T, s = 2p(1 - p)). For random cubics, exact enumeration over
   T gives the largest tau such that X_T >=_st Bin(tau, s^3) on a grid of s, compared with nu = maximum number of pairwise
   disjoint monomials and with rho = rank(M_V)/2 on the full set."""
import itertools, random
def rank_rows(rows,nbits):
    rows=list(rows); r=0
    for bit in range(nbits):
        p=next((i for i in range(r,len(rows)) if rows[i]>>bit&1),None)
        if p is None: continue
        rows[r],rows[p]=rows[p],rows[r]
        for i in range(len(rows)):
            if i!=r and rows[i]>>bit&1: rows[i]^=rows[r]
        r+=1
    return r
def XT(mons,n,T):
    M=[0]*n
    for (i,j,k) in mons:
        for a,b,c in ((i,j,k),(j,i,k),(k,i,j)):
            if T>>a&1 and T>>b&1 and T>>c&1:
                M[b]^=1<<c; M[c]^=1<<b
    idx=[x for x in range(n) if T>>x&1]
    rows=[sum(1<<t for t,y in enumerate(idx) if M[x]>>y&1) for x in idx]
    return rank_rows(rows,len(idx))//2
def nu(mons):
    best=0
    for k in range(len(mons),0,-1):
        for sub in itertools.combinations(mons,k):
            vs=[v for m in sub for v in m]
            if len(set(vs))==3*k: return k
    return 0
def binom_tail(t,s3,j):
    from math import comb
    return sum(comb(t,i)*s3**i*(1-s3)**(t-i) for i in range(j,t+1))
if __name__ == "__main__":
    random.seed(1502); rows=[]
    for trial in range(40):
        n=random.choice([6,7,8,9]); m=random.choice([2,3,4,6,8,12])
        triples=list(itertools.combinations(range(n),3)); mons=random.sample(triples,min(m,len(triples)))
        H={}
        for T in range(1<<n):
            key=(bin(T).count('1'),XT(mons,n,T)); H[key]=H.get(key,0)+1
        full=XT(mons,n,(1<<n)-1); maxX=max(x for (_,x) in H)
        tau=0
        for t in range(1,maxX+3):
            ok=True
            for s in [0.05*i for i in range(1,21)]:
                P=[0.0]*(n+2)
                for (sz,x),c in H.items(): P[x]+=c*s**sz*(1-s)**(n-sz)
                tails=[sum(P[j:]) for j in range(n+2)]
                if any(tails[j] < binom_tail(t,s**3,j)-1e-12 for j in range(1,t+1)): ok=False; break
            if ok: tau=t
            else: break
        rows.append((n,len(mons),nu(mons),full,maxX,tau))
    print("n monomials nu rho_full maxX tau  (tau = largest t with X_T >=_st Bin(t, s^3) on the s grid)")
    for r in rows: print("%d %d %d %d %d %d"%r)
    print("tau >= nu in %d/%d; tau >= rho_full in %d/%d; tau >= maxX in %d/%d"%(sum(r[5]>=r[2] for r in rows),len(rows),sum(r[5]>=r[3] for r in rows),len(rows),sum(r[5]>=r[4] for r in rows),len(rows)))
