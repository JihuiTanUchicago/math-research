# Round 63: search for an exact decomposition  T_{C5} = l1 B1 + m1 A1 + l2 B2 + m2 A2,
# A1 B1 = A2 B2, on the candidate Lsp = <u1,u2,u5,x34>, pairing (u1,u2),(u5,x34).
# A1 = x23u3 + sum b*phi, A2 = u3u4 + sum b*phi (b over the basis of Lsp, phi zero or a
# variable, plus random sparse forms); for fixed A's the conditions are linear in (B1,B2).
import itertools, random, time, sys
N=10
names=['u1','u2','u3','u4','u5','x12','x23','x34','x45','x51']
V={n:i for i,n in enumerate(names)}
edges=[(0,1),(1,2),(2,3),(3,4),(4,0)]
Tm=[(1<<i)|(1<<j)|(1<<(5+k)) for k,(i,j) in enumerate(edges)]
quad=[(1<<i)|(1<<j) for i,j in itertools.combinations(range(N),2)]; qidx={m:i for i,m in enumerate(quad)}
cub={sum(1<<i for i in c):n for n,c in enumerate(itertools.combinations(range(N),3))}
qua={sum(1<<i for i in c):n for n,c in enumerate(itertools.combinations(range(N),4))}
prod=[[ (1<<qua[a|b]) if a&b==0 else 0 for b in quad] for a in quad]      # quadric*quadric -> quartic bit
def lin_times_quad(l):   # for a variable index l: quadric index -> cubic bit
    return [ (1<<cub[q|(1<<l)]) if not (q>>l)&1 else 0 for q in quad]
l1,m1,l2,m2=V['u1'],V['u2'],V['u5'],V['x34']
L1=lin_times_quad(l1); M1=lin_times_quad(m1); L2=lin_times_quad(l2); M2=lin_times_quad(m2)
Tc=0
for m in Tm: Tc^=1<<cub[m]
baseA1=1<<qidx[(1<<V['x23'])|(1<<V['u3'])]
baseA2=1<<qidx[(1<<V['u3'])|(1<<V['u4'])]
Lb=[l1,m1,l2,m2]
def trade(b,phi):        # quadric bits of b*phi (phi a bitmask linear form)
    r=0
    for i in range(N):
        if (phi>>i)&1 and i!=b: r^=1<<qidx[(1<<b)|(1<<i)]
    return r
SH=120
def solve(A1,A2):
    a1=[i for i in range(45) if (A1>>i)&1]; a2=[i for i in range(45) if (A2>>i)&1]
    t=Tc
    for i in a1: t^=M1[i]
    for i in a2: t^=M2[i]
    cols=[]
    for q in range(45):
        w=0
        for i in a1: w^=prod[i][q]
        cols.append((L1[q]|(w<<SH),1<<q))
    for q in range(45):
        w=0
        for i in a2: w^=prod[i][q]
        cols.append((L2[q]|(w<<SH),1<<(45+q)))
    piv={}
    for v,c in cols:
        while v:
            h=v.bit_length()-1
            if h in piv: v^=piv[h][0]; c^=piv[h][1]
            else: piv[h]=(v,c); break
    c=0
    while t:
        h=t.bit_length()-1
        if h not in piv: return None
        t^=piv[h][0]; c^=piv[h][1]
    return c&((1<<45)-1), c>>45
def show(Q): return ' + '.join('.'.join(names[i] for i in range(N) if (quad[k]>>i)&1) for k in range(45) if (Q>>k)&1) or '0'
rng=random.Random(63); t0=time.time(); trials=0; found=None
forms=[0]+[1<<i for i in range(N)]
# phase 1: exhaustive over single-variable trades on a reduced set (4 forms for A1, 4 for A2 is 11^8;
# do phi for A1 exhaustive (11^4) x random 60 choices for A2), then random sparse
def rand_form(p):
    return rng.choice(forms) if rng.random()<p else (rng.choice(forms)^rng.choice(forms))
budget=235
A2choices=[baseA2]
for f in itertools.product(forms,repeat=4):
    A2choices.append(baseA2^trade(Lb[0],f[0])^trade(Lb[1],f[1])^trade(Lb[2],f[2])^trade(Lb[3],f[3]))
A2choices=list(dict.fromkeys(A2choices))
A1choices=list(dict.fromkeys(baseA1^trade(Lb[0],f[0])^trade(Lb[1],f[1])^trade(Lb[2],f[2])^trade(Lb[3],f[3]) for f in itertools.product(forms,repeat=4)))
print('A1 choices',len(A1choices),'A2 choices',len(A2choices),flush=True)
order=[(i,j) for i in range(len(A1choices)) for j in range(0)]  # placeholder
done_pairs=0
# iterate in a randomised order so that partial coverage is unbiased
while time.time()-t0<budget and not found:
    A1=rng.choice(A1choices) if rng.random()<0.7 else baseA1^trade(Lb[0],rand_form(.3))^trade(Lb[1],rand_form(.3))^trade(Lb[2],rand_form(.3))^trade(Lb[3],rand_form(.3))
    A2=rng.choice(A2choices) if rng.random()<0.7 else baseA2^trade(Lb[0],rand_form(.3))^trade(Lb[1],rand_form(.3))^trade(Lb[2],rand_form(.3))^trade(Lb[3],rand_form(.3))
    trials+=1
    r=solve(A1,A2)
    if r is not None: found=(A1,A2,r[0],r[1])
print('trials',trials,'time %.0fs'%(time.time()-t0))
if found:
    A1,A2,B1,B2=found
    print('FOUND'); print('A1 =',show(A1)); print('B1 =',show(B1)); print('A2 =',show(A2)); print('B2 =',show(B2))
    # explicit verification with an extra variable a (index 10)
    def poly(Q): return {quad[k] for k in range(45) if (Q>>k)&1}
    def pmul(P,Q):
        out=set()
        for m in P:
            for q in Q:
                if m&q==0: out^={m|q}
        return out
    a=1<<10
    F1=poly(A1)|{a|(1<<l1)}; G1=poly(B1)|{a|(1<<m1)}; F2=poly(A2)|{a|(1<<l2)}; G2=poly(B2)|{a|(1<<m2)}
    lhs=pmul(F1,G1)^pmul(F2,G2); rhs={a|m for m in Tm}
    print('explicit check (a l1 + A1)(a m1 + B1) + (a l2 + A2)(a m2 + B2) == a*T :',lhs==rhs)
else:
    print('no decomposition found on this candidate within the sampled trades (not a proof)')
