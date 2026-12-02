import itertools, time
exec(open('r598_cex.py').read().split('H=[(0,0,0)')[0])
def nu3(H):
    for k in range(len(H),0,-1):
        for M in itertools.combinations(H,k):
            if all(len({e[i] for e in M})==k for i in range(3)): return k
    return 0
P=[(0,0,0),(0,1,1),(1,0,1),(1,1,0)]; others=[(0,0,1),(0,1,0),(1,0,0),(1,1,1)]
for s in range(0,5):
    for extra in itertools.combinations(others,s):
        H=P+list(extra); v=nu3(H)
        if v>=2: 
            print(f"H=P+{extra}: nu={v} (=max), skip"); continue
        cells=[e+(j,) for j,e in enumerate(H)]; t=time.time()
        r=Qge([2,2,2,len(H)],cells,v+1,3)[0]; print(f"H=P+{extra}: nu={v} Q_F3>={v+1}? {r} [{time.time()-t:.0f}s]",flush=True)
