import pickle
from r492_stab import stabilizer
pickle.dump(stabilizer([(0,2,4),(0,2,5),(0,3,5),(1,2,5),(1,3,4)]), open('/tmp/stabA.pkl', 'wb')); print('A saved')
