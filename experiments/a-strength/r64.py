# Round 64: dependent case for a 2-product decomposition of a*T_{C5}:
#   (a u1 + A1)(a w + B1) + (a u3 + A2)(a w + B2) = a T   iff
#   T = u1 B1 + u3 B2 + w (A1 + A2)   and   A1 (B1 + B2) = S B2,  S = A1 + A2,  A1 free.
# Trades: B1 = B10 + u1 a1 + u3 psi + w chi, B2 = B20 + u3 a2 + u1 psi + w beta,
#         S = S0 + u1 chi + u3 beta + w gamma.  All six forms range over 0 and the variables.
import itertools, time, sys
N=10
names=['u1','u2','u3','u4','u5','x12','x23','x34','x45','x51']; V={n:i for i,n in enumerate(names)}
quad=[(1<<i)|(1<<j) for i,j in itertools.combinations(range(N),2)]; qidx={m:i for i,m in enumerate(quad)}
qua={sum(1<<i for i in c):n for n,c in enumerate(itertools.combinations(range(N),4))}
prod=[[ (1<<qua[a|b]) if a&b==0 else 0 for b in quad] for a in quad]
def Q(*pairs):
    r=0
    for p,q in pairs: r^=1<<qidx[(1<<V[p])|(1<<V[q])]
    return r
def tr(b,phi):          # product of two linear forms (bitmasks) as quadric bits
    r=0
    for i in range(N):
        if (b>>i)&1:
            for j in range(N):
                if (phi>>j)&1 and i!=j: r^=1<<qidx[(1<<i)|(1<<j)]
    return r
def qmul(A,B):          # product of two quadrics (bits) -> quartic bits
    r=0; a=A
    while a:
        i=(a&-a).bit_length()-1; a&=a-1; b=B
        while b:
            j=(b&-b).bit_length()-1; b&=b-1; r^=prod[i][j]
    return r
forms=[0]+[1<<i for i in range(N)]
u1=1<<V['u1']; u3=1<<V['u3']
B10=Q(('x12','u2'),('x51','u5')); B20=Q(('x23','u2'),('x34','u4'))
def run(wname,w,S0,budget):
    t0=time.time(); cache={}; trials=0; found=None
    TRu1=[tr(u1,f) for f in forms]; TRu3=[tr(u3,f) for f in forms]; TRw=[tr(w,f) for f in forms]
    # D depends on (a1^psi, psi^a2, chi^beta); loop over the six forms
    idx=range(11)
    for ia1,ia2,ipsi in itertools.product(idx,repeat=3):
        if time.time()-t0>budget: return trials,None,False
        Dp=B10^B20^tr(u1,forms[ia1]^forms[ipsi])^tr(u3,forms[ipsi]^forms[ia2])
        B2p=B20^TRu3[ia2]^TRu1[ipsi]
        for ichi,ibeta in itertools.product(idx,repeat=2):
            D=Dp^tr(w,forms[ichi]^forms[ibeta])
            piv=cache.get(D)
            if piv is None:
                piv={}
                d=[i for i in range(45) if (D>>i)&1]
                for q in range(45):
                    v=0
                    for i in d: v^=prod[i][q]
                    c=1<<q
                    while v:
                        h=v.bit_length()-1
                        if h in piv: v^=piv[h][0]; c^=piv[h][1]
                        else: piv[h]=(v,c); break
                cache[D]=piv
            B2=B2p^TRw[ibeta]
            Sp=S0^TRu1[ichi]^TRu3[ibeta]
            for ig in idx:
                S=Sp^TRw[ig]
                t=qmul(S,B2); c=0; ok=True
                while t:
                    h=t.bit_length()-1
                    if h not in piv: ok=False; break
                    t^=piv[h][0]; c^=piv[h][1]
                trials+=1
                if ok:
                    B1=B10^TRu1[ia1]^TRu3[ipsi]^TRw[ichi]
                    return trials,(c,B1,c^S,B2),True
    return trials,None,True
def show(Qb): return ' + '.join('.'.join(names[i] for i in range(N) if (quad[k]>>i)&1) for k in range(45) if (Qb>>k)&1) or '0'
T={(1<<i)|(1<<j)|(1<<(5+k)) for k,(i,j) in enumerate([(0,1),(1,2),(2,3),(3,4),(4,0)])}
def verify(w,A1,B1,A2,B2):
    def poly(Qb): return {quad[k] for k in range(45) if (Qb>>k)&1}
    def pmul(P,R):
        out=set()
        for m in P:
            for q in R:
                if m&q==0: out^={m|q}
        return out
    a=1<<10
    wl={a|(1<<i) for i in range(N) if (w>>i)&1}
    lhs=pmul(poly(A1)|{a|u1},poly(B1)|wl)^pmul(poly(A2)|{a|u3},poly(B2)|wl)
    return lhs=={a|m for m in T}
cases=[('x45',1<<V['x45'],Q(('u4','u5'))),('u4',1<<V['u4'],Q(('x45','u5'))),
       ('u4+u5',(1<<V['u4'])|(1<<V['u5']),Q(('x45','u5'))),('u4+x45',(1<<V['u4'])|(1<<V['x45']),Q(('x45','u5'))),
       ('u4+u5+x45',(1<<V['u4'])|(1<<V['u5'])|(1<<V['x45']),Q(('x45','u5')))]
tstart=time.time()
for wname,w,S0 in cases:
    left=270-(time.time()-tstart)
    if left<10: print('w =',wname,': not started'); continue
    trials,sol,complete=run(wname,w,S0,left-5)
    print('w =',wname,': trials',trials,'of',11**6,'complete' if complete else 'PARTIAL','found' if sol else 'none','%.0fs'%(time.time()-tstart),flush=True)
    if sol:
        A1,B1,A2,B2=sol
        print('  A1 =',show(A1)); print('  B1 =',show(B1)); print('  A2 =',show(A2)); print('  B2 =',show(B2))
        print('  explicit check:',verify(w,A1,B1,A2,B2)); break
