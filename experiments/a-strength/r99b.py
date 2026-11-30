# K0 in the C5 + K2 case tree.  Part 1: r = 5 (K0 + x) and type B / case (a).
import json, time, itertools, collections
exec(open('r88d.py').read().split("\nif __name__=='__main__':")[0])     # process2, sat2, pipeline (via r80/r79b), modK, ann_dim? 
K0=[3,5,9,17]
t0=time.time()
r=process2(K0+[1<<10],20,'k0'); print('r = 5, Lsp = K0 + x:',{k:v for k,v in r.items() if k!='hit'},flush=True)
# case (a): Lsp = K0 + <x+d, u>
piv=echelon(K0); free=[i for i in range(10) if i not in piv]
tot=collections.Counter(); alive=[]
for c in range(64):
    d=sum(1<<free[i] for i in range(6) if (c>>i)&1)
    forms=K0+[(1<<10)|d,1<<11]
    rr=pipeline(forms); assert rr[0]=='ok'
    tot['lsp']+=1; tot['fo']+=rr[1]; tot['o1']+=rr[2]; tot['o2alive']+=rr[3]
    if rr[3]:
        Tc,L=coordinatise(Torig,forms)
        for comb,x in rr[4]:
            pi=[[0]*6 for _ in range(6)]
            for n,(j,k) in enumerate(pairs):
                if (comb>>n)&1: pi[j][k]=pi[k][j]=1
            S=make_S(Tc,L,pi); s_,Q=sat2(S['Tn'],S['L'],20,'k0a'); tot[s_]+=1
print('case (a) with K1 = K0:',dict(tot),'%.0fs'%(time.time()-t0),flush=True)
# type B: 3-dim K1 inside K0 with T1 mod K1 nonzero decomposable
exec(open('r75.py').read().split("k3=json.load")[0].split("import json, itertools")[1].replace("N=10","pass"))
span=set([0])
for v in K0: span|={s^v for s in span}
subs=set()
for a,b,c in itertools.combinations(sorted(span-{0}),3):
    if a^b==c: continue
    S3={0}
    for v in (a,b,c): S3|={s^v for s in S3}
    subs.add(tuple(sorted(S3-{0})))
good=[]
for K in subs:
    B=[K[0],K[1],next(v for v in K if v not in (K[0],K[1],K[0]^K[1]))]
    P,fr=modK(T,B)
    if P and ann_dim(P,fr)==3: good.append(B)
print('3-dim subspaces of K0:',len(subs),' with T1 mod K1 nonzero decomposable:',len(good),flush=True)
tb=collections.Counter()
for B in good:
    a,b,c=ann3(B)
    rr=pipeline(B+[(1<<10)|a,(1<<11)|b,(1<<12)|c]); tb['fo']+=rr[1]; tb['o1']+=rr[2]; tb['alive']+=rr[3]
print('type B with K1 inside K0:',dict(tb),'%.0fs'%(time.time()-t0),flush=True)
