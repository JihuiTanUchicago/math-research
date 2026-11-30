import json, random, time, collections
src=open('r92.py').read().split("\nif __name__=='__main__':")[0].replace("    if batch:\n","    return batch\n    if batch:\n")
exec(src)
ns={}; exec(open('r86.py').read().split("\nif __name__=='__main__':")[0],ns)
rng=random.Random(101); R4=json.load(open('r81_reps.json'))+[[3,5,9,17]]
got=[]; t0=time.time()
while len(got)<150 and time.time()-t0<150:
    B=rng.choice(R4); b=run_rep_b(B,'spot')
    if b: got+=rng.sample(b,min(len(b),10))
got=got[:150]; print('instances sampled:',len(got),flush=True)
st=collections.Counter(); t0=time.time()
for c,z,L,Tn in got:
    r=ns['solve'](set(Tn),L,30,'spot'); st[r[0]]+=1
    if time.time()-t0>200: break
print('Python encoder + sat/cdcl on case (b) order-one survivors:',dict(st),'%.0fs'%(time.time()-t0))
