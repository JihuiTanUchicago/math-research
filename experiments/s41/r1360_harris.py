# Harris-type bound for the advantage of an OR of clique indicators in the dominated threshold-density setting:
#   adv(A) <= P[A(N)=0] * sum_t p^C(x_t,2) g(x_t),   g(x) = sum_{a=2}^{x} C(x,a) p^(-C(a,2)) [k]_a/[n]_a.
# For independent (Poisson) terms P[A(N)=0] = exp(-mu), mu = sum_t p^C(x_t,2), so adv <= mu e^(-mu) max g <= max g / e, for ANY m.
# Also the sunflower case: terms Y u P_t sharing a core of size c: P[A(N)=0] >= 1 - p^C(c,2), mu = m p^C(x,2); report mu * g there.
import mpmath as mp, math
mp.mp.dps=40
def g(x,k,n,p): return sum(mp.binomial(x,a)*p**(-mp.binomial(a,2))*mp.ff(k,a)/mp.ff(n,a) for a in range(2,x+1))
for n in [10**6,10**9]:
    r=math.log(n)
    for k in [8,16,32]:
        p=mp.mpf(n)**(-mp.mpf(2)/(k-1)); pc=mp.log10((math.log2(n))**-1)
        row=[]
        for l in sorted(set([3,k//4 if k//4>=3 else 3,k//2])):
            G=max(g(x,k,n,p) for x in range(2,l+1))
            m=mp.mpf(r*l)**l*math.factorial(l)
            # sunflower: core c = l//2, petals; mu = m p^C(l,2); P[A(N)=0] about 1
            mu_sf=m*p**mp.binomial(l,2)
            row.append(f"l={l}: max g={mp.nstr(G,3)}, Poisson bound g/e={mp.nstr(G/mp.e,3)}, sunflower mu*g={mp.nstr(mu_sf*G,3)}")
        print(f"n={n:.0e} k={k} p={mp.nstr(p,3)}: "+"; ".join(row))
