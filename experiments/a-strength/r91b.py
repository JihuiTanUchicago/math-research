# faster case (b) runner: coordinates for (K1', w) computed once, z substituted per candidate.
import json, time, sys, os, itertools
exec(open('r90d.py').read().split("\nif __name__=='__main__':")[0])
def run_rep(B,TAGL,st=None,collect=None):
    out,Lp,free=cands_for(B)
    piv=echelon(B); rb={h:piv[h] for h in Lp}
    P=set(Torig)
    for h,v in piv.items(): P=subst(P,h,v)
    res={'cand':0,'o0':0,'o1':0,'UNSAT':0,'SAT':0,'UNK':0,'hits':[],'unk':[]}
    Lm4=sum(1<<i for i in Lp)
    for c,M,g,zs in out:
        if not zs: continue
        Tn4=recoordk(P,Lp,M); Mi=invk(M,4)
        eimg=[sum(1<<Lp[a] for a in range(4) if (Mi[j]>>a)&1) for j in range(4)]
        def newz(z):
            v=0
            for i in range(10):
                if (z>>i)&1:
                    if i in rb: v^=eimg[Lp.index(i)]^(rb[i]^(1<<i))
                    else: v^=1<<i
            return v
        for z0 in zs:
            for kc in range(16):
                z=z0
                for j in range(4):
                    if (kc>>j)&1: z^=rb[Lp[j]]
                zn=newz(z); nf=zn&~Lm4; p=nf.bit_length()-1
                Tn=subst(Tn4,p,zn)
                L=[Lp[0],Lp[1],Lp[2],Lp[3],10,p]; Lm=Lm4|(1<<10)|(1<<p)
                D0=[set() for _ in range(6)]; T2=set(); T3=set(); bad=False
                for m in Tn:
                    cnt=bin(m&Lm).count('1')
                    if cnt==1: xor(D0[L.index((m&Lm).bit_length()-1)],m&~Lm)
                    elif cnt==2: T2.add(m)
                    elif cnt==3: T3.add(m)
                    elif cnt==0: bad=True
                assert not bad
                res['cand']+=1
                zz=set()
                for i in range(3):
                    for x in mul(D0[2*i],D0[2*i+1]): xor(zz,x)
                if zz: res['o0']+=1; continue
                S=dict(L=L,Lm=Lm,Wv=[i for i in range(13) if not (Lm>>i)&1],D0=D0,T2=T2,T3=T3,Tn=Tn)
                unk,r=order1(S)
                if r is None: res['o1']+=1; continue
                s_,Q=sat2(Tn,L,10,'bn%s'%TAGL)
                if s_=='s UNSATISFIABLE': res['UNSAT']+=1
                elif s_=='s SATISFIABLE': res['SAT']+=1; res['hits'].append(dict(B=B,c=c,z=z,L=L,Tn=sorted(Tn),Q=Q))
                else: res['UNK']+=1; res['unk'].append((c,z))
    return res
if __name__=='__main__':
    if sys.argv[1]=='check':
        R4=json.load(open('r81_reps.json')); TAG='chk'
        for ri in (0,1,3):
            t0=time.time(); a=run_rep(R4[ri],'chk'); t1=time.time()-t0
            print('rep',ri,{k:a[k] for k in ('cand','o0','o1','UNSAT','SAT','UNK')},'%.1fs'%t1,flush=True)
        sys.exit()
    budget=float(sys.argv[1]); start=int(sys.argv[2]); step=int(sys.argv[3]); TAG=sys.argv[4]; sf='r90d_%s.json'%TAG
    R4=json.load(open('r81_reps.json'))
    st=json.load(open(sf)) if os.path.exists(sf) else {'rep':start,'cand':0,'o0':0,'o1':0,'UNSAT':0,'SAT':0,'UNK':0,'hits':[],'unk':[]}
    t0=time.time()
    while st['rep']<len(R4) and time.time()-t0<budget:
        a=run_rep(R4[st['rep']],TAG)
        for k in ('cand','o0','o1','UNSAT','SAT','UNK'): st[k]+=a[k]
        st['hits']+=a['hits']; st['unk']+=[(st['rep'],)+tuple(u) for u in a['unk']]
        st['rep']+=step
        json.dump(st,open(sf+'.tmp','w')); os.replace(sf+'.tmp',sf)
    print(TAG,'rep',st['rep'],'of',len(R4),{k:st[k] for k in ('cand','o0','o1','UNSAT','SAT','UNK')},'%.0fs'%(time.time()-t0),flush=True)
