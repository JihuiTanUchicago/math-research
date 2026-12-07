# Dominated setting: N ~ G(n, p) at the k-clique threshold p = n^(-2/(k-1)), Y = N + K_k (uniform k-set).
# (1) Per-term advantage a(x) = Pr[[X] present in Y but not in N], |X| = x:
#     a(x) = sum_{j >= 2} Pr[|X cap K| = j] p^(C(x,2) - C(j,2)) (1 - p^(C(j,2))).
# (2) Union-bound delta for an approximator with m terms: m * max_{x <= l} a(x), m = (r l)^l l! (sunflower bound, r = log n petals).
# (3) Edge-count benchmark: advantage of [edge count >= median] about C(k,2)(1-p)/sd, sd = sqrt(N p (1-p)).
import mpmath as mp, math
mp.mp.dps=40
def hyp(n,t,i,r): return mp.binomial(t,r)*mp.binomial(n-t,i-r)/mp.binomial(n,i)
for n in [10**6,10**9]:
    N=mp.mpf(n)*(n-1)/2; r=math.log(n)
    for k in [8,16,32]:
        p=mp.mpf(n)**(-mp.mpf(2)/(k-1))
        a=lambda x: sum(hyp(n,k,x,j)*p**(mp.binomial(x,2)-mp.binomial(j,2))*(1-p**mp.binomial(j,2)) for j in range(2,min(x,k)+1))
        edge=mp.binomial(k,2)*(1-p)/mp.sqrt(N*p*(1-p))*mp.npdf(0)
        out=[]
        for l in [3,k//2,k]:
            m=(r*l)**l*math.factorial(l)
            amax=max(a(x) for x in range(2,l+1))
            out.append(f"l={l}: max a={mp.nstr(amax,3)}, m={m:.2e}, m*max a={mp.nstr(m*amax,3)}")
        print(f"n={n:.0e} k={k} p={mp.nstr(p,3)} edge-count adv={mp.nstr(edge,3)}; "+"; ".join(out))
