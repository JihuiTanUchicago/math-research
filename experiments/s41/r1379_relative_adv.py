# (2) Relative advantage rho(x) = a/q of a single x-clique indicator at threshold density p = n^(-2/(k-1)), Y = G(n,p) + K_k:
#     rho(x) = sum_j hyp(j; x, k, n) (p^(-C(j,2)) - 1)  (exact).  Also R414 Monte Carlo values for spread ORs / ANDs.
import mpmath as mp, math
mp.mp.dps=60
def lC(a,b):
    a=mp.mpf(a); return mp.fsum(mp.log(a-i) for i in range(int(b)))-mp.loggamma(b+1)
def rho(n,k,x):
    lp=-2*mp.log(n)/(k-1); s=mp.mpf(0)
    for j in range(2,min(x,k)+1):
        lh=lC(k,j)+lC(n-k,x-j)-lC(n,x)
        s+=mp.exp(lh)*(mp.exp(-math.comb(j,2)*lp)-1)
    return s
print("n, k, x: rho(x) = a/q of a single x-clique")
for (n,k) in [(60,6),(120,6),(2**64,44),(2**64,1967),(2**256,177),]:
    n=mp.mpf(n); ln=mp.log(n)
    xs=sorted(set([3,4,max(3,k//4),max(3,k//2),max(3,(3*k)//4),k-1,k]))
    row=[]
    for x in xs:
        if x>k: continue
        row.append(f"x={x}: {mp.nstr(rho(n,k,x),3)}")
    print(f"n={mp.nstr(n,4)} k={k}: "+"; ".join(row))
print("R414 Monte Carlo (k=6): spread OR f (q about 0.5): a/q = 0.11 (n=60), 0.034 (n=120); AND of two (q about 0.25): 0.24, 0.07")
