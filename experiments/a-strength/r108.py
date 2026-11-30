import sys, json, time, collections, subprocess
exec(open('r107b.py').read().split("Q={int(x)")[0])      # sigma_sat, restrict
cands=[]
for fn in ('sat/m9c.txt','sat/m9d.txt'):
    for ln in open(fn):
        if ln.startswith('ZERO'): cands.append(sorted(int(x) for x in ln.split(':')[1].split()))
cands=[list(x) for x in sorted(set(tuple(c) for c in cands))]
print('nondegenerate cost-0 candidates:',len(cands),[len(c) for c in cands],flush=True)
t0=time.time(); out=[]
for c in cands:
    st,dec,dt,last=sigma_sat(set(c),9,1,25,'m9'); out.append((c,st)); print(len(c),st,'%.0fs'%dt,flush=True)
old=json.load(open('r107_res.json'))
for c,st in old:
    if st=='s UNKNOWN':
        o=subprocess.run(['sat/min9b','eval']+[str(m) for m in c],capture_output=True,text=True).stdout.strip()
        print('undecided from round 107:',len(c),o,flush=True)
json.dump(out,open('r108_res.json','w'))
