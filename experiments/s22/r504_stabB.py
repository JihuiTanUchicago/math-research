import pickle, time
from r492_stab import stabilizer
t0 = time.time(); St = stabilizer([(0,4,5),(1,2,3)])
print('|Stab(B)| =', len(St), 'expected', 20158709760 // 357120, f'{time.time()-t0:.0f}s', flush=True)
pickle.dump(St, open('/tmp/stabB.pkl', 'wb'))
