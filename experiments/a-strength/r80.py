# Round 80: type A, K1 a 3-dim killer of T_C5, Lsp = K1 + graph of a map <x,u,v> -> V1/K1.
import json, time, sys, os, itertools
exec(open('r79b.py').read().split("\nif __name__=='__main__':")[0])
def perm_apply(v,perm):
    return sum(1<<perm[i] for i in range(10) if (v>>i)&1)
rot=[(i+1)%5 for i in range(5)]+[5+(k+1)%5 for k in range(5)]
ref=[(-i)%5 for i in range(5)]+[5+(-k-1)%5 for k in range(5)]
def compose(p,q): return [p[q[i]] for i in range(10)]
G=[list(range(10))]
for g in G:
    for h in (rot,ref):
        c=compose(h,g)
        if c not in G: G.append(c)
assert len(G)==10
# check ref is an automorphism of T1
for g in (rot,ref):
    assert set(perm_apply(m,g) for m in T1)==T1
k3=[tuple(sorted(k)) for k in json.load(open('r62_killers.json'))['killers']]
seen=set(); reps=[]
for K in k3:
    if K in seen: continue
    reps.append(K)
    for g in G: seen.add(tuple(sorted(perm_apply(v,g) for v in K)))
def red(vs):
    piv={}
    for v in vs:
        while v:
            h=v.bit_length()-1
            if h in piv: v^=piv[h]
            else: piv[h]=v; break
    for h in sorted(piv):
        for g in piv:
            if g!=h and (piv[g]>>h)&1: piv[g]^=piv[h]
    return tuple(sorted(piv.values()))
def subspaces_upto3(n):
    levels=[{()}]
    for d in range(3):
        nxt=set()
        for B in levels[-1]:
            for v in range(1,1<<n):
                R=red(list(B)+[v])
                if len(R)==d+1: nxt.add(R)
        levels.append(nxt)
    return [B for lv in levels for B in sorted(lv)]
if __name__=='__main__':
    budget=float(sys.argv[1])
    subs=subspaces_upto3(7)[:2795]
    st={'rep':0,'j':0,'fo_lsp':0,'fo':0,'o1':0,'alive':[],'o1_cases':[]}
    if os.path.exists('r80_state.json'): st=json.load(open('r80_state.json'))
    print('orbit reps of 3-dim killers:',len(reps),[len(set(tuple(sorted(perm_apply(v,g) for v in K)) for g in G)) for K in reps],' subspaces',len(subs),flush=True)
    t0=time.time()
    while st['rep']<len(reps) and time.time()-t0<budget:
        K=reps[st['rep']]; B=[K[0],K[1],next(v for v in K if v not in (K[0],K[1],K[0]^K[1]))]
        piv=echelon(B); free=[i for i in range(10) if i not in piv]
        while st['j']<len(subs) and time.time()-t0<budget:
            D=subs[st['j']]
            d=[sum(1<<free[i] for i in range(7) if (v>>i)&1) for v in D]+[0,0,0]
            forms=B+[(1<<10)|d[0],(1<<11)|d[1],(1<<12)|d[2]]
            r=pipeline(forms)
            if r[0]!='ok':
                assert len(D)==3; st['j']+=1; continue
            if r[1]: st['fo_lsp']+=1
            st['fo']+=r[1]; st['o1']+=r[2]
            if r[2]: st['o1_cases'].append((st['rep'],st['j'],r[1],r[2],r[3]))
            if r[3]: st['alive'].append((st['rep'],st['j'],forms,[(cb,list(x) if isinstance(x,tuple) else x) for cb,x in r[4]]))
            st['j']+=1
        if st['j']>=len(subs): st['rep']+=1; st['j']=0
    json.dump(st,open('r80_state.json','w'))
    print('rep',st['rep'],'j',st['j'],' Lsp with a first-order form:',st['fo_lsp'],' first-order forms',st['fo'],' order-one pass',st['o1'],' cases with order-one pass',len(st['o1_cases']),' not dead at order two:',len(st['alive']),'%.0fs'%(time.time()-t0),flush=True)
