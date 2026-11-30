# adversarial search: largest affine subspace of alternating 6x6 forms over F2 avoiding rank <= 2q
# R002 predicts: avoiding rank <= 4 (all rank 6) needs codim >= 6 (dim <= 9); avoiding rank <= 2 needs codim >= 3 (dim <= 12).
import random,time
exec(open('r309.py').read().split("par=lambda")[0])
n=6; idx,rank=setup(n); N=15
rk=bytearray(1<<N)
for b in range(1<<N): rk[b]=rank(b)
rnd=random.Random(3091); t0=time.time()
def search(minrank,restarts,tl):
    best=0; bestS=None; t1=time.time()
    good=[b for b in range(1<<N) if rk[b]>=minrank]
    for _ in range(restarts):
        if time.time()-t1>tl: break
        p=rnd.choice(good); S=[p]; dirs=[]; span={0}
        cand=list(range(1,1<<N)); rnd.shuffle(cand)
        for v in cand:
            if v in span: continue
            if all(rk[s^v]>=minrank for s in S):
                S+=[s^v for s in S]; span|={x^v for x in span}; dirs.append(v)
                # prune candidates lazily (kept simple)
        if len(dirs)>best: best=len(dirs); bestS=(p,dirs)
    return best,bestS
for minrank,pred in ((6,9),(4,12)):
    best,S=search(minrank,400,150)
    print('largest affine subspace found with all ranks >=',minrank,': dim',best,'| R002 predicts dim <=',pred,'| violation' if best>pred else '| consistent','| example base, directions',S,'t=%.0f'%(time.time()-t0),flush=True)
