# Independent recomputations for registry claims R021, R001, R011 (upper bound identity), R010 on a T. Plain python, GF(2).
import itertools,random
def mul(P,Q):
    R=set()
    for a in P:
        for b in Q:
            if a&b==0: R^={a|b}
    return R
def rank(vecs):
    b={}; r=0
    for v in vecs:
        while v:
            h=v.bit_length()-1
            if h in b: v^=b[h]
            else: b[h]=v; r+=1; break
    return r
def enc(sets):
    m={}; return [sum(1<<m.setdefault(q,len(m)) for q in s) for s in sets]
# ---- R021: V = F2^8, basis a,b,c,d,z1..z4 = bits 0..7 ; D = <ac, ad, bc, bd, ab+cd>
a,b,c,d=1,2,4,8
D=[{a|c},{a|d},{b|c},{b|d},{a|b,c|d}]
n=8; mon=lambda k:[sum(1<<i for i in t) for t in itertools.combinations(range(n),k)]
I6=[mul(g,{m}) for g in D for m in mon(4)]
print('R021 (i): dim Lambda^6 =',len(mon(6)),'| rank of I_6 = D * Lambda^4 :',rank(enc(I6)),'| quotient dim',len(mon(6))-rank(enc(I6)))
I6set=enc(I6+[{m} for m in mon(6)])
# which sextic is nonzero in the quotient: test monomials
# (ii) no surjection p: V -> F2^6 with (Lambda^2 p)(D) = 0  <=>  no 2-dim N with D inside N ^ V
def inideal(g,N):  # g quadric (set of masks), N list of 2 linear forms (masks): g in N ^ V ?
    gens=[mul({1<<i for i in range(n) if f>>i&1},{1<<j}) for f in N for j in range(n)]
    E=enc(gens+[g]); return rank(E[:-1])==rank(E)
cnt=0; hit=0; seen=set()
for f1 in range(1,256):
    for f2 in range(f1+1,256):
        key=frozenset((f1,f2,f1^f2))
        if key in seen: continue
        seen.add(key); cnt+=1
        if all(inideal(g,[f1,f2]) for g in D): hit+=1
print('R021 (ii): 2-dim subspaces N of V tested:',cnt,'| N with D inside N^V (i.e. 6-dim quotients killing D):',hit)
# also kernels of dim >= 2 only matter (surjection to F2^6 has 2-dim kernel)
# ---- R001: random check of the contraction identity, t = 2, n = 24
rnd=random.Random(305); n2=24; q2=[(1<<i)|(1<<j) for i in range(n2) for j in range(i+1,n2)]
def rq(): return set(rnd.sample(q2,rnd.randint(8,30)))
def contr(P,i): return {m^(1<<i) for m in P if m>>i&1}
def qrank(Qd):
    M=[0]*n2
    for m in Qd:
        i,j=[k for k in range(n2) if m>>k&1]; M[i]^=1<<j; M[j]^=1<<i
    return rank(M)
worst=0; ok=True
for trial in range(200):
    t=2; A=[rq() for _ in range(t)]; B=[rq() for _ in range(t)]
    Q=set()
    for i in range(t): Q^=mul(A[i],B[i])
    x,y=rnd.sample(range(n2),2)
    lhs=contr(contr(Q,x),y); L=set()
    for i in range(t):
        if ((1<<x)|(1<<y)) in A[i]: L^=B[i]
        if ((1<<x)|(1<<y)) in B[i]: L^=A[i]
    E=lhs^L; r=qrank(E); worst=max(worst,r); ok&=(r<=4*t)
print('R001: 200 random instances (n = 24, t = 2, coordinate contractions): rank E <= 4t in all:',ok,'| largest rank seen',worst)
# ---- R011 upper-bound identity for rank 8: gamma_2(p1+p2+p3+p4) = (p1+p3+p4)(p2+p3+p4) + p3 p4
p=[{(1<<(2*i))|(1<<(2*i+1))} for i in range(4)]
g2=set()
for i in range(4):
    for j in range(i+1,4): g2^=mul(p[i],p[j])
print('R011: gamma_2 of a rank-8 form equals (p1+p3+p4)(p2+p3+p4) + p3 p4 :',g2==(mul(p[0]^p[2]^p[3],p[1]^p[2]^p[3])^mul(p[2],p[3])))
# ---- R010 on Q = a T_C5: gamma_2(Q) = sum_{i<j} m_i m_j over monomials
T=[(1<<e)|(1<<(5+v))|(1<<(5+(v+1)%5))|(1<<10) for e,v in enumerate(range(5))]
g=set()
for i in range(5):
    for j in range(i+1,5):
        if T[i]&T[j]==0: g^={T[i]|T[j]}
print('R010 on a*T_C5: gamma_2 = 0 :',len(g)==0,'(so h_gamma = 1 while sigma = 3 by R022)')
