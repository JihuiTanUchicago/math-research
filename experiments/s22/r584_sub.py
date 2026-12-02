# (a) C572 on more graphs (F2); (b) 3-partite 3-uniform hypergraph tensors: Q_F2 vs induced matching im and cover tau
import itertools, random, sys, time
src=open('r572_subrank.py').read().split('tests = {')[0]; exec(src)
def Qf2(dims,cells,upper):
    q=0
    for r in range(1,upper+1):
        if subrank_ge(dims,cells,r): q=r
        else: break
    return q
mode=sys.argv[1]; rng=random.Random(int(sys.argv[2]))
if mode=='graph':
    for t in range(int(sys.argv[3])):
        NV=4
        E=set()
        while len(E)<rng.randint(7,11):
            a,b=rng.sample(range(3),2); u=(a,rng.randrange(NV)); v=(b,rng.randrange(NV)); E.add(tuple(sorted((u,v))))
        E=sorted(E); Vs=sorted({x for e in E for x in e}); dims,cells=graph_tensor(Vs,E); n,c=nu(E),vc(E,Vs)
        if n==c: continue
        t0=time.time(); q=Qf2(dims,cells,n+1); print(f"graph |E|={len(E)} nu={n} VC={c} Q_F2>={q}{' (Q>nu!)' if q>n else ''} [{time.time()-t0:.0f}s]",flush=True)
else:
    for t in range(int(sys.argv[3])):
        k=4; H=set()
        m=rng.randint(5,8)
        while len(H)<m: H.add((rng.randrange(k),rng.randrange(k),rng.randrange(k)))
        H=sorted(H); dims=[k,k,k]
        # induced matching: pairwise disjoint in every coordinate and no other edge inside the product of used coordinates
        im=0
        for s in range(len(H),0,-1):
            for M in itertools.combinations(H,s):
                if any(a[i]==b[i] for a,b in itertools.combinations(M,2) for i in range(3)): continue
                X=[{e[i] for e in M} for i in range(3)]
                if all(e in M for e in H if all(e[i] in X[i] for i in range(3))): im=s;break
            if im: break
        tau=min(len(C) for s in range(0,7) for C in itertools.combinations([(i,v) for i in range(3) for v in range(k)],s) if all(any((i,e[i]) in C for i in range(3)) for e in H)) if True else 0
        t0=time.time(); q=Qf2(dims,H,tau); print(f"hyper |H|={len(H)} im={im} tau={tau} Q_F2={q}{' (Q>im)' if q>im else ''} [{time.time()-t0:.0f}s]",flush=True)
