# C1316 (CIDU) in the Poisson model for D = OR of L uniformly random x-clique indicators at p = 1/2, planted size k = t, window v > v_c.
# Missing vertex sets: the number of terms whose missing pairs span (within) an a-set is <= lambda_a = L C(x,a) p^(C(x,2)-C(a,2)) (capped at L);
# such a set lies in K with probability [k]_a/[n]_a. Bound for the window (trivial Moebius bound |mu(U)| <= #families with union U):
#   E #{families with union in K of size > v_c} <= tail_{m > v_c} of exp(G)(z) at z = 1,  G(z) = sum_{a >= 2} g_a z^a,
#   g_a = lambda_a [k]_a/[n]_a   (independent uniform sets; union size <= sum of sizes, so this over-counts).
# Report log10 of the bound and compare with log10((ln n)^8 / N).
import mpmath as mp, math
mp.mp.dps=80
def tail_exp(g,vc,amax):
    # power series of exp(G) up to degree D = vc + amax*? ; tail = exp(G(1)) - sum_{m <= vc} [z^m] exp(G)
    D=vc
    coef=[mp.mpf(0)]*(D+1); coef[0]=mp.mpf(1)
    # exp(G) coefficients by the recurrence m c_m = sum_a a g_a c_{m-a}
    for m in range(1,D+1):
        coef[m]=sum(a*g.get(a,0)*coef[m-a] for a in range(1,m+1))/m
    total=mp.exp(sum(g.values()))
    return total-sum(coef)
for n,t,vc in [(10**4,23,18),(10**6,35,30),(10**9,54,48),(10**12,73,67)]:
    N=mp.mpf(n)*(n-1)/2; k=t; p=mp.mpf(1)/2
    for x in [t-3, t]:
        for name,logL in [("L=n^2",2*math.log(n)),("L=n^4",4*math.log(n)),("L=n^(0.8t)",0.8*t*math.log(n))]:
            L=mp.e**logL
            g={}
            for a in range(2,x+1):
                lam=min(L, L*mp.binomial(x,a)*p**(mp.binomial(x,2)-mp.binomial(a,2)))
                g[a]=lam*mp.ff(k,a)/mp.ff(n,a) if a<=k else mp.mpf(0)
            tb=tail_exp(g,vc,x)
            lam0=L*p**mp.binomial(x,2)
            print(f"n={n:.0e} t={t} v_c={vc} x={x} {name}: lambda_0 (expected present terms)={mp.nstr(lam0,3)}, sum g={mp.nstr(sum(g.values()),3)}, log10 window bound={mp.nstr(mp.log10(abs(tb)) if tb!=0 else -999,4)}, log10(ln^8 n/N)={mp.nstr(mp.log10(mp.log(n)**8/N),4)}")
