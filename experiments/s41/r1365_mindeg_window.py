# Thread C (item 79): top-window U-tail of the min-degree statistic m = [min degree >= theta] at the B' scale.
# NEWTON' (R377): E[Tail_{v0} | |K| = k] = a(k) - P_{v0-1}[a](k), a(i) = E m(W + E(V)), |V| = i uniform, W ~ G(n, p').
# Top window (Section 202): sum_{v > v_c} c_v [k]_v/[n]_v = a(k) - P_{v_c}[a](k).
# Model: degrees independent (as in R405/R406): a(i) = Q0^(n-i) * Qi^i, Q0 = P[Bin(n-1,p') >= th], Qi = P[(i-1) + Bin(n-i,p') >= th].
import mpmath as mp, math
mp.mp.dps=80
def binsf(th,N,p):  # P[Bin(N,p) >= th], exact
    th=max(th,0)
    if th>N: return mp.mpf(0)
    p=mp.mpf(p); return mp.fsum(mp.binomial(N,j)*p**j*(1-p)**(N-j) for j in range(th,N+1))
def newton_extrap(a,deg,x):   # interpolant through (0..deg, a) evaluated at x
    d=list(a[:deg+1]); tot=mp.mpf(0); coef=mp.mpf(1)
    for u in range(deg+1):
        tot+=coef*d[0]; d=[d[j+1]-d[j] for j in range(len(d)-1)]; coef=coef*(x-u)/(u+1)
    return tot
def omega_t(n,p):
    k=2
    while mp.binomial(n,k+1)*mp.mpf(p)**math.comb(k+1,2)>=1: k+=1
    return k
print("n  k  v_c  theta*  adv=a(k)-a(0)  top-window tail  tail*N  full tail v0=5")
for n in [100,200,400,800]:
    p=0.5; N=n*(n-1)//2; k=omega_t(n,p); dstar=math.comb(k,2)*(1-p)/N; pp=p-dstar
    best=None
    for th in range(int(0.35*n),int(0.6*n)):
        Q0=binsf(th,n-1,pp)
        a=[Q0**(n-i)*binsf(th-(i-1) if i>0 else th,n-i if i>0 else n-1,pp)**i if i>0 else Q0**n for i in range(k+1)]
        X=binsf(th,n-1,p)**n
        adv=a[k]-X
        if best is None or adv<best[0]: best=(adv,th,a)
    adv,th,a=best
    for vc in [k-6,k-4]:
        tail=a[k]-newton_extrap(a,vc,k)
        full=a[k]-newton_extrap(a,4,k)
        print(n,k,vc,th,mp.nstr(adv,3),mp.nstr(tail,3),mp.nstr(tail*N,3),mp.nstr(full,3))
