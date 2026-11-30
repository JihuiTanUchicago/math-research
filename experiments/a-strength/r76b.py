# Round 76b: order-one linear test for all (f, pi) passing first order.
# Unknowns A^1_i, B^1_i in Lsp (x) W.  Equations: T^(2) = sum l_i B^1_i + m_i A^1_i, and
# sum A^0_i B^1_i + A^1_i B^0_i = 0.
import itertools, json, time, sys
exec(open('r76.py').read().split("pairs=list")[0])
pairs=list(itertools.combinations(range(6),2))
def symp_basis(pi):
    # find N (rows = vectors n_a in F2^6, as masks) with n_{2i}^T pi n_{2i+1} = 1, other pairings 0:
    # i.e. N pi N^T = J.  We need pi = N'^T J N'  => N' = (N^{-1}) ... handle by returning N with N pi N^T = J
    d=6; rows=[sum(pi[i][j]<<j for j in range(d)) for i in range(d)]
    def form(a,b):
        s=0
        for i in range(d):
            if (a>>i)&1: s^=bin(rows[i]&b).count('1')&1
        return s
    space=[1<<i for i in range(d)]; out=[]
    while space:
        a=space.pop(0)
        k=next(i for i,b in enumerate(space) if form(a,b))
        b=space.pop(k)
        out+= [a,b]
        space=[v^(a if form(v,b) else 0)^(b if form(v,a) else 0) for v in space]
    return out
def inv_T(rows,d=6):
    # inverse of matrix with given rows (masks), return rows of inverse
    aug=[(rows[i],1<<i) for i in range(d)]
    for c in range(d):
        p=next(i for i in range(c,d) if (aug[i][0]>>c)&1)
        aug[c],aug[p]=aug[p],aug[c]
        for i in range(d):
            if i!=c and (aug[i][0]>>c)&1: aug[i]=(aug[i][0]^aug[c][0],aug[i][1]^aug[c][1])
    return [a[1] for a in aug]
def consistent(eqs):
    piv={}
    for v in eqs:
        while v>1:
            h=v.bit_length()-1
            if h in piv: v^=piv[h]
            else: piv[h]=v; break
        if v==1: return False
    return True
def test(f,comb,verbose=False):
    y=f.bit_length()-1
    Tf=subst(T,y,f); L=Kstar+[y]
    pi=[[0]*6 for _ in range(6)]
    for n,(j,k) in enumerate(pairs):
        if (comb>>n)&1: pi[j][k]=pi[k][j]=1
    Nr=symp_basis(pi)             # N pi N^T = J, rows n_a
    # D_a = sum_j (n_a)_j C_j  works: sum_i D_{2i} D_{2i+1} = sum_{j<k} (N^T J N)_{jk} C_j C_k -- need N^T J N = pi.
    # We have N pi N^T = J  =>  pi = N^{-1} J N^{-T}; so use N' = N^{-T}... N'^T J N' = N^{-1} J N^{-T} = pi. ok
    Ninv=inv_T(Nr)                # rows of N^{-1}
    Np=[sum(((Ninv[j]>>a)&1)<<j for j in range(6)) for a in range(6)]   # rows of N^{-T}: (N^{-T})_{a j} = (N^{-1})_{j a}
    # coordinates: e_j = sum_a N'_{a j} lm_a ; substitute variable L[j] := sum_a N'_{aj} L[a]
    Tn=set(Tf)
    # simultaneous substitution via temp: do it monomial-wise
    out=set()
    Lm=sum(1<<i for i in L)
    img=[sum(1<<L[a] for a in range(6) if (Np[a]>>j)&1) for j in range(6)]
    for m in Tn:
        P={m&~Lm}
        for j in range(6):
            if (m>>L[j])&1: P=mul(P,lin(img[j]))
        for x in P: xor(out,x)
    Tn=out
    if any(not (m&Lm) for m in Tn): return 'notkiller'
    Wv=[i for i in range(N) if not (Lm>>i)&1]
    # degree-0 quadrics: partner[a] = quadric multiplying form a ; T^(1) = sum_a lm_a * Dp_a
    D0=[set() for _ in range(6)]
    T2={}
    for m in Tn:
        c=bin(m&Lm).count('1')
        if c==1: xor(D0[L.index((m&Lm).bit_length()-1)],m&~Lm)
        elif c==2: T2[m]=1
    # check first order: sum_i D0[2i] D0[2i+1] = 0
    S=set()
    for i in range(3):
        for x in mul(D0[2*i],D0[2*i+1]): xor(S,x)
    if S: return 'first-order-fail'
    # unknowns: Q_a^1 (the degree-1 part of the quadric multiplying form a), monomial L[c] w
    unk=[(a,c,w) for a in range(6) for c in range(6) for w in Wv]
    eq={}
    for n,(a,c,w) in enumerate(unk):
        bit=1<<(n+1)
        if c!=a:
            m=(1<<L[a])|(1<<L[c])|(1<<w); eq[m]=eq.get(m,0)^bit
        # syzygy: Q_a pairs with Q_{a^1}: term Q_a^1 * Q_{a^1}^0
        for q in D0[a^1]:
            if not (q>>w)&1:
                m=(1<<L[c])|(1<<w)|q; key=('s',m); eq[key]=eq.get(key,0)^bit
    for m in T2: eq[m]=eq.get(m,0)^1
    return 'pass' if consistent(list(eq.values())) else 'order1-fail'
if __name__=='__main__':
    first=json.load(open('r76_first.json'))
    t0=time.time(); stats={}; passed=[]
    # recompute kernels to enumerate all nondegenerate pi per f
    for c,f,kd,nd,ex in first:
        y=f.bit_length()-1; Tf=subst(T,y,f); L=Kstar+[y]; Lm=sum(1<<i for i in L)
        C=[set() for _ in L]
        for m in Tf:
            if bin(m&Lm).count('1')==1: xor(C[L.index((m&Lm).bit_length()-1)],m&~Lm)
        prods=[mul(C[j],C[k]) for j,k in pairs]
        monos=sorted(set().union(*prods)); idx={m:i for i,m in enumerate(monos)}
        cols=[sum(1<<idx[m] for m in P) for P in prods]
        basis=[]; ker=[]
        for n,v in enumerate(cols):
            comb=1<<n
            for bv,bc in basis:
                if v&(bv&-bv): v^=bv; comb^=bc
            if v: basis.append((v,comb))
            else: ker.append(comb)
        for s in range(1,1<<len(ker)):
            comb=0
            for i in range(len(ker)):
                if (s>>i)&1: comb^=ker[i]
            pi=[[0]*6 for _ in range(6)]
            for n,(j,k) in enumerate(pairs):
                if (comb>>n)&1: pi[j][k]=pi[k][j]=1
            if rank_alt(pi)!=6: continue
            r=test(f,comb); stats[r]=stats.get(r,0)+1
            if r=='pass': passed.append((f,comb))
        if time.time()-t0>230: print('TIME OUT at c',c); break
    print(stats,'%.0fs'%(time.time()-t0))
    json.dump(passed,open('r76_pass1.json','w'))
