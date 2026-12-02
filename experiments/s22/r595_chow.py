import sys, random, itertools, time
exec(open('r594_chow.py').read().split('W={(1,0,0)')[0])
seed=int(sys.argv[1]); rng=random.Random(seed)
for t in range(int(sys.argv[2])):
    d=rng.choice([[2,2,3],[2,3,3],[2,2,4]]); dens=rng.choice([0.4,0.5,0.6])
    T={c:1 for c in itertools.product(*[range(x) for x in d]) if rng.random()<dens}
    t0=time.time(); R=rank(d,T,True,9); C=rank(d,T,False,9); print(f"dims {d} |supp|={len(T)}: R_F2={R} Chow_F2={C} {'EQUAL' if R==C else 'DIFFERENT'} [{time.time()-t0:.0f}s]",flush=True)
