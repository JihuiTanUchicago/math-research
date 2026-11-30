import json, time, sys, os, subprocess
exec(open('r88.py').read().split("\nif __name__=='__main__':")[0])
def sat2(Tt,Fl6,tl,tag):
    open('sat/%s.q'%tag,'w').write('13\n'+' '.join(map(str,Fl6))+'\n%d\n'%len(Tt)+' '.join(map(str,sorted(Tt)))+'\n')
    out=subprocess.run(['sat/cdcl2','-q','sat/%s.q'%tag,str(tl)],capture_output=True,text=True).stdout
    st=out.split('\n')[0]; Q=None
    if st=='s SATISFIABLE':
        mdl=out.split('\nv ')[1].split('\n')[0]; Q=[set(quadm[n] for n in range(78) if mdl[78*i+n]=='1') for i in range(6)]
    return st,Q
def process2(forms,tl,tag):
    Tc,L=coordinatise(Torig,forms); Lm=sum(1<<i for i in L)
    if any(not m&Lm for m in Tc): return None
    cands,C=order_zero(Tc,L)
    res={'cands':len(cands),'UNSAT':0,'SAT':0,'UNK':0,'hit':None}
    for nu,comb,rho,pi in cands:
        Mrows=basis_for(nu,pi,rho); Tn=recoord(Tc,L,Mrows)
        st,Q=sat2(Tn,L+[-1],tl,tag)
        if st=='s UNSATISFIABLE': res['UNSAT']+=1
        elif st=='s SATISFIABLE':
            res['SAT']+=1; res['hit']=dict(forms=forms,nu=nu,comb=comb,Mrows=Mrows,L=L,Q=[sorted(q) for q in Q],Tn=sorted(Tn),verified=verify_deg(Q,Tn,L)); return res
        else: res['UNK']+=1; res.setdefault('unk',[]).append((nu,comb))
    return res
if __name__=='__main__':
    budget=float(sys.argv[1]); par=int(sys.argv[2])
    R4=json.load(open('r81_reps.json'))
    jobs=[[1<<1,1<<4,(1<<10)|(1<<2),(1<<11)|(1<<3),(1<<12)|(1<<7)]]+[list(B)+[1<<10] for B in R4]
    for K in reps:
        B=[K[0],K[1],next(v for v in K if v not in (K[0],K[1],K[0]^K[1]))]
        piv=echelon(B); free=[i for i in range(10) if i not in piv]
        for c in range(128):
            d=sum(1<<free[i] for i in range(7) if (c>>i)&1); jobs.append(B+[(1<<10)|d,1<<11])
    sf='r88c_state_%d.json'%par
    st={'i':par,'lsp':0,'cands':0,'UNSAT':0,'SAT':0,'UNK':0,'hits':[],'notkiller':0,'unk':[]}
    if os.path.exists(sf): st=json.load(open(sf))
    t0=time.time()
    while st['i']<len(jobs) and time.time()-t0<budget:
        r=process2(jobs[st['i']],10,'deg%d'%par)
        if r is None: st['notkiller']+=1
        else:
            st['lsp']+=1
            for k in ('cands','UNSAT','SAT','UNK'): st[k]+=r[k]
            if r['hit']: st['hits'].append(r['hit'])
            if r.get('unk'): st['unk'].append((st['i'],r['unk']))
        st['i']+=2
        json.dump(st,open(sf+'.tmp','w')); os.replace(sf+'.tmp',sf)
    print('par',par,'i',st['i'],'of',len(jobs),{k:st[k] for k in ('lsp','cands','UNSAT','SAT','UNK','notkiller')},'hits',len(st['hits']),'%.0fs'%(time.time()-t0),flush=True)
