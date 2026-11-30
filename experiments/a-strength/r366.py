# r366.py (round 356): the five-row two-product orbit gadget for lambda = 3, general p; full decomposition count.
# Pure parts: P1 = y0 w0, P1' = y0 z1 ; P2 = y_b w0 + z2 w2, P2' = z2 w0, with b = -4/3 mod p. Rows 0,1,2,3,4.
import sys
from r364 import run
lam=3
for p in [int(a) for a in sys.argv[1:]]:
    b=(-4*pow(3,-1,p))%p
    rows,ok=run(p,lam,[('y0w0','y0z1'),('y%dw0 + z2w2'%b,'z2w0')],verbose=(p<=11))
    k,rem=divmod(p,5)
    # remaining rows: 1 row costs p (monomials), 2 rows cost p (two-row product, owner LB39/LB40: harmonic only? -> use 2p to be safe)
    extra={0:0,1:p,2:2*p,3:3*p,4:4*p}[rem]   # safe count: monomial rows
    corr=(9*p-3)//2
    total=2*p*k+extra+corr
    print('p',p,'b',b,'rows',rows,'verified',ok,'| blocks',k,'remaining rows',rem,'| products <= 2p*%d + %d + %d = %d'%(k,extra,corr,total),'| (p^2+1)/2 =',(p*p+1)//2,flush=True)
