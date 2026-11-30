import random, itertools, time, json, sys, collections
exec(open('r98.py').read().split("\nif __name__=='__main__':")[0])
n=8; tri=[sum(1<<i for i in c) for c in itertools.combinations(range(n),3)]
rng=random.Random(113); t0=time.time(); res=collections.Counter(); hard=[]
def T(*ts): return {sum(1<<(int(ch)-1) for ch in t) for t in ts}
struct={'123+456+178':T('123','456','178'),'123+456+147+258+368':T('123','456','147','258','368'),'123+456+147+258':T('123','456','147','258'),
        '123+456+178+247+358':T('123','456','178','247','358'),'G2-type + 8*(12+34+56)':T('235','145','345','246','137','357','567','128','348','568'),
        '123+145+167+246+257+347+356+128+348+568+278':T('123','145','167','246','257','347','356','128','348','568','278')}
for name,C in struct.items():
    st,dec,dt,last=sigma_sat({m|256 for m in C},9,2,20,'c8'); res[st]+=1; print('%-45s t=2: %s %.1fs'%(name,st,dt),flush=True)
    if st!='s SATISFIABLE': hard.append(sorted(C))
cnt=0
while time.time()-t0<float(sys.argv[1]):
    dens=rng.choice([0.15,0.25,0.35,0.5]); C={m for m in tri if rng.random()<dens}
    if not C: continue
    st,dec,dt,last=sigma_sat({m|256 for m in C},9,2,20,'c8'); res[st]+=1; cnt+=1
    if st!='s SATISFIABLE': hard.append(sorted(C)); print('  hard instance (%s, %d terms, density %.2f)'%(st,len(C),dens),flush=True)
print('random cubics on 8 variables tested:',cnt,' totals:',dict(res)); json.dump(hard,open('r113_hard.json','w'))
