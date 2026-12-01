import sys
sys.argv=['x','13','3']
src=open('r400.py').read().split("bad=0; cnt=0")[0]
exec(src)
nm=lambda i:'yzw'[i//p]+str(i%p)
found=None
for m0 in reps:
    for i,m1 in enumerate(cross):
        if m1==m0: continue
        for m2 in cross[i+1:]:
            if m2==m0: continue
            k1=None if set(m1)&set(m0) else canon(m1+m0); k2=None if set(m2)&set(m0) else canon(m2+m0)
            if (k1 is None)!=(k2 is None) or (k1 is not None and k1!=k2): continue
            g=graph_rows(m0,m1,m2)
            if len(g)==2 and (g[1]-g[0])%p in (2,p-2):
                found=(m0,m1,m2,g); break
        if found: break
    if found: break
m0,m1,m2,g=found
a=g[0] if (g[1]-g[0])%p==2 else g[1]
s=(4-a)%p
def rs(v): G=v//p; return v if G==0 else G*p+(v%p+s)%p
f=lambda m: '*'.join(nm(rs(v)) for v in m)
print(f(m0)+'|'+f(m1)+'+'+f(m2), 'rows', sorted((r+s)%p for r in g))
