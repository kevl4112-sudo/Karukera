"""python3 bake.py leo kairo ...  bakes fighters of the third generation into dist/art/models. FAST=1 bakes small textures for a quick look."""
import sys,importlib,os
from concurrent.futures import ProcessPoolExecutor
def recipe(n):
    for m in ('founders','attack','defense','ranged','heal'):
        try: C=importlib.import_module(m).CAST
        except ModuleNotFoundError as e:
            if e.name!=m: raise
            continue
        if n in C: return m,lambda:armed(n,C[n]())
def armed(n,s): # what they carry
    from gear import CARRY
    for name,build,copies in CARRY.get(n,()): s.gear(name,build,copies)
    return s
def one(n):
    if n=='toussaint':
        import hero_toussaint as h;s=h.build();s.paint();s.visage.finish();print(n,s.save(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../dist/art/models/toussaint.js'),n),flush=True);return
    m,f=recipe(n);f().bake(n,cls={'founders':'attack'}.get(m,m))
if __name__=='__main__':
    L=sys.argv[1:]
    if len(L)==1: one(L[0])
    else:
        os.environ.setdefault('FORGE_JOBS','1');os.environ.setdefault('NUMBA_NUM_THREADS','1')
        import subprocess as sp
        run=[];todo=list(L)
        while todo or run:
            while todo and len(run)<4: run.append(sp.Popen([sys.executable,__file__,todo.pop(0)]))
            run[0].wait();run=[p for p in run if p.poll() is None]
