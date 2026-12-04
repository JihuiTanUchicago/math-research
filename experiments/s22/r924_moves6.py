# Round 924: radius-1 / radius-2 local moves and supp-kappa (V1) moves on the d = 6 hard cases (r924_cases6.pkl).
import pickle, time
from collections import Counter
exec(open('r761_pivot2.py').read().split('rng = random.Random(int(sys.argv[1]))')[0])
CASES=pickle.load(open('r924_cases6.pkl','rb')); st=Counter(); T0=time.time(); fr=Counter()
def nbhd(H,cq,rad):
    nb=list(cq)
    for _ in range(rad): nb=[y for y in H if any(y[1]==x[1] or y[2]==x[2] for x in nb)]
    return nb
for ci,(H,dims,A,B,C,kap,_) in enumerate(CASES):
    d=dims[0]; r=A.shape[0]; ncol=dims[1]+dims[2]; sk=[p for p in range(d) if kap[p]]
    fb={x[1] for x in H if x[0] in sk}; fc={x[2] for x in H if x[0] in sk}
    v1=[zp for zp in range(d) if model_cols(dims,H,r,B,C,fb,fc,zp)]
    st[('V1',bool(v1))]+=1; fr['V1']+=(len(fb)+len(fc))/ncol
    for rad in (1,2):
        ok=set(); fsum=0
        for q in range(d):
            nb=nbhd(H,[x for x in H if x[0]==q],rad); fb2={y[1] for y in nb}; fc2={y[2] for y in nb}
            fsum+=(len(fb2)+len(fc2))/ncol
            for zp in range(d):
                if model_cols(dims,H,r,B,C,fb2,fc2,zp): ok.add(zp); break
        st[('radius',rad,bool(ok))]+=1; fr[('radius',rad)]+=fsum/d
    print(ci,'V1',v1,round(time.time()-T0),flush=True)
print('STATS'); [print(v,k) for k,v in sorted(st.items(),key=lambda t:str(t[0]))]
print('mean fraction of columns freed',{k:round(v/len(CASES),3) for k,v in fr.items()})
