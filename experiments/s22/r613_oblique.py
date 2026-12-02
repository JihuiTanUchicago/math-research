# NAE-3SAT -> support-level obliqueness (orders on index sets making Phi an antichain). Verify both directions by SAT.
import itertools, random
from pysat.solvers import Cadical153
from pysat.formula import IDPool
def build(n,clauses):
    # groups: (part, id); values: (group, 0/1) meaning p / p'. Returns support list of triples of values.
    gid=[0]; occ={j:[] for j in range(n)}; Phi=[]
    def newgroup(part): gid[0]+=1; return (part,gid[0])
    for ci,cl in enumerate(clauses):
        gs=[newgroup(f) for f in range(3)]
        for f,lit in enumerate(cl):
            occ[abs(lit)-1].append((gs[f], lit<0))   # (group, negated)
        Phi.append(tuple((gs[f],0) for f in range(3))); Phi.append(tuple((gs[f],1) for f in range(3)))
    # copies: link consecutive occurrences; orientation(group) XOR neg = x_j
    def copy(A,B,flip):  # enforce orient(B) = orient(A) XOR flip, A,B in different parts
        h=3-A[0]-B[0]; c=newgroup(h)
        a0,a1=(A,0),(A,1)
        # copy elements share c: orientations opposite: orient(B)=NOT orient(A) if B values aligned (b0 with a0)
        b0,b1=((B,0),(B,1)) if flip else ((B,1),(B,0))
        e1=[None]*3; e2=[None]*3
        e1[A[0]]=a0; e1[B[0]]=b0; e1[h]=(c,0); e2[A[0]]=a1; e2[B[0]]=b1; e2[h]=(c,0)
        Phi.append(tuple(e1)); Phi.append(tuple(e2))
    for j in range(n):
        L=occ[j]
        for (A,na),(B,nb) in zip(L,L[1:]):
            want=(na!=nb)   # orient(B) = orient(A) XOR (na xor nb)
            if A[0]!=B[0]: copy(A,B,want)
            else:
                M=newgroup((A[0]+1)%3); copy(A,M,False); copy(M,B,want)
    return Phi
def orderable(Phi):
    pool=IDPool(); cl=[]
    vals=[sorted({e[f] for e in Phi},key=str) for f in range(3)]
    def lt(f,a,b):  # var: a<b in part f
        if str(a)<str(b): return pool.id((f,a,b))
        return -pool.id((f,b,a))
    for f in range(3):
        for a,b,c in itertools.permutations(vals[f],3): cl.append([-lt(f,a,b),-lt(f,b,c),lt(f,a,c)])
    for e,g in itertools.combinations(Phi,2):
        same=[f for f in range(3) if e[f]==g[f]]
        if len(same)>=2: return False
        diff=[f for f in range(3) if e[f]!=g[f]]
        # forbid e<=g and g<=e coordinatewise
        cl.append([-lt(f,e[f],g[f]) for f in diff]); cl.append([-lt(f,g[f],e[f]) for f in diff])
    s=Cadical153(bootstrap_with=cl); r=s.solve(); s.delete(); return r
def nae_sat(n,clauses):
    for bits in itertools.product([0,1],repeat=n):
        if all(len({bits[abs(l)-1]^(l<0) for l in c})==2 for c in clauses): return True
    return False
rng=random.Random(4); agree=0; tot=0; sat=0
for t in range(200):
    n=rng.randint(3,6); m=rng.randint(2,12)
    clauses=[tuple(rng.choice([1,-1])*v for v in rng.sample(range(1,n+1),3)) for _ in range(m)]
    a=nae_sat(n,clauses); b=orderable(build(n,clauses)); tot+=1; agree+=(a==b); sat+=a
print(f"{agree}/{tot} instances agree (NAE-satisfiable: {sat})")
