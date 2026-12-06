# Round 1154: how many single-variable restricted copies does one downward-extension step need?
# Band {w, w+1}. Generators: thresholds T_w, T_{w+1}, T_{w+2}, D_w, and G(x|_{j<-1}) for j in J,
# where G = D_{w+1} (simulator of the upper slice; two-sided random slack off its slice).
# Gluing criterion as in r1153. (a) random instances: minimal |J|; (b) adversarial instances of Lemma RL
# (F = up(u), slack chosen adversarially): gluing fails for every J missing two coordinates.
import itertools, random
random.seed(1154)
n=7; w=3; X=range(1<<n); wt=[bin(x).count('1') for x in X]
def rand_upset(nmin, lo, hi):
    mins=[sum(1<<i for i in random.sample(range(n), random.randint(lo,hi))) for _ in range(nmin)]
    return [int(any((x & a)==a for a in mins)) for x in X]
def glues(F,Dw,G,J):
    band=[x for x in X if wt[x] in (w,w+1)]
    def g(x): return [int(wt[x]>=w),int(wt[x]>=w+1),int(wt[x]>=w+2),Dw[x]]+[G[x|(1<<j)] for j in J]
    V={x:g(x) for x in band}
    pos=[x for x in band if F[x]]; neg=[x for x in band if not F[x]]
    return not any(all(a<=b for a,b in zip(V[u],V[v])) for u in pos for v in neg)
hist={}
for t in range(150):
    F=rand_upset(random.randint(4,10),2,4)
    A=rand_upset(random.randint(1,6),w+1,w+2); B=rand_upset(random.randint(1,6),1,w)
    A2=rand_upset(random.randint(1,6),w+2,w+3); B2=rand_upset(random.randint(1,6),1,w+1)
    Dw=[(F[x]&(B[x]|(wt[x]>=w)))|A[x] for x in X]; G=[(F[x]&(B2[x]|(wt[x]>=w+1)))|A2[x] for x in X]
    best=None
    for r in range(0,n+1):
        if any(glues(F,Dw,G,J) for J in itertools.combinations(range(n),r)): best=r; break
    hist[best]=hist.get(best,0)+1
# adversarial: F = up(u), D_w = F on slices <= w and 1 above (max overestimate), G = F on slice w+1, 0 below, 1 above
adv_fail=0; adv_tot=0
u=0b0001111  # |u| = 4 > w? use |u| = w
u=0b0000111
F=[int((x&u)==u) for x in X]
Dw=[F[x] if wt[x]<=w else 1 for x in X]
G=[F[x] if wt[x]==w+1 else (0 if wt[x]<=w else 1) for x in X]
for r in range(0,n+1):
    for J in itertools.combinations(range(n),r):
        ok=glues(F,Dw,G,J); adv_tot+=1
        missing=n-r
        if missing>=2 and ok: adv_fail+=1   # would contradict Lemma RL only if the missing pair lies outside u
res=f"(a) random instances (n={n}, w={w}, 150 trials): histogram of minimal |J| = {dict(sorted(hist.items(), key=lambda kv: (kv[0] is None, kv[0])))}\n"
# report adversarial: J sets that glue, by number missing
glue_by_missing={}
for r in range(0,n+1):
    for J in itertools.combinations(range(n),r):
        if glues(F,Dw,G,J):
            miss=tuple(sorted(set(range(n))-set(J))); glue_by_missing.setdefault(n-r,[]).append(miss)
res+=f"(b) adversarial F = up(u), u = {{0,1,2}}: J glues only when the missing coordinates are: {glue_by_missing}\n"
print(res); open('r1154_out.txt','w').write(res)
