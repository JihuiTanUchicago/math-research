# Round 1219: exact sunflower formula on VTW (Lemma SFV). Sunflower: core K = triangle (c0,c1,c2), petals: private vertex z_i
# joined to c0 and c1. Labels uniform on Z_p blobs; edge probability between blobs = p1 * A[label,label].
# (i) petal pair j = (z, c0): creation = Pr[K|L] * p1*A[z,c1] * F, F = prod_{other petals}(1 - p1^2 A[z',c0]A[z',c1]),
#     F depends only on core labels (c0, c1) once z' are averaged: common to both types given the core labels.
#     Conditional ratio rho(y) for core labels c0 -> 0, c1 -> y (y in edge orbital, triangle closable):
#     rho(y) = mean_{x non-edge orbital of 0} A[x,y] / mean_{x edge orbital of 0} A[x,y].
#     Sunflower constant (petal positions) = sum_y w(y) E[F|y] rho_num(y) / sum_y w(y) E[F|y] rho_den(y) <= max_y rho(y).
# (ii) core pair j = (c0, c1): creation = Pr[K - j] * (1 - prod_i (1 - p1^2 codeg-term)); ratio <= max(1, codeg ratio).
import numpy as np
from sympy import primitive_root
def host(p,d):
    g=primitive_root(p); cls=[sorted(set((pow(g,c,p)*pow(g,d*i,p))%p for i in range((p-1)//d))) for c in range(d)]
    S=set(range(1,p))-set(cls[0]); A=np.zeros((p,p))
    for x in range(p):
        for s in S: A[x,(x+s)%p]=1
    return A,sorted(S),cls[0]
out=[]
for p,d in [(61,6),(89,4),(97,6),(109,6),(233,4)]:
    A,E,N=host(p,d)
    tri=A@A  # tri[0,y] = codegree of 0 and y
    rhos=[]; num={}; den={}
    for y in E:
        if A[0].dot(A[y])==0: continue  # need c2 adjacent to both for the triangle core
        nm=np.mean([A[x,y] for x in N]); dn=np.mean([A[x,y] for x in E if x!=y])
        rhos.append(nm/dn); num[y]=nm; den[y]=dn
    cod_e=np.mean([tri[0,y] for y in E]); cod_n=np.mean([tri[0,x] for x in N])
    line=f"p={p} d={d}: petal-pair conditional ratio rho(y): max={max(rhos):.4f} min={min(rhos):.4f}; codegree ratio non-edge/edge={cod_n/cod_e:.4f}"
    for p1 in (0.3,0.6):
        for s in (2,8,32):
            w={y:A[0].dot(A[y]) for y in num}   # Pr[K|L] weight: number of c2 completions
            EF={y:np.mean([1-p1**2*A[z,0]*A[z,y] for z in range(p)])**(s-1) for y in num}
            Cp=sum(w[y]*EF[y]*num[y] for y in num)/sum(w[y]*EF[y]*den[y] for y in num)
            a=p1**2*cod_n/p; b=p1**2*cod_e/p
            Cc=(1-(1-a)**s)/(1-(1-b)**s)
            line+=f"\n   p1={p1} s={s}: petal constant={Cp:.4f}, core constant={Cc:.4f}"
    out.append(line); print(line,flush=True)
open('experiments/s41/r1219_out.txt','w').write("\n".join(out)+"\n")
