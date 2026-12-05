import itertools, numpy as np
# 1) Lemma A: every intersecting family in [m]^3 (check maximal cliques) lies in star / M(p) / even cube
import networkx as nx
def share(u,v): return any(u[i]==v[i] for i in range(3))
for m in (2,3,4):
    cells=list(itertools.product(range(m),repeat=3))
    G=nx.Graph(); G.add_nodes_from(cells)
    G.add_edges_from((u,v) for u,v in itertools.combinations(cells,2) if share(u,v))
    bad=0;n=0
    for Z in nx.find_cliques(G):
        n+=1;Z=set(Z)
        ok=any(all(c[f]==a for c in Z) for f in range(3) for a in range(m))
        ok=ok or any(all(sum(c[i]==p[i] for i in range(3))>=2 for c in Z) for p in cells)
        if not ok:
            for a,d in itertools.permutations(range(m),2):
              for b,b2 in itertools.permutations(range(m),2):
                for c,c2 in itertools.permutations(range(m),2):
                  if Z<= {(a,b,c),(a,b2,c2),(d,b,c2),(d,b2,c)}: ok=True
        bad+= not ok
    print("LemmaA m=%d maximal=%d bad=%d"%(m,n,bad))
# 2) M(p) contains no full even cube; every triple of E lies in M(antipode of missing cell)
E=[(0,0,0),(0,1,1),(1,0,1),(1,1,0)]
for miss in E:
    tri=[c for c in E if c!=miss]; p=tuple(1-x for x in miss)
    print("triple missing",miss,"in M",p, all(sum(c[i]==p[i] for i in range(3))>=2 for c in tri))
# 3) brute force Q of 2x2x2 tensors over F_q: Q=2 iff some (A,B,C) maps T to <2>
def Q2(T,q):
    mats=[np.array(x).reshape(2,2) for x in itertools.product(range(q),repeat=4)]
    unit=np.zeros((2,2,2),int);unit[0,0,0]=unit[1,1,1]=1
    # apply A on mode 0 first, then B, then C
    for A in mats:
        TA=np.einsum('ia,abc->ibc',A,T)%q
        if not TA.any(): continue
        for B in mats:
            TB=np.einsum('jb,ibc->ijc',B,TA)%q
            for C in mats:
                if (np.einsum('kc,ijc->ijk',C,TB)%q==unit).all(): return True
    return False
def cube(q,co):
    T=np.zeros((2,2,2),int)
    for c,v in zip(E,co): T[c]=v
    return T
W=np.zeros((2,2,2),int);W[1,0,0]=W[0,1,0]=W[0,0,1]=1
for q in (2,3):
    print("q=%d W Q2:"%q,Q2(W,q))
    for co in itertools.product(range(1,q),repeat=4):
        print(" q=%d cube coeffs %s Q2=%s  prod=%d"%(q,co,Q2(cube(q,co),q),np.prod(co)%q))
