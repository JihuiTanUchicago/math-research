# Round 788: run a function in a forked child with a hard kill after tl seconds (signals inside sympy are unreliable).
import multiprocessing as mp
_ctx = mp.get_context('fork')
def _run(conn, fn, a, kw):
    try: conn.send(('ok', fn(*a, **kw)))
    except BaseException as e: conn.send(('err', repr(e)))
    finally: conn.close()
def hard_call(fn, *a, tl=30, default=None, **kw):
    r, w = _ctx.Pipe(False)
    p = _ctx.Process(target=_run, args=(w, fn, a, kw)); p.start(); w.close()
    if r.poll(tl):
        try: tag, val = r.recv()
        except EOFError: tag, val = 'err', 'eof'
        p.join(1)
        if p.is_alive(): p.kill()
        return val if tag == 'ok' else default
    p.kill(); p.join(); return default
