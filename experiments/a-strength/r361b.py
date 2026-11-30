# r361b.py: certification by direct evaluation with weights rounded to integers / 10000 (plain math, no optimizer state).
import math, sys
sys.argv=[sys.argv[0]]
from r361 import solve
def Hx(d): 
    s=sum(d.values()); return -sum(v/s*math.log(v/s) for v in d.values() if v>0)
def direct(pts,W,lam):
    out=[]
    for fn in (lambda i,j:i, lambda i,j:j, lambda i,j:i+lam*j, lambda i,j:i+(lam-1)*j):
        d={}
        for (i,j),w in zip(pts,W): d[fn(i,j)]=d.get(fn(i,j),0)+w
        out.append(Hx(d))
    return out
for lam,m,n in ((3,4,3),(3,5,4),(4,5,4),(5,5,5)):
    pts=[(lam*i,j) for i in range(m) for j in range(n)]
    v,P=solve(pts,lam,tlim=40)
    W=[int(round(10000*float(w))) for w in P]
    h=direct(pts,W,lam)
    print('lambda',lam,'grid %dx%d'%(m,n),'integer weights (sum %d):'%sum(W),{p:w for p,w in zip(pts,W) if w})
    print('   H(i)=%.6f H(j)=%.6f H(i+lam j)=%.6f H(target)=%.6f  ratio %.5f  exponent %.5f'%(h[0],h[1],h[2],h[3],h[3]/max(h[:3]),2-max(h[:3])/h[3]),flush=True)
