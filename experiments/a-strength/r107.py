import sys, json, time, collections
exec(open('r98.py').read().split("\nif __name__=='__main__':")[0])
cands=[]
for fn in ('sat/m9a.txt','sat/m9b.txt'):
    for ln in open(fn):
        if ln.startswith('ZERO'): cands.append(sorted(int(x) for x in ln.split(':')[1].split()))
cands=[list(x) for x in sorted(set(tuple(c) for c in cands))]
print('distinct cost-0 quartics with gamma_2 = 0:',len(cands),' sizes',sorted(collections.Counter(len(c) for c in cands).items()))
res=[]; t0=time.time(); tl=float(sys.argv[1])
for c in cands:
    st,dec,dt,last=sigma_sat(set(c),9,1,tl,'m9'); res.append((c,st)); 
    if st!='s SATISFIABLE': print('  not shown to be a product:',st,len(c),c,'%.0fs'%dt,flush=True)
    if time.time()-t0>240: break
print(collections.Counter(s for _,s in res),'tested',len(res),'of',len(cands))
json.dump(res,open('r107_res.json','w'))
