import json, time, sys
exec(open('r91b.py').read().split("\nif __name__=='__main__':")[0])
TAG='cmp'
R4=json.load(open('r81_reps.json'))
for ri in (0,3,4):
    B=R4[ri]; out,Lp,free=cands_for(B); piv=echelon(B); rbl=[piv[h] for h in Lp]
    cnt={}; t0=time.time()
    for c,M,g,zs in out:
        forms4=[]
        for a in range(4):
            v=0
            for j in range(4):
                if (M[a]>>j)&1: v^=rbl[j]
            forms4.append(v)
        for z0 in zs:
            for kc in range(16):
                z=z0
                for j in range(4):
                    if (kc>>j)&1: z^=rbl[j]
                r=test(forms4+[1<<10,z]); r=r if isinstance(r,str) else 'SAT'; cnt[r]=cnt.get(r,0)+1
    print('old rep',ri,cnt,'%.1fs'%(time.time()-t0)); a=run_rep(B,'cmp'); print('new rep',ri,{k:a[k] for k in ('cand','o0','o1','UNSAT','SAT','UNK')},flush=True)
