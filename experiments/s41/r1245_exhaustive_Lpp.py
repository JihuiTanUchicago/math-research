# Round 1244: exhaustive test of Conjecture C1243 on all monotone Boolean functions of M <= 6 variables.
# phi(q) = sum_k c_k q^k (1-q)^(M-k), c_k = #{x : |x| = k, g(x) = 1}. Ratio R(g, q) = |phi''| q (1-q) / (phi' sqrt(M log(e/phi')))
# over a q grid; report max R per M and the maximising function's level counts.
import numpy as np, math, time
def monotone(M):
    fs=[np.array([0,1],dtype=np.uint64)]  # M = 0: constant functions on 1 point (bit 0)
    for m in range(1,M+1):
        prev=fs[-1]; sh=1<<(m-1)
        A=prev[:,None]; B=prev[None,:]
        ok=(A & ~B)==0                      # f0 <= f1
        i,j=np.nonzero(ok)
        fs.append(prev[i] | (prev[j]<<np.uint64(sh)))
    return fs[M]
out=[]; qs=np.linspace(0.01,0.99,197)
for M in range(1,7):
    t0=time.time(); F=monotone(M); P=1<<M
    lv=np.array([bin(x).count('1') for x in range(P)])
    C=np.zeros((len(F),M+1),dtype=np.int64)
    for x in range(P):
        C[:,lv[x]]+=((F>>np.uint64(x))&np.uint64(1)).astype(np.int64)
    C=np.unique(C,axis=0)
    best=(0,None,None)
    for q in qs:
        k=np.arange(M+1)
        base=q**k*(1-q)**(M-k)
        d1=base*(k/q-(M-k)/(1-q))
        d2=base*((k/q-(M-k)/(1-q))**2-k/q**2-(M-k)/(1-q)**2)
        ph1=C@d1; ph2=C@d2
        ok=ph1>1e-12
        R=np.zeros(len(C)); L=1+np.maximum(0,np.log(M/ph1[ok]**2)); R[ok]=np.abs(ph2[ok])*q*(1-q)/(ph1[ok]*np.sqrt(M*L))
        i=int(np.argmax(R))
        if R[i]>best[0]: best=(R[i],q,C[i].tolist())
    line=f"M={M}: {len(F)} monotone functions, {len(C)} distinct level-count vectors; max ratio R = {best[0]:.4f} at q = {best[1]:.3f}, counts {best[2]} ({time.time()-t0:.1f}s)"
    out.append(line); print(line,flush=True)
open('experiments/s41/r1245_exh_out.txt','w').write("\n".join(out)+"\n")
