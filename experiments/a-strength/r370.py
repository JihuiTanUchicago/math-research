# r370.py (round 358): hub construction. Hub product: A1 = x0 z0 + y0 z_gam + (additions), B1 = x_gam w_gam + y0 w0.
# Spoke of type Z, parameter v != 0 (rows lam v, (1-lam) v, -lam v):
#   A = x_{-lam v} w0 + x_{lam v} w_{lam v} + y0 z_{(1-lam)v},  B = x_{(1-lam)v} w_{(1-lam)v} + y0 z_{lam v} + y_v z_{(1-lam)v},
#   hub addition x_{-lam v} z_{lam v} + x_{lam v} z_{-lam v}.
# Spoke of type S, parameter t != 0 (rows (lam-1)t, lam t, (lam+1)t): the second product of R040 scaled by t,
#   A = x_{ct} y0 + x_{(lam+1)t} z_{c1 t} + z_{ct} w0,  B = x_{lam t} y_{-t} + x_{(lam+1)t} z_{c2 t} + y_{beta t} w0 + z_{ct} w_{ct},
#   hub addition x_{ct} y_{beta t}.
# Direct expansion check, then a randomized greedy packing of disjoint row triples and the resulting product count.
import sys,random
def build(p,lam,gam,Vs,Ts):
    inv=pow(lam,-1,p); c=lam-1; beta=(-(lam+1)*inv)%p; c1=((lam*lam-1)*inv)%p; c2=((lam-1)**2*inv)%p
    V=lambda G,i: 'xyzw'.index(G)*p+i%p
    m=lambda a,b: frozenset((V(*a),V(*b)))
    A1={m(('x',0),('z',0)),m(('y',0),('z',gam))}; B1={m(('x',gam),('w',gam)),m(('y',0),('w',0))}
    prods=[]
    for v in Vs:
        A1^={m(('x',-lam*v),('z',lam*v)),m(('x',lam*v),('z',-lam*v))}
        prods.append(({m(('x',-lam*v),('w',0)),m(('x',lam*v),('w',lam*v)),m(('y',0),('z',(1-lam)*v))},
                      {m(('x',(1-lam)*v),('w',(1-lam)*v)),m(('y',0),('z',lam*v)),m(('y',v),('z',(1-lam)*v))}))
    for t in Ts:
        A1^={m(('x',c*t),('y',beta*t))}
        prods.append(({m(('x',c*t),('y',0)),m(('x',(lam+1)*t),('z',c1*t)),m(('z',c*t),('w',0))},
                      {m(('x',lam*t),('y',-t)),m(('x',(lam+1)*t),('z',c2*t)),m(('y',beta*t),('w',0)),m(('z',c*t),('w',c*t))}))
    return [(A1,B1)]+prods
def check(p,lam,gam,Vs,Ts):
    sh=(0,1,1,lam); tot=set()
    for F,G in build(p,lam,gam,Vs,Ts):
        prod=set()
        for a in F:
            for b in G:
                if not (a&b): prod^={a|b}
        for j in range(p): tot^={frozenset((v//p)*p+(v%p+j*sh[v//p])%p for v in mo) for mo in prod}
    xd=lambda mo: sum(1 for v in mo if v<p)
    R=[0,gam%p]+[r%p for v in Vs for r in (lam*v,(1-lam)*v,-lam*v)]+[r%p for t in Ts for r in ((lam-1)*t,lam*t,(lam+1)*t)]
    if len(set(R))!=len(R): return None
    target={frozenset((a,p+b,2*p+(a+b)%p,3*p+(a+lam*b)%p)) for a in R for b in range(p)}
    return (not any(xd(mo)==0 for mo in tot)) and {mo for mo in tot if xd(mo)==1}==target and all(xd(mo)<=2 for mo in tot)
def pack(p,lam,tries,rnd):
    best=None
    fam=[('V',v,frozenset(r%p for r in (lam*v,(1-lam)*v,-lam*v))) for v in range(1,p)]+[('S',t,frozenset(r%p for r in ((lam-1)*t,lam*t,(lam+1)*t))) for t in range(1,p)]
    fam=[f for f in fam if len(f[2])==3 and 0 not in f[2]]
    for _ in range(tries):
        rnd.shuffle(fam); used={0}; ch=[]
        for f in fam:
            if not (f[2]&used): used|=f[2]; ch.append(f)
        if best is None or len(ch)>len(best): best=list(ch)
    return best
if __name__=='__main__':
    rnd=random.Random(1)
    def primes(a,b): return [n for n in range(a,b) if all(n%d for d in range(2,int(n**.5)+1))]
    for lam in (3,2,4,5):
        for p in primes(7,120):
            if lam%p in (0,1) or (lam+1)%p==0: continue
            ch=pack(p,lam,300,rnd); used={0}.union(*[f[2] for f in ch]); free=[a for a in range(p) if a not in used]
            if not free: ch=ch[:-1]; used={0}.union(*[f[2] for f in ch]); free=[a for a in range(p) if a not in used]
            gam=free[0]; Vs=[f[1] for f in ch if f[0]=='V']; Ts=[f[1] for f in ch if f[0]=='S']
            ok=check(p,lam,gam,Vs,Ts); m_=len(ch); rows=2+3*m_; rest=p-rows
            total=p*(1+m_)+rest*p+(9*p-3)//2
            print('lambda',lam,'p',p,'spokes',m_,'(Z %d, S %d)'%(len(Vs),len(Ts)),'rows per orbit set',rows,'of',p,'verified',ok,'| products <= %d'%total,'| ratio to p^2: %.3f'%(total/p/p),'| (2/5) bound', 2*p*(p//5)+(p%5)*p+(9*p-3)//2 if lam==3 else '-', '| (p^2+1)/2 =',(p*p+1)//2,flush=True)
