import sys, itertools, random
d=int(sys.argv[1]); N=int(sys.argv[2]) if len(sys.argv)>2 else 0
src=open('/tmp/rev/pat.py').read().split("if __name__=='__main__':")[0]
src=src.replace("    s=Glucose4(bootstrap_with=cl)","    if globals().get('R1ONLY'):\n        cl+=[[-R2[p]] for p in range(d)]\n    s=Glucose4(bootstrap_with=cl)")
exec(src)
R1ONLY=True
M=list(matchings(2*d)); seen=set(); st=dict(nopim=0,sat=0)
it=itertools.product(M,M) if N==0 else ((random.choice(M),random.choice(M)) for _ in range(N))
for mb,mc in it:
    if any(x//2==y//2 for x,y in mb+mc): continue
    cells=support(d,mb,mc)
    if tuple(cells) in seen: continue
    seen.add(tuple(cells))
    if not linear_ok(cells) or not connected(cells) or has_pim(cells,d): continue
    st['nopim']+=1
    s=pattern_sat(cells,d)
    if s: st['sat']+=1; print('RANK-ONE COUNTEREXAMPLE',cells,s); sys.stdout.flush()
print(d,st)
