# Covering capacity of one AND-gate error at threshold density (pair part, lower estimate):
#   kappa_2 >= [k]_2/[n]_2 (1-p)/p * (expected number of discarded overlapping unions missing one edge, no kept union present)
#   ~ [k]_2/[n]_2 (1-p)/p * c_g,  c_g = l ln(1/beta) mu P[...] >= 1 for gates whose inputs are on with constant probability.
# Compare with the requirement kappa <= n^(-ln n) (S = n^(ln n)) and with the trivial-circuit capacity 1/C(n,k).
import mpmath as mp, math
mp.mp.dps=50
print("n, k: p, pair weight w2 = [k]_2/[n]_2 (1-p)/p, implied S <= 1/w2 (as n^x), requirement n^(-ln n), trivial capacity 1/C(n,k)")
for e in (64,256,1024):
    n=mp.mpf(2)**e; ln=mp.log(n)
    for name,k in (("ln n",int(ln)),("(ln n)^2",int(ln*ln))):
        p=mp.power(n,-mp.mpf(2)/(k-1)); w2=mp.mpf(k)*(k-1)/(n*(n-1))*(1-p)/p
        lC=mp.loggamma(k+1)-mp.fsum(mp.log(n-i) for i in range(k))
        print(f"  n=2^{e} k={k} ({name}): p={mp.nstr(p,3)} w2={mp.nstr(w2,3)} = n^{mp.nstr(mp.log(w2)/ln,4)}; requirement n^{mp.nstr(-ln,4)}; trivial 1/C(n,k) = n^{mp.nstr(lC/ln,4)}")
