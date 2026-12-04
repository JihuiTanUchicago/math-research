# Round 810 (switched to r811_ffd.py in round 811): resumable coordinator for the d = 5 exact F_2 checks. Segment files r807_out/seg_p{part}_t{type}_s{start}.txt.
# Coverage of a (type, part): union of [start, last progress index] over segments, or [start, end] if the segment
# printed DONE. Runs one worker per part (two parts in parallel), resuming at the first uncovered representative.
import glob, re, subprocess, sys, time
types = [l.strip() for l in open('r807_types.txt') if l.strip()]
def coverage(k, part):
    done_from = None; hi = -1; total = None; segs = []
    for f in glob.glob('r807_out/seg_p%d_t%d_s*.txt' % (part, k)):
        s = int(re.search(r'_s(\d+)\.txt', f).group(1)); txt = open(f).read()
        m = re.findall(r'b reps \(this part\) (\d+)', txt)
        if m: total = int(m[0])
        prog = [int(x) for x in re.findall(r'progress (\d+) /', txt)]
        last = max(prog) if prog else s - 1
        if 'DONE' in txt: last = 10 ** 9
        segs.append((s, last))
    cov = -1
    for s, last in sorted(segs):
        if s <= cov + 1: cov = max(cov, last)
    return cov, total
def status():
    out = []
    for k in range(1, len(types) + 1):
        c = [coverage(k, p) for p in (0, 1)]
        out.append((k, all(cv >= 10 ** 9 for cv, _ in c), c))
    return out
if __name__ == '__main__':
    if sys.argv[1:] == ['status']:
        for k, ok, c in status(): print('type', k, 'CERTIFIED' if ok else 'incomplete', [cv if cv < 10 ** 9 else 'DONE' for cv, _ in c])
        sys.exit()
    for k in range(1, len(types) + 1):
        procs = []
        for p in (0, 1):
            cv, _ = coverage(k, p)
            if cv >= 10 ** 9: continue
            start = cv + 1
            f = open('r807_out/seg_p%d_t%d_s%d.txt' % (p, k, start), 'a')
            procs.append(subprocess.Popen(['python3', 'r811_ffd.py', types[k - 1], str(p), '2', str(start)], stdout=f, stderr=subprocess.STDOUT))
        for pr in procs: pr.wait()
        print('type', k, 'segment finished', time.strftime('%H:%M:%S'), flush=True)
