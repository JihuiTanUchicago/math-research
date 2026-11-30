def pm(P,Q):
    R=set()
    for a in P:
        for b in Q:
            if not a&b: R^={a|b}
    return R
T=set(map(int,open('r141_house.txt').read().split())); bad=0; n=0
for fn in ('r141_k3.txt','r141_k4.txt'):
    for ln in open(fn):
        B=[int(x) for x in ln.split()]
        if not B: continue
        P=T
        for b in B: P=pm(P,{1<<j for j in range(11) if b>>j&1})
        n+=1; bad+=bool(P)
print('listed subspaces',n,'failing the product criterion T*k1*..*kd = 0:',bad)
