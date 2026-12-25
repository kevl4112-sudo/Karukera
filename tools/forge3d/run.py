import sys,time,importlib
from concurrent.futures import ProcessPoolExecutor
import os;S=os.path.join(os.environ.get('FORGE_WORK','work'),'')
def one(n):
    import os;os.environ['NUMBA_NUM_THREADS']='1'
    t=time.time();import cv2,numpy as np
    for g in('attack','defense','ranged','heal'):
        try: C=importlib.import_module('cast_'+g).CAST
        except ModuleNotFoundError: continue
        if n in C:
            from kit import shots,pack,view
            s=C[n]();m=s.build();shots(m,S+f'art/k_{n}.jpg',yaws=(0,.7,3.14,3.9),W=430,H=700,span=2.62,cy=1.17);im=np.hstack([view(m,y,span=.62,cy=s.hc[1],W=430,H=430) for y in(0,.65,1.57,3.14)]);a=cv2.imread(S+f'art/k_{n}.jpg');cv2.imwrite(S+f'art/k_{n}.jpg',np.vstack([a,im[...,::-1]]))
            k=pack(m,s.m,S+f'art/{n}.js',n,extra=dict(cls=g));return f'{n} v{len(m["v"])} t{len(m["f"])} {k//1024}KB {time.time()-t:.0f}s'
if __name__=='__main__':
    with ProcessPoolExecutor(4) as e:
        for r in e.map(one,sys.argv[1:]): print(r,flush=True)
