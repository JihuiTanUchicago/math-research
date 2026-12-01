import os,sys,subprocess,time
from pathlib import Path
from verify import verify
for backend in ("z3","cms"):
    path=Path(f"long-control-{backend}.log")
    start=time.monotonic()
    with path.open("w") as out:
        subprocess.run([sys.executable,"decide.py","2","14","--template","--full-word","--cube","11111112222222","--seconds","60"],env={**os.environ,"R034_ENGINE":backend},stdout=out,check=True)
    elapsed=time.monotonic()-start
    assert verify(path,2)==14
    print(backend,elapsed,"seconds end-to-end",flush=True)
