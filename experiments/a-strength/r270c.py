import sys,time,collections,itertools,random,json
exec(open('r270.py').read().split("\nif __name__=='__main__'")[0])
v=lambda *a: sum(1<<i for i in a)
fv=(v(5),v(6),v(7),v(8)); hs=hyper(fv); random.seed(2701); t0=time.time(); pairs=[]
while len(pairs)<45:
    b=random.choice(tg); hb=hyper(b)
    if hb: pairs.append((random.choice(hs),random.choice(hb)))
run_group('four-vertex x (940)',pairs,110,t0)
