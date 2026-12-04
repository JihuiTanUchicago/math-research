# Round 916 (K-I2): how often is the (b,c) bipartite graph of a tight connected two-cell-group
# support without a perfect induced matching acyclic?  d = 5 census data (r722_out/data.pkl).
import sys, pickle, time
sys.path.insert(0,'experiments/s22/review866')
from pat import support, linear_ok, connected, has_pim, tight
d=5; T0=time.time(); LIM=float(sys.argv[1]) if len(sys.argv)>1 else 400
Ms,reps=pickle.load(open('experiments/s22/r722_out/data.pkl','rb'))
def acyclic(cells):
    # bipartite multigraph: b-values vs c-values, edge per cell; acyclic iff E = V - components
    par={}
    def f(x):
        while par.setdefault(x,x)!=x: x=par[x]
        return x
    for c in cells:
        a,b=f(('b',c[1])),f(('c',c[2]))
        if a==b: return False
        par[a]=b
    return True
st=dict(conn_lin=0,nopim=0,nopim_acyc=0,nopim_acyc_tight=0,nopim_cyc_tight=0,tight_checked_cyc=0)
done=False
for orb in range(len(reps)):
    mb=[tuple(e) for e in reps[orb]]
    for mcs in Ms:
        if time.time()-T0>LIM: done=True; break
        cells=support(d,mb,[tuple(e) for e in mcs])
        if not linear_ok(cells) or not connected(cells): continue
        st['conn_lin']+=1
        if has_pim(cells,d): continue
        st['nopim']+=1
        if acyclic(cells):
            st['nopim_acyc']+=1
            if tight(cells): st['nopim_acyc_tight']+=1
        elif st['tight_checked_cyc']<2000:
            st['tight_checked_cyc']+=1
            if tight(cells): st['nopim_cyc_tight']+=1
    if done: break
print('orbits reached',orb,st,'time',round(time.time()-T0),flush=True)
