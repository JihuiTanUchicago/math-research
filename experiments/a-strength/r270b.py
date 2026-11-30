import sys,time,collections,itertools
exec(open('r270.py').read().split("\nif __name__=='__main__'")[0])
v=lambda *a: sum(1<<i for i in a)
fv=(v(5),v(6),v(7),v(8)); hs=hyper(fv); print('true four-vertex killer <u0..u3>: killer hyperplanes',[(h,x) for h,x in hs])
t0=time.time()
pairs=[(a,b) for a in hs for b in hs]
run_group('four-vertex x four-vertex (all hyperplane choices)',pairs,200,t0)
# cover + extra form on each side: K_i = cover <u0,u1,u3>, x = x-type or u-type forms
cov=(v(5),v(6),v(8)); xs=[v(7),v(9),v(0),v(2),v(3),v(7,9),v(0,7)]
pairs=[((cov,a),(cov,b)) for a in xs for b in xs][:40]
run_group('cover + x, cover + y',pairs,420,t0)
