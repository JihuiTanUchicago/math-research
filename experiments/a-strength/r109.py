import sys, json, time, os
exec(open('r107b.py').read().split("Q={int(x)")[0])
cands=sorted(set(tuple(sorted(int(x) for x in ln.split(':')[1].split())) for ln in open('sat/m9_all.txt') if ln.startswith('ZERO')))
tab=json.load(open('r109_table.json')) if os.path.exists('r109_table.json') else {}
t0=time.time()
for c in cands:
    key=' '.join(map(str,c))
    if key in tab: continue
    st,dec,dt,last=sigma_sat(set(c),9,1,30,'m9x')
    if st=='s SATISFIABLE': tab[key]='product'
    elif st=='s UNKNOWN': tab[key]='undecided'
    else:
        w=None
        for l in range(1,512):
            R=restrict(set(c),l,9)
            if not R: continue
            s,_,_,_=sigma_sat(R,8,1,30,'m9xr')
            if s!='s SATISFIABLE': w=(l,s); break
        tab[key]='MINIMAL' if w is None else 'non-product, not minimal (hyperplane %d: %s)'%w
    json.dump(tab,open('r109_table.json','w')); print(len(c),tab[key],'%.0fs'%(time.time()-t0),flush=True)
    if time.time()-t0>250: break
import collections; print(collections.Counter(v.split(' (')[0] for v in tab.values()),'of',len(cands))
