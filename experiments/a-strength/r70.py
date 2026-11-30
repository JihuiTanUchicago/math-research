# Round 70 (1): independent recount of the 3-dim killers by MULTIPLICATION (T*a*b*c = 0),
# with polynomials as Python ints over degree-graded monomial indices (no substitution code).
import itertools, json, time, random
N=10
edges=[(0,1),(1,2),(2,3),(3,4),(4,0)]
mons={d:[sum(1<<i for i in c) for c in itertools.combinations(range(N),d)] for d in range(3,8)}
idx={d:{m:i for i,m in enumerate(mons[d])} for d in mons}
# multiplication by variable k: degree d -> d+1, as list of (source bit -> target bit or -1)
up={d:[[ (idx[d+1][m|(1<<k)] if not (m>>k)&1 else -1) for m in mons[d]] for k in range(N)] for d in range(3,7)}
def times_var(P,d,k):
    out=0; tbl=up[d][k]
    while P:
        b=P&-P; i=b.bit_length()-1; P^=b
        t=tbl[i]
        if t>=0: out^=1<<t
    return out
def times_form(P,d,form):
    out=0
    for k in range(N):
        if (form>>k)&1: out^=times_var(P,d,k)
    return out
T=0
for k,(i,j) in enumerate(edges): T|=1<<idx[3][(1<<i)|(1<<j)|(1<<(5+k))]
t0=time.time()
Ta={a:times_form(T,3,a) for a in range(1,1<<N)}
killers=set(); pairs=0
for a in range(1,1<<N):
    for b in range(a+1,1<<N):
        if (a^b)<b: continue
        P=times_form(Ta[a],4,b); pairs+=1
        if P==0: killers.add(('2dim',a,b)); continue
        piv={}
        for k in range(N):
            v=times_var(P,5,k); c=1<<k
            while v:
                h=v.bit_length()-1
                if h in piv: v^=piv[h][0]; c^=piv[h][1]
                else: piv[h]=(v,c); break
            if v==0:
                # c with P*c = 0 ; keep if outside <a,b>
                if c in (a,b,a^b): continue
                S=set()
                for m in range(1,8):
                    x=0
                    for t,vv in enumerate((a,b,c)):
                        if (m>>t)&1: x^=vv
                    S.add(x)
                if len(S)==7: killers.add(tuple(sorted(S)))
print('pairs',pairs,'; 3-dim killers by multiplication:',len([k for k in killers if k[0]!='2dim']),'; 2-dim killers:',len([k for k in killers if k[0]=='2dim']),'time %.0fs'%(time.time()-t0),flush=True)
old={tuple(sorted(k)) for k in json.load(open('r62_killers.json'))['killers']}
new={k for k in killers if k[0]!='2dim'}
print('identical to the r62 list:',old==new)
# soundness of all 7290 four-dim killers by multiplication
K4=json.load(open('r68_state.json'))['killers4']; bad=0
for L in K4:
    P=T; d=3
    for v in L: P=times_form(P,d,v); d+=1
    bad+=(P!=0)
print('four-dim killers re-checked by multiplication:',len(K4),' failures:',bad)
# completeness spot check: 3000 random 3-dim spaces, all d with T*a*b*c*d = 0 must give a listed killer
K4s={tuple(L) for L in K4}; rng=random.Random(70); miss=0; hits=0
def rr(vs):
    piv={}
    for v in vs:
        while v:
            h=v.bit_length()-1
            if h in piv: v^=piv[h]
            else: piv[h]=v; break
    for h in sorted(piv):
        for g in piv:
            if g!=h and (piv[g]>>h)&1: piv[g]^=piv[h]
    return tuple(sorted(piv.values()))
for _ in range(3000):
    a,b,c=rng.randrange(1,1<<N),rng.randrange(1,1<<N),rng.randrange(1,1<<N)
    if len(rr([a,b,c]))<3: continue
    P=times_form(times_form(Ta[a],4,b),5,c)
    for d in range(1,1<<N):
        if len(rr([a,b,c,d]))<4: continue
        if times_form(P,6,d)==0:
            hits+=1
            if rr([a,b,c,d]) not in K4s: miss+=1
print('spot check: 4-dim killers met',hits,' not in the list:',miss,' time %.0fs'%(time.time()-t0))
