# Proposition RANDF: a random family F of m l-subsets of [n], m = (1/2) ln(1/beta) p^(-C(l,2)), has (whp) no beta-robust
# clique-sunflower. Criterion (Harris/FKG, rigorous given the counts): for a kernel B (|B| = b) with d = |F_B| members,
#   P[no K_A, A in F_B | K_B] >= (1 - p^(C(l,2) - C(b,2)))^d,   so B is non-robust if d * (-ln(1 - p^(C(l,2)-C(b,2)))) < ln(1/beta).
# Counts: for B inside some member, d = 1 + Bin(m-1, pi_b), pi_b = C(n-b,l-b)/C(n,l); Chernoff: d <= 1 + s_b with
#   m C(l,b) (e mu_b/s_b)^(s_b) <= 1/n (mu_b = m pi_b), union over all (member, subset) pairs; kernels outside members have d = 0.
# beta from the accounting: ln(1/beta) = ln S + ln m + ln 8 - ln target, S = n^(ln n), target (ln n)^(-1/2).
import mpmath as mp, math
mp.mp.dps=60
def lC(a,b): return mp.loggamma(a+1)-mp.loggamma(b+1)-mp.loggamma(a-b+1) if b<1e6 else None
def lCs(a,b):  # stable for huge a
    a=mp.mpf(a); return mp.fsum(mp.log(a-i) for i in range(int(b)))-mp.loggamma(b+1)
def check(n,k,l):
    ln=mp.log(n); lp=-2*ln/(k-1); target=ln**(-0.5); lS=ln*ln
    lm=mp.mpf(0)
    for _ in range(60):
        l1b=lS+lm+mp.log(8)-mp.log(target)
        lm=mp.log(l1b/2)-math.comb(l,2)*lp
    worst=-mp.inf; wb=None
    for b in sorted(set(list(range(0,min(l,60)))+[int(l*f) for f in (0.25,0.5,0.75,0.9)]+list(range(max(0,l-40),l)))):
        e=math.comb(l,2)-math.comb(b,2)
        q=mp.exp(e*lp)                       # p^(e)
        w=-mp.log1p(-q) if q<mp.mpf('0.999999') else -mp.log(-mp.expm1(e*lp))
        if b==0: d=mp.exp(lm)
        else:
            lmu=lm+lCs(n-b,l-b)-lCs(n,l); mu=mp.exp(lmu)
            lpairs=lm+lCs(l,b)+mp.log(n)
            s=mp.mpf(1)
            if mu>1e-300:
                while (s*(1+mp.log(mu)-mp.log(s)) + lpairs)>0 and s<1e12: s*=1.2
            d=1+max(s,mu*mp.e**2) if mu>1 else 1+s
        val=mp.log(d)+mp.log(w)-mp.log(l1b)      # < 0 means non-robust
        if val>worst: worst=val; wb=b
    c=lm/(math.comb(l,2)*(-lp))
    return lm,c,worst,wb
print("regime n k l : ln m = ln|F|, c, worst over kernels of ln(d w / ln(1/beta)) (<0: no robust kernel), at b")
for e in [64,256,1024]:
    n=mp.mpf(2)**e; ln=mp.log(n)
    for name,k in [("ln n",int(ln)),("(ln n)^2",int(ln*ln)),("(ln n)^3",int(ln**3)),("n^(1/4)",int(mp.power(n,0.25)))]:
        for l in sorted(set([int(mp.sqrt(k*ln)), int(2*mp.sqrt(k*ln))])):
            if l<3 or l>=k or l>5000: continue
            lm,c,worst,wb=check(n,k,l)
            print(f"{name:9s} n=2^{e} k={mp.nstr(k,4)} l={l}: ln|F|={mp.nstr(lm,6)} c={mp.nstr(c,5)} worst={mp.nstr(worst,4)} (b={wb})")
