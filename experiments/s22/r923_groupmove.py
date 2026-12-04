# Round 923: multi-column moves. For each stored two-cell acyclic hard case (r921_cases.pkl): free the B/C columns of the
# values of the cells of one group q (others fixed), A free, require A-column zp = 0 (SAT, model_cols of r761_pivot2.py).
import pickle, sys, time
from collections import Counter
src=open('r761_pivot2.py').read().split('rng = random.Random(int(sys.argv[1]))')[0]
exec(src)
CASES=pickle.load(open('r921_cases.pkl','rb')); st=Counter(); T0=time.time()
for ci,(H,dims,A,B,C,kap,dele) in enumerate(CASES):
    d=dims[0]; r=A.shape[0]; res={}
    for q in range(d):
        fb={x[1] for x in H if x[0]==q}; fc={x[2] for x in H if x[0]==q}
        res[('self',q)]=model_cols(dims,H,r,B,C,fb,fc,q)
        res[('any',q)]=any(model_cols(dims,H,r,B,C,fb,fc,zp) for zp in range(d))
    sk=[p for p in range(d) if kap[p]]
    st[('some q: free own columns, delete q', any(res[('self',q)] for q in range(d)))]+=1
    st[('some q in supp kappa: free own columns, delete q', any(res[('self',q)] for q in sk))]+=1
    st[('some q: free own columns, delete some group', any(res[('any',q)] for q in range(d)))]+=1
    st[('self-move groups subset of deletable', {q for q in range(d) if res[('self',q)]}<=set(dele))]+=1
    print(ci,'self',[q for q in range(d) if res[('self',q)]],'any',[q for q in range(d) if res[('any',q)]],'dele',dele,'sk',sk,round(time.time()-T0),flush=True)
print('STATS'); [print(v,k) for k,v in sorted(st.items(),key=lambda t:str(t[0]))]
