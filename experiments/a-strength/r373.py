# r373.py (round 360): hub-and-spokes with (a) extra translated hubs for leftover row pairs, (b) randomized choice among
# optimal packings and of gamma to minimize the number of corrections; full expansion check; witness output.
import sys,time,random,json
from pysat.formula import WCNF
from pysat.examples.rc2 import RC2
sys_argv=sys.argv[:]; sys.argv=['x']
from r370 import build
def family(p,lam):
    fam=[('V',v,frozenset(r%p for r in (lam*v,(1-lam)*v,-lam*v))) for v in range(1,p)]+[('S',t,frozenset(r%p for r in ((lam-1)*t,lam*t,(lam+1)*t))) for t in range(1,p)]
    return [f for f in fam if len(f[2])==3 and 0 not in f[2]]
def pack(p,lam,rnd,force=0):
    fam=family(p,lam); w=WCNF()
    for i in range(len(fam)): w.append([i+1],weight=1)
    by={}
    for i,f in enumerate(fam):
        for r in f[2]: by.setdefault(r,[]).append(i+1)
    for r,L in by.items():
        for i in range(len(L)):
            for j in range(i+1,len(L)): w.append([-L[i],-L[j]])
    for i in rnd.sample(range(len(fam)),force): w.append([i+1])
    m=RC2(w).compute()
    if m is None: return None
    ch=[fam[i-1] for i in m if i>0]
    if 3*len(ch)>p-2: ch=ch[:-1]
    return ch
def full2(p,lam,ch,gam,verify=True,want=False):
    sh=(0,1,1,lam)
    act=lambda mo,j: frozenset((v//p)*p+(v%p+j*sh[v//p])%p for v in mo)
    V=lambda G,i: 'xyzw'.index(G)*p+i%p
    mm=lambda a,b: frozenset((V(*a),V(*b)))
    used={0,gam}.union(*[f[2] for f in ch]) if ch else {0,gam}
    Vs=[f[1] for f in ch if f[0]=='V']; Ts=[f[1] for f in ch if f[0]=='S']
    base=build(p,lam,gam,Vs,Ts)
    rest=[a for a in range(p) if a not in used]
    while len(rest)>=2:      # translated hub for a pair of leftover rows
        s,s2=rest[0],rest[1]; rest=rest[2:]
        base.append(({mm(('x',s),('z',s)),mm(('y',0),('z',s2))},{mm(('x',s2),('w',s2)),mm(('y',0),('w',s))}))
    def mul(F,G):
        out=set()
        for a in F:
            for b in G:
                if not (a&b): out^={a|b}
        return out
    prods=[]
    for F,G in base:
        for j in range(p): prods.append(({act(mo,j) for mo in F},{act(mo,j) for mo in G}))
    tot=set()
    for F,G in prods: tot^=mul(F,G)
    xd=lambda mo: sum(1 for v in mo if v<p)
    d2={mo for mo in tot if xd(mo)==2}
    mat={}
    for mo in d2:
        xs=frozenset(v for v in mo if v<p); pure=frozenset(v for v in mo if v>=p)
        mat.setdefault(xs,set()).add(min(tuple(sorted(act(pure,j))) for j in range(p)))
    cid={}
    for xs in mat:
        for c in mat[xs]: cid.setdefault(c,len(cid))
    rowv={xs:sum(1<<cid[c] for c in mat[xs]) for xs in mat}
    E=[]
    for xs in sorted(mat,key=sorted):
        v=rowv[xs]
        for b in E: v=min(v,v^b)
        if v: E.append(v)
    for i in range(len(E)):
        hb=E[i].bit_length()-1
        for j in range(len(E)):
            if i!=j and E[j]>>hb&1: E[j]^=E[i]
    r=len(E); total=len(prods)+r+len(rest)*p
    if not (verify or want): return total,r,None,None
    inv={k:c for c,k in cid.items()}; corr=[]
    for e in E:
        hb=e.bit_length()-1
        xi={xs for xs in mat if rowv[xs]>>hb&1}; Eq=set()
        for k in range(len(cid)):
            if e>>k&1:
                for j in range(p): Eq^={act(frozenset(inv[k]),j)}
        corr.append((xi,Eq))
    mono=[({frozenset((a,p+b))},{frozenset((2*p+(a+b)%p,3*p+(a+lam*b)%p))}) for a in rest for b in range(p)]
    allp=prods+corr+mono; T=set()
    for F,G in allp: T^=mul(F,G)
    Q={frozenset((a,p+b,2*p+(a+b)%p,3*p+(a+lam*b)%p)) for a in range(p) for b in range(p)}
    return total,r,(T==Q),allp
if __name__=='__main__':
    lam=int(sys_argv[1]); tries=int(sys_argv[2]); rnd=random.Random(7)
    for p in [int(a) for a in sys_argv[3:]]:
        t0=time.time(); best=None
        for it in range(tries):
            ch=pack(p,lam,rnd,force=0 if it==0 else rnd.randint(1,2))
            if ch is None: continue
            used={0}.union(*[f[2] for f in ch]) if ch else {0}; free=[a for a in range(p) if a not in used]
            for gam in (free if len(free)<=4 else rnd.sample(free,4)):
                total,r,_,_=full2(p,lam,ch,gam,verify=False)
                if best is None or total<best[0]: best=(total,r,ch,gam)
            if time.time()-t0>45: break
        total,r,ok,allp=full2(p,lam,best[2],best[3],verify=True)
        nm=lambda v:'xyzw'[v//p]+str(v%p)
        out=[[sorted(''.join(sorted(nm(v) for v in mo)) for mo in F),sorted(''.join(sorted(nm(v) for v in mo)) for mo in G)] for F,G in allp]
        json.dump({'p':p,'lambda':lam,'products':out},open('witness2_lam%d_p%d.json'%(lam,p),'w'))
        print('lambda',lam,'p',p,'spokes',len(best[2]),'gamma',best[3],'corrections',r,'TOTAL',total,'full expansion equals Q_p:',ok,'| (p^2+1)/2 =',(p*p+1)//2,'| %.0fs'%(time.time()-t0),flush=True)
