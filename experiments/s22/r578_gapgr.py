import itertools, random, math
exec(open('r576_c565.py').read().split('\nrng = random')[0])
Zs = {'plane sum=2 (n=3)': ([(0,0,2),(0,1,1),(0,2,0),(1,0,1),(1,1,0),(2,0,0)], 3)}
rng = random.Random(7)
for name, (Z, n) in Zs.items():
    T = set(Z)
    for trial in range(3):
        coef = {c: rng.randint(1, 28) for c in T}
        ps = [29, 31, 37]; lx = [math.log(p) for p in ps]; ly = [math.log(countZc(T, coef, n, p)) for p in ps]
        mx, my = sum(lx)/3, sum(ly)/3; sl = sum((a-mx)*(b-my) for a,b in zip(lx,ly))/sum((a-mx)**2 for a in lx)
        print(name, 'sc', cover(T, n), 'GR~', round(2*n - sl, 2), flush=True)
