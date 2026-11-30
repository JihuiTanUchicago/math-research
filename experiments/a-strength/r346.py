# r346.py: for pure data of solutions of the x-degree <= 1 relaxation (t = 3): which subsets of the degree-two equations are consistent?
import sys
from itertools import combinations
from r341 import pipeline,I2
pairs12=list(combinations(range(12),2)); m=len(pairs12); t=3
for outf in sys.argv[1:]:
    bits=[l.split()[1] for l in open(outf) if l.startswith('v')][0]
    FG=[]
    for k in range(t):
        pr=[]
        for off in (k*m,t*m+k*m):
            msk=0
            for i,(u,v) in enumerate(pairs12):
                if bits[off+i]=='1' and u>=3: msk|=1<<I2[(u-3,v-3)]
            pr.append(msk)
        FG.append(tuple(pr))
    res=[]
    for up in [(0,),(1,),(2,),(0,1),(0,2),(1,2),(0,1,2)]:
        r,_=pipeline(FG,verbose=False,use_pairs=up,use_deg3=False); res.append((up,r.split(' (')[0]))
    print(outf,res,flush=True)
