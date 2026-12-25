"""Dry run: paints and weighs every garment on sample points, so slips show in seconds."""
import sys,importlib,traceback,numpy as np
from concurrent.futures import ProcessPoolExecutor
def one(a):
    g,n=a;out=[]
    try: s=importlib.import_module('cast_'+g).CAST[n]()
    except Exception: return n+' BUILD '+traceback.format_exc(limit=-2)
    r=np.random.RandomState(0)
    for p in s.m.parts:
        try:
            P=p.lo+r.rand(400,3)*(p.hi-p.lo);N=r.normal(size=(400,3));N/=np.linalg.norm(N,axis=1)[:,None];d=p.fn(P);assert d.shape==(400,),d.shape;c=p.paint(dict(P=P,N=N,cav=P[:,0],wide=P[:,0]));c=c[0] if isinstance(c,tuple) else c;assert c.shape==(400,3) and np.isfinite(c).all(),'colour';w=p.w(P);assert np.allclose(w.sum(1),1,atol=.02),('weights',w.sum(1).min(),w.sum(1).max())
            if not np.isfinite(d).all(): out.append(f'{n}/{p.name} nan')
        except Exception as e: t=traceback.extract_tb(e.__traceback__)[-1];u=[x for x in traceback.extract_tb(e.__traceback__) if 'cast_' in x.filename or 'wear' in x.filename];out.append(f'{n}/{p.name}: {type(e).__name__} {str(e)[:110]} @{u[-1].filename.split("/")[-1] if u else t.filename}:{u[-1].lineno if u else t.lineno}')
    return f'{n} {len(s.m.parts)} parts '+('ok' if not out else '\n  '+'\n  '.join(out))
if __name__=='__main__':
    L=[(g,n) for g in('attack','defense','ranged','heal') for n in importlib.import_module('cast_'+g).CAST]
    with ProcessPoolExecutor(4) as e:
        for r in e.map(one,L): print(r)
