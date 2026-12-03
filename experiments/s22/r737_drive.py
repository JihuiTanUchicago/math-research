# Round 737: driver for the d = 6 census (r723_chunk.py): runs missing chunks (orbit, start) of size CH until the
# time budget is used; worker w of W takes chunk indices congruent to w mod W.
import os, sys, time, subprocess, pickle
CH = 4000
w, W, budget = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
Ms, reps = pickle.load(open('r723_out/data.pkl', 'rb'))
jobs = [(o, s) for o in range(len(reps)) for s in range(0, len(Ms), CH)]
t0 = time.time()
for k, (o, s) in enumerate(jobs):
    if k % W != w: continue
    f = 'r723_out/o%d_%d.txt' % (o, s)
    if os.path.exists(f) and 'DONE' in open(f).read(): continue
    left = budget - (time.time() - t0)
    if left < 60: break
    try: subprocess.run(['python3', 'r723_chunk.py', str(o), str(s), str(s + CH)], timeout=left)
    except subprocess.TimeoutExpired: break
done = sum(1 for (o, s) in jobs if os.path.exists('r723_out/o%d_%d.txt' % (o, s)) and 'DONE' in open('r723_out/o%d_%d.txt' % (o, s)).read())
print('chunks done', done, 'of', len(jobs))
