# Round 1174: host-domination ratios C_P = avg over giant-internal pairs of copies of pattern P created
# / avg over host pairs, on the giant-part witness, for small patterns with clique number <= 3 < k - 1.
import numpy as np
rng=np.random.default_rng(1174)
def run(m,k,alpha,p,T=6,S=400):
    acc={}
    for t in range(T):
        perm=rng.permutation(m); lab=np.empty(m,int); big=int(alpha*m)
        lab[perm[:big]]=0; lab[perm[big:]]=1+np.arange(m-big)%(k-2)
        inter=lab[:,None]!=lab[None,:]
        A=np.triu((rng.random((m,m))<p)&inter,1); A=A|A.T; Ai=A.astype(np.int64)
        deg=Ai.sum(1); A2=Ai@Ai; A3=A2@Ai
        def created(a,b):
            c=int(A2[a,b]); common=np.nonzero(A[a]&A[b])[0]
            P3=int(deg[a]+deg[b])                      # 2-edge paths using ab
            C4=int(A3[a,b]-(deg[a]+deg[b]-0)*0)        # 3-edge paths a..b (a,b non-adjacent so no degeneracy except x=y impossible)
            dia_shared=c*(c-1)//2                      # ab is the shared edge of two triangles
            dia_side=int(sum(A2[a,x]-1+A2[b,x]-1 for x in common))  # ab a side edge
            K13=int(deg[a]*(deg[a]-1)//2+deg[b]*(deg[b]-1)//2)      # stars K_{1,3} with ab as an edge
            return {"P3 (path, 2 edges)":P3,"triangle":c,"C4":C4,"diamond (K4 minus edge)":dia_shared+dia_side,"star K_{1,3}":K13}
        G=[(a,b) for a in range(m) for b in range(a+1,m) if lab[a]==lab[b]==0]
        H=[(a,b) for a in range(m) for b in range(a+1,m) if inter[a,b] and not A[a,b]]
        for name,lst in (("G",G),("H",H)):
            for i in rng.integers(0,len(lst),S):
                for key,val in created(*lst[i]).items():
                    acc.setdefault((key,name),[]).append(val)
    keys=sorted(set(k for k,_ in acc))
    return {kname: np.mean(acc[(kname,"G")])/np.mean(acc[(kname,"H")]) for kname in keys}
out=[]
for m,k,alpha,p in [(100,6,0.5,0.6),(100,8,0.5,0.6),(150,6,0.6,0.6)]:
    r=run(m,k,alpha,p)
    out.append(f"m={m} k={k} alpha={alpha} p={p}: "+"; ".join(f"{a}: {b:.2f}" for a,b in r.items()))
    print(out[-1],flush=True)
open('r1174_out.txt','w').write("\n".join(out)+"\n")
