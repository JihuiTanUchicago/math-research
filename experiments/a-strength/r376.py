# r376.py (round 361): direct check of the tiling construction: translated copies of a hub-and-spokes tile.
# usage: python3 r376.py p lam N gam "S1 Z5 ..."
import sys
sys_argv=sys.argv[:]; sys.argv=['x']
from r370 import build
p=int(sys_argv[1]); lam=int(sys_argv[2]); N=int(sys_argv[3]); gam=int(sys_argv[4]); sp=sys_argv[5].split()
Ts=[int(s[1:]) for s in sp if s[0]=='S']; Vs=[int(s[1:]) for s in sp if s[0]=='Z']
R=[0,gam]+[r for t in Ts for r in ((lam-1)*t,lam*t,(lam+1)*t)]+[r for v in Vs for r in (lam*v,(1-lam)*v,-lam*v)]
assert len({r%N for r in R})==N==len(R), 'not a tile'
lo,hi=min(R),max(R); J=(p-1-hi+lo)//N + 0
copies=[]; s=-lo
while s+hi<=p-1: copies.append(s); s+=N
base=build(p,lam,gam,Vs,Ts)
def trans(mo,s): return frozenset((v//p)*p+(v%p+(s if v//p in (0,2,3) else 0))%p for v in mo)
sh=(0,1,1,lam); tot=set(); nprod=0
for s in copies:
    for F,G in base:
        F2={trans(mo,s) for mo in F}; G2={trans(mo,s) for mo in G}; prod=set(); nprod+=1
        for a in F2:
            for b in G2:
                if not (a&b): prod^={a|b}
        for j in range(p): tot^={frozenset((v//p)*p+(v%p+j*sh[v//p])%p for v in mo) for mo in prod}
xd=lambda mo: sum(1 for v in mo if v<p)
rows=sorted((r+s)%p for s in copies for r in R); assert len(set(rows))==len(rows)
target={frozenset((a,p+b,2*p+(a+b)%p,3*p+(a+lam*b)%p)) for a in rows for b in range(p)}
ok=(not any(xd(mo)==0 for mo in tot)) and {mo for mo in tot if xd(mo)==1}==target and all(xd(mo)<=2 for mo in tot)
# corrections: rank of the residual
d2={mo for mo in tot if xd(mo)==2}; mat={}
act=lambda mo,j: frozenset((v//p)*p+(v%p+j*sh[v//p])%p for v in mo)
for mo in d2:
    xs=frozenset(v for v in mo if v<p); pure=frozenset(v for v in mo if v>=p)
    mat.setdefault(xs,set()).add(min(tuple(sorted(act(pure,j))) for j in range(p)))
cid={}
for xs in mat:
    for c in mat[xs]: cid.setdefault(c,len(cid))
E=[]
for xs in mat:
    v=sum(1<<cid[c] for c in mat[xs])
    for b in E: v=min(v,v^b)
    if v: E.append(v)
unc=p-len(rows)
print('p',p,'lambda',lam,'tile N',N,'copies',len(copies),'rows covered',len(rows),'orbit products',nprod*p,'verified',ok,'| corrections rank',len(E),'| uncovered rows',unc,'| total with monomial leftovers',nprod*p+len(E)+unc*p,'| (p^2+1)/2 =',(p*p+1)//2,'| coefficient*p^2 = %.0f'%((len(base))/N*p*p))
