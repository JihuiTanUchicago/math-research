# r486.py (round 486): over F_3, symmetric setting. For random F_1..F_m (quadrics in n vars), symmetric M, and error quadrics E_j of
# rank r (support S_j), compute J(l) = sum_{i,j} M_ij F_i * (d_{l_j} E_j) on the domain (+)_j S_j^*, and its kernel dimension.
# Question: is J injective for random (generic) data, and how often is it not for structured data (E_j sharing supports)?
import itertools, random, sys
q=3; random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 1)
def rank_mod(rows,ncols):
    M=[r[:] for r in rows]; r=0
    for c in range(ncols):
        piv=next((i for i in range(r,len(M)) if M[i][c]%q),None)
        if piv is None: continue
        M[r],M[piv]=M[piv],M[r]; inv=pow(M[r][c],q-2,q); M[r]=[x*inv%q for x in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][c]%q:
                f=M[i][c]; M[i]=[(a-f*b)%q for a,b in zip(M[i],M[r])]
        r+=1
    return r
def trial(n,m,r,shared):
    cub=list(itertools.combinations_with_replacement(range(n),3)); ci={c:k for k,c in enumerate(cub)}
    quad=list(itertools.combinations_with_replacement(range(n),2))
    F=[{qq:random.randrange(q) for qq in quad} for _ in range(m)]
    M=[[0]*m for _ in range(m)]
    for i in range(m):
        for j in range(i,m): M[i][j]=M[j][i]=random.randrange(q)
    # E_j = sum_{a<r} s_a(x) * s'_a(x) with support vectors chosen among a small pool (shared) or random
    pool=[[random.randrange(q) for _ in range(n)] for _ in range(2*r)]
    cols=[]
    for j in range(m):
        vecs=pool if shared else [[random.randrange(q) for _ in range(n)] for _ in range(2*r)]
        # support S_j = span(vecs); domain S_j^*: functionals l on V restricted; parametrize l by its values on a basis of S_j -> use derivative
        # d_l E_j for E_j = sum_a u_a w_a: d_l E = sum_a (l(u_a) w_a + l(w_a) u_a); domain coordinates = values l(v) for v in vecs (2r of them)
        pairs=[(vecs[2*a],vecs[2*a+1]) for a in range(r)]
        for t_idx in range(2*r):
            # basis functional: l(vecs[t_idx])=1, others 0 (assumes vecs independent; random ok)
            lin=[0]*n
            for a,(u,w) in enumerate(pairs):
                if 2*a==t_idx: lin=[(x+y)%q for x,y in zip(lin,w)]
                if 2*a+1==t_idx: lin=[(x+y)%q for x,y in zip(lin,u)]
            col=[0]*len(cub)
            for i in range(m):
                if M[i][j]%q==0: continue
                for (a,b),co in F[i].items():
                    if co==0: continue
                    for c in range(n):
                        if lin[c]: k=ci[tuple(sorted((a,b,c)))]; col[k]=(col[k]+M[i][j]*co*lin[c])%q
            cols.append(col)
    rows=[list(x) for x in zip(*cols)]
    rk=rank_mod(rows,len(cols)); return len(cols),rk
for shared in (False,True):
    stats=[]
    for it in range(20):
        dom,rk=trial(7,3,1,shared); stats.append(dom-rk)
    print('n=7 m=3 rank(E_j)=2 shared_supports=',shared,': kernel dims over 20 trials',stats)
