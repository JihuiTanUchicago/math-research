import sys
src=open('r244.py').read().split("K3=[tuple")[0]; exec(src)
# positive control: T = x1 y1y2 + x2 y1y3 + x3 y4y5 + x4 y4y6, a T = (a x1 + y1y3)(a x2 + y1y2) + (a x3 + y4y6)(a x4 + y4y5)
v=lambda *a: sum(1<<i for i in a)
T0={v(0,4,5),v(1,4,6),v(2,7,8),v(3,7,9)}
print('control (true 2-pair decomposition exists):',fo(forced(T0,10,[1,2,4,8])))
# same after a change of basis of the killer
print('control, other basis:',fo(forced(T0,10,[1^2,2^4,4^8,8])))
