import itertools, time, json
src=open('r85.py').read().split("# (3) support")[0]
exec(src)
# per-pair span rows
rows_g={}
for g in pairs_g:
    rows_g[g]=[tobits(Bsym(a,b)) for a in syz[g] for b in syz[neg(g)]]
def in_span(rows,v):
    p={}
    for r in rows:
        while r:
            h=r.bit_length()-1
            if h in p: r^=p[h]
            else: p[h]=r; break
    while v:
        h=v.bit_length()-1
        if h in p: v^=p[h]
        else: return False
    return True
t0=time.time(); sols=[]; tested=0
for k in passed:
    Q0=graded[k]; d0=tobits(defect(Q0))
    supports=[]
    for r in (1,2,3):
        for S in itertools.combinations(pairs_g,r):
            if any(set(s)<=set(S) for s in supports): continue
            if in_span([x for g in S for x in rows_g[g]],d0): supports.append(S)
    dims=[sum(len(syz[g])+len(syz[neg(g)]) for g in S) for S in supports]
    print('Q0 #%d defect %s : minimal supports %d, sizes %s, dims %s'%(k,show(defect(Q0)),len(supports),[len(S) for S in supports][:12],dims[:12]),flush=True)
    for S,n in zip(supports,dims):
        if n>18: print('   skipped support with',n,'bits'); continue
        basis=[b for g in S for b in syz[g]+syz[neg(g)]]
        # precompute linear and bilinear pieces
        lin_=[Bsym(Q0,b)^bracket(b,b) for b in basis]
        bil={(i,j):Bsym(basis[i],basis[j]) for i in range(n) for j in range(i+1,n)}
        base=defect(Q0)
        for z in range(1,1<<n):
            idx=[i for i in range(n) if (z>>i)&1]
            d=set(base)
            for i in idx: d^=lin_[i]
            for a in range(len(idx)):
                for b in range(a+1,len(idx)):
                    d^=bil[(idx[a],idx[b])]
                if len(d)>40: break
            tested+=1
            if not d:
                Qf=Q0
                for i in idx: Qf=qadd(Qf,basis[i])
                assert lhs(Qf)==T and not defect(Qf)
                sols.append(Qf); print('   SOLUTION FOUND',flush=True); break
        if sols: break
    if sols or time.time()-t0>230: break
print('assignments tested',tested,' solutions',len(sols),'%.0fs'%(time.time()-t0))
if sols:
    for i in range(6): print(names[F[i]],':',show(sols[0][i]))
    json.dump([sorted(q) for q in sols[0]],open('r85_solution.json','w'))
