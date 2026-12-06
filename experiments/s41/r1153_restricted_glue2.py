# Round 1153: gluing two slice simulators with RESTRICTED copies.
# Criterion: a monotone phi(g_1..g_r) agreeing with F on band slices {w, w+1} exists iff there is no pair
# (u, v) in the band with F(u) = 1, F(v) = 0 and g(u) <= g(v) componentwise.
# Generators: symmetric thresholds T_w, T_{w+1}, T_{w+2}; D_w, D_{w+1} (random sandwich functions as in r1152);
# level 1 adds D(x|_{i<-0}), D(x|_{i<-1}) for all i (restrictions = substituting constants, monotone);
# level 2 adds all restrictions of two variables.
import itertools, random
random.seed(1153)
n=7; w=3; X=range(1<<n); wt=[bin(x).count('1') for x in X]
def rand_upset(nmin, lo, hi):
    mins=[sum(1<<i for i in random.sample(range(n), random.randint(lo,hi))) for _ in range(nmin)]
    return [int(any((x & a)==a for a in mins)) for x in X]
def restrictions(level):
    R=[(0,0)]  # (mask, value): x -> (x & ~mask) | value
    for L in range(1,level+1):
        for S in itertools.combinations(range(n),L):
            mask=sum(1<<i for i in S)
            for vals in itertools.product([0,1],repeat=L):
                R.append((mask,sum(v<<i for v,i in zip(vals,S))))
    return R
res={}
for level in (0,1,2):
    R=restrictions(level); glue=0; T=200
    random.seed(1153)
    for t in range(T):
        F=rand_upset(random.randint(4,10),2,4)
        A=rand_upset(random.randint(1,6),w+1,w+2); B=rand_upset(random.randint(1,6),1,w)
        A2=rand_upset(random.randint(1,6),w+2,w+3); B2=rand_upset(random.randint(1,6),1,w+1)
        # two-sided slack (Lemma SAND): D_v <= F below v (F AND L, L = 1 from slice v up), >= F above v (OR A, A = 0 up to slice v)
        Dw=[(F[x]&(B[x]|(wt[x]>=w)))|A[x] for x in X]; Dw1=[(F[x]&(B2[x]|(wt[x]>=w+1)))|A2[x] for x in X]
        band=[x for x in X if wt[x] in (w,w+1)]
        def g(x):
            v=[int(wt[x]>=w),int(wt[x]>=w+1),int(wt[x]>=w+2)]
            for mask,val in R:
                z=(x&~mask)|val; v.append(Dw[z]); v.append(Dw1[z])
            return v
        G={x:g(x) for x in band}
        pos=[x for x in band if F[x]]; neg=[x for x in band if not F[x]]
        bad=any(all(a<=b for a,b in zip(G[u],G[v])) for u in pos for v in neg)
        glue+= (not bad)
    res[level]=(glue,T,len(R))
    print(level,res[level],flush=True)
open('r1153_out2.txt','w').write("level: (instances where a monotone gluing exists, trials, number of restrictions per simulator)\n"+"\n".join(f"{k}: {v}" for k,v in res.items())+"\n")
