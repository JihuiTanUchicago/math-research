# Compare Q over F_p (SAT restriction model, d=3) with min_f nu^{(p)}_f(supp T) on random sparse tensors; look for Q > bound.
import itertools, random, sys, time, threading
from pysat.formula import IDPool
from pysat.solvers import Cadical153
def nu_p(supp, f, p):
    supp=list(supp); best=0
    def rec(start, chosen, used_other, cnt):
        nonlocal best
        best=max(best,len(chosen))
        for idx in range(start,len(supp)):
            c=supp[idx]; oth=[(k,c[k]) for k in range(3) if k!=f]
            if any(o in used_other for o in oth) or cnt.get(c[f],0)>=p-1: continue
            cnt[c[f]]=cnt.get(c[f],0)+1
            rec(idx+1, chosen+[c], used_other|set(oth), cnt)
            cnt[c[f]]-=1
    rec(0,[],frozenset(),{}); return best
def Q_at_least(T, ns, q, p, tl=15):
    pool=IDPool(); cl=[]
    def elem(name):
        lits=[pool.id((name,a)) for a in range(p)]
        cl.append(lits); cl.extend([[-x,-y] for x,y in itertools.combinations(lits,2)]); return name
    v=lambda n,a: pool.id((n,a))
    A=[{(i,a):elem(('A',k,i,a)) for i in range(q) for a in range(ns[k])} for k in range(3)]
    def mul(n1,n2,tag,scal=1):
        out=elem(tag)
        for a,b in itertools.product(range(p),repeat=2): cl.append([-v(n1,a),-v(n2,b),v(out,(scal*a*b)%p)])
        return out
    U={}
    for i,j in itertools.product(range(q),repeat=2):
        for c1,c2 in {(c[0],c[1]) for c in T}: U[(i,j,c1,c2)]=mul(A[0][(i,c1)],A[1][(j,c2)],('U',i,j,c1,c2))
    for i,j,k in itertools.product(range(q),repeat=3):
        terms=[mul(U[(i,j,c[0],c[1])],A[2][(k,c[2])],('t',i,j,k,c),T[c]) for c in T]
        cur=terms[0]
        for n,t in enumerate(terms[1:]):
            s=elem(('s',i,j,k,n))
            for a,b in itertools.product(range(p),repeat=2): cl.append([-v(cur,a),-v(t,b),v(s,(a+b)%p)])
            cur=s
        cl.append([v(cur,1 if i==j==k else 0)])
    from pysat.solvers import Glucose4
    S=Glucose4(bootstrap_with=cl); tm=threading.Timer(tl,S.interrupt); tm.start(); r=S.solve_limited(expect_interrupt=True); tm.cancel(); S.delete(); return r
if __name__=='__main__':
    seed,p,N,n,dens=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5])
    random.seed(seed); ns=(n,n,n); viol=0; tight=0; stats={}
    T0=time.time()
    for it in range(N):
        cells=[c for c in itertools.product(range(n),repeat=3) if random.random()<dens]
        if not cells: continue
        T={c:random.randrange(1,p) for c in cells}
        b=min(nu_p(cells,f,p) for f in range(3)); nu1=nu_p(cells,0,2)
        if time.time()-T0>420: break
        r=None
        if b<n:
            r=Q_at_least(T,ns,b+1,p)
            if r: viol+=1; print('VIOLATION',T,b,flush=True)
            if r is None: stats['timeout']=stats.get('timeout',0)+1
        qb=Q_at_least(T,ns,b,p) if b<=2 else None
        tight+=bool(qb); key=(nu1,b,qb); stats[key]=stats.get(key,0)+1
    print('done',it+1,'p',p,'n',n,'dens',dens,'samples',N,'violations',viol,'Q=bound in',tight,'time %.0f'%(time.time()-T0))
    print('(nu, min_f nu^(p)_f, Q>=bound) counts:',stats)
