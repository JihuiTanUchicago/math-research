# Exact first moments under Yc (R408) vs null G(n,p): triangle count, sum of squared degrees, sum of squared codegrees.
# Given K all pairs are independent: inside K prob 1, cross a = p(1-r), outside b = p + (1-p)s.
import math
from fractions import Fraction as F
def law(n,k,p,r,s):
    a=p*(1-r); b=p+(1-p)*s; return a,b
def moments(n,k,a,b,inside=1.0):
    C=math.comb
    tri=C(k,3)*inside**3+C(k,2)*(n-k)*inside*a*a+k*C(n-k,2)*a*a*b+C(n-k,3)*b**3
    # degrees
    mK=(k-1)*inside+(n-k)*a; vK=(k-1)*inside*(1-inside)+(n-k)*a*(1-a)
    mo=k*a+(n-k-1)*b; vo=k*a*(1-a)+(n-k-1)*b*(1-b)
    deg2=k*(mK*mK+vK)+(n-k)*(mo*mo+vo)
    def cod(pis):  # list of (count, prob)
        m=sum(c*q for c,q in pis); v=sum(c*q*(1-q) for c,q in pis); return m*m+v
    KK=cod([(k-2,inside),(n-k,a*a)]); Ko=cod([(k-1,inside*a),(n-k-1,a*b)]); oo=cod([(k,a*a),(n-k-2,b*b)])
    cod2=C(k,2)*KK+k*(n-k)*Ko+C(n-k,2)*oo
    edges=C(k,2)*inside+k*(n-k)*a+C(n-k,2)*b
    return dict(edges=edges,tri=tri,deg2=deg2,cod2=cod2)
def null_sd(n,p):
    C=math.comb
    vt=C(n,3)*(p**3-p**6)+C(n,2)*C(n-2,2)*(p**5-p**6)
    return dict(edges=math.sqrt(C(n,2)*p*(1-p)),tri=math.sqrt(vt))
def omega_t(n,p):
    k=2
    while math.comb(n,k+1)*p**math.comb(k+1,2)>=1: k+=1
    return k
if __name__=="__main__":
    p=0.5
    for n in [200,400,800]:
        k=omega_t(n,p)+1; r=(k-1)*(1-p)/((n-k)*p); s=k*(n-k)*p*r/(2*math.comb(n-k,2)*(1-p))
        a,b=law(n,k,p,r,s); Y=moments(n,k,a,b); X=moments(n,0,p,p) if False else moments(n,k,p,p,inside=p)
        sd=null_sd(n,p)
        print(f"n={n} k={k}: d_edges={Y['edges']-X['edges']:+.3f}, d_tri={Y['tri']-X['tri']:+.2f} ({(Y['tri']-X['tri'])/sd['tri']:+.4f} sd), "
              f"d_deg2={Y['deg2']-X['deg2']:+.2f}, d_cod2={Y['cod2']-X['cod2']:+.2f}")
