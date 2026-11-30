# case (b) deduplicated by the 5-dim space K1 = K1' + y up to the dihedral group.
import json, time, sys, os
exec(open('r90.py').read().split("\nif __name__=='__main__':")[0])
def jobs5():
    if os.path.exists('r90_jobs.json'): return json.load(open('r90_jobs.json'))
    R4=json.load(open('r81_reps.json')); seen=set(); out=[]
    for B in R4:
        piv=echelon(B); free=[i for i in range(10) if i not in piv]
        for c in range(1,64):
            y=sum(1<<free[i] for i in range(6) if (c>>i)&1)
            key=min(red([perm_apply(v,g) for v in list(B)+[y]]) for g in G)
            if key in seen: continue
            seen.add(key); out.append(list(key))
    json.dump(out,open('r90_jobs.json','w')); return out
if __name__=='__main__':
    J=jobs5(); print('distinct 5-dim K1 (containing a 4-dim killer) up to dihedral:',len(J),flush=True)
    if len(sys.argv)<2: sys.exit()
    budget=float(sys.argv[1]); start=int(sys.argv[2]); step=int(sys.argv[3]); tag=sys.argv[4]; sf='r90b_%s.json'%tag
    st={'i':start,'lsp':0,'fo_lsp':0,'fo':0,'o1':0,'o2alive':0,'UNSAT':0,'SAT':0,'UNK':0,'hits':[],'unk':[]}
    if os.path.exists(sf): st=json.load(open(sf))
    t0=time.time()
    while st['i']<len(J) and time.time()-t0<budget:
        forms=list(J[st['i']])+[1<<10]
        r=pipeline(forms); assert r[0]=='ok'
        st['lsp']+=1; st['fo']+=r[1]; st['o1']+=r[2]; st['o2alive']+=r[3]
        if r[1]: st['fo_lsp']+=1
        if r[3]:
            Tc,L=coordinatise(Torig,forms)
            for comb,rr in r[4]:
                pi=[[0]*6 for _ in range(6)]
                for n,(j,k) in enumerate(pairs):
                    if (comb>>n)&1: pi[j][k]=pi[k][j]=1
                S=make_S(Tc,L,pi); s_,Q=sat2(S['Tn'],S['L'],10,'b'+tag)
                if s_=='s UNSATISFIABLE': st['UNSAT']+=1
                elif s_=='s SATISFIABLE': st['SAT']+=1; st['hits'].append(dict(forms=forms,comb=comb,L=S['L'],Tn=sorted(S['Tn']),Q=Q))
                else: st['UNK']+=1; st['unk'].append((st['i'],comb))
        st['i']+=step
        if st['lsp']%5==0: json.dump(st,open(sf+'.tmp','w')); os.replace(sf+'.tmp',sf)
    json.dump(st,open(sf+'.tmp','w')); os.replace(sf+'.tmp',sf)
    print(tag,'i',st['i'],'of',len(J),{k:st[k] for k in ('lsp','fo_lsp','fo','o1','o2alive','UNSAT','SAT','UNK')},'%.0fs'%(time.time()-t0),flush=True)
