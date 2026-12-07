# Lemma MIX: adv(A) <= C(l,2) [k]_2/[n]_2 (1-p)/p + (1 + Delta/mu) sum_(a=3)^l [k]_a/[n]_a C(l,a) p^(-C(a,2)).
# (a) triangle clique families at n = 60 (Delta/mu from R429, true adv from rounds 1386/1394);
# (b) asymptotics at threshold density: ratio W = (a >= 3 part)/(a = 2 part) and the largest overlap Delta/mu that keeps the
#     a >= 3 part below the a = 2 part, versus ln(1/beta)^(sqrt k) (the C1326 scale) with ln(1/beta) = (ln n)^2.
import math, mpmath as mp
def parts(n,k,l,p):
    a2=math.comb(l,2)*k*(k-1)/(n*(n-1))*(1-p)/p
    a3=sum(math.comb(l,a)*math.perm(k,a)/math.perm(n,a)*p**(-math.comb(a,2)) for a in range(3,l+1))
    return a2,a3
n,k=60,6; p=n**(-2/(k-1))
print("(a) triangle clique families, n = 60, k = 6")
for (u,DoverMu,adv) in ((10,0.79,0.041),(15,1.36,0.026),(20,1.93,0.003),(30,3.06,0.000)):
    a2,a3=parts(n,k,3,p)
    print(f"  u={u}: MIX bound = {a2:.4f} + (1+{DoverMu}) x {a3:.4f} = {a2+(1+DoverMu)*a3:.4f}   true adv {adv}")
print("(b) threshold density: W = (a>=3 part)/(a=2 part) for l = sqrt(k ln n); overlap allowed ~ 1/W; C1326 scale L1^sqrt(k)")
for e in (64,256,1024):
    nn=mp.mpf(2)**e; ln=mp.log(nn)
    for name,kk in (("ln n",int(ln)),("(ln n)^1.5",int(ln**1.5)),("(ln n)^2",int(ln*ln))):
        pp=mp.power(nn,-mp.mpf(2)/(kk-1)); l=min(kk-1,int(mp.sqrt(kk*ln)))
        a2=math.comb(l,2)*mp.mpf(kk)*(kk-1)/(nn*(nn-1))*(1-pp)/pp
        a3=mp.fsum(math.comb(l,a)*mp.exp(mp.fsum(mp.log(kk-i)-mp.log(nn-i) for i in range(a)))*pp**(-math.comb(a,2)) for a in range(3,min(l,40)+1))
        W=a3/a2; c1326=mp.power(ln*ln,mp.sqrt(kk))
        print(f"  n=2^{e} k={kk} ({name}) l={l}: W={mp.nstr(W,3)} allowed overlap ~{mp.nstr(1/W,3)}  C1326 scale {mp.nstr(c1326,3)}  {'OK' if c1326<1/W else 'NOT covered'}")
