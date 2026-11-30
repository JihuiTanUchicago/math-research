# Round 97: independent confirmation of s(C5) = 3 with the fixed-pairing SAT pipeline (10 variables, 2 terms).
import json, time, sys, itertools, subprocess, random
exec(open('r89.py').read().split("\nif __name__=='__main__':")[0])   # reps, G, coordinatise, recoordk, invk, mul, xor, lin, echelon
edges=[(0,1),(1,2),(2,3),(3,4),(4,0)]
TC5=set((1<<i)|(1<<j)|(1<<(5+k)) for k,(i,j) in enumerate(edges))
quad10=[(1<<i)|(1<<j) for i in range(10) for j in range(i+1,10)]
def batch_sat(insts,tag,tl=20):
    fn='sat/c5_%s.q'%tag
    with open(fn,'w') as f:
        f.write('%d\n'%len(insts))
        for slots,Tn in insts: f.write('10 '+' '.join(map(str,slots))+' %d '%len(Tn)+' '.join(map(str,sorted(Tn)))+'\n')
    o=subprocess.run(['sat/cdcl4','-b',fn,str(tl)],capture_output=True,text=True).stdout
    lines=o.split('\n'); sts=[]; models=[]
    for i,ln in enumerate(lines):
        if ln.startswith('s '):
            sts.append(ln); models.append(lines[i+1][2:] if ln=='s SATISFIABLE' else None)
    assert len(sts)==len(insts)
    return sts,models
def verify(model,slots,Tn):
    Q=[set(quad10[n] for n in range(45) if model[45*i+n]=='1') for i in range(6)]
    a=1<<10; tot=set()
    for i in range(3):
        P=set(Q[2*i+1]); Qq=set(Q[2*i])
        if slots[2*i]>=0: P^={a|(1<<slots[2*i])}
        if slots[2*i+1]>=0: Qq^={a|(1<<slots[2*i+1])}
        for x in mul(P,Qq): xor(tot,x)
    return tot=={a|m for m in Tn} and not Q[4] and not Q[5]
if __name__=='__main__':
    rng=random.Random(2)
    def rl(): return {1<<k for k in range(10) if rng.random()<0.35} or {1}
    # controls
    for name,slots in (('rank 4',[0,1,2,3,-2,-2]),('rank 3',[0,1,2,-1,-2,-2])):
        Qp=[]
        for i in range(2):
            lam=rl(); Qp+=[mul(lam,rl()),mul(lam,rl())]
        Tp=set()
        for i in range(4):
            if slots[i]>=0:
                for x in mul({1<<slots[i]},Qp[i]): xor(Tp,x)
        sts,ms=batch_sat([(slots,Tp)],'ctl'); print('control',name,sts[0],'verified' if ms[0] and verify(ms[0],slots,Tp) else '',flush=True)
    sts,ms=batch_sat([([0,1,2,3,-2,-2],{0b0000000111,0b0000111000 | 0})],'ctl'); 
    t0=time.time()
    # rank 3: Lsp = 3-dim killer, all ordered bases (l1,m1,l2)
    tot3={}; 
    for K in reps:
        B=[K[0],K[1],next(v for v in K if v not in (K[0],K[1],K[0]^K[1]))]
        Tc,L=coordinatise(TC5,B); insts=[]
        for rows in itertools.permutations(range(1,8),3):
            if rows[0]^rows[1]==rows[2]: continue
            Tn=recoordk(Tc,L,list(rows)); insts.append(([L[0],L[1],L[2],-1,-2,-2],Tn))
        sts,ms=batch_sat(insts,'r3')
        for s_ in sts: tot3[s_]=tot3.get(s_,0)+1
    print('rank 3 (5 killer reps x 168 bases):',tot3,'%.0fs'%(time.time()-t0),flush=True)
    # rank 4: Lsp = 4-dim killer (828 dihedral reps), all 28 symplectic structures
    R4=json.load(open('r81_reps.json')); prs=list(itertools.combinations(range(4),2)); tot4={}; hits=[]
    forms=[]
    for c in range(1,64):
        pi=[[0]*4 for _ in range(4)]
        for n,(j,k) in enumerate(prs):
            if (c>>n)&1: pi[j][k]=pi[k][j]=1
        form=lambda x,y: sum(pi[i][j] for i in range(4) for j in range(4) if (x>>i)&1 and (y>>j)&1)&1
        space=[1,2,4,8]; M=[]; ok=True
        while space:
            x=space.pop(0); k=next((i for i,y in enumerate(space) if form(x,y)),None)
            if k is None: ok=False; break
            y=space.pop(k); M+=[x,y]
            space=[v^(x if form(v,y) else 0)^(y if form(v,x) else 0) for v in space]
        if ok: forms.append(M)
    assert len(forms)==28
    for ri,B in enumerate(R4):
        Tc,L=coordinatise(TC5,list(B)); insts=[]
        for M in forms:
            Tn=recoordk(Tc,L,M); insts.append(([L[0],L[1],L[2],L[3],-2,-2],Tn))
        sts,ms=batch_sat(insts,'r4')
        for s_,m,(sl,Tn) in zip(sts,ms,insts):
            tot4[s_]=tot4.get(s_,0)+1
            if m: hits.append((ri,verify(m,sl,Tn)))
        if time.time()-t0>250: print('TIME at rep',ri); break
    print('rank 4 (reps done %d of 828, 28 structures each):'%(ri+1),tot4,'hits',hits[:3],'%.0fs'%(time.time()-t0),flush=True)
