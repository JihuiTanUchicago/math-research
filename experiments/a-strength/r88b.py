import json, time, sys, os, random
exec(open('r88.py').read().split("\nif __name__=='__main__':")[0])
def process_T(Tc,L,tl=10,tag='deg'):
    cands,C=order_zero(Tc,L); res={'cands':len(cands),'UNSAT':0,'SAT':0,'UNK':0}
    for nu,comb,rho,pi in cands:
        Tn=recoord(Tc,L,basis_for(nu,pi,rho)); st,Q=sat_degenerate(Tn,L,tl,tag)
        if st=='s UNSATISFIABLE': res['UNSAT']+=1
        elif st=='s SATISFIABLE': res['SAT']+=1; res['ver']=verify_deg(Q,Tn,L); return res
        else: res['UNK']+=1
    return res
if __name__=='__main__':
    mode=sys.argv[1]
    if mode=='ctl':
        rng=random.Random(11)
        def rl(): return {1<<k for k in range(NVV) if rng.random()<0.3} or {1}
        for t in range(3):
            Fl=[0,1,2,3,4]; Qp=[]
            for i in range(3):
                lam=rl(); Qp+=[mul(lam,rl()),mul(lam,rl())]
            Tp=set()
            for i in range(5):
                for x in mul({1<<Fl[i]},Qp[i]): xor(Tp,x)
            # scramble the forms inside Lsp by a random GL5 change so the planted pairing is hidden
            while True:
                rows=[rng.randrange(1,32) for _ in range(5)]
                try: inv5(rows); break
                except StopIteration: pass
            Ts=recoord(Tp,Fl,rows)
            print('scrambled planted control',t,process_T(Ts,Fl),flush=True)
    else:
        budget=float(sys.argv[2]); par=int(sys.argv[3])
        R4=json.load(open('r81_reps.json'))
        jobs=[('K4+x',B,[list(B)+[1<<10]]) for B in R4]
        for K in reps:
            B=[K[0],K[1],next(v for v in K if v not in (K[0],K[1],K[0]^K[1]))]
            piv=echelon(B); free=[i for i in range(10) if i not in piv]
            for c in range(128):
                d=sum(1<<free[i] for i in range(7) if (c>>i)&1)
                jobs.append(('K3+x+d,u',B,[B+[(1<<10)|d,1<<11]]))
        sf='r88_state_%d.json'%par
        st={'i':par,'lsp':0,'cands':0,'UNSAT':0,'SAT':0,'UNK':0,'hits':[],'notkiller':0}
        if os.path.exists(sf): st=json.load(open(sf))
        t0=time.time()
        while st['i']<len(jobs) and time.time()-t0<budget:
            kind,B,fl=jobs[st['i']]
            r=process(fl[0],10,'deg%d'%par)
            if r is None: st['notkiller']+=1
            else:
                st['lsp']+=1
                for k in ('cands','UNSAT','SAT','UNK'): st[k]+=r[k]
                if r['hit']: st['hits'].append(r['hit'])
            st['i']+=2
            json.dump(st,open(sf+'.tmp','w')); os.replace(sf+'.tmp',sf)
        print('par',par,'i',st['i'],'of',len(jobs),{k:st[k] for k in ('lsp','cands','UNSAT','SAT','UNK','notkiller')},'hits',len(st['hits']),'%.0fs'%(time.time()-t0),flush=True)
