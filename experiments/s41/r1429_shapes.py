# Round 1429: certificate shapes at threshold density. For a certificate family of shape H (v vertices, e edges),
# mu_H = (number of copies) p^e and R_H = max over j-subsets S of V(H) of [k]_j/[n]_j p^(-e_H(S)) (dominant term).
# Shapes: K_k minus d edges (d = 0..3, edges removed at one vertex), triangle path on k vertices (2k-3 edges),
# K_j for j < k, K_k plus one pendant vertex of degree r.
from mpmath import mp, mpf, log, binomial, log10
mp.dps=40
def lff(x,a):
    s=mpf(0)
    for i in range(a): s+=log(mpf(x)-i)
    return s
def run(bits):
    n=mpf(2)**bits; k=int(round(float(log(n)))); E=k*(k-1)//2
    lp=-(lff(n,k)-lff(k,k))/E
    lC=lambda v: lff(n,v)-lff(v,v)
    out=[]
    for d in range(4):
        mu=lC(k)+log(binomial(k-1,d))+lp*(E-d)          # copies with the d missing edges at one vertex
        R=lff(k,k)-lff(n,k)-lp*(E-d)                      # S = V(H) inside K
        out.append((f"K_k minus {d} edges",mu,R))
    e=2*k-3
    mu=lC(k)+lp*e; R=max(lff(k,j)-lff(n,j)-lp*(2*j-3) for j in range(3,k+1))
    out.append(("triangle path",mu,R))
    for j in (k//2,k-1):
        mu=lC(j)+lp*(j*(j-1)//2); R=lff(k,j)-lff(n,j)-lp*(j*(j-1)//2)
        out.append((f"K_{j}",mu,R))
    for r in (2,k//2):
        mu=lC(k)+log(n-k)+log(binomial(k,r))+lp*(E+r); R=lff(k,k)-lff(n,k)-lp*E
        out.append((f"K_k + pendant deg {r}",mu,R))
    return k,float(lp/log(10)),[(s,float(m/log(10)),float(R/log(10)),float((m+R)/log(10))) for s,m,R in out]
for bits in (64,256):
    k,lp,rows=run(bits)
    print(f"n=2^{bits} k={k} log10 p={lp:.3f}")
    for s,m,R,t in rows: print(f"  {s:24s} log10 mu={m:9.2f} log10 R={R:9.2f} log10 mu*R={t:9.2f}")
