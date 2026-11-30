# Test B: Theorem P3 (Vandermonde-type family) and Test C: alternative three-point evaluation, over K = GF(2^12)
import random,itertools,time
t0=time.time(); S=12; POLY=0x1053; Qn=1<<S
EXP=[0]*(2*Qn); LOG=[0]*Qn; x=1
for i in range(Qn-1):
    EXP[i]=x; LOG[x]=i; x<<=1
    if x&Qn: x^=POLY
assert x==1, 'polynomial not primitive'
for i in range(Qn-1,2*Qn): EXP[i]=EXP[i-(Qn-1)]
def mulk(a,b): return 0 if a==0 or b==0 else EXP[LOG[a]+LOG[b]]
def powk(a,e): return (1 if e==0 else 0) if a==0 else EXP[(LOG[a]*e)%(Qn-1)]
def det3(m):
    r=0
    for p in itertools.permutations(range(3)): r^=mulk(mulk(m[0][p[0]],m[1][p[1]]),m[2][p[2]])
    return r
rnd=random.Random(3182)
# ---- lowest-term structure (integers)
n=6; B=n+1; ok=True
for r in (1,2,3):
    rows=(r,r*B,r*B*B)
    for a,b,c in itertools.combinations(range(1,n+1),3):
        exps=sorted(sum(rho*x for rho,x in zip(rows,p)) for p in itertools.permutations((a,b,c)))
        ok&= exps[0]==r*(B*B*a+B*b+c) and exps[0]<exps[1]
print('lowest exponent of the T_r coordinate equals r (B^2 a + B b + c), uniquely:',ok)
# ---- P3 count of bad alpha
N=2; R=sorted({r*B**e for r in range(1,N+1) for e in range(3)}); cols=list(itertools.combinations(range(1,n+1),3)); rowt=list(itertools.combinations(R,3))
Delta=3*N*N*(n+1)**2*n+N*N*n
trials=12; Ws=[]
for _ in range(trials):
    while True:
        w1=rnd.randrange(1,1<<20); w2=rnd.randrange(1,1<<20)
        if w1!=w2: break
    Ws.append((w1,w2))
Ss=[(rnd.randrange(1,64),) for _ in range(trials)]   # a 1-dim support each (vector in F2^6)
bad=[0]*trials; badS=[0]*trials
for alpha in range(Qn):
    M={rho:[powk(alpha,rho*a) for a in range(1,n+1)] for rho in R}
    minors=[[det3([[M[rho][a-1] for a in tri] for rho in rt]) for tri in cols] for rt in rowt]   # [rowtriple][coltriple]
    for ti,(w1,w2) in enumerate(Ws):
        v1=[0]*len(rowt); v2=[0]*len(rowt)
        for ri in range(len(rowt)):
            mr=minors[ri]; a1=a2=0
            for ci in range(20):
                if w1>>ci&1: a1^=mr[ci]
                if w2>>ci&1: a2^=mr[ci]
            v1[ri]=a1; v2[ri]=a2
        # K-rank of {v1, v2}
        i=next((k for k in range(len(v1)) if v1[k]),None)
        if i is None: dep=True
        else:
            c=mulk(v2[i],EXP[(Qn-1-LOG[v1[i]])%(Qn-1)])
            dep=all(v2[k]==mulk(c,v1[k]) for k in range(len(v1)))
        bad[ti]+=dep
        s=Ss[ti][0]
        img=[0]*len(R)
        for k,rho in enumerate(R):
            for a in range(1,n+1):
                if s>>(a-1)&1: img[k]^=M[rho][a-1]
        badS[ti]+= not any(img)
print('P3, n = 6, N = 2, q = 4096, Delta =',Delta,': bad alpha per random W_3 (dim 2):',bad,'| per random support vector:',badS,'| max',max(bad),'<= Delta:',max(bad)<=Delta,'t=%.0f'%(time.time()-t0),flush=True)
# ---- Test C: alternative construction: theta(Lambda^3 pi_a (T)) = P_T(a) and the implication
def mulset(P,Qs):
    Rr=set()
    for a in P:
        for b in Qs:
            if a&b==0: Rr^={a|b}
    return Rr
viol=0; ident=0; nz=0; trials=120
for _ in range(trials):
    a=[rnd.randrange(Qn) for _ in range(3)]
    T=rnd.randrange(1,1<<20); tris=list(itertools.combinations(range(n),3))
    PT=0
    for ci,(i,j,k) in enumerate(tris):
        if T>>ci&1: PT^=det3([[powk(a[r],c) for c in (i,j,k)] for r in range(3)])
    # pi_a(e_i) as a linear form in 36 F2-variables: variable (coordinate c, bit b) -> index c*S+b
    img=[]
    for i in range(n):
        s=set()
        for c in range(3):
            val=powk(a[c],i)
            for b in range(S):
                if val>>b&1: s.add(1<<(c*S+b))
        img.append(s)
    L3=set()
    for ci,(i,j,k) in enumerate(tris):
        if T>>ci&1: L3^=mulset(mulset(img[i],img[j]),img[k])
    # theta: monomial with one variable from each coordinate block -> product of x^b ; others -> 0
    th=0
    for mono in L3:
        bits=[q for q in range(3*S) if mono>>q&1]
        if sorted(q//S for q in bits)==[0,1,2]:
            v=1
            for q in bits: v=mulk(v,EXP[q%S])
            th^=v
    ident+= th==PT; nz+= PT!=0; viol+= (PT!=0 and len(L3)==0)
print('alternative construction, n = 6, K = GF(4096):',trials,'random (a, T): theta identity holds in',ident,'| P_T(a) != 0 in',nz,'| violations of the implication:',viol,'t=%.0f'%(time.time()-t0))
