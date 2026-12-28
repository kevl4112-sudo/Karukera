"""python3 music.py <out folder> [name]   the music: ka drums, ti-bwa, pan, flute, bass, brass and a guitar, written here and played by FluidSynth with the FluidR3 GM bank (MIT)."""
import sys,os
from kit import *
KEY=dict(CHACHA=70,TIBWA=76,TIBWA2=77,KA_O=64,KA_T=63,KA_M=62,KICK=36,SNARE=38,HAT=42,HATO=46,CRASH=49,TOM=(41,43,45,47),SPLASH=55,RIDE=51,CLAP=39)
class Song:
    def __init__(s,bpm,bars,per=4): s.bpm=bpm;s.bars=bars;s.per=per;s.ev=[];s.ch={};s.r=np.random.RandomState(5)
    def ins(s,name,prog,vol=100,pan=64,rev=40): c=[x for x in range(16) if x!=9][len(s.ch)];s.ch[name]=c;s.ev+=[(0,c,'prog',prog,0),(0,c,'cc',7,vol),(0,c,'cc',10,pan),(0,c,'cc',91,rev)]
    def n(s,name,b,note,d,v=96,hum=6):
        c=9 if name=='drum' else s.ch[name];v=int(np.clip(v+s.r.randint(-hum,hum+1),1,127));t=max(0,b+s.r.randn()*.006);s.ev+=[(t,c,'on',note,v),(t+d*.96,c,'off',note,0)]
    def out(s,tail=0.): # the tail of the last bar rings on into the first: a seamless loop
        L=s.bars*s.per*60/s.bpm;x=render(s.ev,s.bpm,L+3,True,.42);n=int(round(L*SR));o=x[:n].copy();o[:len(x)-n]+=x[n:];return o
def wide(x,want=.17):
    x=np.stack([shelf(shelf(hp(c,38),110,-3,False),2500,3) for c in x.T],1);e=np.sqrt((x**2).mean())
    for _ in range(3): x=np.tanh(x*want/e*1.05);e=np.sqrt((x**2).mean())
    return x/np.abs(x).max()*.93
def ka(s,b,style,k=1.):
    """one bar of ka: boula keeps time, the makè answers; ti-bwa taps the cinquillo"""
    g=lambda t,n,v: s.n('drum',b+t,KEY[n],.2,v*k)
    if style=='toumblak': 
        for t,n,v in ((0,'KA_O',112),(.75,'KA_T',84),(1.5,'KA_T',92),(2,'KA_O',104),(2.75,'KA_T',84),(3,'KA_M',80),(3.5,'KA_T',98)): g(t,n,v)
    if style=='graj':
        for t,n,v in ((0,'KA_O',100),(1,'KA_M',70),(1.5,'KA_T',86),(2.5,'KA_T',80),(3,'KA_O',88),(3.5,'KA_M',70)): g(t,n,v)
    if style=='mendé':
        for t,n,v in ((0,'KA_O',114),(.5,'KA_M',72),(1,'KA_T',92),(1.5,'KA_O',100),(2.25,'KA_T',86),(2.5,'KA_O',104),(3,'KA_T',96),(3.5,'KA_T',90),(3.75,'KA_M',76)): g(t,n,v)
    for t in (0,1,1.5,2.5,3): g(t,'TIBWA',74)
    for j in range(8): g(j*.5,'CHACHA',62 if j%2 else 44)
def fight(heat):
    """148 bpm, D minor with the flat second of a storm coming: 16 bars. heat=False: drums, bass, strings. heat=True: the layer that joins when a life hangs by a thread"""
    s=Song(148,16);n=s.n;P=[50,50,46,48,50,50,53,51]*2 # one root a bar
    if not heat:
        s.ins('bass',38,104,64,10);s.ins('low',48,84,58,50);s.ins('stac',45,96,84,45);s.ins('pan',114,92,40,45);s.ins('flute',75,100,70,70);s.ins('taiko',116,112,64,45);s.ins('horn',60,86,76,55)
        for b in range(16):
            t=b*4;r=P[b];ka(s,t,'mendé' if b%8>=4 else 'toumblak')
            for q,v in ((0,120),(1.5,104),(2.5,112)): n('taiko',t+q,38 if q==0 else 45,.5,v)
            n('drum',t,36,.2,118);n('drum',t+1.5,36,.2,100);n('drum',t+2.5,36,.2,108);n('drum',t+1,38,.2,92);n('drum',t+3,38,.2,100)
            for j in range(8): n('drum',t+j*.5,42,.1,70 if j%2 else 52)
            if b%8==7: [n('drum',t+2+j*.25,(47,47,45,45,43,43,41,41)[j],.2,92+j*4) for j in range(8)]
            if b%8==0: n('drum',t,49,1,104)
            for j,q in enumerate((0,.75,1.5,2,2.75,3.5)): n('bass',t+q,r-12+(12 if j in (2,5) else 0),.4,112 if j==0 else 96)
            m=(0,3,7) if r in (50,) else (0,4,7) # the chord
            for j in range(8): n('stac',t+j*.5,r+12+(m[0],m[2],m[1]+12,m[2],m[0]+12,m[2],m[1],m[2])[j],.25,84 if j%4 else 100)
            for k in m: n('low',t,r+k,3.9,74)
        # the pan asks, the flute answers
        A=[(0,74,.5),(.5,77,.5),(1,81,.75),(1.75,79,.25),(2,77,.5),(2.5,76,.5),(3,74,1),(4.5,74,.5),(5,77,.5),(5.5,79,.5),(6,81,1.5)];B=[(0,82,.75),(.75,81,.25),(1,77,1),(2,74,.5),(2.5,77,.5),(3,79,1),(4,79,.75),(4.75,77,.25),(5,76,1),(6,72,.5),(6.5,76,.5),(7,79,1)]
        C=[(0,81,1.5),(1.5,79,.5),(2,77,.5),(2.5,79,.5),(3,74,1),(4,74,.5),(4.5,72,.5),(5,74,2.5)];D=[(0,77,.5),(.5,81,.5),(1,84,1),(2,82,.5),(2.5,81,.5),(3,77,1),(4,79,.5),(4.5,82,.5),(5,87,.75),(5.75,86,.25),(6,82,.5),(6.5,81,.5),(7,79,1)]
        for base,L,w in ((0,A,'pan'),(8,B,'pan'),(16,C,'flute'),(24,D,'flute'),(32,A,'pan'),(40,B,'pan'),(48,C,'flute'),(56,D,'flute')):
            for t,k,d in L:
                n(w,base+t,k,d,104)
                if base>=32: n('horn',base+t,k-12,d,86)
    else:
        s.ins('gtr',30,82,46,25);s.ins('gtr2',29,74,86,25);s.ins('brass',61,96,64,45);s.ins('choir',52,92,64,70);s.ins('lead',81,60,64,50);s.ins('tai',116,110,64,40)
        for b in range(16):
            t=b*4;r=P[b]-12
            for j in range(8):
                if j in (3,6) and b%2: continue
                for k in (0,7,12): n('gtr' if j%2==0 else 'gtr2',t+j*.5,r+k,.22 if j%4 else .45,108 if j%4==0 else 88)
            for q,d in ((0,.4),(1.5,.4),(3,.8)): [n('brass',t+q,P[b]+k+12,d,104) for k in ((0,3,7) if P[b]==50 else (0,4,7))]
            for k in (12,19,24): n('choir',t,P[b]+k,3.9,86)
            for j in range(16): n('drum',t+j*.25,42,.08,48+30*(j%4==0))
            n('drum',t,49 if b%4==0 else 51,1,100);[n('tai',t+q,50,.4,112) for q in (0,.5,1.5,2,2.5,3.25,3.5)]
            if b%4==3: [n('drum',t+3+j*.25,38,.1,80+j*10) for j in range(4)]
        for base in (0,32):
            for t,k,d in ((0,86,2),(2,84,1),(3,81,1),(4,82,3),(7,81,1),(8,77,2),(10,79,1),(11,81,1),(12,79,4),(16,86,2),(18,89,1),(19,86,1),(20,84,3),(23,82,1),(24,81,2),(26,84,2),(28,87,2),(30,86,2)): n('lead',base+t,k,d,88)
    return s.out()
def menu():
    """92 bpm, G major leaning to E minor: pan, flute and nylon guitar over a slow graj"""
    s=Song(92,12);n=s.n;s.ins('bass',32,98,64,20);s.ins('gt',24,88,44,45);s.ins('pan',114,96,80,60);s.ins('fl',73,92,60,80);s.ins('str',48,70,64,70);s.ins('mar',12,84,90,50);s.ins('bell',11,60,30,70)
    P=[(43,(0,4,7,11)),(40,(0,3,7,10)),(48,(0,4,7,11)),(50,(0,5,7,10))]*2+[(45,(0,3,7,10)),(50,(0,4,7,10)),(40,(0,3,7,10)),(50,(0,5,7,12))]
    for b,(r,c) in enumerate(P):
        t=b*4;ka(s,t,'graj',.72);[n('bass',t+q,r-12+(7 if q==2.5 else 0),.9,94) for q in (0,1.5,2.5)]
        for j,q in enumerate((0,.5,1,1.5,2,2.5,3,3.5)): n('gt',t+q,r+12+c[(0,2,1,3,2,1,3,2)[j]],.6,78)
        for k in c: n('str',t,r+12+k,3.9,58)
        for q in (1,1.5,2.5,3): n('mar',t+q,r+24+c[int(q*2)%4],.3,70)
        if b%4==0: n('bell',t,r+36+c[2],2,70)
    M=[(0,74,1.5),(1.5,71,.5),(2,74,1),(3,76,1),(4,79,2),(6.5,78,.5),(7,76,1),(8,76,1.5),(9.5,74,.5),(10,71,1),(11,72,1),(12,74,3)];N=[(16,79,1),(17,81,.5),(17.5,83,1.5),(19,81,1),(20,79,1.5),(21.5,76,.5),(22,74,2),(24,72,1),(25,74,.5),(25.5,76,1.5),(27,79,1),(28,78,2),(30,74,1.5)];O=[(32,72,1),(33,76,1),(34,79,2),(36,78,1.5),(37.5,76,.5),(38,74,2),(40,71,1),(41,74,1),(42,79,1.5),(43.5,78,.5),(44,74,3)]
    for t,k,d in M: n('pan',t,k,d,98)
    for t,k,d in N: n('fl',t,k,d,92)
    for t,k,d in O: n('pan',t,k,d,96);n('fl',t,k+(0 if t<40 else 12),d,70)
    return s.out()
S={'fight':lambda:wide(fight(False)),'heat':lambda:wide(fight(True),.14),'menu':lambda:wide(menu(),.13)}
if __name__=='__main__':
    import soundfile as sf;os.makedirs(sys.argv[1],exist_ok=True)
    for k in (sys.argv[2:] or S): x=S[k]();sf.write(f'{sys.argv[1]}/{k}.wav',x.astype('float32'),SR);print(k,round(len(x)/SR,2),'s rms',round(float(np.sqrt((x**2).mean())),3),flush=True)
