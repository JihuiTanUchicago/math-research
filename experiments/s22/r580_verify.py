import itertools
E=[('v0','v1','p01'),('p12','v1','v2'),('v3','p23','v2'),('v3','v4','p34')]
S=[tuple(tuple(e[i] for e in c) for i in range(3)) for c in itertools.product(E,repeat=2)]
best=None
for k in [6,7]:
    found=None
    for sub in itertools.combinations(S,k):
        if any(a[i]==b[i] for a,b in itertools.combinations(sub,2) for i in range(3)): continue
        X={s[0] for s in sub};Y={s[1] for s in sub};Z={s[2] for s in sub}
        if sorted(t for t in S if t[0] in X and t[1] in Y and t[2] in Z)==sorted(sub): found=sub;break
    print(k, "found" if found else "none")
    if found: best=found
print("witness of size 6 (restriction of T(x)T to these coordinates is the unit tensor <6>):")
for s in best: print("  ",s)
