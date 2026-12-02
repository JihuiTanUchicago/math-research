# sanity: codim of V(grad f_H) by brute-force point count over F_p vs psi(H) on tiny hypergraphs
import itertools, random, math
def psi(H,V):
    best=None
    for s in range(len(V)+1):
        for S in itertools.combinations(V,s):
            S=set(S)
            if all(set(e)&S for e in H):
                val=len(S)+sum(1 for v in S if any(set(e)&S=={v} for e in H)); best=val if best is None else min(best,val)
    return best
def codim(H,V,p):
    E=len(H); cnt=0
    for x in itertools.product(range(p),repeat=len(V)):
        X=dict(zip(V,x))
        if any(all(X[v] for v in e) for e in H): continue
        # count z in F_p^E satisfying linear equations for each v
        rows=[]
        for v in V:
            row=[0]*E
            for i,e in enumerate(H):
                if v in e:
                    m=1
                    for u in e:
                        if u!=v: m*=X[u]
                    row[i]=m%p
            if any(row): rows.append(row)
        # rank mod p
        M=[r[:] for r in rows]; rk=0; col=0
        while rk<len(M) and col<E:
            piv=next((i for i in range(rk,len(M)) if M[i][col]%p),None)
            if piv is None: col+=1; continue
            M[rk],M[piv]=M[piv],M[rk]; inv=pow(M[rk][col],p-2,p)
            M[rk]=[a*inv%p for a in M[rk]]
            for i in range(len(M)):
                if i!=rk and M[i][col]: M[i]=[(a-M[i][col]*b)%p for a,b in zip(M[i],M[rk])]
            rk+=1; col+=1
        cnt+=p**(E-rk)
    return len(V)+E-math.log(cnt,p)
rng=random.Random(2)
for t in range(6):
    V=[(i,j) for i in range(3) for j in range(2)]
    H=sorted({tuple((i,rng.randrange(2)) for i in range(3)) for _ in range(rng.randint(2,5))})
    print(f"|H|={len(H)} psi={psi(H,V)} codim~(p=7)={codim(H,V,7):.2f} codim~(p=11)={codim(H,V,11):.2f}",flush=True)
print("exact stratum formula check (p=7): brute count vs sum_S (p-1)^{N-|S|} p^{E-c(S)}")
rng=random.Random(2); p=7
for t in range(6):
    V=[(i,j) for i in range(3) for j in range(2)]
    H=sorted({tuple((i,rng.randrange(2)) for i in range(3)) for _ in range(rng.randint(2,5))})
    brute=round(p**(len(V)+len(H)-codim(H,V,p))); form=0
    for s in range(len(V)+1):
        for S in itertools.combinations(V,s):
            S=set(S)
            if all(set(e)&S for e in H):
                c=sum(1 for v in S if any(set(e)&S=={v} for e in H)); form+=(p-1)**(len(V)-len(S))*p**(len(H)-c)
    print(len(H),brute,form,brute==form)
