# Window family bound for a sunflower DNF: terms X_t = Y u P_t, |Y| = c (common core), petals P_t disjoint of size x - c, L <= n/(x-c) terms.
# Condition on Q = K cap Y (q = |Q|) and on the core missing set C_Y subset Q (prob p^(C(c,2) - C(q,2))). Given these, terms are
# independent; term t contributes a family member iff its missing vertex set lies in K: Y-part inside Q, petal part R (|R| = r) inside K.
#   psi_q(r) <= C(x-c, r) p^(C(x-c,2) + c(x-c) - C(r,2) - q r) (k/n)^r      (pairs of the term outside E(Q u R) present; R in K)
# Families with union > v_c need q + sum r > v_c; bound = sum_q C(c,q) (k/n)^q p^(C(c,2)-C(q,2)) * tail_{m > v_c - q} exp(L psi_q(z)).
# Compare with the independent Poisson model (R394) for the same L and x.
import mpmath as mp, math
mp.mp.dps=80
def exp_tail(g,thr,D):
    if thr<0: thr=-1
    coef=[mp.mpf(0)]*(D+1); coef[0]=mp.mpf(1)
    for m in range(1,D+1):
        coef[m]=sum(a*g.get(a,0)*coef[m-a] for a in range(1,m+1))/m
    return sum(coef[m] for m in range(thr+1,D+1))
for n,t,vc in [(10**4,23,18),(10**6,35,30),(10**9,54,48),(10**12,73,67)]:
    N=mp.mpf(n)*(n-1)/2; k=t; p=mp.mpf(1)/2; kn=mp.mpf(k)/n; x=t
    allow=mp.log10(mp.log(n)**8/N)
    for c in sorted(set([1,x//4,x//2])):
        L=n//(x-c); P=x-c
        tot=mp.mpf(0)
        for q in range(0,c+1):
            pre=mp.binomial(c,q)*kn**q*p**(mp.binomial(c,2)-mp.binomial(q,2))
            g={r: L*mp.binomial(P,r)*p**(mp.binomial(P,2)+c*P-mp.binomial(r,2)-q*r)*kn**r for r in range(1,P+1)}
            tot+=pre*exp_tail(g,vc-q,vc+P+2)
        # independent model with the same L, x (R394 style)
        gi={a: min(mp.mpf(L),L*mp.binomial(x,a)*p**(mp.binomial(x,2)-mp.binomial(a,2)))*mp.ff(k,a)/mp.ff(n,a) for a in range(2,x+1)}
        ind=exp_tail(gi,vc,vc+x+2)
        print(f"n={n:.0e} x=t={t} v_c={vc} c={c} L={L}: sunflower log10 bound={mp.nstr(mp.log10(tot),4)}, independent-model log10={mp.nstr(mp.log10(ind),4)}, allowance log10={mp.nstr(allow,4)}")
