# Round 777: exact full check of a dumped timeout pattern, with the independence of the diagonals (INDEP) on or off.
import sys, pickle, time
fn, mode, tl = sys.argv[1], sys.argv[2], int(sys.argv[3])
sys.argv = ['x', '4', '0', '1']
exec(open('r780_cegar.py').read().split('st = Counter(); t0')[0])
INDEP[0] = (mode == 'indep')
H, q, circ, pat, sdr, r, others = pickle.load(open(fn, 'rb'))
t0 = time.time(); v = circuit_exact(H, q, circ, pat, sdr, r, tl=tl, others=others)
print('RESULT', fn, mode, v, round(time.time() - t0, 1), flush=True)
