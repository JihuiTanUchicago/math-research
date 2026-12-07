# Clique-size profile of subgraph-count circuits m = [#K_s >= theta] at p' = 1/2 (Gaussian local law for the count, smooth threshold
# window): a(i) = Phi((mu_extra(i) - t0) / sigma), mu_extra(i) = sum_{j >= 2} C(i,j) C(n-i, s-j) p^(C(s,2)-C(j,2)) (1 - p^(C(j,2))),
# sigma^2 ~ N p (1-p) (C(n-2, s-2) p^(C(s,2)-1))^2 (edge-fluctuation part). Newton extrapolation error E Tail = a(k) - P_{v0-1}[a](k).
import mpmath as mp, math, sys
mp.mp.dps=80
def comb(a,b): return mp.binomial(a,b)
def profile(n,s,k,p=mp.mpf(1)/2,t0=0):
    sig=mp.sqrt(comb(n,2)*p*(1-p))*comb(n-2,s-2)*p**(comb(s,2)-1)
    a=[]
    for i in range(k+1):
        mu=sum(comb(i,j)*comb(n-i,s-j)*p**(comb(s,2)-comb(j,2))*(1-p**comb(j,2)) for j in range(2,min(i,s)+1))
        a.append(mp.ncdf(mu/sig-t0))
    return a,sig
def newton_err(a,k,v0):
    d=[sum((-1)**(u-i)*mp.binomial(u,i)*a[i] for i in range(u+1)) for u in range(k+1)]
    return sum(mp.binomial(k,u)*d[u] for u in range(v0,k+1))
for s in [4,5,6]:
    for n in [10**3,10**4,10**5]:
        k=int(round(2*math.log(n))); N=n*(n-1)//2
        a,sig=profile(n,s,k)
        # influence of [#K_s >= theta] at the median: I = sum_e Pr[e pivotal] ~ N * (mean edge contribution / sigma) * phi(0)
        I=N*(comb(n-2,s-2)*mp.mpf(2)**(-(comb(s,2)-1)))/sig*mp.npdf(0)
        out=[]
        for v0 in [5,7]:
            e=newton_err(a,k,v0); out.append(f"v0={v0}: N|err|/(1+I)={mp.nstr(abs(e)*N/(1+I),3)}")
        print(f"s={s} n={n} k={k} adv a(k)-a(0)={mp.nstr(a[k]-a[0],3)} I={mp.nstr(I,3)} "+"; ".join(out))
