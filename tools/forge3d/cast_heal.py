from wear import *
def imani():
    s=Wear(0x6e4024,fem=True,brow=1.,fierce=1,iris=0x3a2414,lip=0x8a4434,mouth='frown',marks=[('claw',0xf4ecdc,1)]);O=0x4a5a2a;Y=0xe8b024
    s.sandal=0x4a6a2c;s.pants(O,y0=.42,loose=1.45,stripe=None,paint=lambda x:mix(cloth(O)(x),0x2f3a1a,((np.abs(np.abs(np.abs(x['P'][:,0])-.21)-.055)<.003)&(np.abs(x['P'][:,1]-.86)<.09)|((np.abs(np.abs(x['P'][:,0])-.21)<.055)&((np.abs(x['P'][:,1]-.95)<.004)|(np.abs(x['P'][:,1]-.905)<.004)))))).wraps()
    s.crop(0x3f5226,0x33421e,1.42,1.66,off=.015,neck=0x33421e);s.belt(0x3a2f26,plate_=False,pouches=[(-.55,1.15,.042,.050,.030,0x5a4430),(-.95,1.15,.042,.050,.030,0x5a4430)]);s.stand=.02
    s.obi(0x2f3a24,1.285,.036)
    for i in range(3): a=-.40-.28*i;p=s.rim(a,1.215,.034);s.m.add(Prims().cone(p,p+V(0,.055,0),.021,.018,k=0),lambda x,p=p:mix(fill(len(x['P']),0xd8ece4),0x6aa84a if i%2 else 0xe8b024,(x['P'][:,1]<p[1]+.03)),s.rigid('hips'),soft=False);s.m.add(Prims().cone(p+V(0,.068,0),p+V(0,.082,0),.013,.013,k=0),flat(0xa87a4a),s.rigid('hips'),soft=False)
    rs=np.random.RandomState(3);s.leaves([(s.rim(-.9+.05*i,1.19,.03),s.rim(-1.0+.07*i,1.29+.03*rs.rand(),.05+.05*rs.rand()),.020,.006,(rs.normal(),.3,-1)) for i in range(9)],[0x5a9a34,0x3f7a24],s.rigid('hips'))
    zz=zig(Y,0xfff2cc,2.2,3.4,.17);s.skirt(1.245,lambda a:.84+.14*np.cos(a-.9),lambda u,v,x:cloth(Y)(x),flare=.07,a0=.1,a1=4.6,hem=(Y,.055,0xfff2cc),out=.010,folds=.024,n=8)
    s.panel(.30,.095,1.235,.72,lambda u,v,x:mix(fill(len(u),Y),0xfff2cc,((v<-.05)&((tri(u*2+0*v)*.35+(v%.36)/.36<.45)))),fr=0xf0bc30,out=.024,flare=.07)
    for a in(.0,.10): s.rope([s.rim(a,1.24,.03),s.rim(a*1.4,1.10,.055)],.010,0xf0e6d0,w=s.hang('sash',1.24,.2));s.leaves([(s.rim(a*1.4,1.13-.07*i,.055),s.rim(a*1.4,1.04-.07*i,.065),.019,.013) for i in range(2)],[0xf4ecd8],s.hang('sash',1.24,.2),rib=False)
    # shawl
    def sw(a,v,x):
        P=x['P'];y=x['y'];o=cloth(Y)(x);b=y-1.24-.10*np.cos(a);o=mix(o,0xfff2cc,((b<.13)&(np.abs(tri(a*3.2)*.075-(b-.035))<.011))|(np.abs(b-.135)<.006));return crest(mix(o,mul(Y,.6),((b<.022)&(tri(a*22)<.35))),x,'sun',0xfff2cc,(0,1.52),.10)
    s.cape(sw,y1=1.80,y0=1.22,spread=lambda y:2.95-1.0*ss(1.62,1.35,y),flare=.11,ragged=.028,n=9,folds=.024);s.m.add(Prims().cone((-.12,1.775,.0),(.12,1.775,.0),.064,.064,k=0).ell((0,1.745,-.045),(.165,.050,.115),k=.05),cloth(Y),s.torso,fine=True,name='collar')
    q=V(.03,1.70,-.165);s.m.add(Prims().ell(q,(.038,.038,.017),k=0),lambda x:crest(fill(len(x['P']),0xd8d8dc),x,'spiral',0x6a6470,(.03,1.70),.034,back=False),s.rigid('chest'),soft=False);s.leaves([(q+V(-.02+.02*i,-.03,-.01),q+V(-.035+.035*i,-.13,-.02),.016,.012) for i in range(3)],[0xf4ecd8],s.rigid('chest'),rib=False)
    s.armband('AB',.70,.745,0x3f7a34,.012,paint=lambda x,t:mix(fill(len(t),0x3f7a34),Y,(np.abs(t-.722)<.010)))
    h=s.hs;c=s.hc;s.scalp(0x1c1412).locs(60,.62,.0180,0x271b17,0xc88a3a,2,wind=(.10,-.10,.75),grav=.95,lift=.10,seed=14,front_len=.26);s.headband(Y,y=.080,h_=.026,plate_=False,off=.026,tails=False);s.leaves([(c+V(.09,.08,.06)*h,c+V(.13,-.06,.10)*h,.030,.008,(1,0,.3)),(c+V(.09,.08,.07)*h,c+V(.10,-.09,.13)*h,.028,.008,(1,0,.6))],[Y,0x4a9a3a],s.hairw(),fine=True)
    s.flower(c+V(.100,.095,-.050)*h,.055,0xffd82a,0xc87818,(1,.35,-.55)).hoops(0xe0b040,.030,.0055,drop=.036);return s
def celeste():
    s=Wear(0xa86a44,fem=True,brow=.7,iris=0x4a3a8a,lip=0xa04a48,mouth='flat',shadow=0x6a4a8a);W=0xf2eff0;B=0x2a3f9a
    s.sandal=0xf0ebe4;s.tight(W,.98).wraps(0xf0ebe4,.14,.56,cross=True)
    s.crop(W,B,1.36,1.665,off=.018,plunge=.6,neck=W,tw=.010);s.obi(0x2a2f78,1.355,.050).obi(0x3a55b8,1.285,.026,off=.030)
    pat=lambda u,v,x:zig(W,B,3,5,.16)(u,v)
    s.skirt(1.27,lambda a:.22+.06*np.cos(a*2),lambda u,v,x:stamp(cloth(W)(x),u*2.4,v,[(-1.75,-.42),(-1.15,-.72),(1.7,-.35),(1.05,-.70),(2.2,-.72),(-2.2,-.75)],0x3550b0,0xffffff,.30),flare=.17,a0=.18,a1=6.05,hem=(0xf6f4f6,.030),out=-.004,folds=.022,n=10,share=.70)
    s.skirt(1.275,lambda a:.62+.14*np.cos(a*1.0),lambda u,v,x:crest(cloth(B)(x),x,'hibiscus',W,(0,.92),.13),flare=.155,a0=.62,a1=5.66,hem=(0x3a55b8,.055,W),out=.032,folds=.026,n=8,share=.72)
    s.belt(0x2a2f78,y=1.24,off=.036,h=.018)
    for k,l in enumerate((1.08,1.0)): s.beads([s.rim(-1.3,1.24,.02),s.rim(-.8,l,.06),s.rim(-.25,l+.06,.075),s.rim(.0,1.22,.035)],.0165,[0xf4ecdc],w=s.hang('sash',1.25,.25),n=9,shell=True);s.beads([s.rim(1.3,1.24,.02),s.rim(.8,l-.02,.06),s.rim(.25,l+.04,.075),s.rim(.0,1.22,.035)],.0165,[0xf4ecdc],w=s.hang('sash',1.25,.25),n=9,shell=True)
    s.sleeve('AB',lambda u,v,x:mix(cloth(W)(x),B,((np.abs(u)>.62)&(np.minimum(tri(v*4+u*3),tri(v*4-u*3))<.20))),t0=.20,t1=.68,r0=.070,r1=.150,drop=1.95,hem=(W,.040,B)).armband('AB',.70,.75,0xc8ccd8,.012)
    s.beads([V(-.05,1.815,-.045),V(0,1.80,-.070),V(.05,1.815,-.045)],.012,[0xd8dce8],'neck',12).beads([V(-.09,1.79,-.03),V(-.045,1.69,-.12),V(0,1.61,-.15),V(.045,1.69,-.12),V(.09,1.79,-.03)],.0105,[0xe8e4e0,0xc8a880],n=20)
    h=s.hs;c=s.hc;s.scalp(0x17131a,back=-.09);T=[];rs=np.random.RandomState(8)
    for i in range(54):
        a=lerp(-2.45,2.45,rs.rand());dx,dz=math.sin(a),math.cos(a);k=.09*rs.rand();l=lerp(1.22,1.62,rs.rand()) if abs(a)<1.7 else 1.62;ph=rs.rand()*6;w=.030
        p=[c+V(dx*.04,.125,.02+dz*.04)*h,c+V(dx*(.115+k*.4),.085,.02+dz*(.125+k*.4))*h]
        y=c[1]+.02
        while y>l: ph+=1.25;q=(c[1]-y);r=.135+.10*ss(0,.4,q)+k;p.append(V(dx*r+w*math.sin(ph),y,.035+max(dz*r,-.055)+w*math.cos(ph)+.03));y-=.062
        T.append((p,[.012,.022,.024,.024,.023,.020,.014,.005]))
    s.strands(T,None,0x1f1a22,0x5a4c66,seg=17);s.flower(c+V(.100,.085,-.045)*h,.056,0xffffff,0xf0d050,(1,.35,-.5)).hoops(0xd0d4e0,.024,.0058,drop=.036);return s
def kwame():
    s=Wear(0x6a3e24,beard='chin',brow=.5,iris=0x5a2a3a,mouth='grin',tilt=.03,sw=.234,arm=1.12);R0=0xb8202a;Y=0xf0be28
    s.pants(0x2a2428,y0=.41,loose=1.35,paint=lambda x:mix(cloth(0x2a2428)(x),R0,(np.abs(x['P'][:,1]-.62-.30*(np.abs(x['P'][:,0])-.13))<.030))).wraps(0x2a2428,.135,.30).wraps(0xe0d4c0,.29,.43)
    def vs(x):
        P=x['P'];o=cloth(R0)(x);q=P[:,0]*.8*np.where(P[:,2]>0,1,1)+(P[:,1]-1.50);o=mix(o,0xf4eee4,(np.abs(q)<.062));o=mix(o,0x1c191c,(np.abs(q)<.040));u=P[:,0]*7;v=(P[:,1]-1.5)*7;o=stamp(o,np.abs(u),v,[(1.15,.95),(1.05,-1.35),(.30,-2.0)],Y,0xc8501c,.42);return mix(o,0x2f7a3a,((np.hypot(np.abs(u)-.75,v-.60)<.16)|(np.hypot(np.abs(u)-.70,v+1.0)<.16)))
    s.vest(R0,Y,off=.022,gap=.085,y0=1.20,paint=vs);s.m.add(Prims().cone((-.12,1.765,.085),(.12,1.765,.085),.050,.050,k=0).ell((0,1.70,.135),(.12,.085,.05),k=.05),lambda x:mix(cloth(0x8a1a22)(x),Y,(x['P'][:,1]>1.795)),s.torso)
    s.obi(0x2a2226,1.262,.018,off=.034);s.stand=.02;s.belt(0x2a2226,pouches=[(1.0,1.14,.046,.052,.030,0x4a3a30),(1.35,1.02,.044,.052,.030,0x4a3a30),(-1.3,1.15,.034,.050,.026,0x4a3a30)])
    s.skirt(1.245,lambda a:.90+.08*np.cos(a*2),lambda u,v,x:cloth(R0)(x),flare=.06,a0=.5,a1=5.78,hem=(Y,.022),out=.006,folds=.024,n=9);tt=flag('trinidad')
    s.panel(.18,.125,1.235,.60,lambda u,v,x:np.where((v<-.62)[:,None],zig(R0,0xf4eee4,2.4,7,.22)(u,v),tt(u,v*1.2+.2,x)),fr=Y,out=.020,flare=.07);s.panel(-.75,.050,1.235,.74,lambda u,v,x:trimmed(zig(R0,0xf4eee4,1.6,5,.24),0xf4eee4,.10)(u,v,x),out=.018,flare=.06)
    s.armband('AB',.64,.755,0xc4c8d0,.018,paint=lambda x,t:mix(fill(len(t),0xc4c8d0),0x7a7e8a,((np.abs(t-.655)<.006)|(np.abs(t-.74)<.006)|(np.hypot((t-.697)*18,x['P'][:,2]*16)<.34))),flare=.006,soft=False)
    s.beads([V(-.10,1.785,-.06),V(-.055,1.70,-.140),V(0,1.665,-.155),V(.055,1.70,-.140),V(.10,1.785,-.06)],.0115,[0xb8bcc8,0x4a3a34],n=16)
    s.scalp(0x1a1312).locs(48,.24,.0165,0x241916,0xb0b4c0,1,wind=(.05,-.05,.55),grav=.60,lift=.22,seed=21,front_len=.20,vary=.3).hoops(0xc8ccd8,.022,.0055);return s
def anya():
    s=Wear(0x9a5c34,fem=True,brow=.9,iris=0x8a5420,mouth='grin',marks=[('freckles',0)],head=1.24,arm=.92,ex=.40,ew=.27,eh=.19);G=0x3a5a2c;P0=0x5a2f6a
    s.pants(P0,y0=.46,loose=1.5,paint=lambda x:mix(cloth(P0)(x),0x6aa03a,((x['P'][:,1]<.50)|(np.abs(x['P'][:,1]-.80-.1*np.sin(x['P'][:,0]*20))<.02)))).wraps(y1=.46)
    s.crop(0x2a3522,0x1c2418,1.43,1.69,off=.016,tw=.010,paint=lambda x:cloth(0x2f3c26)(x));s.belt(0x3a2f28,pouches=[(1.05,1.14,.048,.048,.030,0x5a8034),(-1.4,1.15,.040,.046,.026,0x4a3a30)]);s.stand=.02;s.obi(G,1.275,.036)
    s.panel(.62,.105,1.235,.86,lambda u,v,x:flag('grenada')(u,v,x),out=.018,flare=.07);s.panel(-.35,.048,1.235,.78,lambda u,v,x:trimmed(cloth(0x6aa03a)(x) if 0 else (lambda a,b,c_:fill(len(a),0x6aa03a)),0x3f6a24,.12)(u,v,x),out=.018,flare=.07,point=.06)
    s.armband('AB',.50,.72,0x6a6e78,.022,paint=lambda x,t:mix(mix(fill(len(t),0x7a7e8a),0x2a2a30,(tri(t*11)<.24)),0xc8ccd4,(np.abs(np.sin(np.arctan2(x['P'][:,2],x['P'][:,1]-1.4)*3))<.10)*.8),soft=False).handwrap('AB',0x26242a,.72,.845,.6).armband('AB',.18,.215,0x8a2f7a,.008)
    # wings folded as a cloak: three rows, green over violet over teal
    L=Leaves()
    for row,(n,y,l,w) in enumerate(((15,1.60,.62,.050),(13,1.66,.44,.050),(11,1.72,.27,.046))):
        for i in range(n): a=lerp(-1.95,1.95,i/(n-1));dx,dz=math.sin(a),math.cos(a);r=.205-.02*row+(.02 if abs(a)>1.2 else 0);p=V(dx*(r+.03),y-.05*abs(a)*.4,.02+dz*(r*.72)+.012*row);ll=l*(1+.45*abs(math.sin(a*1.1)));q=p+V(dx*(.13+.05*(2-row)),-ll,.10+dz*.10-.0*row);L.add(p,q,w,.0088,n=V(dx,.15,dz))
    L.done()
    def pt(x):
        d1,d2,i,uv=L.full(x['P']);v=uv[:,1];row=np.where(i<15,0,np.where(i<28,1,2));top=np.array([C(0x7a4ab8),C(0x4aa84a),C(0x3a9a4a)])[row];tip=np.array([C(0x2fc8b0),C(0x8a4ac0),C(0xa8e04a)])[row];t=ss(-.2,.7,v)[:,None];o=top*(1-t)+tip*t;o=mix(o,o*.5,(np.abs(uv[:,0])<.075));o=mix(o,o*.72,(tri(v*6-np.abs(uv[:,0])*1.2)<.18)*.8);o=mix(o,np.clip(o*1.5+.1,0,1),((np.abs(uv[:,0]-.4)<.08)&(v>-.4))*.6);return mix(o,INK,np.clip(1-(d2-d1)/.005,0,1)*.85)
    s.m.add(L,pt,s.capew(1.62,1.12),name='wings');s.m.add(Prims().cone((-.10,1.785,.02),(.10,1.785,.02),.062,.062,k=0).ell((0,1.755,-.035),(.140,.045,.10),k=.05),lambda x:mix(cloth(0x3f9a4a)(x),0x8ad84a,(np.sin(x['P'][:,0]*90)*np.sin(x['P'][:,1]*110+x['P'][:,2]*70)>.35)),s.torso,fine=True,name='collar')
    h=s.hs;c=s.hc;s.scalp(0x1f1512,back=-.09).curls(170,.027,.040,0x2a1b16,ymin=-.40,front=.52,seed=2,top=.022,hi_=0x3f2a20).flower(c+V(.150,.080,-.075)*h,.064,0xe0282c,0xf8c838,(1,.35,-.5)).hoops(0xe8d8b0,.013,.0050);return s
def lucien():
    s=Wear(0x5a3422,beard='goatee',brow=.9,iris=0x9a5ae0,mouth='flat',sw=.232,browc=0x4a4048);N=0x272a4e;W=0xdcdcea;P0=0x6a3a9a
    s.pants(0x282a4a,y0=.38,loose=1.45).wraps(0x25243a,.135,.24).wraps(0xd8d0c4,.24,.40)
    pts=[(-.62,.45),(.1,-.1),(.66,.5),(-.45,-.55),(.55,-.6)]
    def coat(x):
        P=x['P'];o=s.seam(cloth(N)(x),x,.5);o=crest(o,x,'hibiscus',W,(0,1.50),.125);a=np.abs(P[:,0]);o=stamp(o,a*8,(P[:,1]-1.5)*8,[(1.05,.1),(1.1,-1.6)],W,0x8a8ab0,.55) if 1 else o;return mix(o,W,((P[:,2]<.02)&(np.abs(a-.070-.35*np.maximum(0,P[:,1]-1.50)-.10*np.maximum(0,1.4-P[:,1])-.013)<.0045)))
    s.vest(N,N,off=.024,gap=.060,y0=1.20,paint=coat,vee=.42);s.sleeve('AB',lambda u,v,x:stamp(cloth(N)(x),u*2.2,v,[(-1.2,.45),(0,.35),(1.2,.45),(-.6,-.3),(.6,-.3)],W,0x8a8ab0,.30),t0=-.045,t1=.50,r0=.098,r1=.135,drop=1.35,hem=(N,.055,W))
    s.m.add(Prims().cone((-.115,1.80,.045),(-.13,1.79,-.05),.030,.022,k=0).cone((.115,1.80,.045),(.13,1.79,-.05),.030,.022,k=0).cone((-.115,1.805,.055),(.115,1.805,.055),.034,.034,k=.02),lambda x:mix(cloth(N)(x),W,(tri(x['P'][:,0]*17+x['P'][:,2]*17)<.20)),s.torso,fine=True,name='collar')
    s.obi(P0,1.285,.044);s.belt(0x3a2f34,off=.036,pouches=[(.85,1.18,.044,.050,.028,0x4a3a34),(1.25,1.10,.046,.056,.030,0x5a4438)])
    s.skirt(1.245,lambda a:.60+.10*np.cos(a),lambda u,v,x:crest(stamp(cloth(N)(x),u*2.6,v,[(-1.9,-.35),(1.9,-.35),(-2.3,.3),(2.3,.3)],W,0x8a8ab0,.32),x,'moon',W,(0,.86),.13),flare=.13,a0=.32,a1=5.96,hem=(N,.050,W),out=.010,folds=.028,n=9,share=.72)
    s.panel(-.62,.095,1.235,.62,lambda u,v,x:madras()(u,v),fr=0xe8d8b0,out=.034,flare=.10);s.panel(-.05,.045,1.235,.74,lambda u,v,x:trimmed(lambda a,b,c_:fill(len(a),P0),0xe8d8f0,.10)(u,v,x),out=.030,flare=.08,point=.05)
    s.armband('AB',.70,.75,0x2a2438,.010).beads([V(-.10,1.775,-.08),V(-.05,1.67,-.155),V(0,1.62,-.165),V(.05,1.67,-.155),V(.10,1.775,-.08)],.009,[0xd8a840],n=22)
    h=s.hs;c=s.hc;s.scalp(0xc8c4cc,line=0x7a7684,rows=24,back=-.09);rs=np.random.RandomState(6)
    for i in range(15): a=lerp(-1.65,1.65,i/14);dx,dz=math.sin(a),math.cos(a);l=1.10+.22*rs.rand();s.braid([c+V(dx*.085,.075,.03+dz*.095)*h,c+V(dx*.115,-.02,.060+dz*.125)*h,V(dx*.155,1.70,.15+max(dz,0)*.10),V(dx*.165,1.42,.19+max(dz,0)*.09),V(dx*.14,l,.20+max(dz,0)*.07)],.0215,0xdcd8e0,0xd8a83a,[.55+.2*rs.rand(),.92])
    for sg in(-1,1): s.braid([c+V(sg*.075,.090,-.060)*h,c+V(sg*.118,.0,-.055)*h,c+V(sg*.118,-.12,-.045)*h,c+V(sg*.112,-.22,-.040)*h],.011,0xdcd8e0,0xd8a83a,[.8])
    s.hoops(0xe0b040,.022,.0055,q=(1,));return s
CAST=dict(imani=imani,celeste=celeste,kwame=kwame,anya=anya,lucien=lucien)
