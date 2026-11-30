# batched SAT version of r91b (cdcl3 -b: one process per representative, fork per instance)
import json, time, sys, os, subprocess
exec(open('r91b.py').read().split("\nif __name__=='__main__':")[0])
def run_rep_b(B,TAGL):
    out,Lp,free=cands_for(B)
    piv=echelon(B); rb={h:piv[h] for h in Lp}
    P=set(Torig)
    for h,v in piv.items(): P=subst(P,h,v)
    res={'cand':0,'o0':0,'o1':0,'UNSAT':0,'SAT':0,'UNK':0,'hits':[],'unk':[]}
    Lm4=sum(1<<i for i in Lp); batch=[]
    for c,M,g,zs in out:
        if not zs: continue
        Tn4=recoordk(P,Lp,M); Mi=invk(M,4)
        eimg=[sum(1<<Lp[a] for a in range(4) if (Mi[j]>>a)&1) for j in range(4)]
        for z0 in zs:
            for kc in range(16):
                z=z0
                for j in range(4):
                    if (kc>>j)&1: z^=rb[Lp[j]]
                v=0
                for i in range(10):
                    if (z>>i)&1:
                        if i in rb: v^=eimg[Lp.index(i)]^(rb[i]^(1<<i))
                        else: v^=1<<i
                zn=v; p=(zn&~Lm4).bit_length()-1
                Tn=subst(Tn4,p,zn)
                L=[Lp[0],Lp[1],Lp[2],Lp[3],10,p]; Lm=Lm4|(1<<10)|(1<<p)
                D0=[set() for _ in range(6)]; T2=set(); T3=set()
                for m in Tn:
                    cnt=bin(m&Lm).count('1')
                    assert cnt
                    if cnt==1: xor(D0[L.index((m&Lm).bit_length()-1)],m&~Lm)
                    elif cnt==2: T2.add(m)
                    elif cnt==3: T3.add(m)
                res['cand']+=1
                zz=set()
                for i in range(3):
                    for x in mul(D0[2*i],D0[2*i+1]): xor(zz,x)
                if zz: res['o0']+=1; continue
                S=dict(L=L,Lm=Lm,Wv=[i for i in range(13) if not (Lm>>i)&1],D0=D0,T2=T2,T3=T3,Tn=Tn)
                unk,r=order1(S)
                if r is None: res['o1']+=1; continue
                batch.append((c,z,L,Tn))
    if batch:
        fn='sat/batch_%s.q'%TAGL
        with open(fn,'w') as f:
            f.write('%d\n'%len(batch))
            for c,z,L,Tn in batch: f.write('13 '+' '.join(map(str,L))+' %d '%len(Tn)+' '.join(map(str,sorted(Tn)))+'\n')
        o=subprocess.run(['sat/cdcl3','-b',fn,'10'],capture_output=True,text=True).stdout
        sts=[ln for ln in o.split('\n') if ln.startswith('s ')]
        assert len(sts)==len(batch),(len(sts),len(batch))
        vs=[ln for ln in o.split('\n') if ln.startswith('v ')]
        for (c,z,L,Tn),s_ in zip(batch,sts):
            if s_=='s UNSATISFIABLE': res['UNSAT']+=1
            elif s_=='s SATISFIABLE': res['SAT']+=1; res['hits'].append(dict(B=B,c=c,z=z,L=L,Tn=sorted(Tn)))
            else: res['UNK']+=1; res['unk'].append((c,z))
    return res
if __name__=='__main__':
    R4=json.load(open('r81_reps.json'))
    if sys.argv[1]=='check':
        for ri in (2,5,7):
            t0=time.time(); a=run_rep(R4[ri],'chk'); t1=time.time()-t0; t0=time.time(); b=run_rep_b(R4[ri],'chk'); t2=time.time()-t0
            ks=('cand','o0','o1','UNSAT','SAT','UNK')
            print('rep',ri,[a[k] for k in ks],'%.1fs'%t1,' batched',[b[k] for k in ks],'%.1fs'%t2,'AGREE' if all(a[k]==b[k] for k in ks) else 'DIFFER',flush=True)
        sys.exit()
    budget=float(sys.argv[1]); start=int(sys.argv[2]); step=int(sys.argv[3]); TAG=sys.argv[4]; sf='r90d_%s.json'%TAG
    st=json.load(open(sf)) if os.path.exists(sf) else {'rep':start,'cand':0,'o0':0,'o1':0,'UNSAT':0,'SAT':0,'UNK':0,'hits':[],'unk':[]}
    t0=time.time()
    while st['rep']<len(R4) and time.time()-t0<budget:
        a=run_rep_b(R4[st['rep']],TAG)
        for k in ('cand','o0','o1','UNSAT','SAT','UNK'): st[k]+=a[k]
        st['hits']+=a['hits']; st['unk']+=[(st['rep'],)+tuple(u) for u in a['unk']]
        st['rep']+=step
        json.dump(st,open(sf+'.tmp','w')); os.replace(sf+'.tmp',sf)
    print(TAG,'rep',st['rep'],'of',len(R4),{k:st[k] for k in ('cand','o0','o1','UNSAT','SAT','UNK')},'%.0fs'%(time.time()-t0),flush=True)
