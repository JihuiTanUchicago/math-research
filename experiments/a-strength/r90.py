# Round 90: case (b): Lsp = K1' + <y, x>, K1' a 4-dim killer of T_C5, y in V1/K1' nonzero.
import json, time, sys, os, subprocess
exec(open('r80.py').read().split("\nif __name__=='__main__':")[0])
quadm=[(1<<i)|(1<<j) for i in range(13) for j in range(i+1,13)]
def sat2(Tt,Fl6,tl,tag):
    open('sat/%s.q'%tag,'w').write('13\n'+' '.join(map(str,Fl6))+'\n%d\n'%len(Tt)+' '.join(map(str,sorted(Tt)))+'\n')
    out=subprocess.run(['sat/cdcl2','-q','sat/%s.q'%tag,str(tl)],capture_output=True,text=True).stdout
    st=out.split('\n')[0]; Q=None
    if st=='s SATISFIABLE':
        mdl=out.split('\nv ')[1].split('\n')[0]; Q=[sorted(quadm[n] for n in range(78) if mdl[78*i+n]=='1') for i in range(6)]
    return st,Q
if __name__=='__main__':
    budget=float(sys.argv[1]); start=int(sys.argv[2]); step=int(sys.argv[3]); tag=sys.argv[4]; sf='r90_%s.json'%tag
    R4=json.load(open('r81_reps.json'))
    st={'rep':start,'lsp':0,'fo_lsp':0,'fo':0,'o1':0,'o2alive':0,'UNSAT':0,'SAT':0,'UNK':0,'hits':[],'unk':[]}
    if os.path.exists(sf): st=json.load(open(sf))
    t0=time.time()
    while st['rep']<len(R4) and time.time()-t0<budget:
        B=R4[st['rep']]; piv=echelon(B); free=[i for i in range(10) if i not in piv]
        for c in range(1,64):
            y=sum(1<<free[i] for i in range(6) if (c>>i)&1)
            forms=list(B)+[y,1<<10]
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
                    else: st['UNK']+=1; st['unk'].append((st['rep'],c,comb))
        st['rep']+=step
        json.dump(st,open(sf+'.tmp','w')); os.replace(sf+'.tmp',sf)
    print(tag,'rep',st['rep'],'of',len(R4),{k:st[k] for k in ('lsp','fo_lsp','fo','o1','o2alive','UNSAT','SAT','UNK')},'%.0fs'%(time.time()-t0),flush=True)
