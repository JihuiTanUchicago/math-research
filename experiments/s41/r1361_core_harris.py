# (b) Core-conditioned HARRIS for a sunflower approximator (core c, petals of size l - c, m terms), dominated threshold-density setting.
#   adv <= max_x g(x)/e  (core present: petals conditionally independent, Poisson/Harris)  +  G_core,
#   G_core = sum_{c' >= 2} C(c,c') p^(C(c,2) - C(c',2)) [k]_c'/[n]_c'   (core missing set inside K; rest bounded by 1).
# (c) Plucking error at threshold density: replacing the sunflower by its core errs on N with probability
#   p^C(c,2) (1 - p^(e))^r, e = C(l,2) - C(c,2): petals needed for error <= n^(-2): r >= p^(-e) * 2 ln n.
import mpmath as mp, math
mp.mp.dps=40
def g(x,k,n,p): return sum(mp.binomial(x,a)*p**(-mp.binomial(a,2))*mp.ff(k,a)/mp.ff(n,a) for a in range(2,x+1))
for n,k,l in [(10**6,32,8),(10**6,32,16),(10**6,16,8),(10**9,32,16),(10**9,16,8)]:
    p=mp.mpf(n)**(-mp.mpf(2)/(k-1)); c=l//2
    G=max(g(x,k,n,p) for x in range(2,l+1))
    Gc=sum(mp.binomial(c,cc)*p**(mp.binomial(c,2)-mp.binomial(cc,2))*mp.ff(k,cc)/mp.ff(n,cc) for cc in range(2,c+1))
    e=mp.binomial(l,2)-mp.binomial(c,2)
    r_need=p**(-e)*2*mp.log(n)
    print(f"n={n:.0e} k={k} l={l} c={c}: core-conditioned adv bound = {mp.nstr(G/mp.e+Gc,3)} (g/e={mp.nstr(G/mp.e,3)}, G_core={mp.nstr(Gc,3)}); plucking: petals needed for error n^-2: {mp.nstr(r_need,3)} (log10 {mp.nstr(mp.log10(r_need),3)}), disjoint petals allow <= {n//(l-c)}")
