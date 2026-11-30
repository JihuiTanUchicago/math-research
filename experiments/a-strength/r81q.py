# Round 81: case (a): Lsp = K1 + <x+d, u>, K1 a 4-dim killer of T_C5.
import json, time, sys, os
exec(open('r80.py').read().split("\nif __name__=='__main__':")[0])
def reps4():
    if os.path.exists('r81_reps.json'): return json.load(open('r81_reps.json'))
    k4=json.load(open('r68_state.json'))['killers4']
    seen=set(); reps=[]
    for B in k4:
        c=min(red([perm_apply(v,g) for v in B]) for g in G)
        if c in seen: continue
        seen.add(c); reps.append(list(c))
    json.dump(reps,open('r81_reps.json','w')); return reps
if __name__=='__main__':
    budget=float(sys.argv[1]); R4=reps4(); start=int(sys.argv[2]); step=int(sys.argv[3]); sf='r81_q_%s.json'%sys.argv[4]
    st={'rep':start,'lsp':0,'fo_lsp':0,'fo':0,'o1':0,'alive':[],'o1_cases':[]}
    if os.path.exists(sf): st=json.load(open(sf))
    t0=time.time()
    while st['rep']<len(R4) and time.time()-t0<budget:
        B=R4[st['rep']]
        piv=echelon(B); free=[i for i in range(10) if i not in piv]
        for c in range(64):
            d=sum(1<<free[i] for i in range(6) if (c>>i)&1)
            r=pipeline(list(B)+[(1<<10)|d,1<<11])
            assert r[0]=='ok'
            st['lsp']+=1
            if r[1]: st['fo_lsp']+=1
            st['fo']+=r[1]; st['o1']+=r[2]
            if r[2]: st['o1_cases'].append((st['rep'],c,r[1],r[2],r[3]))
            if r[3]: st['alive'].append((st['rep'],c,[(cb,list(x) if isinstance(x,tuple) else x) for cb,x in r[4]]))
        st['rep']+=step
        json.dump(st,open(sf+'.tmp','w')); os.replace(sf+'.tmp',sf)
    json.dump(st,open(sf,'w'))
    print('reps',st['rep'],'of',len(R4),' Lsp',st['lsp'],' with first-order form',st['fo_lsp'],' forms',st['fo'],' order-one pass',st['o1'],'(cases',len(st['o1_cases']),') not dead at order two:',len(st['alive']),'%.0fs'%(time.time()-t0),flush=True)
