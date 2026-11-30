import sys,itertools,collections,time,random
exec(open('r263.py').read().split("\nif __name__=='__main__'")[0])
N20=20; Km=127; KV=[1<<i for i in range(7)]; FV=[1<<i for i in range(7,20)]
q0=[a|b for a,b in itertools.combinations(FV,2)]; q1=[k|m for k in KV for m in FV]
def elim(cols,target):
    basis={}
    for v in cols:
        while v:
            h=v.bit_length()-1
            b=basis.get(h)
            if b is None: basis[h]=v; break
            v^=b
    v=target
    while v:
        h=v.bit_length()-1
        b=basis.get(h)
        if b is None: return False
        v^=b
    return True
def joint(T,relax=True):
    kd=lambda t: bin(t&Km).count('1')
    C=[{t&~Km for t in T if t&Km==1<<j} for j in range(7)]
    T2={t for t in T if kd(t)==2}
    monos={}; enc=lambda s,tag=0: sum(1<<monos.setdefault((tag,t),len(monos)) for t in s)
    P=pm(C[0],C[1])^pm(C[2],C[3])^pm(C[4],C[5])
    ok,null,part=solve_aff([enc(pm(C[6],{t})) for t in q0],enc(P))
    if not ok: return ('S0 unsolvable',None)
    d0=len(null)
    R0={q0[k] for k in range(len(q0)) if part>>k&1}
    cols=[]
    partner={0:1,1:0,2:3,3:2,4:5,5:4}
    for j in range(7):
        mult=C[partner[j]] if j<6 else R0
        for t in q1: cols.append(enc(pm({1<<j},{t}),1)|enc(pm(mult,{t}),2))
    for t in q1: cols.append(enc(pm(C[6],{t}),2))
    if relax:
        for code in null:
            Nq={q0[k] for k in range(len(q0)) if code>>k&1}
            for t in q1: cols.append(enc(pm(Nq,{t}),2))
    return ('pass' if elim(cols,enc(T2,1)) else 'FAIL',d0)
if __name__=='__main__':
    t0=time.time()
    # positive control
    y=lambda i:1<<i
    Q=[{y(7)|y(8),y(2)|y(7)},{y(7)|y(10)},{y(11)|y(12)},{y(11)|y(13),y(0)|y(11)},{y(14)|y(15)},{y(14)|y(16)},{y(17)|y(18)}]; R={y(17)|y(19)}
    assert not (pm(Q[0],Q[1])^pm(Q[2],Q[3])^pm(Q[4],Q[5])^pm(R,Q[6]))
    Tc=set()
    for j in range(7): Tc^=pm({1<<j},Q[j])
    print('control (true decomposition): relaxed',joint(Tc),'| unrelaxed with particular R_0',joint(Tc,False),flush=True)
    k3=reps[0]; adm,total=admissible(k3,K2,maxpi=10**6)
    random.seed(265); res=collections.Counter(); res2=collections.Counter()
    for a in random.sample(adm,30):
        n_,slots,T=instance(k3,K2,*a); r=joint(set(T)); res[r]+=1; res2[joint(set(T),False)[0]]+=1
        if time.time()-t0>400: break
    print('30 samples, relaxed joint second order (verdict, d0):',sorted(res.items(),key=str))
    print('same samples, unrelaxed with one particular R_0 (not a valid test, for information):',dict(res2))
    print('t=%.0f'%(time.time()-t0))
