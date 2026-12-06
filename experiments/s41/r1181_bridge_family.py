# Round 1181 (part 3): explicit bridge family. A_N = complete (k-1)-partite graph with one part of size N containing a
# and k-2 singleton parts; B_N a disjoint copy containing b; P_N = A_N + B_N + edge ab. chi(P_N) = k-1.
# Exact C_P by enumeration of colourings (definition in r1181_pattern_sup.py), compared with (alpha/x)^N.
import numpy as np, itertools
def cp(nv,E,k,alpha):
    q=k-2; K=q+1; x=(1-alpha)/q; w=np.array([alpha]+[x]*q); h=1-alpha**2-q*x**2
    C=np.array(list(itertools.product(range(K),repeat=nv)),dtype=np.int8); W=np.prod(w[C],axis=1)
    viol=np.zeros(len(C),np.int16); S={}
    for e in E: S[e]=(C[:,e[0]]==C[:,e[1]]); viol+=S[e]
    hom=W[viol==0].sum()
    num=sum(W[(viol==1)&(C[:,e[0]]==0)&(C[:,e[1]]==0)].sum() for e in E)
    return (num/alpha**2)/(len(E)*hom/h), x
def bridge(N,k):
    def block(off):
        big=list(range(off,off+N)); sing=list(range(off+N,off+N+k-2)); E=[]
        for u in big:
            for s in sing: E.append((u,s))
        for i in range(len(sing)):
            for j in range(i+1,len(sing)): E.append((sing[i],sing[j]))
        return big[0],E,N+k-2
    a,EA,na=block(0); b,EB,nb=block(na)
    return na+nb, EA+EB+[(a,b)]
out=[]
for k,alpha,Ns in [(4,0.5,[1,2,3,4,5]),(5,0.5,[1,2])]:
    for N in Ns:
        nv,E=bridge(N,k); c,x=cp(nv,E,k,alpha)
        out.append(f"k={k} alpha={alpha} N={N} |P|={nv} e(P)={len(E)}: C_P={c:.3f}; (alpha/x)^N={ (alpha/x)**N:.1f}; C_P*e(P)/(alpha/x)^N={c*len(E)/(alpha/x)**N:.3f}")
        print(out[-1],flush=True)
open('r1181_bridge_out.txt','w').write("\n".join(out)+"\n")
