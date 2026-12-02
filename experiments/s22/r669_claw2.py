# Round 669: is Q(claw (+) claw) = 4 ? (F2 SAT)
import time, r663_claw as R
claw = [(0,0,0),(0,1,1),(1,0,2),(2,2,0)]
H = claw + [(a+3,b+3,c+3) for a,b,c in claw]
for r in (4, 5):
    t = time.time(); print('Q >=', r, R.Qge(H, r), 'time %.1f' % (time.time()-t), flush=True)
