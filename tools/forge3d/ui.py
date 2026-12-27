"""Draws the vector pieces of KARUKERA's interface (ink rims, ink flame, gold frames, button plates).   python3 ui.py   -> dist/art/ui/*.svg"""
import math,os,numpy as np
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../dist/art/ui/')
INK='#130d12'
def path(p,close=True):return 'M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in p)+('Z' if close else '')
def smooth(p):
    # closed curve through the points
    n=len(p);s=f'M{p[0][0]:.1f} {p[0][1]:.1f}'
    for i in range(n):
        a,b,c,d=p[i-1],p[i],p[(i+1)%n],p[(i+2)%n];s+=f'C{b[0]+(c[0]-a[0])/6:.1f} {b[1]+(c[1]-a[1])/6:.1f} {c[0]-(d[0]-b[0])/6:.1f} {c[1]-(d[1]-b[1])/6:.1f} {c[0]:.1f} {c[1]:.1f}'
    return s+'Z'
def save(n,w,h,body,extra=''):
    if n.startswith('plate')or n=='flame':extra+=' preserveAspectRatio="none"' # these stretch with the button
    open(OUT+n+'.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"{extra}>{body}</svg>')
def ring(name,seed,spikes=15,reach=11):
    """a brushed ink rim: thick here, thin there, a few strokes that fly off"""
    r=np.random.default_rng(seed);C=64;P=[];n=150
    ph=r.random(5)*6.28;fly=np.sort(r.random(spikes)*n).astype(int)
    for i in range(n):
        a=i/n*2*math.pi;R=54.5+1.6*math.sin(a*3+ph[0])+1.1*math.sin(a*7+ph[1])+.7*math.sin(a*17+ph[2]);
        if i in fly:R+=reach*(.35+.65*r.random());a-=.045
        P.append((C+math.cos(a)*R,C+math.sin(a)*R))
    hole=[(C+math.cos(-i/60*2*math.pi)*47.5,C+math.sin(-i/60*2*math.pi)*47.5) for i in range(60)]
    dots=''.join(f'<circle cx="{C+math.cos(a)*q:.1f}" cy="{C+math.sin(a)*q:.1f}" r="{s:.1f}"/>' for a,q,s in zip(r.random(6)*6.28,60+r.random(6)*3.5,.6+r.random(6)*1.1))
    save(name,128,128,f'<g fill="{INK}"><path fill-rule="evenodd" d="{path(P)}{path(hole)}"/>{dots}</g>')
def flame():
    """black fire behind the life bar: a round body on the left, tongues that lie down to the right"""
    r=np.random.default_rng(4);W,H=560,190;up=[];lo=[];x=96
    P=[]
    for i in range(24):
        a=math.pi*.62+i/23*math.pi*1.02;R=72+ (15*r.random()+5 if i%2 else -2);P.append((92+math.cos(a)*R*1.05,100+math.sin(a)*R))
    x=150
    while x<520:
        t=(x-150)/370;h=(1-t)**.8;top=100-58*h-r.random()*22*h;P.append((x+26,top+4+14*h));P.append((x+34+20*h,top-16*h-8*r.random()));x+=24+r.random()*20
    P.append((556,112));x=520
    while x>140:
        t=(x-140)/380;h=(1-t)**.75;b=126+34*h;P.append((x,b+6*r.random()));P.append((x-18,b+4+14*h*r.random()+5*h));x-=26+r.random()*24
    embers=''.join(f'<path d="M{x:.0f} {y:.0f}l{s:.1f} {-s*2.1:.1f}l{s*.9:.1f} {s*1.7:.1f}z"/>' for x,y,s in zip(170+r.random(12)*330,18+r.random(12)*40+np.linspace(0,26,12),2+r.random(12)*4))
    save('flame',W,H,f'<g fill="{INK}"><path d="{path(P)}"/>{embers}</g>')
GOLD='<linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff0a8"/><stop offset=".45" stop-color="#ffc53a"/><stop offset="1" stop-color="#b56a10"/></linearGradient>'
def curl(x,y,s,flip=1):
    """a conch spiral: the island's own ornament"""
    P=[]
    for i in range(34):
        a=i/33*math.pi*3.1;R=s*(1-i/40);P.append((x+flip*math.cos(a)*R,y+math.sin(a)*R*.92))
    return 'M'+'L'.join(f'{a:.1f} {b:.1f}' for a,b in P)
def frame():
    """gold frame of a bar, nine slices: 46 px caps, 10 px rails"""
    W,H=200,44;rail=f'<path d="M22 9H178L188 22L178 35H22L12 22Z" fill="none" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/><path d="M22 9H178L188 22L178 35H22L12 22Z" fill="none" stroke="url(#g)" stroke-width="4" stroke-linejoin="round"/>'
    cap=''.join(f'<path d="{curl(x,y,6.2,f)}" fill="none" stroke="{INK}" stroke-width="6.5" stroke-linecap="round"/><path d="{curl(x,y,6.2,f)}" fill="none" stroke="url(#g)" vector-effect="non-scaling-stroke" stroke-width="2.6" stroke-linecap="round"/>' for x,y,f in((24,7.5,-1),(24,36.5,-1),(176,7.5,1),(176,36.5,1)))
    tip=''.join(f'<path d="M{x} 22l{d*-9} -8l{d*17} 8l{d*-17} 8z" fill="url(#g)" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>' for x,d in((186,1),(14,-1)))
    save('frame',W,H,f'<defs>{GOLD}</defs>{rail}{cap}{tip}')
def rough(w,h,seed,m=6,j=3.2,slant=0,step=9,ends=1.):
    """a plate torn off by a dry brush: straight along its length, ragged at both ends"""
    r=np.random.default_rng(seed);P=[];n=int((w-2*m)/step)
    for i in range(n+1):P.append((m+slant+i*(w-2*m-slant)/n,m+(r.random()-.5)*j))
    k=7
    for i in range(1,k):P.append((w-m-(slant*i/k)+(ends*m*1.9*r.random() if i%2 else -ends*m*1.5*r.random()),m+(h-2*m)*i/k))
    for i in range(n+1):P.append((w-m-slant-i*(w-2*m-slant)/n,h-m+(r.random()-.5)*j))
    for i in range(1,k):P.append((m+slant*(i/k)-(ends*m*1.9*r.random() if i%2 else -ends*m*1.5*r.random()),h-m-(h-2*m)*i/k))
    return P
def plates():
    save('plate',160,60,f'<path d="{path(rough(160,60,7,8,3.4,14))}" fill="{INK}"/>')
    save('plate_in',160,60,f'<path d="{path(rough(160,60,12,13,2.2,13,ends=.35))}" fill="#fff"/>')
    save('plate_gold',160,60,f'<defs>{GOLD}</defs><path d="{path(rough(160,60,7,8,3.4,14))}" fill="{INK}"/><path d="M27 13.5H146L134.5 46.5H14.5Z" fill="none" stroke="url(#g)" vector-effect="non-scaling-stroke" stroke-width="2.6" stroke-linejoin="round"/>')
def target():
    """the ring round a foe's head: broken circle, four hooks"""
    b=''.join(f'<path transform="rotate({a} 40 40)" d="M40 5A35 35 0 0 1 66 16L60 22A27 27 0 0 0 40 13Z"/><path transform="rotate({a+52} 40 40)" d="M40 1l5 9h-10z"/>' for a in(0,90,180,270));save('target',80,80,f'<g fill="#ff3d2e" stroke="{INK}" stroke-width="2" stroke-linejoin="round">{b}</g>')
if __name__=='__main__':
    ring('ring',3);ring('ring2',8,20,13);flame();frame();plates();target();print(sorted(f for f in os.listdir(OUT) if f.endswith('.svg')))
