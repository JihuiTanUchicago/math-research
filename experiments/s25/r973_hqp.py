# Characteristic-p hyperdeterminantal parameter hq^{(p)}_f(T): the largest q such that for some phi:[q]->[n_f]
# (nondecreasing, fibres of size < p) and q-subsets J of the two other factors, Det(T_phi[:, J, J']) != 0 in F_p
# (Det = Cayley's first hyperdeterminant with signs in the two other factors; factor f plays the role of factor 1).
# Theorem 5.1's proof gives Q <= BQ <= hq^{(p)}_f <= nu^{(p)}_f. Compare Q, min_f hq^{(p)}_f, min_f nu^{(p)}_f.
import itertools, random, sys, time
sys.path.insert(0, 'experiments/s25/review_r229')
from r229_q2 import nu_p, Q_at_least
def sgn(s):
    s=list(s); n=0
    for i in range(len(s)):
        for j in range(i+1,len(s)):
            if s[i]>s[j]: n+=1
    return -1 if n%2 else 1
PERMS={q:[(s,sgn(s)) for s in itertools.permutations(range(q))] for q in range(1,6)}
def det_phi(T,f,phi,J2,J3,p):
    q=len(phi); o=[k for k in range(3) if k!=f]; tot=0
    for s2,g2 in PERMS[q]:
        for s3,g3 in PERMS[q]:
            pr=g2*g3
            for i in range(q):
                c=[0,0,0]; c[f]=phi[i]; c[o[0]]=J2[s2[i]]; c[o[1]]=J3[s3[i]]
                v=T.get(tuple(c),0)
                if not v: pr=0; break
                pr*=v
            tot+=pr
    return tot%p
def hq_p(T,f,p,n):
    best=0
    for q in range(1,n+1):
        ok=False
        for phi in itertools.combinations_with_replacement(range(n),q):
            if max(phi.count(x) for x in set(phi))>=p: continue
            for J2 in itertools.combinations(range(n),q):
                for J3 in itertools.combinations(range(n),q):
                    if det_phi(T,f,phi,J2,J3,p): ok=True; break
                if ok: break
            if ok: break
        if ok: best=q
        else: break  # downward closed? checked separately below
    return best
seed,p,N,n,dens=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5])
random.seed(seed); stats={}; T0=time.time(); viol=0
for it in range(N):
    if time.time()-T0>300: break
    cells=[c for c in itertools.product(range(n),repeat=3) if random.random()<dens]
    if not cells: continue
    T={c:random.randrange(1,p) for c in cells}
    nub=min(nu_p(cells,f,p) for f in range(3))
    hq=min(hq_p(T,f,p,n) for f in range(3))
    Q=0
    for q in range(hq+1,0,-1):
        r=Q_at_least(T,(n,n,n),q,p)
        if r is None: Q=None; break
        if r: Q=q; break
    if Q is not None and Q>hq: viol+=1; print('VIOLATION Q>hq',T,flush=True)
    key=(Q,hq,nub); stats[key]=stats.get(key,0)+1
print('done',it+1,'p',p,'n',n,'dens',dens,'violations',viol,'time %.0f'%(time.time()-T0))
print('(Q, min hq^(p), min nu^(p)) counts:',sorted(stats.items(),key=str))
q_lt_nu=sum(v for k,v in stats.items() if k[0] is not None and k[0]<k[2]); hq_closes=sum(v for k,v in stats.items() if k[0] is not None and k[0]<k[2] and k[0]==k[1])
print('Q < nu^(p) in',q_lt_nu,'of which hq^(p) = Q in',hq_closes)
