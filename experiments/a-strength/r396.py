# r396.py (round 383): hub-and-spokes tiles (lambda = 3) translated by multiples of N; residual blocks grouped by quadric;
# explicit correction counts; full expansion.  Tiles from r375 (gamma, spokes).
import sys
sys.argv_=sys.argv[:]; sys.argv=['x']
from r370 import build as hsbuild
import r394
def lin(p,g,i): return 1<<(g*p+i%p)
TILES={5:(1,[('S',1)]),8:(4,[('Z',5),('Z',7)]),11:(8,[('Z',3),('Z',5),('S',7)]),17:(12,[('S',2),('S',5),('Z',6),('S',12),('S',15)]),20:(7,[('Z',1),('S',4),('Z',5),('S',11),('Z',13),('Z',17)])}
def rows_of(lam,gam,sp):
    R=[0,gam]
    for t,v in sp: R+= [r*v for r in ((lam-1,lam,lam+1) if t=='S' else (lam,1-lam,-lam))]
    return R
def normalize(N,lam,gam,sp):
    sp2=[]
    for t,v in sp:
        best=None
        for vv in (v%N, v%N-N):
            if vv==0: continue
            R=rows_of(lam,0,[(t,vv)]); spread=max(abs(r) for r in R[2:])
            if best is None or spread<best[0]: best=(spread,vv)
        sp2.append((t,best[1]))
    g=gam%N
    if g>N//2: g-=N
    return g,sp2
def build(p,N,lam=3):
    gam,sp=normalize(N,lam,*TILES[N]); R=rows_of(lam,gam,sp); lo,hi=min(R),max(R)
    assert len({r%N for r in R})==N
    Vs=[v for t,v in sp if t=='Z']; Ts=[v for t,v in sp if t=='S']
    base=[({sum(1<<v for v in m) for m in F},{sum(1<<v for v in m) for m in G}) for F,G in hsbuild(p,lam,gam%p,Vs,Ts)]
    sh=(0,1,1,lam)
    def act(m,j):
        o=0
        for b in range(4*p):
            if m>>b&1: G=b//p; o|=1<<(G*p+(b%p+j*sh[G])%p)
        return o
    def trans(m,s):
        o=0
        for b in range(4*p):
            if m>>b&1: G=b//p; o|=1<<(G*p+(b%p+(s if G in (0,2,3) else 0))%p)
        return o
    copies=[]; s=-lo
    while s+hi<=p-1: copies.append(s); s+=N
    prods=[]; covered=set()
    for s in copies:
        covered|={(r+s)%p for r in R}
        for F,G in base:
            F2={trans(m,s) for m in F}; G2={trans(m,s) for m in G}
            for j in range(p): prods.append(({act(m,j) for m in F2},{act(m,j) for m in G2}))
    for a in range(p):
        if a not in covered:
            for b in range(p): prods.append(({lin(p,0,a)|lin(p,1,b)},{lin(p,2,a+b)|lin(p,3,a+lam*b)}))
    return prods,len(copies),len(base),p-len(covered)
def run(p,N,lam=3):
    prods,J,k,unc=build(p,N,lam); tot=set()
    for A,B in prods: tot^=r394.mulset(A,B)
    Q={lin(p,0,a)|lin(p,1,b)|lin(p,2,a+b)|lin(p,3,a+lam*b) for a in range(p) for b in range(p)}
    R=tot^Q; xm=(1<<p)-1; blocks={}
    bad=sum(1 for q in R if bin(q&xm).count('1')!=2)
    for q in R: blocks.setdefault(q&xm,set()).symmetric_difference_update({q>>p})
    groups={}
    for xs,Qd in blocks.items():
        if Qd: groups.setdefault(frozenset(Qd),set()).add(xs)
    corr=[(xs,{q<<p for q in Qd}) for Qd,xs in groups.items()]
    tot2=set()
    for A,B in prods+corr: tot2^=r394.mulset(A,B)
    nb=sum(1 for Qd in blocks.values() if Qd)
    print('p',p,'tile N',N,'copies',J,'products per orbit',k,'uncovered rows',unc,'| nonzero blocks',nb,'per copy %.1f'%(nb/max(J,1)),'grouped corrections',len(corr),'| total',len(prods)+len(corr),'| ok',tot2==Q and bad==0,flush=True)
    return len(prods)+len(corr)
if __name__=='__main__':
    N=int(sys.argv_[1])
    for p in [int(a) for a in sys.argv_[2:]]: run(p,N)
