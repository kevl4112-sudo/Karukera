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
    if n.startswith('plate')or n in('flame','splash'):extra+=' preserveAspectRatio="none"' # these stretch with the button
    open(OUT+n+'.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"{extra}>{body}</svg>')
def ring(name,seed,tails=5,reach=13):
    """a turn of the brush: heavy where it starts, thin where it lifts, with tongues of ink that all lean the way the hand went"""
    r=np.random.default_rng(seed);C=64;n=180;ph=r.random(4)*6.28;hole=[(C+math.cos(-i/72*2*math.pi)*47.5,C+math.sin(-i/72*2*math.pi)*47.5) for i in range(72)]
    start=-2.2;P=[]
    for i in range(n):
        t=i/n;a=start+t*2*math.pi;R=56.6-3.6*t+1.0*math.sin(a*3+ph[0])+.45*math.sin(a*11+ph[1]);P.append((C+math.cos(a)*R,C+math.sin(a)*R))
    out=''
    for k in range(tails):
        a=start+(k+.35+.4*r.random())/tails*2*math.pi;l=.42+.5*r.random();h=reach*(.5+.5*r.random());q=[]
        pt=lambda x,R:(C+math.cos(x)*R,C+math.sin(x)*R)
        # a tongue: root on the rim, belly out, tip ahead of the hand
        r0=pt(a-l*.55,50);r1=pt(a+l*.35,50);c0=pt(a-l*.1,55+h*.25);tip=pt(a+l,55+h);c1=pt(a+l*.62,54+h*.30)
        out+=f'<path d="M{r0[0]:.1f} {r0[1]:.1f}Q{c0[0]:.1f} {c0[1]:.1f} {tip[0]:.1f} {tip[1]:.1f}Q{c1[0]:.1f} {c1[1]:.1f} {r1[0]:.1f} {r1[1]:.1f}Z"/>'
    dots=''.join(f'<circle cx="{C+math.cos(a)*q:.1f}" cy="{C+math.sin(a)*q:.1f}" r="{s:.1f}"/>' for a,q,s in zip(r.random(4)*6.28,60+r.random(4)*3,.7+r.random(4)*1.0))
    save(name,128,128,f'<g fill="{INK}"><path fill-rule="evenodd" d="{path(P)}{path(hole)}"/>{out}{dots}</g>')
def tongue(x,y,l,h,bend):
    """one lick of flame lying down to the right: root at x..x+l*.55, tip at x+l,y-h"""
    return f'M{x:.0f} {y:.0f}C{x+l*.10:.0f} {y-h*.75:.0f} {x+l*.45:.0f} {y-h*.55-bend:.0f} {x+l:.0f} {y-h:.0f}C{x+l*.72:.0f} {y-h*.42:.0f} {x+l*.80:.0f} {y-h*.10:.0f} {x+l*.55:.0f} {y+4:.0f}Z'
def flame():
    """black fire behind the life bar: it licks up round the picture and lies down along the bar"""
    r=np.random.default_rng(11);W,H=560,190;body=f'M20 104C18 58 52 26 94 28C140 30 158 62 178 82C250 96 380 104 548 116C400 128 262 138 188 144C164 170 128 182 92 180C48 178 22 148 20 104Z';out=''
    for x,y,l,h,b in ((34,66,46,52,10),(66,42,56,40,8),(102,40,74,34,6),(136,62,84,42,8),(168,86,92,40,8),(224,96,96,34,6),(290,102,96,26,5),(356,106,92,18,4),(18,122,-16,34,-4),(150,152,96,-24,-6),(226,140,104,-16,-4),(60,176,72,-12,-4)):out+=f'<path d="{tongue(x,y,l,h,b)}"/>'
    embers=''.join(f'<path d="{tongue(x,y,s*3.2,s*1.9,1)}"/>' for x,y,s in ((96,16,5),(176,34,6),(262,54,5),(330,66,4),(410,82,4),(12,44,4)))
    save('flame',W,H,f'<g fill="{INK}"><path d="{body}"/>{out}{embers}</g>')
def splash():
    """a swirl of ink for the clock: crescents thrown round a dark heart"""
    W,H=180,96;s=''
    for a0,a1,R,w,g in ((2.5,4.6,40,15,1.32),(3.4,5.5,50,10,1.45),(-.7,1.4,40,15,1.32),(.25,2.3,50,10,1.45),(4.4,6.4,30,14,1.5),(1.3,3.2,30,14,1.5)):
        U=[];D=[];n=26
        for i in range(n+1):
            t=i/n;a=a0+(a1-a0)*t;r=R*(1+(g-1)*t*t*.55);h=w*math.sin(math.pi*min(1,t*.93+.07))**.8*(1-t*.55);c,q=math.cos(a)*1.42,math.sin(a)*.70
            U.append((90+c*(r+h*.5),48+q*(r+h*.5)));D.append((90+c*(r-h*.5),48+q*(r-h*.5)))
        s+=f'<path d="{path(U+D[::-1])}"/>'
    save('splash',W,H,f'<g fill="{INK}"><ellipse cx="90" cy="48" rx="47" ry="26"/>{s}</g>')
def banner():
    """a wide dry stroke for what the game has to say: solid in the middle, bristles at both ends and along its sides"""
    from PIL import Image
    r=np.random.default_rng(5);W,H=960,132;y,x=np.mgrid[0:H,0:W].astype(float);out=np.clip((np.abs(np.arange(H)-H/2)/(H/2)-.70)/.26,0,1.2)
    h=np.repeat(r.random(H//2+1),2)[:H];h2=np.repeat(r.random(H//2+1),2)[:H];L=30+h*170+out*(120+260*h2);R=W-30-h2*190-out*(120+260*h)
    a=1/(1+np.exp(-(x-L[:,None])/5))*1/(1+np.exp((x-R[:,None])/5));a*=(1-np.clip((out[:,None]-.35)*1.4,0,1)*(np.repeat(r.random(H//2+1),2)[:H,None]>.45))
    grain=np.repeat(r.random((H//2+1,W//30+2)),2,0)[:H];gx=np.clip(x/30,0,W//30);i=gx.astype(int);f=gx-i;g=np.take_along_axis(grain,i,1)*(1-f)+np.take_along_axis(grain,i+1,1)*f;mid=np.clip(1-np.abs(x-W/2)/(W/2),0,1)*(1-out[:,None]*.45)
    a*=np.clip((g-.60+mid*1.5)*5,0,1);im=np.zeros((H,W,4),np.uint8);im[...,:3]=(0x13,0x0d,0x12);im[...,3]=np.clip(a*.90*255,0,255);Image.fromarray(im).save(OUT+'banner.webp',quality=80,method=6)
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
    ring('ring',3);ring('ring2',8,7,15);flame();splash();banner();frame();plates();target();print(sorted(f for f in os.listdir(OUT) if f.endswith('.svg')))
