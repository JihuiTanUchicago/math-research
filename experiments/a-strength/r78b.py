# Round 78b: order two for the 24 adapted pairings of the f = u2 family.
import json, time, sys, itertools
import numpy as np
exec(open('r78.py').read().split("\nif __name__=='__main__':")[0])
def polys(vec,unk,L):
    D=[set() for _ in range(6)]
    for n,(a,c,w) in enumerate(unk):
        if (vec>>(n+1))&1: D[a].add((1<<L[c])|(1<<w))
    return D
def split_basis(basis,Amask):
    # returns sigma dirs (independent A-parts) and tau dirs (zero A-part)
    piv={}; sig=[]; tau=[]
    for b in basis:
        v=b
        while True:
            a=v&Amask
            if not a: tau.append(v); break
            h=a.bit_length()-1
            if h in piv: v^=piv[h]
            else: piv[h]=v; sig.append(v); break
    return sig,tau
def run(g,verbose=True):
    S=adapted(g); L=S['L']; Lm=S['Lm']; D0=S['D0']
    unk,r=order1(S); part,basis=r
    Amask=sum(1<<(n+1) for n,(a,c,w) in enumerate(unk) if a&1)
    sig,tau=split_basis(basis,Amask); ns=len(sig); nt=len(tau)
    P0=polys(part,unk,L); PS=[polys(v,unk,L) for v in sig]; PT=[polys(v,unk,L) for v in tau]
    # term indexing
    tid={}; 
    def t(key):
        if key not in tid: tid[key]=len(tid)
        return tid[key]
    t('1')
    for k in range(ns): t(('s',k))
    for j in range(ns):
        for k in range(j+1,ns): t(('ss',j,k))
    for j in range(nt): t(('t',j))
    for k in range(ns):
        for j in range(nt): t(('st',k,j))
    A2=[(i,c1,c2) for i in range(3) for c1 in range(6) for c2 in range(c1+1,6)]
    eqP={}; eqA={}
    def add(prod,key):
        b=1<<t(key)
        for m in prod: eqP[m]=eqP.get(m,0)^b
    for i in range(3):
        Bp=[P0[2*i]]+[p[2*i] for p in PS]; Ap=[P0[2*i+1]]+[p[2*i+1] for p in PS]
        for k in range(ns+1):
            for k2 in range(ns+1):
                pr=mul(Bp[k],Ap[k2])
                if not pr: continue
                if k==0 and k2==0: key='1'
                elif k==0: key=('s',k2-1)
                elif k2==0: key=('s',k-1)
                elif k==k2: key=('s',k-1)
                else: key=('ss',min(k,k2)-1,max(k,k2)-1)
                add(pr,key)
        for j in range(nt):
            Tb=PT[j][2*i]
            if not Tb: continue
            for k2 in range(ns+1):
                pr=mul(Tb,Ap[k2])
                if pr: add(pr,('t',j) if k2==0 else ('st',k2-1,j))
        assert not D0[2*i+1]
    for n,(i,c1,c2) in enumerate(A2):
        mm=(1<<L[c1])|(1<<L[c2])
        for q in D0[2*i]: eqA[mm|q]=eqA.get(mm|q,0)^(1<<n)
    keys=set(eqP)|set(eqA)
    rows=[(eqA.get(k,0),eqP.get(k,0)) for k in keys]
    # eliminate A2
    piv={}; red=[]
    for a,pmask in rows:
        while a:
            h=a.bit_length()-1
            if h in piv: a^=piv[h][0]; pmask^=piv[h][1]
            else: piv[h]=(a,pmask); break
        if not a and pmask: red.append(pmask)
    # eliminate tau / st terms to extract pure-sigma equations
    npure=1+ns+ns*(ns-1)//2
    piv={}; pure=[]; mixed=[]
    for v in red:
        while v>>npure:
            h=v.bit_length()-1
            if h in piv: v^=piv[h]
            else: piv[h]=v; break
        if v and not v>>npure: pure.append(v)
    mixed=list(piv.values())
    # reduce pure
    pv={}; 
    for v in pure:
        while v:
            h=v.bit_length()-1
            if h in pv: v^=pv[h]
            else: pv[h]=v; break
    pure=list(pv.values())
    if verbose: print('g',g,'ns',ns,'nt',nt,'reduced eqs',len(red),'pure',len(pure),'mixed',len(mixed),flush=True)
    # enumerate sigma on pure equations with numpy
    M=1<<ns
    sg=np.arange(M,dtype=np.uint32)
    bits=[((sg>>k)&1).astype(np.uint8) for k in range(ns)]
    alive=np.ones(M,dtype=bool)
    pairidx={}
    idx=1+ns
    for j in range(ns):
        for k in range(j+1,ns): pairidx[idx]=(j,k); idx+=1
    for v in pure:
        val=np.zeros(M,dtype=np.uint8)
        if v&1: val^=1
        x=v>>1; i=1
        while x:
            if x&1:
                if i<=ns: val^=bits[i-1]
                else:
                    j,k=pairidx[i]; val^=bits[j]&bits[k]
            x>>=1; i+=1
        alive&=(val==0)
        if not alive.any(): break
    surv=np.nonzero(alive)[0]
    if verbose: print('   sigma surviving pure equations:',len(surv),'of',M,flush=True)
    # full consistency for survivors
    good=[]
    st0=1+ns+ns*(ns-1)//2
    for s in surv[:200000]:
        s=int(s)
        eqs=[]
        for v in mixed+pure:
            c=v&1
            x=(v>>1)&((1<<ns)-1); c^=bin(x&s).count('1')&1
            y=(v>>(1+ns))&((1<<(ns*(ns-1)//2))-1); i=1+ns
            while y:
                if y&1:
                    j,k=pairidx[i]
                    if (s>>j)&1 and (s>>k)&1: c^=1
                y>>=1; i+=1
            trow=(v>>st0)&((1<<nt)-1)
            z=v>>(st0+nt)
            for k in range(ns):
                if (s>>k)&1: trow^=(z>>(k*nt))&((1<<nt)-1)
            eqs.append((trow<<1)|c)
        if consistent(eqs): good.append(s)
    if verbose: print('   sigma passing full degree-2 test:',len(good),flush=True)
    return dict(S=S,unk=unk,part=part,sig=sig,tau=tau,good=good,nsurv=len(surv))
if __name__=='__main__':
    ok=json.load(open('r78_ok.json')); t0=time.time(); out=[]
    for g in ok:
        R=run(tuple(g)); out.append((g,R['nsurv'],len(R['good']),R['good'][:50]))
        if time.time()-t0>240: print('TIME'); break
    json.dump(out,open('r78_order2.json','w'))
    print('pairings done',len(out),'total sigma passing order two:',sum(o[2] for o in out),'%.0fs'%(time.time()-t0))
