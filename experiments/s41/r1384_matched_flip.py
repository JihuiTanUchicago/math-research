# GCOUP for arbitrary couplings, and the matched law. For a single x-clique indicator under
#   X = G(n,p),  Y = thin(X, keep (p-d)/p) u K_k  (matched: d = d* = C(k,2)(1-p)/N),
# compute adv = P_Y - P_X, the two-sided flip probability P[g(X) != g(Y)] = 2 P[X has, Y not] + adv, and their ratio;
# also the dominated law (d = 0), where flip = adv exactly.
import mpmath as mp, math
mp.mp.dps=60
def lC(a,b):
    a=mp.mpf(a); return mp.fsum(mp.log(a-i) for i in range(int(b)))-mp.loggamma(b+1)
def single(n,k,x,d_frac):
    p=mp.power(n,-mp.mpf(2)/(k-1)); N=mp.mpf(n)*(n-1)/2; d=d_frac*math.comb(k,2)*(1-p)/N; keep=(p-d)/p
    PX=p**math.comb(x,2); PY=mp.mpf(0); lose=mp.mpf(0)
    for j in range(0,min(x,k)+1):
        h=mp.exp(lC(k,j)+lC(n-k,x-j)-lC(n,x)); e=math.comb(x,2)-math.comb(j,2)
        PY+=h*(p-d)**e; lose+=h*PX*(1-keep**e)
    adv=PY-PX; flip=2*lose+adv
    return adv,flip
print("n, k, x, law: adv, P[flip], P[flip]/|adv|")
for (n,k) in [(60,6),(120,6),(10**6,12),(2**64,44)]:
    for x in (3,4):
        for name,df in (("dominated",0),("matched",1)):
            adv,flip=single(mp.mpf(n),k,x,df)
            print(f"n={mp.nstr(mp.mpf(n),3)} k={k} x={x} {name:9s}: adv={mp.nstr(adv,3)} flip={mp.nstr(flip,3)} ratio={mp.nstr(flip/abs(adv),4)}")
