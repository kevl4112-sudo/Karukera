"""python3 sfx.py <out folder> [name part]   every sound effect of KARUKERA, synthesised; a few layers come from the FluidR3 GM bank (MIT). No recordings of others."""
import sys,os
from concurrent.futures import ProcessPoolExecutor
from kit import *
A={};LEVEL={}
def sfx(name,level=1.,n=1):
    def f(fn):
        for i in range(n): A[name+(str(i) if n>1 else '')]=(fn,i,level)
        return fn
    return f
# ---- blows
def thud(f0,f1,d,k,g=2.5): t=T(d);return drive(tone(f1+(f0-f1)*np.exp(-t/(k*.35)))*np.exp(-t/k)*np.minimum(1,t/.0015),g)
def snap_(f,k,d=.12): return bp(nz(d),f*.55,f*1.9)*dec(d,k,.0004)
def click(d=.02): return hp(nz(d),3500)*dec(d,.0025,.0002)
@sfx('hit',.85,5)
def _(i):
    p=[1,1.12,.9,1.2,.82][i];x=mix((click(),0,.9),(snap_(2300*p,.020),.0005,3.0),(snap_(900*p,.036,.2),.001,3.0),(thud(260*p,95*p,.2,.045),0,.8),(one(116,62+i,.3),0,.22));return cut(room(drive(norm(x),1.9),.28,.20,4200))
@sfx('heavy',1.,3)
def _(i):
    p=[1,.9,1.1][i];x=mix((click(),0,.9),(snap_(1700*p,.030,.2),.0005,3.2),(snap_(560*p,.065,.35),.001,3.4),(thud(210*p,56*p,.5,.12,3),0,1.1),(one(116,48+i,.8),0,.45),(grains(.45,70,700,3800,.005,np.exp(-T(.45)/.12)),.02,.7));return cut(room(drive(norm(x),2.3),.6,.28,2600))
@sfx('finish',1.05)
def _(i):
    x=mix((click(),0,.9),(snap_(1500,.045,.3),0,3.2),(snap_(520,.09,.4),0,3.),(thud(190,40,1.0,.28,3.2),0,1.2),(one(116,43,1.4),0,.6),(one(0,49,1.8,drum=True),.005,.45),(bp(nz(1.1),180,1100)*dec(1.1,.2),.01,1.4),(grains(.9,130,500,3200,.007,np.exp(-T(.9)/.25)),.04,.8));return cut(room(drive(norm(x),2.2),1.3,.35,2200),.2)
@sfx('launch',1.)
def _(i): return cut(room(drive(norm(mix((click(),0,.8),(snap_(1900,.028,.2),0,3.),(snap_(640,.05,.25),0,2.4),(thud(200,60,.4,.10),0,.9),(moving(.5,curve(.5,(0,500),(.7,2600),(1,3200)),.6)*bell(.5,.35,.3),.03,1.3))),2.),.5,.25,3500))
@sfx('block',.8,2)
def _(i):
    p=[1,1.13][i];return cut(room(drive(norm(mix((click(),0,.5),(snap_(1300*p,.018,.12),0,2.6),(struck(410*p,[1,1.51,2.27,3.4],[.07,.05,.04,.02],[1,.6,.4,.3],.35),0,.8),(thud(180,85,.18,.04),0,.8),(one(115,60+i*3,.3),0,.5))),1.6),.3,.2,3000))
@sfx('parry',.95)
def _(i): return cut(room(mix((click(),0,.8),(struck(1180,[1,1.483,2.09,2.76,3.61,5.12],[.42,.35,.28,.2,.14,.07],[1,.7,.6,.5,.35,.3],1.2),0,.9),(struck(2360,[1,1.51,2.2],[.2,.15,.1],[.5,.4,.3],.7),.012,.6),(moving(.35,curve(.35,(0,6000),(1,2600)),.4)*dec(.35,.1),0,.7),(thud(160,60,.25,.06),0,.7)),.9,.35,6500),.15)
@sfx('break',1.)
def _(i): return cut(room(drive(norm(mix((click(),0,.8),(snap_(1500,.045,.3),0,2.8),(thud(180,55,.5,.12),0,.9),(struck(700,[1,1.7,2.4,3.3,4.6],[.2,.16,.12,.09,.05],[1,.8,.7,.5,.4],.7),0,.7),(grains(.7,90,1200,5200,.008,np.exp(-T(.7)/.2)),.02,.8))),1.6),.8,.3,4000),.1)
# ---- movement
def whoosh(d,a,b,c,w=.5,at=.5,s=.17): return moving(d,curve(d,(0,a),(at,b),(1,c)),w)*bell(d,at,s,1.3)
@sfx('swing',.42,4)
def _(i): p=[1,1.2,.88,1.35][i];return norm(mix((whoosh(.20,500*p,2300*p,900*p,.55,.45),0,1.),(whoosh(.20,250*p,600*p,240*p,.5,.45),0,.6)))
@sfx('swingbig',.6,2)
def _(i): p=[1,.86][i];return norm(mix((whoosh(.36,260*p,1500*p,420*p,.6,.5),0,1.),(whoosh(.36,130*p,360*p,120*p,.5,.5),0,.9),(tone(curve(.36,(0,90),(.5,150),(1,70)))*bell(.36,.5,.2),0,.25)))
@sfx('dash',.62)
def _(i): return cut(norm(mix((whoosh(.42,900,3600,700,.6,.28,.16),0,1.),(whoosh(.42,220,700,160,.55,.3),0,.8),(thud(150,60,.16,.04),0,.5))))
@sfx('pursuit',.8)
def _(i): return cut(room(mix((thud(170,60,.25,.07),0,.8),(snap_(1100,.03,.15),0,.6),(whoosh(.75,350,3100,900,.55,.55,.26),0,1.2),(tone(curve(.7,(0,240),(.8,900),(1,980)))*bell(.7,.6,.25),.02,.10)),.5,.25,5000),.1)
@sfx('jump',.42)
def _(i): return norm(mix((whoosh(.26,420,1700,900,.6,.35),0,1.),(snap_(420,.03,.1),0,.5),(bp(nz(.18),2500,7000)*bell(.18,.3,.2),0,.12)))
@sfx('flip',.38)
def _(i): return norm(mix((whoosh(.17,700,2400,1000,.45,.5),0,1.),(whoosh(.18,800,2900,1100,.45,.5),.12,.8)))
@sfx('land',.55,2)
def _(i): p=[1,.88][i];return cut(room(mix((thud(170*p,75*p,.18,.04),0,.8),(snap_(800*p,.028,.15),0,1.8),(grains(.25,30,900,3800,.004,np.exp(-T(.25)/.06)),.01,.35)),.2,.12))
@sfx('landbig',.95)
def _(i): return cut(room(drive(norm(mix((click(),0,.6),(thud(170,46,.6,.16,3),0,1.1),(one(116,46,.9),0,.4),(snap_(620,.07,.3),0,3.),(snap_(1700,.025,.15),0,1.6),(grains(.8,130,350,2800,.007,np.exp(-T(.8)/.18)),.03,.6),(lp(nz(.8),900)*dec(.8,.2,.02),0,.5))),1.8),.7,.25,2200),.1)
for m,lo,hi,g in (('stone',900,3000,.8),('grass',2200,7500,1.2),('sand',700,2600,1.),('wood',300,1200,.7)):
    def mk(m=m,lo=lo,hi=hi,g=g):
        @sfx('step_'+m,.2,3)
        def _(i):
            p=[1,1.1,.92][i];b={'wood':struck(210*p,[1,2.3,3.9],[.04,.02,.01],[1,.5,.3],.12)*1.2,'stone':thud(150*p,80*p,.07,.018)*.8,'grass':thud(110,70,.06,.015)*.4,'sand':thud(110,60,.08,.02)*.5}[m];return cut(mix((b,0,1.),(bp(nz(.10),lo*p,hi*p)*bell(.10,.25,.22),0,.6*g),(grains(.10,int(14*g),lo,hi,.002),0,.25)))
    mk()
@sfx('poof',.9)
def _(i): return cut(room(mix((thud(190,70,.18,.04),0,.8),(moving(.5,curve(.5,(0,2600),(.3,1200),(1,380)),.9)*dec(.5,.13,.006),0,1.5),(struck(520,[1,2.1,3.3],[.05,.03,.02],[1,.5,.3],.2),.10,.55),(struck(610,[1,2.1,3.3],[.05,.03,.02],[1,.5,.3],.2),.19,.35)),.35,.2,4000))
# ---- things that break
@sfx('crash',1.,2)
def _(i):
    p=[1,.86][i];e=np.exp(-T(1.3)/.35);return cut(room(drive(norm(mix((click(),0,.6),(thud(160*p,42*p,.7,.2,3),0,1.),(snap_(700*p,.10,.5),0,3.2),(snap_(1900*p,.03,.2),0,1.8),(grains(1.3,220,220*p,2200*p,.011,e),.02,1.),(grains(1.3,160,1500,5200,.004,e),.05,.4),(one(127,45,1.),0,.3),(lp(nz(1.3),500)*e,0,.6))),1.9),.9,.3,2400),.2)
@sfx('snap',.8,2)
def _(i):
    p=[1,1.2][i];return cut(room(drive(norm(mix((snap_(1500*p,.02,.1),0,1.),(struck(330*p,[1,1.83,2.7,4.2],[.06,.045,.03,.02],[1,.8,.5,.4],.25),0,1.1),(struck(270*p,[1,1.9,2.9],[.05,.04,.02],[1,.7,.4],.2),.06,.8),(grains(.4,60,700,3600,.005,np.exp(-T(.4)/.1)),.01,.8))),1.6),.4,.2,3200))
# ---- the hands gather the breath of the island
@sfx('gather',.5)
def _(i): return norm(mix((moving(.45,curve(.45,(0,400),(1,4200)),.35)*np.linspace(0,1,int(.45*SR))**2.2,0,1.),(tone(curve(.45,(0,180),(1,720)))*np.linspace(0,1,int(.45*SR))**2,0,.35),(tone(curve(.45,(0,271),(1,1085)))*np.linspace(0,1,int(.45*SR))**2.4,0,.2)))
@sfx('empty',.35)
def _(i): return cut(mix((struck(190,[1,2.02],[.05,.03],[1,.4],.16),0,1.),(struck(150,[1,2.02],[.06,.03],[1,.4],.2),.08,1.)))
# ---- elements: a cast and a burst for each family
@sfx('fire_c',.85)
def _(i): d=.95;e=bell(d,.22,.16,3.2);return cut(norm(mix((moving(d,curve(d,(0,260),(.25,1500),(1,300)),1.1,slope=-.2)*e*(1+.35*lp(nz(d),28)*9),0,1.),(lp(nz(d),160)*e*3,0,.9),(grains(d,110,900,5200,.003,e),0,.55),(thud(130,55,.3,.09),0,.5))),.1)
@sfx('fire_b',1.)
def _(i): d=1.3;e=np.exp(-T(d)/.3);return cut(room(drive(norm(mix((snap_(900,.05,.3),0,2.4),(thud(180,46,.8,.2,3),0,1.),(moving(d,curve(d,(0,2200),(.12,1100),(1,170)),1.2)*np.minimum(1,T(d)/.006)*e,0,1.6),(grains(d,170,700,5200,.004,e),.03,.6),(one(116,38,1.),0,.5))),1.9),.8,.25,2600),.2)
def zap(d,n,lo=2200): # arcs: a buzz that stutters
    t=T(d);g=np.repeat(R.rand(int(d*70)+1)>.42,int(SR/70)+1)[:len(t)].astype(float);g=lp(g,400);f=110*(1+.5*np.repeat(R.rand(int(d*90)+1),int(SR/90)+1)[:len(t)]);s=sg.sawtooth(2*np.pi*np.cumsum(f)/SR);return (hp(drive(s+.7*nz(d),3),lo)*g*n)
@sfx('storm_c',.8)
def _(i): d=.6;return cut(room(mix((zap(d,1.)*bell(d,.25,.25,1.8),0,.7),(snap_(3000,.03,.12),0,.8),(tone(curve(d,(0,900),(1,140)))*dec(d,.12),0,.25),(thud(160,60,.2,.05),0,.4)),.4,.2,7000))
@sfx('storm_b',1.05)
def _(i): d=1.6;e=np.exp(-T(d)/.42);return cut(room(drive(norm(mix((hp(nz(.09),1800)*dec(.09,.018,.0002),0,1.8),(hp(nz(.06),2400)*dec(.06,.012,.0002),.055,1.2),(zap(.5,1.)*np.exp(-T(.5)/.14),.01,.6),(thud(170,42,1.,.26,3),.01,1.),(moving(d,curve(d,(0,900),(.2,260),(1,80)),1.)*e*(1+.5*lp(nz(d),9)*14),.02,1.5))),2.),1.2,.3,2600),.3)
@sfx('sea_c',.85)
def _(i): d=.95;e=bell(d,.35,.24,1.7);return cut(norm(mix((moving(d,curve(d,(0,500),(.4,2100),(1,600)),.95)*e,0,1.),(bubbles(d,70,280,2200,.6,e),0,1.1),(lp(nz(d),260)*e,0,1.3))),.1)
@sfx('sea_b',1.)
def _(i): d=1.4;e=np.exp(-T(d)/.34);return cut(room(drive(norm(mix((thud(170,55,.5,.13,2.5),0,.7),(moving(d,curve(d,(0,3200),(.15,1700),(1,420)),1.05)*np.minimum(1,T(d)/.01)*e,0,1.7),(bubbles(d,150,260,3000,.5,np.exp(-T(d)/.4)),.04,1.3),(grains(d,110,2500,8000,.002,np.exp(-T(d)/.5)),.1,.35))),1.5),.8,.25,4200),.2)
@sfx('wind_c',.8)
def _(i): d=.9;e=bell(d,.42,.24,1.4);f=curve(d,(0,480),(.45,1650),(1,620));return cut(norm(mix((moving(d,f,.55)*e,0,1.2),(moving(d,f*1.02,.07)*e,0,.9),(moving(d,f*1.52,.06)*e,.04,.45),(lp(nz(d),200)*e,0,1.))),.1)
@sfx('wind_b',.95)
def _(i): d=1.1;e=np.exp(-T(d)/.3)*np.minimum(1,T(d)/.02);f=curve(d,(0,2600),(.3,1300),(1,380));return cut(room(norm(mix((thud(130,45,.4,.11),0,1.),(moving(d,f,.8)*e,0,1.6),(moving(d,f*.9,.08)*e,0,.8),(whoosh(.5,300,2600,500,.5,.3),.05,.8))),.6,.25,4500),.15)
@sfx('leaf_c',.75)
def _(i): d=.75;e=bell(d,.35,.24,1.6);return cut(norm(mix((grains(d,420,2400,9000,.0022,e),0,1.),(whoosh(d,500,2600,900,.5,.35),0,.9),(struck(240,[1,1.7,2.9],[.05,.03,.02],[1,.6,.4],.2),.02,.4))),.08)
@sfx('leaf_b',.95)
def _(i): d=1.;e=np.exp(-T(d)/.22);return cut(room(drive(norm(mix((thud(140,50,.4,.1),0,1.),(snap_(1300,.04,.2),0,.9),(grains(d,420,1800,8500,.003,e),.01,1.1),(struck(300,[1,1.9,3.1],[.08,.05,.03],[1,.7,.4],.3),.02,.7))),1.5),.5,.2,3800),.1)
IRON=[1,1.47,2.09,2.56,3.39,4.08,5.43,6.8]
@sfx('iron_c',.85)
def _(i): return cut(room(mix((click(),0,.7),(struck(330,IRON,[.4,.32,.3,.24,.18,.14,.09,.06],[1,.8,.7,.6,.5,.4,.3,.2],1.1),0,.9),(whoosh(.35,400,1700,600,.4,.45),0,.6),(thud(130,60,.2,.05),0,.6)),.7,.25,4500),.15)
@sfx('iron_b',1.05)
def _(i): return cut(room(drive(norm(mix((click(),0,.8),(struck(196,IRON,[.7,.55,.5,.4,.3,.2,.14,.1],[1,.9,.8,.6,.5,.4,.3,.25],1.6),0,1.),(thud(170,46,.7,.18,3),0,1.),(snap_(1000,.05,.3),0,2.6),(grains(.8,80,600,3000,.007,np.exp(-T(.8)/.2)),.03,.5))),1.7),1.,.3,3000),.25)
def glassy(d,n,lo,hi,k,spread):
    o=np.zeros(int((d+spread)*SR));L=int(d*SR);t=np.arange(L)/SR
    for j in range(n): s=int(spread*SR*(j/n)**1.4);f=lo*(hi/lo)**R.rand();o[s:s+L]+=(.35+.65*R.rand())*np.exp(-t/(k*(.5+R.rand())))*(np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*2.76*t)*np.exp(-t/.05))
    return o
@sfx('crystal_c',.7)
def _(i): return cut(room(mix((glassy(.6,14,1500,5200,.16,.28),0,1.),(moving(.6,curve(.6,(0,2200),(1,6500)),.3)*bell(.6,.5,.25),0,.6)),.8,.35,8000),.15)
@sfx('crystal_b',1.)
def _(i): return cut(room(drive(norm(mix((snap_(3200,.03,.2),0,1.2),(thud(150,45,.5,.13),0,1.),(glassy(.55,34,1300,7000,.11,.45),0,1.5),(grains(.7,160,2600,9000,.004,np.exp(-T(.7)/.18)),.01,.8))),1.4),.9,.3,7500),.2)
def spooky(d,f,g=1.): # a hollow choir that slides
    t=T(d);v=1+.012*np.sin(2*np.pi*5.1*t);o=np.zeros(len(t))
    for h,a in ((1,1.),(2,.45),(3,.22),(4,.1)):
        for q in (.993,1,1.008): o+=a*tone(f*h*v*q,ph=R.rand()*6)
    return o/4*g
@sfx('ghost_c',.8)
def _(i): d=1.;e=bell(d,.4,.25,1.6);return cut(room(mix((spooky(d,curve(d,(0,300),(.4,430),(1,250)))*e,0,1.),(moving(d,curve(d,(0,700),(.5,1900),(1,600)),.35)*e,0,.9)),1.1,.5,2800),.2)
@sfx('ghost_b',1.)
def _(i): d=1.2;e=np.exp(-T(d)/.35)*np.minimum(1,T(d)/.015);return cut(room(drive(norm(mix((thud(120,36,.8,.22),0,1.2),(spooky(d,curve(d,(0,620),(.3,330),(1,150)))*e,0,.9),(moving(d,curve(d,(0,2400),(1,300)),.6)*e,0,1.),(one(52,48,1.),0,.35))),1.6),1.2,.4,2600),.25)
@sfx('gold_c',.75)
def _(i): # a run on the pan
    return cut(room(mix(*[(one(114,n,.7),j*.055,.5+.1*j) for j,n in enumerate((67,71,74,79))],(moving(.6,curve(.6,(0,2500),(1,7000)),.3)*bell(.6,.55,.25),0,.4)),.8,.3,7000),.15)
@sfx('gold_b',1.)
def _(i): return cut(room(drive(norm(mix((thud(140,44,.6,.17),0,1.1),(one(114,67,.9),0,.6),(one(114,74,.9),.01,.6),(one(114,79,.9),.02,.6),(one(0,57,1.4,drum=True),0,.35),(moving(.9,curve(.9,(0,5000),(1,900)),.7)*np.exp(-T(.9)/.2),0,.9))),1.4),1.,.3,5500),.25)
@sfx('moon_c',.7)
def _(i): return cut(room(mix(*[(one(8,n,.8),j*.07,.6) for j,n in enumerate((81,86,88,93))],(spooky(.8,curve(.8,(0,520),(1,660)))*bell(.8,.4,.25),0,.35)),1.1,.45,6500),.2)
# ---- help
@sfx('heal',.7)
def _(i): return cut(room(mix(*[(one(11,n,.9),j*.09,.55) for j,n in enumerate((72,76,79,84,88))],(bubbles(.9,26,700,2600,.4),0,.35),(moving(1.,curve(1.,(0,1800),(1,5200)),.35)*bell(1.,.5,.25),0,.35)),1.1,.4,6500),.2)
@sfx('ward',.8)
def _(i): return cut(room(mix((thud(170,80,.3,.08),0,.7),(struck(520,[1,1.5,2,3,4.02],[.5,.4,.35,.25,.15],[1,.7,.6,.4,.3],1.),0,.6),(moving(.7,curve(.7,(0,700),(.5,2600),(1,1400)),.3)*bell(.7,.35,.25),0,.8)),.8,.3,5000),.15)
@sfx('power',.8)
def _(i): return cut(room(mix((tone(curve(.8,(0,110),(1,330)))*bell(.8,.7,.3),0,.5),(sg.sawtooth(2*np.pi*np.cumsum(curve(.8,(0,110),(1,330)))/SR)*bell(.8,.7,.3)*.2,0,.5),(moving(.9,curve(.9,(0,350),(.75,2900),(1,1200)),.55)*bell(.9,.7,.26),0,1.),(one(116,45,.8),.55,.8)),.6,.25,4500),.15)
# ---- spirits and the last word
@sfx('call',1.)
def _(i): return cut(room(drive(norm(mix((snap_(700,.07,.35),0,2.4),(thud(170,42,1.,.26,3),0,1.),(one(116,43,1.4),0,.6),(moving(.9,curve(.9,(0,2000),(.3,900),(1,220)),1.)*dec(.9,.22,.004),0,1.4),(one(14,55,1.6),.02,.35),(spooky(1.1,curve(1.1,(0,150),(1,300)))*bell(1.1,.4,.3),.05,.5))),1.8),1.2,.35,2600),.3)
def growl(d,f0,f1,fm,form,rough,br): # a throat: pulses through moving vowels
    t=T(d);f=curve(d,(0,f0),(.3,f1),(1,f0*.72))*(1+.05*lp(nz(d),14)*20);p=np.cumsum(f)/SR;s=sg.sawtooth(2*np.pi*p)*(1-rough*.5*(1+np.sin(2*np.pi*p*fm)))+br*nz(d);o=np.zeros(len(t))
    for a,b,w,g in form: o+=g*moving(d,curve(d,(0,a),(.35,b),(1,a*.85)),w,s)
    return drive(norm(o),3)*bell(d,.3,.24,2.)
@sfx('roar',1.)
def _(i): return cut(room(mix((growl(1.35,72,118,.5,((380,720,.22,1.),(900,1350,.2,.7),(2400,2700,.25,.35)),.9,.5),0,1.),(lp(growl(1.35,40,60,.5,((180,300,.4,1.),),.7,.3),500),0,.8)),1.2,.35,2600),.3)
@sfx('screech',.85)
def _(i): d=.85;t=T(d);f=curve(d,(0,1500),(.15,2700),(1,1700))*(1+.05*np.sin(2*np.pi*34*t));return cut(room(mix((drive(tone(f)+.6*tone(f*2.01)+.5*hp(nz(d),2200),2.2)*bell(d,.2,.17,3.),0,.7),(whoosh(.7,350,1200,300,.5,.4),0,.7)),1.1,.35,5500),.2)
@sfx('deep',1.)
def _(i): return cut(room(mix((growl(1.4,46,64,.5,((220,340,.3,1.),(560,760,.25,.5)),.6,.35),0,1.1),(bubbles(1.2,40,120,700,.4),.05,.8)),1.2,.35,1800),.3)
@sfx('wail',.85)
def _(i): d=1.3;return cut(room(mix((spooky(d,curve(d,(0,340),(.3,690),(1,280)))*bell(d,.35,.25,1.6),0,1.),(spooky(d,curve(d,(0,227),(.3,460),(1,187)))*bell(d,.35,.25,1.6),0,.6),(moving(d,curve(d,(0,800),(.35,2200),(1,500)),.3)*bell(d,.35,.25,1.6),0,.7)),1.4,.5,3000),.3)
@sfx('focus',.95)
def _(i): return cut(room(mix((one(116,38,1.2),0,.9),(struck(2300,[1,1.34,1.9,2.6],[.5,.35,.25,.15],[1,.7,.5,.4],1.),0,.35),(moving(.5,curve(.5,(0,7000),(1,1200)),.5)*dec(.5,.12,.003),0,.8)),1.2,.35,5000),.25)
@sfx('charge',.9)
def _(i): d=1.0;u=np.linspace(0,1,int(d*SR));return norm(mix((moving(d,curve(d,(0,200),(1,3600)),.6)*u**1.8,0,1.1),(sg.sawtooth(2*np.pi*np.cumsum(curve(d,(0,55),(1,220)))/SR)*u**2*.4,0,.7),(tone(curve(d,(0,220),(1,1320)))*u**2.2,0,.25),(grains(d,160,1200,6000,.003,u**2),0,.5),(lp(nz(d),110)*u*3,0,.8)))
@sfx('ultimate',1.15)
def _(i): d=2.4;e=np.exp(-T(d)/.6);return cut(room(drive(norm(mix((click(),0,.9),(snap_(1100,.07,.4),0,3.2),(snap_(420,.14,.6),0,3.),(thud(180,34,1.8,.45,3.5),0,1.2),(one(116,43,1.8),0,.6),(one(0,49,2.2,drum=True),0,.5),(moving(d,curve(d,(0,2600),(.12,900),(1,90)),1.2)*np.minimum(1,T(d)/.004)*e,0,2.),(grains(d,300,260,3600,.009,e),.05,.8),(one(127,40,1.8),.04,.4))),2.1),1.8,.35,2300),.5)
# ---- the fight itself
@sfx('ko',1.1)
def _(i): return cut(room(mix((click(),0,.7),(snap_(1000,.06,.35),0,2.4),(one(116,43,1.8),0,.8),(one(47,43,1.8),0,.5),(one(0,49,2.2,drum=True),0,.6),(thud(170,38,1.2,.32,3),0,1.),(one(55,55,1.2),.0,.7)),1.8,.35,2600),.5)
@sfx('gong',.95)
def _(i): return cut(room(mix((struck(98,[1,1.36,1.98,2.41,3.02,3.77,4.6,5.9,7.3],[1.5,1.3,1.1,.9,.7,.5,.4,.3,.2],[1,.8,.8,.7,.6,.5,.4,.3,.3],2.6),0,1.),(moving(2.2,curve(2.2,(0,500),(.15,2200),(1,700)),.6)*bell(2.2,.12,.09,4.),0,.35),(one(116,38,1.),0,.6)),1.6,.3,4500),.6)
@sfx('drums',.95)
def _(i): return cut(room(mix(*[(one(116,n,.8,v),t,v/127) for t,n,v in ((0,52,100),(.14,52,80),(.28,55,105),(.42,52,85),(.56,55,110),(.70,57,115),(.84,45,127))]),1.,.3,3000),.3)
@sfx('win',.95)
def _(i): # steel pans and brass: home
    s=(0,62),(.13,66),(.26,69),(.39,74),(.65,71),(.78,74),(1.04,78);return cut(room(mix(*[(one(114,n+12,1.),t,.5) for t,n in s],*[(one(61,n,.9,115,hold=.3 if t<1 else .9),t,.42) for t,n in s],(one(116,38,1.),1.04,.8),(one(0,49,2.,drum=True),1.04,.35),(one(61,57,1.2,110,hold=.9),1.04,.35),(one(61,62,1.2,110,hold=.9),1.04,.35)),1.2,.25,5500),.5)
@sfx('lose',.9)
def _(i): return cut(room(mix(*[(one(73,n,1.3,100,hold=.6),t,.6) for t,n in ((0,74),(.4,72),(.8,69),(1.3,62))],(one(48,38,2.4,90,hold=1.8),0,.5),(one(116,36,1.4),1.3,.7)),1.6,.35,3500),.6)
@sfx('tick',.34)
def _(i): return cut(mix((struck(880,[1,2.7],[.03,.012],[1,.4],.1),0,1.),(one(115,76,.12),0,.5)))
@sfx('ok',.55)
def _(i): return cut(room(mix((one(116,57,.5),0,.8),(one(114,74,.6),0,.5),(one(114,81,.6),.07,.5)),.4,.2,6000),.1)
@sfx('back',.4)
def _(i): return cut(room(mix((one(116,52,.4),0,.8),(one(114,69,.5),0,.4)),.3,.2,5000),.1)
@sfx('ready',.5)
def _(i): return cut(room(mix(*[(one(114,n,.8),j*.06,.5) for j,n in enumerate((74,78,81,86))]),.7,.3,7000),.15)
@sfx('low',.55)
def _(i): return cut(mix((thud(75,42,.2,.05,2),0,1.),(thud(68,38,.24,.06,2),.17,.8)))
# ---- the crowd and the air of each place (loops: the end is folded over the beginning)
def fold(x,d,f=1.): n=int(d*SR);m=int(f*SR);w=np.linspace(0,1,m);o=x[:n].copy();o[:m]=o[:m]*np.sqrt(w)+x[n:n+m]*np.sqrt(1-w);return o
def murmur(d): # many throats far away
    o=np.zeros(int(d*SR));t=T(d)
    for j in range(26):
        f=R.uniform(110,240);am=np.maximum(0,lp(nz(d),2.6)*60)**1.;s=sg.sawtooth(2*np.pi*np.cumsum(f*(1+.08*lp(nz(d),3)*40))/SR);o+=bp(s,R.uniform(350,620),R.uniform(900,1700))*am
    return o
def cheerers(d,n,up): # a crowd that shouts: vowels in many pitches
    o=np.zeros(int(d*SR))
    for j in range(n):
        L=R.uniform(.45,.9)*d;s0=R.uniform(0,.12*d);f=R.uniform(170,430);c=curve(L,(0,f*.85),(.25,f*up),(1,f*.8));x=sg.sawtooth(2*np.pi*np.cumsum(c)/SR)+.25*nz(L);F=R.choice([620,700,480]);x=bp(x,F*.8,F*1.3)+.7*bp(x,1100,1700)+.25*bp(x,2400,3200);x=x*bell(L,.3,.25,1.6);i=int(s0*SR);m=min(len(x),len(o)-i);o[i:i+m]+=x[:m]*R.uniform(.4,1)
    return o
@sfx('cheer',.7,2)
def _(i): d=2.6;return cut(room(norm(mix((norm(cheerers(d,46,[1.25,1.5][i])),0,.8),(one(126,60,2.4),0,.55),(moving(d,curve(d,(0,900),(.3,1700),(1,900)),.7)*bell(d,.3,.24,1.8),0,.35))),1.6,.4,3200),.6)
@sfx('gasp',.55)
def _(i): d=1.2;return cut(room(norm(cheerers(d,34,.8)),1.2,.4,2200),.3)
@sfx('air_arena',.5)
def _(i): d=9;return fold(norm(mix((norm(murmur(d+1)),0,.8),(lp(nz(d+1),420)*(1+.4*lp(nz(d+1),.6)*90),0,.8),*[(norm(cheerers(1.6,5,1.3)),R.uniform(.2,d-1.5),.10) for _ in range(5)])),d)
@sfx('air_forest',.45)
def _(i): # tree frogs, birds, leaves
    d=9;n=d+1;o=[(moving(n,1400*(1+.5*np.sin(2*np.pi*T(n)/n*2)),.8)*(.5+.4*np.sin(2*np.pi*T(n)/4.5)),0,.18)]
    for j in range(9):
        f=R.uniform(2300,3400);s=R.uniform(0,1);g=R.uniform(.04,.12);per=R.uniform(.55,1.2)
        while s<n-.3: L=.055;o.append((tone(curve(L,(0,f),(1,f*1.12)))*bell(L,.4,.25),s,g));s+=per*(1+.08*R.randn())
    for j in range(5): b=one(123,int(R.uniform(66,84)),1.5);o.append((b,R.uniform(0,d-1.6),.10))
    return fold(norm(mix(*o)),d)
@sfx('air_sea',.5)
def _(i): d=9;t=T(d+1);s=(.5+.5*np.sin(2*np.pi*t/4.5))**1.6;return fold(norm(mix((moving(d+1,420+900*s,.9)*(.25+s),0,1.),(hp(nz(d+1),2600)*s**2,0,.12),(lp(nz(d+1),160),0,.7),*[(one(123,int(R.uniform(60,70)),1.2),R.uniform(0,7.4),.06) for _ in range(3)])),d)
@sfx('air_town',.45)
def _(i): d=9;return fold(norm(mix((moving(d+1,700+300*np.sin(2*np.pi*T(d+1)/4.5),.9),0,.6),(norm(murmur(d+1)),0,.35),*[(one(123,int(R.uniform(66,82)),1.4),R.uniform(0,7.4),.12) for _ in range(5)],*[(struck(R.uniform(900,1500),[1,2.4,3.9],[.4,.2,.1],[1,.5,.3],.9),R.uniform(0,7.5),.07) for _ in range(4)])),d)
def make(a):
    n,out=a;import soundfile as sf,zlib;fn,i,l=A[n];R.seed(zlib.crc32(n.encode())%2**31);x=np.nan_to_num(fn(i));x=norm(x,.95) if n.startswith('air_') else master(x);sf.write(f'{out}/{n}.wav',x.astype('float32'),SR);return n,len(x)/SR
if __name__=='__main__':
    out=sys.argv[1];os.makedirs(out,exist_ok=True);L=[n for n in A if len(sys.argv)<3 or any(p in n for p in sys.argv[2:])];tot=0
    with ProcessPoolExecutor(4) as p:
        for n,d in p.map(make,[(n,out) for n in L]): tot+=d
    import json;json.dump({n:A[n][2] for n in A},open(out+'/levels.json','w'));print(len(L),'sounds',round(tot,1),'s')
