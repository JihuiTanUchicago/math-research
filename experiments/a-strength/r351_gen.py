# r351_gen.py: tables for the exhaustive gadget search r351.c (criterion R035), prime p given.
import sys
from itertools import combinations
p=int(sys.argv[1]); n=3*p; sh=(1,1,2)
def tr(v,j): g=v//p; return g*p+(v%p+j*sh[g])%p
def canon(mon): return min(tuple(sorted(tr(v,j) for v in mon)) for j in range(p))
cross=[(u,v) for u in range(n) for v in range(u+1,n) if u//p!=v//p]
cid={}; qid={}
def cl(mon,d):
    c=canon(mon)
    if c not in d: d[c]=len(d)
    return d[c]
targets=[cl((0,p+a,2*p+a),cid) for a in range(p)]
gen=[[ (cl((v,a,b),cid) if v not in (a,b) else -1) for v in range(n)] for (a,b) in cross]
qq=[[ (cl((a,b,c,d),qid) if len({a,b,c,d})==4 else -1) for (c,d) in cross] for (a,b) in cross]
# orbit representatives of cross monomials
reps=sorted({cross.index(tuple(sorted(canon(m)))) for m in cross})
M=len(cross)
with open('g351/tab.h','w') as f:
    f.write('#define P %d\n#define NV %d\n#define M %d\n#define NC %d\n#define NQ %d\n#define NREP %d\n'%(p,n,M,len(cid),len(qid),len(reps)))
    f.write('static const int targets[P]={%s};\n'%','.join(map(str,targets)))
    f.write('static const short gen[M][NV]={%s};\n'%','.join('{'+','.join(map(str,r))+'}' for r in gen))
    f.write('static const short qq[M][M]={%s};\n'%','.join('{'+','.join(map(str,r))+'}' for r in qq))
    f.write('static const int reps[NREP]={%s};\n'%','.join(map(str,reps)))
    f.write('static const char *names[M]={%s};\n'%','.join('"%s%d%s%d"'%('yzw'[a//p],a%p,'yzw'[b//p],b%p) for a,b in cross))
print('p',p,'cross monomials',M,'cubic classes',len(cid),'quartic classes',len(qid),'reps',len(reps))
