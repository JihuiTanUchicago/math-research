# Round 89: case (c'): forms spanning exactly 4 dimensions.  Lsp = K1 (3-dim killer of T_C5) + x.
import json, time, sys, itertools, random
exec(open('r88d.py').read().split("\nif __name__=='__main__':")[0])
def verify_slots(Q,Tt,slots):
    a=1<<NVV; tot=set()
    for i in range(3):
        P=set(Q[2*i+1]); Qq=set(Q[2*i])
        if slots[2*i]>=0: P^={a|(1<<slots[2*i])}
        if slots[2*i+1]>=0: Qq^={a|(1<<slots[2*i+1])}
        for x in mul(P,Qq): xor(tot,x)
    return tot=={a|m for m in Tt}
def invk(rows,k):
    aug=[(rows[i],1<<i) for i in range(k)]
    for c in range(k):
        p=next(i for i in range(c,k) if (aug[i][0]>>c)&1)
        aug[c],aug[p]=aug[p],aug[c]
        for i in range(k):
            if i!=c and (aug[i][0]>>c)&1: aug[i]=(aug[i][0]^aug[c][0],aug[i][1]^aug[c][1])
    return [a[1] for a in aug]
def recoordk(Tc,L,Mrows):
    k=len(L); Mi=invk(Mrows,k); Lm=sum(1<<i for i in L); out=set()
    img=[sum(1<<L[a] for a in range(k) if (Mi[j]>>a)&1) for j in range(k)]
    for m in Tc:
        P={m&~Lm}
        for j in range(k):
            if (m>>L[j])&1: P=mul(P,lin(img[j]))
        for x in P: xor(out,x)
    return out
def complete(vs,k):
    out=list(vs); span={0}
    for v in out: span|={s^v for s in span}
    for v in range(1,1<<k):
        if v not in span: out.append(v); span|={s^v for s in span}
    return out
if __name__=='__main__':
    rng=random.Random(9)
    def rl(): return {1<<k for k in range(NVV) if rng.random()<0.3} or {1}
    t0=time.time(); tot={'iso':0,'hyp':0,'UNSAT':0,'SAT':0,'UNK':0}; hits=[]
    TL=float(sys.argv[1]); which=[int(z) for z in sys.argv[2].split(',')]; unk=[]
    for ri,K in enumerate(reps):
        if ri not in which: continue
        B=[K[0],K[1],next(v for v in K if v not in (K[0],K[1],K[0]^K[1]))]
        Tc,L=coordinatise(Torig,B+[1<<10]); Lm=sum(1<<i for i in L)
        assert all(m&Lm for m in Tc)
        # isotropic: 2-dim subspaces H = <l1,m1> of F2^4 (35), complement arbitrary (gauge)
        seenH=set()
        for a in range(1,16):
            for b in range(a+1,16):
                H=frozenset((a,b,a^b))
                if H in seenH: continue
                seenH.add(H)
                M=complete([a,b],4)         # rows: l1,m1,l2,l3
                Tn=recoordk(Tc,L,M); slots=[L[0],L[1],L[2],-1,L[3],-1]
                st,Q=sat2(Tn,slots,TL,'c4_%s'%sys.argv[2]); tot['iso']+=1
                if st=='s UNKNOWN': unk.append((ri,'iso',M))
                key='UNSAT' if st=='s UNSATISFIABLE' else ('SAT' if st=='s SATISFIABLE' else 'UNK'); tot[key]+=1
                if Q: hits.append(dict(K=B,shape='iso',M=M,L=L,slots=slots,Q=[sorted(q) for q in Q],Tn=sorted(Tn),ver=verify_slots(Q,Tn,slots)))
        # hyperbolic: nondegenerate alternating forms on F2^4 (28)
        prs=list(itertools.combinations(range(4),2))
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
            if not ok: continue
            Tn=recoordk(Tc,L,M); slots=[L[0],L[1],L[2],L[3],-1,-1]
            st,Q=sat2(Tn,slots,TL,'c4_%s'%sys.argv[2]); tot['hyp']+=1
            if st=='s UNKNOWN': unk.append((ri,'hyp',M))
            key='UNSAT' if st=='s UNSATISFIABLE' else ('SAT' if st=='s SATISFIABLE' else 'UNK'); tot[key]+=1
            if Q: hits.append(dict(K=B,shape='hyp',M=M,L=L,slots=slots,Q=[sorted(q) for q in Q],Tn=sorted(Tn),ver=verify_slots(Q,Tn,slots)))
        print('rep done',tot,'%.0fs'%(time.time()-t0),flush=True)
    json.dump(dict(hits=hits,unk=unk,tot=tot),open('r89_res_%s.json'%sys.argv[2].replace(',','_'),'w')); print('hits',len(hits),[ (h['shape'],h['ver']) for h in hits][:5])
