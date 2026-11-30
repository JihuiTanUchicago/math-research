import json, itertools, time
exec(open('r98.py').read().split("\nif __name__=='__main__':")[0])
rows=json.load(open('r111_rows.json'))
def lam(C):
    C=set(C)
    lf=lambda l:{1<<i for i in range(7) if (l>>i)&1}
    for d in (1,2,3,4):
        for vs in itertools.combinations(range(1,128),d):
            # independent?
            sp={0}
            ok=True
            for v in vs:
                if v in sp: ok=False; break
                sp|={s^v for s in sp}
            if not ok: continue
            P=C
            for v in vs:
                P=pmul(P,lf(v))
                if not P: break
            if not P: return d
        if d==3: return 4
t0=time.time(); out=[]
for s,rep,ldiv,st,cost,rad in rows:
    C=[sum(1<<(int(ch)-1) for ch in t) for t in rep.split(' + ')]
    L=lam(C)
    if st=='s SATISFIABLE': sg=1; note=''
    else:
        Q={m|128 for m in C}
        st2,dec,dt,last=sigma_sat(Q,8,2,100,'x8c2')
        if st2=='s SATISFIABLE': sg=2; note=' ; '.join('(%s)*(%s)'%(show(a,8),show(b,8)) for a,b in dec)
        elif st2=='s UNSATISFIABLE': sg='>=3'; note='t=2 UNSAT'
        else: sg='?'; note='t=2 timeout'
    out.append((s,rep,L,sg)); print(tuple(s),'| C =',rep,'| lambda',L,'| s =',sg,'|',note[:200],'%.0fs'%(time.time()-t0),flush=True)
json.dump(out,open('r112_rows.json','w'))
