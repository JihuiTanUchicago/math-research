# Round 84: alternating exact linear solves for the pairing (u0,u3),(u1,u),(u2,x'), x' = x + x01.
import random, time, sys, itertools, json
NV=13
names=['u0','u1','u2','u3','u4','x01','x12','x23','x34','x40',"x'",'u','v']
def M(*idx): return sum(1<<i for i in idx)
def pmul(P,Q):
    out=set()
    for m in P:
        for q in Q:
            if not m&q:
                x=m|q
                if x in out: out.discard(x)
                else: out.add(x)
    return out
def padd(P,Q): return P^Q
quad=[M(i,j) for i in range(NV) for j in range(i+1,NV)]; qidx={m:i for i,m in enumerate(quad)}
F=[0,3,1,11,2,10]                      # u0,u3,u1,u,u2,x'
T1={M(0,1,5),M(1,2,6),M(2,3,7),M(3,4,8),M(4,0,9)}
T=T1^{M(10,11,12),M(5,11,12)}          # x u v = (x'+x01) u v
def lhs(Q):
    out=set()
    for i in range(6): out^=pmul({1<<F[i]},Q[i])
    return out
def defect(Q):
    out=set()
    for i in range(3): out^=pmul(Q[2*i],Q[2*i+1])
    return out
def step(Q,T,side,rng,keep=0.9):
    # side 0: solve for positions 0,2,4 with 1,3,5 fixed ; side 1: the reverse
    xs=[2*i+side for i in range(3)]; ys=[2*i+1-side for i in range(3)]
    rhs=set(T)
    for j in ys: rhs^=pmul({1<<F[j]},Q[j])
    eqL={}
    for k,i in enumerate(xs):
        fb=1<<F[i]
        for n,m in enumerate(quad):
            if not m&fb:
                key=m|fb; eqL[key]=eqL.get(key,0)^(1<<(78*k+n+1))
    for m in rhs: eqL[m]=eqL.get(m,0)^1
    eqS={}
    for k,(i,j) in enumerate(zip(xs,ys)):
        for n,m in enumerate(quad):
            b=1<<(78*k+n+1)
            for q in Q[j]:
                if not m&q:
                    key=m|q; eqS[key]=eqS.get(key,0)^b
    piv={}
    def add(v):
        while v>1:
            h=v.bit_length()-1
            if h in piv: v^=piv[h]
            else: piv[h]=v; return True
        return v==0
    for v in eqL.values():
        if not add(v): return None
    rows=list(eqS.values()); rng.shuffle(rows)
    rej=0
    for v in rows:
        if not add(v): rej+=1
    # solution: free variables keep current value (with prob keep) else random
    cur=0
    for k,i in enumerate(xs):
        for m in Q[i]: cur|=1<<(78*k+qidx[m]+1)
    x=0
    for h in range(1,3*78+1):
        if h not in piv:
            bit=(cur>>h)&1
            if rng.random()>keep: bit=rng.getrandbits(1)
            if bit: x|=1<<h
    for h in sorted(piv):
        v=piv[h]
        val=(v&1)^(bin(v&x&~1&~(1<<h)).count('1')&1)
        if val: x|=1<<h
    Qn=list(Q)
    for k,i in enumerate(xs):
        Qn[i]=set(quad[n] for n in range(78) if (x>>(78*k+n+1))&1)
    return Qn,rej
def search(Q0,T,budget,seed,verbose=True):
    rng=random.Random(seed); t0=time.time(); best=(len(defect(Q0)),Q0); Q=Q0; it=0; side=0; stall=0
    while time.time()-t0<budget:
        keep=rng.choice([1.0,0.98,0.9,0.7])
        r=step(Q,T,side,rng,keep)
        assert r is not None
        Qn,rej=r; it+=1
        d=len(defect(Qn))
        assert lhs(Qn)==T
        if d==0:
            if verbose: print('  ZERO DEFECT after',it,'steps, %.1fs'%(time.time()-t0),flush=True)
            return Qn,it
        if d<best[0]: best=(d,Qn); stall=0
        else: stall+=1
        Q=Qn; side^=1
        if stall>60:
            Q=best[1] if rng.random()<0.5 else Q0; stall=0
            # random Koszul kick
            Q=[set(q) for q in Q]
            for _ in range(rng.randint(1,4)):
                i,j=rng.sample(range(6),2); lam={1<<k for k in range(NV) if rng.random()<0.15}
                Q[i]^=pmul({1<<F[j]},lam); Q[j]^=pmul({1<<F[i]},lam)
            best=(len(defect(Q)),Q) if rng.random()<0.3 else best
    if verbose: print('  no zero; steps',it,'best defect size',best[0],flush=True)
    return None,it
def show(P):
    return ' + '.join(''.join(names[i]+' ' for i in range(NV) if (m>>i)&1).strip().replace(' ','.') for m in sorted(P)) or '0'
if __name__=='__main__':
    # planted control: random exact solution with shared factors, then Koszul perturbation
    rng=random.Random(1)
    def rl(): 
        return {1<<k for k in range(NV) if rng.random()<0.3} or {1}
    okc=0
    for c in range(3):
        Qp=[]
        for i in range(3):
            lam=rl(); Qp+=[pmul(lam,rl()),pmul(lam,rl())]
        assert not defect(Qp)
        Tp=lhs(Qp)
        Qs=[set(q) for q in Qp]
        for _ in range(6):
            i,j=rng.sample(range(6),2); lam=rl()
            Qs[i]^=pmul({1<<F[j]},lam); Qs[j]^=pmul({1<<F[i]},lam)
        print('control',c,'start defect',len(defect(Qs)),flush=True)
        r,it=search(Qs,Tp,40,100+c)
        okc+= r is not None
    print('controls solved',okc,'of 3',flush=True)
    Q0=[{M(4,9)},{M(4,8),M(2,7)},{M(0,10),M(0,5)},{M(10,12),M(5,12)},{M(1,6)},{M(0,1)}]
    assert lhs(Q0)==T; print('hand start defect:',show(defect(Q0)))
    r,it=search(Q0,T,float(sys.argv[1]),7)
    if r:
        json.dump([sorted(q) for q in r],open('r84_solution.json','w'))
        for i in range(6): print(names[F[i]],':',show(r[i]))
