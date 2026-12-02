import itertools, random, math, ast, sys
exec(open('r576_c565.py').read().split('\nrng = random')[0])
gaps = [ast.literal_eval(l.split('GAP ')[1].split(' sc')[0]) for l in open('r578_n4.txt') if l.startswith('GAP')]
rng = random.Random(3)
for Z in gaps:
    T = set(Z); coef = {c: rng.randint(1, 12) for c in T}
    ps = [13, 17, 19]; lx = [math.log(p) for p in ps]; ly = [math.log(countZc(T, coef, 4, p)) for p in ps]
    mx, my = sum(lx)/3, sum(ly)/3; sl = sum((a-mx)*(b-my) for a,b in zip(lx,ly))/sum((a-mx)**2 for a in lx)
    print(Z, 'sc', cover(T, 4), 'GR~', round(8 - sl, 2), flush=True)
