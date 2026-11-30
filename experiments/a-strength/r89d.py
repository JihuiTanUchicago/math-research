import json, time, sys, itertools
exec(open('r89.py').read().split("\nif __name__=='__main__':")[0])
quad9=[(1<<i)|(1<<j) for i in range(9) for j in range(i+1,9)]
def ann2(G):
    cols=[mul({q},G) for q in quad9]
    monos=sorted(set().union(*cols)) if any(cols) else []; idx={m:i for i,m in enumerate(monos)}
    vecs=[sum(1<<idx[m] for m in P) for P in cols]
    basis=[]; ker=[]
    for n,v in enumerate(vecs):
        comb=1<<n
        for bv,bc in basis:
            if v&(bv&-bv): v^=bv; comb^=bc
        if v: basis.append((v,comb))
        else: ker.append(comb)
    return ker
def solveY(X,G):
    # Y with X*Y = G
    eq={}
    for n,q in enumerate(quad9):
        for m in mul({q},X): eq[m]=eq.get(m,0)^(1<<(n+1))
    for m in G: eq[m]=eq.get(m,0)^1
    piv={}
    for v in eq.values():
        while v>1:
            h=v.bit_length()-1
            if h in piv: v^=piv[h]
            else: piv[h]=v; break
        if v==1: return False
    return True
def is_product(G):
    if not G: return True,0
    ker=ann2(G); d=len(ker)
    if d>18: return None,d
    for s in range(1,1<<d):
        comb=0
        for i in range(d):
            if (s>>i)&1: comb^=ker[i]
        X={quad9[n] for n in range(36) if (comb>>n)&1}
        if solveY(X,G): return True,d
    return False,d
if __name__=='__main__':
    assert is_product(mul({3,12},{48,192,5}))[0]==True and is_product({0b1111,0b11110000})[0]==False
    t0=time.time(); stats={}; surv=[]
    prs=list(itertools.combinations(range(4),2))
    for ri,K in enumerate(reps):
        B=[K[0],K[1],next(v for v in K if v not in (K[0],K[1],K[0]^K[1]))]
        Tc,L=coordinatise(Torig,B+[1<<10]); Lm=sum(1<<i for i in L); Wv=[i for i in range(NVV) if not (Lm>>i)&1]
        remap=lambda m: sum(1<<Wv.index(i) for i in range(NVV) if (m>>i)&1)
        for c in range(1,64):
            pi=[[0]*4 for _ in range(4)]
            for n,(j,k) in enumerate(prs):
                if (c>>n)&1: pi[j][k]=pi[k][j]=1
            form=lambda x,y: sum(pi[i][j] for i in range(4) for j in range(4) if (x>>i)&1 and (y>>j)&1)&1
            space=[1,2,4,8]; M=[]; ok=True
            while space:
                x=space.pop(0); k=next((i for i,y in enumerate(space) if form(x,y)),None)
                if k is None: ok=False; break
                y=space.pop(k); M+=[x,y]
                space=[v^(x if form(v,y) else 0)^(y if form(v,x) else 0) for v in space]
            if not ok: continue
            Tn=recoordk(Tc,L,M)
            D0=[set() for _ in range(4)]
            for m in Tn:
                if bin(m&Lm).count('1')==1: xor(D0[L.index((m&Lm).bit_length()-1)],m&~Lm)
            G=set()
            for i in range(2):
                for x in mul(D0[2*i],D0[2*i+1]): xor(G,x)
            r,d=is_product({remap(m) for m in G})
            key=(ri,r,d); stats[key]=stats.get(key,0)+1
            if r is not False: surv.append((ri,c,M,r,d,len(G)))
        print('rep',ri,'%.0fs'%(time.time()-t0),flush=True)
        if time.time()-t0>230: break
    for k in sorted(stats,key=str): print(k,stats[k])
    json.dump(surv,open('r89_hyp_surv.json','w')); print('hyperbolic order-zero survivors:',len(surv))
