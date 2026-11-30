import sys,itertools,collections
exec(open('r248.py').read().split("\nif __name__=='__main__'")[0])
def third(F2,Cn,T2,T3,q1,null,part,n):
    """returns list of equations (const, linmask, {pairmask}) in c in F2^d, d"""
    d=len(null); m1=len(q1)//4
    def polys(code): return [{q1[j*m1+i] for i in range(m1) if code>>(j*m1+i)&1} for j in range(4)]
    P=polys(part); N=[polys(x) for x in null]
    ks=[1<<i for i in range(4)]; q2=[a|b for a,b in itertools.combinations(ks,2)]
    monos={}; enc=lambda s,tag=0: sum(1<<monos.setdefault((tag,q),len(monos)) for q in s)
    S=lambda A,B: pm(A[0],B[1])^pm(A[2],B[3])
    cols=[]
    for j,mult in ((0,Cn[1]),(1,Cn[0]),(2,Cn[3]),(3,Cn[2])):
        for q in q2: cols.append(enc(pm({1<<j},{q}),1)|enc(pm(mult,{q}),2))
    basis={}
    for v in cols:
        while v:
            h=v.bit_length()-1
            if h in basis: v^=basis[h]
            else: basis[h]=v; break
    def red(v):
        while v:
            h=v.bit_length()-1
            hit=False
            for hh in sorted(basis,reverse=True):
                if v>>hh&1: v^=basis[hh]; hit=True
            if not hit: break
            if all(not (v>>hh&1) for hh in basis): break
        return v
    const=enc(T3,1)^enc(S(P,P),2)
    lin=[enc(S(N[k],P)^S(P,N[k])^S(N[k],N[k]),2) for k in range(d)]
    quad={(k,l):enc(S(N[k],N[l])^S(N[l],N[k]),2) for k in range(d) for l in range(k+1,d)}
    const=red(const); lin=[red(v) for v in lin]; quad={kl:red(v) for kl,v in quad.items()}
    allbits=const
    for v in lin: allbits|=v
    for v in quad.values(): allbits|=v
    eqs=[]
    for b in range(allbits.bit_length()):
        if allbits>>b&1:
            eqs.append((const>>b&1, sum(1<<k for k in range(d) if lin[k]>>b&1), frozenset(kl for kl,v in quad.items() if v>>b&1)))
    return eqs,d
def solve_quad(eqs,d):
    """exhaustive DFS with linear-equation propagation; returns True if a solution exists"""
    used=0
    for c,l,q in eqs:
        used|=l
        for k,m in q: used|=(1<<k)|(1<<m)
    vars_=[k for k in range(d) if used>>k&1]
    if any(c and not l and not q for c,l,q in eqs): return False,len(vars_),0
    import numpy as np
    nv=len(vars_)
    if nv>26: return None,nv,0
    idx=np.arange(1<<nv,dtype=np.uint32); pos={k:i for i,k in enumerate(vars_)}
    bit=lambda k:(idx>>pos[k])&1
    alive=np.ones(1<<nv,dtype=bool)
    for c,l,q in sorted(eqs,key=lambda e:len(e[2])):
        val=np.full(1<<nv,c,dtype=np.uint32)
        for k in range(d):
            if l>>k&1: val^=bit(k)
        for k,m in q: val^=bit(k)&bit(m)
        alive&=(val==0)
        if not alive.any(): return False,nv,1<<nv
    return True,nv,1<<nv
if __name__=='__main__':
    v=lambda *a: sum(1<<i for i in a)
    Q=[{v(4,5),v(2,4)},{v(4,6)},{v(7,8)},{v(7,9),v(0,7)}]; Tc=set()
    for j in range(4): Tc^=pm({1<<j},Q[j])
    for S_ in setup(Tc,10,[3,6,12,8]):
        eqs,d=third(*S_,10); print('control: d',d,'eqs',len(eqs),'result',solve_quad(eqs,d))
    rd=lambda fn:[tuple(map(int,l.split())) for l in open(fn).read().strip().split('\n')]
    n=10; C5=[(i,(i+1)%5) for i in range(5)]
    T0={(1<<e)|(1<<(5+v_))|(1<<(5+w)) for e,(v_,w) in enumerate(C5)}
    res=collections.Counter(); surv=set(); pts=0
    for k in rd('r242_C5_k4.txt'):
        for S_ in setup(T0,n,list(k)):
            eqs,d=third(*S_,n); r=solve_quad(eqs,d); res[(d,len(eqs),r[1],r[0])]+=1; pts+=r[2]
            if r[0] is not False: surv.add(k)
    print('(d, #eqs, #effective vars, solvable): count'); 
    for kk,vv in sorted(res.items(),key=str): print('  ',kk,vv)
    print('third-order survivors (killers):',len(surv),'| points enumerated',pts)
