# Independent recheck of one orbit of the d = 5 Lemma F census (R160, r722_chunk.py) using the reviewer's
# independent four-rule encoder (experiments/s22/review866/pat.py). Usage: r906_recheck.py orbit
import sys, pickle
sys.path.insert(0,'experiments/s22/review866')
from pat import support, linear_ok, connected, has_pim, tight, pattern_sat
orb=int(sys.argv[1]); d=5
Ms,reps=pickle.load(open('experiments/s22/r722_out/data.pkl','rb'))
mb=[tuple(e) for e in reps[orb]]
st=dict(conn_lin=0,nopim=0,sat=0,sat_tight=0)
for mcs in Ms:
    mc=[tuple(e) for e in mcs]
    cells=support(d,mb,mc)
    if not linear_ok(cells) or not connected(cells): continue
    st['conn_lin']+=1
    if has_pim(cells,d): continue
    st['nopim']+=1
    if pattern_sat(cells,d):
        st['sat']+=1
        if tight(cells): st['sat_tight']+=1
print('orbit',orb,st,flush=True)
