# Top-window mass of polynomial-size DNFs of clique indicators: D = OR of L uniformly random K_s indicators, s = k - j.
# Poisson model a-bar(i) = 1 - exp(-Lambda(i)), Lambda(i) = L E_r[p^(C(s,2) - C(r,2))], r ~ Hypergeom(n, s, i).
# Top-window part = sum_{v > v_c} c_v [k]_v/[n]_v = a-bar(k) - P_{v_c}[a-bar](k) (Newton through 0..v_c), v_c from Lemma LAYERS.
# Compare with CLIQUE_s (L = C(n, s), all terms).
import mpmath as mp, math
mp.mp.dps=400
def hyp(n,t,i,r): return mp.binomial(t,r)*mp.binomial(n-t,i-r)/mp.binomial(n,i)
def newton_top(a,k,vc):
    # a(k) - P(k), P interpolating a at 0..vc (Newton forward differences)
    d=list(a[:vc+1]); coef=[]
    for u in range(vc+1):
        coef.append(d[0]); d=[d[i+1]-d[i] for i in range(len(d)-1)]
    P=sum(mp.binomial(k,u)*coef[u] for u in range(vc+1))
    return a[k]-P
p=mp.mpf(1)/2
for n,t,vc in [(10**4,23,18),(10**6,35,30)]:
    N=n*(n-1)//2; k=t
    for j in range(4):
        s=k-j
        for name,L in [("L=n^2",mp.mpf(n)**2),("L=n^4",mp.mpf(n)**4),("CLIQUE_s (L=C(n,s))",mp.binomial(n,s))]:
            Lam=[L*sum(hyp(n,s,i,r)*p**(mp.binomial(s,2)-mp.binomial(r,2)) for r in range(0,min(i,s)+1)) for i in range(k+1)]
            a=[-mp.expm1(-x) for x in Lam]
            top=newton_top(a,k,vc)
            print(f"n={n:.0e} k={k} v_c={vc} s={s}: {name}: a(0)={mp.nstr(a[0],3)} a(k)={mp.nstr(a[k],3)} top-window mass={mp.nstr(top,3)}  N*|top|={mp.nstr(abs(top)*N,3)}",flush=True)
