# r395.py (round 382): R040 five-row gadget (lambda = 3, gamma = 1, rows 0..4) translated by 5t, leftover rows monomial;
# residual analysis: per-copy blocks, quadrics, merging across copies, exact correction rank, full expansion.
import sys
sys.argv_=sys.argv[:]
sys.argv=['x']
import r394
def lin(p,g,i): return 1<<(g*p+i%p)
def gadget(p,lam,s):
    # closed form of section 10 (r367.py), translated by s: x_a -> x_{a+s}, z -> z+s, w -> w+s
    inv=pow(lam,-1,p); c=(lam-1)%p; beta=(-(lam+1)*inv)%p; c1=((lam*lam-1)*inv)%p; c2=((lam-1)**2*inv)%p; gam=1
    X=lambda a:lin(p,0,a+s); Y=lambda b:lin(p,1,b); Z=lambda q:lin(p,2,q+s); W=lambda d:lin(p,3,d+s)
    A1={X(0)|Z(0),X(c)|Y(beta),Y(0)|Z(gam)}; B1={X(gam)|W(gam),Y(0)|W(0)}
    A2={X(c)|Y(0),X(lam+1)|Z(c1),Z(c)|W(0)}; B2={X(lam)|Y(-1),X(lam+1)|Z(c2),Y(beta)|W(0),Z(c)|W(c)}
    return [(A1,B1),(A2,B2)]
def orbit(p,lam,F):
    sh=(0,1,1,lam); out=[]
    def act(m,j):
        o=0
        for b in range(4*p):
            if m>>b&1: G=b//p; o|=1<<(G*p+(b%p+j*sh[G])%p)
        return o
    for A,B in F:
        for j in range(p): out.append(({act(m,j) for m in A},{act(m,j) for m in B}))
    return out
def build(p,lam=3):
    T=p//5; prods=[]
    for t in range(T): prods+=orbit(p,lam,gadget(p,lam,5*t))
    for a in range(5*T,p):
        for b in range(p): prods.append(({lin(p,0,a)|lin(p,1,b)},{lin(p,2,a+b)|lin(p,3,a+lam*b)}))
    return prods
def target(p,lam): return {lin(p,0,a)|lin(p,1,b)|lin(p,2,a+b)|lin(p,3,a+lam*b) for a in range(p) for b in range(p)}
if __name__=='__main__':
    lam=3
    for p in [int(a) for a in sys.argv_[1:]]:
        prods=build(p,lam); tot=set()
        for A,B in prods: tot^=r394.mulset(A,B)
        R=tot^target(p,lam); xm=(1<<p)-1
        blocks={}
        for q in R: blocks.setdefault(q&xm,set()).symmetric_difference_update({q>>p})
        quads={}
        for xs,Q in blocks.items():
            if Q: quads.setdefault(frozenset(Q),[]).append(tuple(b for b in range(p) if xs>>b&1))
        # exact rank
        pid={}; basis=[]
        for xs,Q in blocks.items():
            v=0
            for q in Q:
                if q not in pid: pid[q]=len(pid)
                v^=1<<pid[q]
            for bb in basis: v=min(v,v^bb)
            if v: basis.append(v); basis.sort(reverse=True)
        T=p//5
        print('p',p,'copies',T,'orbit products',len(prods),'nonzero pair blocks',sum(1 for Q in blocks.values() if Q),'distinct quadrics',len(quads),'rank',len(basis),'total',len(prods)+len(basis),flush=True)
        if p in (11,13,17):
            for Q,prs in sorted(quads.items(),key=lambda t:t[1]): print('   ',prs,len(Q))

def verify_grouped(p,lam=3):
    prods=build(p,lam); tot=set()
    for A,B in prods: tot^=r394.mulset(A,B)
    R=tot^target(p,lam); xm=(1<<p)-1; blocks={}
    for q in R: blocks.setdefault(q&xm,set()).symmetric_difference_update({q>>p})
    groups={}
    for xs,Q in blocks.items():
        if Q: groups.setdefault(frozenset(Q),set()).add(xs)
    corr=[(xs,{q<<p for q in Q}) for Q,xs in groups.items()]
    tot2=set()
    for A,B in prods+corr: tot2^=r394.mulset(A,B)
    T=p//5; bound=2*p*T+(p-5*T)*p+4*T+1
    print('p',p,'grouped corrections',len(corr),'(<= 4T+1 =',4*T+1,') total',len(prods)+len(corr),'explicit bound',bound,'full expansion equals Q_p:',tot2==target(p,lam),flush=True)
