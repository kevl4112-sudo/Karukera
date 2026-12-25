from wear import *
def nyla():
    s=Wear(0x7a4a2e,fem=True,brow=.7,iris=0x3a6a6a,lip=0x9a4a48,mouth='flat',marks=[('dots',0xa8f0f0)],shadow=0x3a8a8a);A=0x1f8a8e;Y=0xe0b83a;W=0xf2eee4
    s.sandal=0xd8a83c;s.pants(0x2f3048,y0=.44,loose=1.45,paint=lambda x:(lambda P:mix(cloth(0x2f3048)(x),0x5ac8c0,((np.abs(P[:,1]-.60-.022*np.sin(np.arctan2(P[:,0]-.13*np.sign(P[:,0]),-P[:,2])*8))<.007)|(np.abs(P[:,1]-.56)<.005)|((np.abs(np.hypot((np.arctan2(P[:,0]-.13*np.sign(P[:,0]),-P[:,2])*8/6.283%1)-.5,(P[:,1]-.655)*14)-.30)<.07)&(P[:,1]>.645)))))(x['P'])).wraps(0xece4d6,.14,.44)
    s.crop(W,0xd8d0c4,1.47,1.655,off=.016,neck=W,plunge=.7);s.belt(0x3a2c26,pouches=[(-1.0,1.15,.052,.052,.028,0x5a4434)]);s.stand=.02
    s.skirt(1.27,lambda a:.80+.16*np.cos(a+.8),lambda u,v,x:mix(cloth(A)(x),Y,(np.abs(((u*2.2+v*.8)%1)-.5)<.10)),flare=.085,a0=-.35,a1=4.4,hem=(0x176a70,.040,0x9ae8e0),out=.006,folds=.024,n=8)
    s.panel(.55,.085,1.25,.70,lambda u,v,x:trimmed(waves(A,0xb8f4ec),Y,.10)(u,v,x),out=.026,flare=.08,point=.10)
    for k,(d,l) in enumerate(((.02,1.10),(.03,1.02),(.04,.95))): s.beads([s.rim(-1.0,1.21,d),s.rim(-.6,l+.03,d+.03),s.rim(-.15,l,d+.045),s.rim(.35,l+.05,d+.03),s.rim(.65,1.21,d)],.0155,[W],w=s.hang('sash',1.24,.25),n=13,shell=True)
    s.beads([V(-.12,1.77,-.02),V(-.07,1.66,-.115),V(0,1.58,-.145),V(.07,1.66,-.115),V(.12,1.77,-.02)],.013,[W],n=14,shell=True).beads([V(-.09,1.79,-.03),V(-.045,1.72,-.105),V(0,1.69,-.115),V(.045,1.72,-.105),V(.09,1.79,-.03)],.009,[W,Y],n=14)
    # water veil: pale, lit from inside, crossed by caustics
    def veil(P): k=np.minimum(tri(P[:,0]*5+.7*np.sin(P[:,1]*6)+P[:,2]*3),tri(P[:,1]*4.5+.8*np.sin(P[:,0]*7+P[:,2]*5)));o=fill(len(P),0x8accf0);o=mix(o,0x5aa8e4,(np.sin(P[:,1]*9+3*np.sin(P[:,0]*6))>.5)*.7);o=mix(o,0xf0fcff,(k<.075));return o,np.full(len(P),.22)
    s.sleeve('AB',lambda u,v,x:veil(x['P'])[0],t0=.10,t1=.60,r0=.074,r1=.145,drop=1.9);s.cape(lambda a,v,x:veil(x['P']),y1=1.66,y0=.36,spread=1.55,flare=.20,ragged=.05,n=7,folds=.036,r=(.02,.03))
    for q in 'AB': s.armband(q,.60,.64,W,.012).armband(q,.665,.70,0xd8a83c,.010)
    s.scalp(0x1a6a70,line=0x0f454c,back=-.09);c=s.hc;h=s.hs;rs=np.random.RandomState(1)
    for i in range(9): a=i*2.4;y=1-2*(i+.5)/9;q=c+V(.0,.135,.075)*h+V(math.cos(a)*math.sqrt(1-y*y)*.058,y*.045,math.sin(a)*math.sqrt(1-y*y)*.055);d=np.cross(q-c-V(0,.135,.075)*h,V(.2,1,.3));d/=np.linalg.norm(d);s.braid([q-d*.06,q+V(0,.02,0),q+d*.06],.023,0x1f8088,0xf0e8d8,[.5] if i%2 else [],tail=0,w=lambda P:s.W(P,head=.6,hair2=.4))
    for i in range(11): a=lerp(-1.75,1.75,i/10);dx,dz=math.sin(a),math.cos(a);l=1.18+.16*rs.rand();s.braid([c+V(dx*.095,.045,.02+dz*.105)*h,c+V(dx*.125,-.05,.045+dz*.13)*h,V(dx*.165,1.68,.12+max(dz,0)*.10),V(dx*.17,1.42,.15+max(dz,0)*.08),V(dx*.14,l,.15+max(dz,0)*.05)],.0195,0x1f8a92,0xf0e8d8,[.25+.3*rs.rand(),.75])
    for sg in(-1,1): s.leaves([(c+V(sg*.112,-.03,.0)*h,c+V(sg*.118,-.115,-.004)*h,.018,.014,(sg,0,0))],[W],s.rigid('head'),fine=True,rib=False)
    return s
def malik():
    s=Wear(0x7c4a2a,beard='goatee',brow=1.15,fierce=1,iris=0x2a1a14,mouth='flat',marks=[('scar',0xd8a080)],sw=.226);N=0x2c3154;K=0x1f2238;Y=0xf2c02a
    s.sandal=0x232844;s.pants(N,y0=.40,loose=1.1,paint=lambda x:mix(cloth(N)(x),K,((np.abs(x['P'][:,1]-.80)<.004)|((np.abs(np.abs(x['P'][:,0])-.215)<.004)&(np.abs(x['P'][:,1]-.88)<.09))))).wraps(0x39406a,.135,.42).greave(0x5a607a,.50,.68,K,off=.050,side='B')
    s.shell(.026,lambda P:np.maximum(1.17-P[:,1],P[:,1]-1.79-.0*P[:,0]),lambda x:mix(crest(s.seam(cloth(N)(x),x,.5),x,'trident',Y,(0,1.52),.105),0xd8c89a,((np.abs(x['P'][:,0]+.02)<.004)&(x['P'][:,2]<0))),sleeve=.26)
    s.m.add(Prims().cone((-.10,1.785,.03),(.10,1.785,.03),.060,.060,k=0).ell((0,1.72,.13),(.12,.09,.05),k=.05).ell((0,1.765,-.045),(.115,.045,.07),k=.04),cloth(0x343a62),s.torso,fine=True,name='collar')
    s.strap(0x5a4632,False,1,off=.040,w=.020,y=1.52).strap(0x5a4632,False,-1,off=.040,w=.017,y=1.40);s.badge(V(-.10,1.64,-.18),.034,.026,.1,metal=0xe0bc4a)
    s.belt(0x5a4632,pouches=[(1.0,1.20,.040,.040,.026,0x4a4038),(1.45,1.08,.042,.052,.028,0x4a4038),(-1.3,1.17,.044,.052,.028,0x4a4038),(2.3,1.17,.050,.046,.03,0x4a4038)]);s.pouch(1.45,.82,.042,.056,.026,0x4a4038,bone='legA',c=(.245,.84,0.));s.armband
    s.panel(.0,.072,1.21,.74,flag('barbados'),out=.022,flare=.055,point=.05);s.skirt(1.245,1.12,lambda u,v,x:cloth(0x343a62)(x),flare=.03,a0=.6,a1=5.6,hem=(Y,.012),out=.006)
    s.armband('AB',.50,.755,0x2a2a34,.011,paint=lambda x,t:mix(fill(len(t),0x2a2a34),0x8a6a44,(tri(t*8)<.14)));s.glove=(0x2a2a34,.085)
    # quiver
    a=V(.13,1.30,.20);b=V(-.06,1.80,.235);d=(b-a)/np.linalg.norm(b-a);s.m.add(Prims().cone(a,b,.050,.060,k=0),lambda x:mix(fill(len(x['P']),0x4a3828),Y,(np.abs((x['P']-a)@d%.21-.10)<.010)),s.rigid('chest'),soft=False,name='quiver')
    it=[];rs=np.random.RandomState(2)
    for i in range(6): o=V(math.cos(i)*.030,0,math.sin(i)*.030);p=b+o+d*(.06+.03*rs.rand());s.rope([b+o-d*.05,p+d*.08],.0055,0x2a2430,'chest',twist=False,n=2);[it.append((p,p+d*.115,.022,.007,(math.cos(i+k*1.57),0,math.sin(i+k*1.57)))) for k in(0,1)]
    s.leaves(it,[0x4a7af0,0x7aa0ff],s.rigid('chest'),edge=0x24305a)
    s.scalp(0x1f1614,back=-.07,rows=22).locs(40,.30,.0165,0x2a1c18,0xf0c030,1,wind=(.15,.40,.75),grav=.16,lift=.05,seed=16,ymin=.45,front=.95,top=True,tip=0xd8b04a).hoops(r=.017)
    c=s.hc+V(0,.150,.055)*s.hs;s.m.add(Prims().cone(c-V(0,.016,0),c+V(0,.016,.006),.043,.043,k=0),flat(Y),s.rigid('head'),fine=True);return s
def solene():
    s=Wear(0x7a4426,fem=True,brow=.8,iris=0x5a3a24,lip=0x7a3038,mouth='flat',marks=[('line',0xe8d8d8)],shadow=0x4a2a4a);P0=0x3a2f7e;W=0xefe8dc;R0=0xc02a34
    s.pants(0xe4dccf,y0=.40,loose=1.7).wraps(y1=.42)
    pts=[(-.55,.35),(.15,.05),(.6,.5),(-.15,-.45),(.5,-.6),(-.7,-.75)]
    robe=lambda u,v,x:stamp(stamp(fill(len(u),W),u,v,pts,0xc8323a,0xf0c050,.17),u,v,[(.35,-.28),(-.45,-.10)],0x3a3a9a,0xf0c050,.12)
    s.shell(.026,lambda P:np.maximum(1.22-P[:,1],P[:,1]-1.76),lambda x:(lambda P:mix(mix(cloth(P0)(x),W,((np.abs(np.abs(P[:,0])-.035-.42*np.maximum(0,P[:,1]-1.44))<.026)&(P[:,2]<0))),R0,((np.abs(np.abs(P[:,0])-.063-.42*np.maximum(0,P[:,1]-1.44))<.0045)&(P[:,2]<0))))(x['P']) if 0 else crest((lambda P:mix(mix(cloth(P0)(x),W,((np.abs(np.abs(P[:,0])-.035-.42*np.maximum(0,P[:,1]-1.44))<.026)&(P[:,2]<0))),R0,((np.abs(np.abs(P[:,0])-.063-.42*np.maximum(0,P[:,1]-1.44))<.0045)&(P[:,2]<0))))(x['P']),x,'hibiscus',0xc8323a,(0,1.56),.105))
    s.skirt(1.285,lambda a:.42-.08*np.cos(a*2),lambda u,v,x:crest(cloth(P0)(x),x,'sun',0xe8c8c0,(0,.85),.15),flare=.19,a0=.75,a1=5.53,hem=(R0,.055,0xe8c8c0),out=.034,folds=.028,n=10,share=.72)
    s.skirt(1.28,lambda a:.56-.05*np.cos(a*2),lambda u,v,x:stamp(fill(len(u),W),u*2.2,v,[(-1.4,-.5),(1.4,-.5),(0,.1)],0xd8cfc0,0xc8bfb0,.3),flare=.11,hem=(0xd8cfc0,.035,W),out=-.006,folds=.012,n=9)
    s.sleeve('AB',robe,t0=-.02,t1=.665,r0=.090,r1=.165,drop=1.75,hem=(W,.040,0x4a4050));s.obi(R0,1.315,.062).obi(P0,1.262,.020,off=.032)
    s.belt(0x4a3628,y=1.225,h=.018,off=.036,pouches=[(1.0,1.15,.040,.044,.026,0x4a4450),(1.4,1.10,.036,.050,.026,0x4a4450)]);s.panel(0,.105,1.225,.50,flag('haiti'),out=.030,flare=.12)
    for a,l in((-.30,.86),(-.52,.80),(.36,.90)): s.rope([s.rim(a,1.22,.035),s.rim(a*1.05,1.05,.075),s.rim(a*1.08,l+.06,.105)],.0135,0xd04a34,w=s.hang('sash',1.24,.2));s.leaves([(s.rim(a*1.08,l+.08,.105),s.rim(a*1.1,l-.05,.115),.022,.018)],[0xc02a30],s.hang('sash',1.24,.2))
    s.beads([V(-.10,1.785,-.03),V(-.06,1.68,-.125),V(0,1.62,-.150),V(.06,1.68,-.125),V(.10,1.785,-.03)],.0105,[0xe8b840,0xd8d0c0,0x6a3a2a],n=22).beads([V(-.075,1.80,-.03),V(-.04,1.745,-.095),V(0,1.73,-.105),V(.04,1.745,-.095),V(.075,1.80,-.03)],.009,[0xc8323a,0x3a5ab0,0xe8b840],n=16)
    h=s.hs;c=s.hc;s.scalp(0x17110f,back=-.08)
    B=Prims().ell(c+V(0,.062,.020)*h,r3((.116,.085,.128))*h,k=0);s.m.add(lambda P:np.maximum(B(P),(c[1]+.040*h-.30*(P[:,2]-c[2]))-P[:,1]),lambda x:zig(0x5a3a9a,0xd8486a,5,30)(np.arctan2(x['P'][:,0],-x['P'][:,2])/np.pi*3,(x['P'][:,1]-c[1]),x),s.rigid('head'),*B.box(),fine=True,name='band')
    Tw=Prims().ell(c+V(0,.155,.040)*h,r3((.128,.095,.130))*h,k=0).ell(c+V(.035,.205,.055)*h,r3((.090,.070,.090))*h,rot(0,0,-.4),k=.03).ell(c+V(-.04,.185,.0)*h,r3((.085,.060,.085))*h,rot(.3,0,.5),k=.02).ell(c+V(-.02,.215,.075)*h,r3((.070,.055,.080))*h,k=.02)
    s.m.add(Tw,lambda x:mix(cloth(0x3c2f86)(x),0x241c56,(np.abs(np.sin(x['P'][:,0]*34+x['P'][:,1]*52+3*np.sin(x['P'][:,2]*16)))<.13)),s.rigid('head'),fine=True,name='turban')
    s.braid([c+V(0,-.05,.12)*h,V(.02,1.72,.16),V(.05,1.50,.185),V(.07,1.25,.195),V(.06,1.00,.20),V(.05,.80,.19)],.040,0x231917,0xd8a83a,[.45,.62,.78,.9],tail=.12);s.hoops(0xe0b040,.036,.0060);return s
def rafael():
    s=Wear(0xa8683e,beard='goatee',brow=.6,iris=0x4a2c18,mouth='smirk',tilt=.02,sw=.232);O=0x55602f;Br=0x4a3426
    s.pants(Br,y0=.41,loose=1.3,paint=lambda x:mix(cloth(Br)(x),0x2f2018,((np.abs(np.abs(x['P'][:,0])-.21)<.05)&(np.abs(np.abs(x['P'][:,1]-.88)-.085)<.004)|((np.abs(np.abs(np.abs(x['P'][:,0])-.21)-.05)<.003)&(np.abs(x['P'][:,1]-.88)<.085))))).wraps(0xd8c8a8,y1=.43)
    s.shell(.014,lambda P:np.maximum(1.18-P[:,1],P[:,1]-1.74),cloth(0xe8dcc4))
    def jk(x):
        P=x['P'];o=crest(s.seam(cloth(O)(x),x,.5),x,'butterfly',0xe8dcc4,(0,1.52),.105);S=s.J['shoulderA'];t=(P-S)@s.u;a=np.arctan2(P[:,2],(P-S)@np.cross(s.u,V(0,0,1)));k=(t>.13)&(t<.235)&(np.abs(a-1.6)<9);z=P[:,2]/.075;m=(t>.135)&(t<.225)&(np.abs(z)<1)&((P-S)@np.cross(V(0,0,1),s.u)*1.>-.03)&(P[:,0]>.27);f=flag('cuba')(-(-z),1-2*(t-.135)/.09,x);return mix(o,f,m)
    s.shell(.030,lambda P:np.maximum.reduce([np.where(P[:,2]<.02,.070+.10*np.maximum(0,1.5-P[:,1])-np.abs(P[:,0]),-1.),1.08-P[:,1],P[:,1]-1.80]),jk,sleeve=.40);s.armband('AB',.375,.425,0x6a763c,.034)
    s.badge(V(.330,1.665,-.0),.036,.036,0,'shM_A',1.35);s.strap(0x4a3424,False,1,off=.030,w=.018)
    s.belt(0x4a3424,plate_=False,off=.040,pouches=[(.55,1.18,.040,.046,.026),(1.0,1.18,.036,.046,.026)]);g=s.rim(1.55,1.10,.075)
    s.m.add(Prims().ell(g,(.066,.070,.066),k=0).ell(g+V(0,.090,0),(.038,.042,.038),k=.03).cone(g+V(0,.12,0),g+V(0,.155,0),.016,.014,k=.01),lambda x:mix(fill(len(x['P']),0xc88a3a),0x7a4a20,(np.minimum(tri(x['P'][:,1]*13+np.arctan2(x['P'][:,0]-g[0],x['P'][:,2]-g[2])),tri(x['P'][:,1]*13-np.arctan2(x['P'][:,0]-g[0],x['P'][:,2]-g[2])))<.16)),s.hang('flapA',1.24,.12),soft=False,name='gourd')
    for k in range(4): s.rope([s.rim(-.7-.06*k,1.24,.02),s.rim(-1.1,1.05-.05*k,.06+.012*k),s.rim(-1.55,.86-.04*k,.07+.012*k),s.rim(-2.0,1.02-.03*k,.06),s.rim(-2.2-.05*k,1.24,.02)],.0125,0xc8a868,w=s.hang('flapB',1.24,.25),n=26)
    rs=np.random.RandomState(4);it=[];pa=[V(.12,1.83,.06),V(.25,1.80,.075),V(.27,1.62,.15),V(.21,1.42,.20),V(.20,1.24,.19),V(.23,1.05,.16),V(.25,.84,.13)];cc=curve(pa,26);s.rope(pa,.0085,0x5a7a2a,w=s.torso,twist=False,n=26)
    for i,p in enumerate(cc):
        for k in range(2): d=V(rs.normal(0,.6)+.35,rs.normal(-.25,.5),rs.normal(.55,.4));d/=np.linalg.norm(d);it.append((p,p+d*(.10+.05*rs.rand()),.034,.007,(rs.normal(0,.4),.4,1)))
    s.leaves(it,[0x5a9a2a,0x76b83a,0x4a8424],lambda P:s.torso(P)*(P[:,1]>1.2)[:,None]+s.W(P,hips=1.)*(P[:,1]<=1.2)[:,None])
    R0=0xb8242c;s.m.add(Prims().cone((-.10,1.80,.0),(.10,1.80,.0),.070,.070,k=0).ell((0,1.765,-.055),(.155,.062,.105),k=.05).ell((0,1.71,-.12),(.08,.055,.045),k=.05).ell((0,1.76,.09),(.12,.05,.05),k=.04),lambda x:mix(cloth(R0)(x),0x7a1420,(np.abs(np.sin(x['P'][:,1]*62+5*x['P'][:,0]+2*np.sin(x['P'][:,0]*14)))<.12)),s.torso,fine=True,name='scarf')
    s.leaves([(V(-.09,1.79,.10),V(-.24,1.50,.24),.055,.010,(0,.2,1)),(V(-.06,1.78,.11),V(-.10,1.40,.27),.050,.010,(0,.2,1))],[R0],lambda P:s.W(P,chest=1-ss(1.74,1.62,P[:,1]),hair0=0,cape0=ss(1.74,1.62,P[:,1])),rib=False)
    s.armband('AB',.66,.70,0x3a2820,.010).armband('AB',.715,.735,0xc8a868,.010)
    h=s.hs;c=s.hc;s.curls(150,.024,.010,0x17110f,ymin=-.45,front=.40,seed=4,ymax=.12).scalp(0x17110f,back=-.08)
    o=c+V(0,.095,.030)*h;R=rot(-.20,0,.10)
    def hat(P): q=(P-o)@R;r=np.hypot(q[:,0],q[:,2]);a=np.arctan2(q[:,2],q[:,0]);y=q[:,1]+.45*np.maximum(0,r-.10)**1.25-.012*np.sin(a*3+1);br=np.maximum(np.abs(y)-.0075,r-.315-.012*np.sin(a*23)-.010*np.sin(a*41+1));cr=np.maximum(np.sqrt((r/.128)**2+(np.maximum(q[:,1],0)/.125)**2)*.12-.12,-q[:,1]-.004);return np.minimum(br*.8,cr)
    def hp(x): q=(x['P']-o)@R;r=np.hypot(q[:,0],q[:,2]);a=np.arctan2(q[:,2],q[:,0]);w=np.where(q[:,1]>.02,q[:,1]*40,r*44);b=fill(len(r),0xd0a45a);b=mix(b,0xa8783a,((w%1)<.22));b=mix(b,0xe4c07a,(((a*14+np.floor(w)*.5)%1)<.25)*.7);return mix(b,0x5a3a20,((q[:,1]>.004)&(q[:,1]<.030)&(r<.135)))
    s.m.add(hat,hp,s.rigid('head'),o-V(.36,.20,.36),o+V(.36,.18,.36),fine=True,soft=False,name='hat');s.hoops(r=.015,q=(1,));return s
def aaliyah():
    s=Wear(0x8a522e,fem=True,brow=.7,iris=0xa8741e,lip=0x9a4a3a,mouth='flat',marks=[('dots',0xffe08a)],shadow=0xc89030);W=0xf0ebe2;Y=0xe0a832
    s.sandal=0xe8e0d0;s.tight(0x242026,.52).greave(W,.14,.62,Y,off=.022);gd=lambda x:mix(fill(len(x['P']),W),Y,((tri(x['P'][:,1]*9+np.abs(x['P'][:,0])*3)<.13)))
    s.crop(W,Y,1.475,1.665,off=.020,paint=lambda x:crest(cloth(W)(x),x,'sun',Y,(0,1.57),.075),plunge=.4,tw=.013,neck=0xd8a030)
    def tat(c,o): P=c['P'];k=(P[:,1]>1.27)&(P[:,1]<1.44)&(P[:,2]<-.03)&(np.abs(np.abs(P[:,0])-.045-.10*np.abs(P[:,1]-1.35))<.0045);return mix(o,0xf0c050,k)
    s.tattoo=tat;s.belt(0x3a2f34,off=.034,pouches=[(.75,1.13,.046,.058,.030,0x4a3a34)]);s.obi(Y,1.268,.014,off=.034,paint=flat(Y),line=False)
    tr=(W,.060,Y);s.skirt(1.255,lambda a:.50+.10*np.cos(a+.4),lambda u,v,x:crest(cloth(W)(x),x,'sun',Y,(0,.90),.15),flare=.17,a0=.62,a1=5.40,hem=(0xf4e4b8,.060,Y),out=.006,folds=.034,n=9,share=.70)
    s.skirt(1.262,lambda a:.92+.18*np.cos(a-1.4),lambda u,v,x:cloth(0xe4ddd2)(x),flare=.075,a0=.35,a1=4.9,hem=(Y,.014),out=.020,folds=.026,n=8)
    s.panel(.02,.125,1.225,.70,flag('antigua'),out=.012,flare=.06,point=.12);s.panel(.70,.055,1.23,.55,lambda u,v,x:trimmed(zig(W,Y,2,4),Y,.16)(u,v,x),out=.034,flare=.12,point=.06);s.panel(-.72,.055,1.23,.55,lambda u,v,x:trimmed(zig(W,Y,2,4),Y,.16)(u,v,x),out=.034,flare=.12,point=.06)
    s.pad('A',(.098,.080,.100),lambda x:fill(len(x['P']),W),off=(.004,.028,0),cut=-.12,edge=Y,tilt=.30,thick=.012,layers=2,lay=.045);s.armband('A',.22,.27,0x2a2428,.009,edge=Y).armband('AB',.50,.74,W,.016,edge=Y,flare=.016,paint=lambda x,t:mix(fill(len(t),W),Y,(np.abs(t-.62)<.012)),soft=False).armband('B',.20,.225,Y,.007)
    s.beads([V(-.10,1.785,-.03),V(-.05,1.715,-.115),V(0,1.695,-.128),V(.05,1.715,-.115),V(.10,1.785,-.03)],.0125,[0xf6f0e4,Y],n=16)
    h=s.hs;c=s.hc;s.scalp(0x241816,rows=26,back=-.09);t=c+V(0,.135,.105)*h;s.m.add(Prims().cone(t-V(0,.012,.014),t+V(0,.020,.022),.050,.052,k=0),lambda x:mix(fill(len(x['P']),Y),mul(Y,.55),(tri((x['P'][:,1]+x['P'][:,2])*50)<.25)),s.rigid('head'),fine=True);rs=np.random.RandomState(5)
    for i in range(13): a=i*2.4;r=.030*math.sqrt(i/13+.1);p=t+V(math.cos(a)*r,.03+math.sin(a)*r,.02);sx=(i-6)/6;l=.95+.30*rs.rand();s.braid([p,p+V(sx*.03,.045,.075),V(sx*.075,1.95,.27),V(sx*.115,1.70,.29),V(sx*.13,1.42,.27),V(sx*.12,l,.23)],.0205,0x2a1c18,0xe8b040,[.35+.3*rs.rand(),.82,.93])
    s.hoops(0xe8b040,.032,.0058);return s
CAST=dict(nyla=nyla,malik=malik,solene=solene,rafael=rafael,aaliyah=aaliyah)
