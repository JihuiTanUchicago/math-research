# Round 923c: radius-2 variant of V2.
# Round 923b: free the columns of the values of all cells of the groups in supp kappa (V1), and of a group plus its
# forest neighbours (V2: values of cells of q and of cells sharing a value with them); A free; some zero column.
import pickle, time
from collections import Counter
exec(open('r761_pivot2.py').read().split('rng = random.Random(int(sys.argv[1]))')[0])
CASES=pickle.load(open('r921_cases.pkl','rb')); st=Counter(); T0=time.time()
for ci,(H,dims,A,B,C,kap,dele) in enumerate(CASES):
    d=dims[0]; r=A.shape[0]; sk=[p for p in range(d) if kap[p]]
    fb={x[1] for x in H if x[0] in sk}; fc={x[2] for x in H if x[0] in sk}
    v1=[zp for zp in range(d) if model_cols(dims,H,r,B,C,fb,fc,zp)]
    v2=set()
    for q in range(d):
        cq=[x for x in H if x[0]==q]
        nb=[y for y in H if any(y[1]==x[1] or y[2]==x[2] for x in cq)]
        nb=[y for y in H if any(y[1]==x[1] or y[2]==x[2] for x in nb)]
        fb2={y[1] for y in nb}|{y[2] for y in []}; fc2={y[2] for y in nb}
        for zp in range(d):
            if model_cols(dims,H,r,B,C,fb2,fc2,zp): v2.add(zp)
    st[('V1 (supp kappa columns) gives a deletion',bool(v1))]+=1
    st[('V2 (one group + neighbours) gives a deletion',bool(v2))]+=1
    print(ci,'V1',v1,'V2',sorted(v2),'dele',dele,'sk',sk,'#free V1',len(fb)+len(fc),round(time.time()-T0),flush=True)
print('STATS'); [print(v,k) for k,v in sorted(st.items(),key=lambda t:str(t[0]))]
