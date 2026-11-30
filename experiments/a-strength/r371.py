# r371.py (round 359): (1) exact maximum packing of rows by spoke triples (RC2 MaxSAT); (2) true number of corrections
# (rank of the x-degree-2 residual in Lambda^2 X (x) I_2); (3) FULL decomposition of Q_p^{(lam)} expanded and compared with Q_p.
import sys,time
from pysat.formula import WCNF
from pysat.examples.rc2 import RC2
sys_argv=sys.argv[:]; sys.argv=['x']
from r370 import build
def pack_exact(p,lam):
    fam=[('V',v,frozenset(r%p for r in (lam*v,(1-lam)*v,-lam*v))) for v in range(1,p)]+[('S',t,frozenset(r%p for r in ((lam-1)*t,lam*t,(lam+1)*t))) for t in range(1,p)]
    fam=[f for f in fam if len(f[2])==3 and 0 not in f[2]]
    w=WCNF()
    for i in range(len(fam)): w.append([i+1],weight=1)
    by={}
    for i,f in enumerate(fam):
        for r in f[2]: by.setdefault(r,[]).append(i+1)
    for r,L in by.items():
        for i in range(len(L)):
            for j in range(i+1,len(L)): w.append([-L[i],-L[j]])
    # keep at least one free row for gamma: the number of triples is at most floor((p-2)/3) automatically when 3m <= p-2;
    # if 3m = p-1 we drop one triple afterwards.
    m=RC2(w).compute(); ch=[fam[i-1] for i in m if i>0]
    if 3*len(ch)>p-2: ch=ch[:-1]
    return ch
def f2rank(rows):
    b=[]
    for v in rows:
        for x in b: v=min(v,v^x)
        if v: b.append(v)
    return b
def full(p,lam,ch,verify=True):
    sh=(0,1,1,lam)
    act=lambda mo,j: frozenset((v//p)*p+(v%p+j*sh[v//p])%p for v in mo)
    used={0}.union(*[f[2] for f in ch]) if ch else {0}; free=[a for a in range(p) if a not in used]; gam=free[0]
    Vs=[f[1] for f in ch if f[0]=='V']; Ts=[f[1] for f in ch if f[0]=='S']
    base=build(p,lam,gam,Vs,Ts)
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
    rowsR=sorted(used|{gam}); rest=[a for a in range(p) if a not in rowsR]
    xd=lambda mo: sum(1 for v in mo if v<p)
    d2={mo for mo in tot if xd(mo)==2}
    # residual matrix: (a,a') x orbit class of the pure pair
    cls={}; mat={}
    for mo in d2:
        xs=frozenset(v for v in mo if v<p); pure=frozenset(v for v in mo if v>=p)
        c=min(tuple(sorted(act(pure,j))) for j in range(p))
        mat.setdefault(xs,set()).add(c)
    cid={}
    for xs in mat:
        for c in mat[xs]: cid.setdefault(c,len(cid))
    # rank factorisation over F_2: rows indexed by x-pairs, bitmask over classes, with combination tracking
    xs_list=sorted(mat,key=sorted); basis=[]   # (vector, set of x-pairs)
    for xs in xs_list:
        v=sum(1<<cid[c] for c in mat[xs]); comb={xs}
        for bv,bc in basis:
            if v^bv<v: v^=bv; comb=comb^bc
        if v: basis.append((v,comb)); basis.sort(key=lambda t:-t[0])
    r=len(basis)
    # express: residual = sum over basis vectors E_k (invariant quadric = sum of classes) times xi_k; get xi_k by solving
    # use reduced basis of class vectors: rows -> coordinates
    Evec=[bv for bv,_ in basis]
    # reduce to echelon with unique pivots
    piv=[]
    for i in range(len(Evec)):
        for j in range(len(Evec)):
            if i!=j:
                hb=Evec[i].bit_length()-1
                if Evec[j]>>hb&1: Evec[j]^=Evec[i]
    corr=[]
    inv_cid={k:c for c,k in cid.items()}
    for E in Evec:
        hb=E.bit_length()-1
        xi={xs for xs in xs_list if (sum(1<<cid[c] for c in mat[xs])>>hb)&1} if False else None
        corr.append(E)
    # coordinates of each row in the echelon basis: pivot bit of each basis vector
    pivs=[E.bit_length()-1 for E in Evec]
    corr_prods=[]
    for E,hb in zip(Evec,pivs):
        xi=set()
        for xs in xs_list:
            v=sum(1<<cid[c] for c in mat[xs])
            if v>>hb&1: xi.add(xs)
        Eq=set()
        for k in range(len(cid)):
            if E>>k&1:
                c=inv_cid[k]
                for j in range(p): Eq^={act(frozenset(c),j)}
        corr_prods.append((xi,Eq))
    mono=[({frozenset((a,p+b))},{frozenset((2*p+(a+b)%p,3*p+(a+lam*b)%p))}) for a in rest for b in range(p)]
    allp=prods+corr_prods+mono
    ok=None
    if verify:
        T=set()
        for F,G in allp: T^=mul(F,G)
        Q={frozenset((a,p+b,2*p+(a+b)%p,3*p+(a+lam*b)%p)) for a in range(p) for b in range(p)}
        ok=(T==Q)
    return dict(p=p,lam=lam,gam=gam,spokes=len(ch),orbit_products=len(prods),corrections=r,uncovered=len(rest),total=len(allp),ok=ok,prods=allp)
if __name__=='__main__':
    lam=int(sys_argv[1]); P=[int(a) for a in sys_argv[2:]]
    for p in P:
        t0=time.time(); ch=pack_exact(p,lam); res=full(p,lam,ch,verify=(p<=45))
        print('lambda',lam,'p',p,'max disjoint triples',len(ch),'of',(p-2)//3,'| orbit products',res['orbit_products'],'corrections (rank)',res['corrections'],'safe',(9*p-3)//2,'uncovered rows',res['uncovered'],'| TOTAL',res['total'],'| full expansion equals Q_p:',res['ok'],'| (p^2+1)/2 =',(p*p+1)//2,'| p^2/3 = %.0f'%(p*p/3),'| %.0fs'%(time.time()-t0),flush=True)
