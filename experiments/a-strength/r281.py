import sys,random,io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open('r280b.py').read())
random.seed(281); smp=random.sample(hits,20); same=0; moved=0
for a,b,nn in smp:
    ri,x=k1[a]; i,y=k2[b]; a2=m1[(ri,rep1[(ri,x)])]; b2=m2[(i,rep2[(i,y)])]
    moved+=((a2,b2)!=(a,b)); A,B=so8([line(a,b),line(a2,b2)]); same+=(A[:5]==B[:5])
print('invariance check: 20 random survivors vs their orbit representatives: identical so8 output in',same,'of 20 | representative differs from the survivor in',moved,'cases')
