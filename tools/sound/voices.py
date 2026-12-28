"""python3 voices.py <kokoro.onnx> <voices.bin> <out folder> [id ...]   the fighters' voices
Speech from Kokoro (open model, Apache 2.0) read from Creole phonemes, then turned into shouts with the WORLD vocoder (pyworld, MIT):
higher and wider pitch, brighter effort, a held last syllable, a little saturation. Nobody's voice is imitated: every fighter mixes two stock voices."""
import sys,os,re,json,numpy as np,pyworld as pw,scipy.signal as sg
SR=24000
# ---- Creole spelling to sounds
WORDS={'cœur':'kœʁ','des':'dez','îles':'il','soucouyant':'sukujɑ̃','volcan':'vɔlkɑ̃','lannuit':'lɑ̃nɥit','chien':'ʃjɛ̃','kannaval':'kanaval','bondié':'bɔ̃dje','moman':'mɔmɑ̃','hein':'ɛ̃','k.o.':'kao'}
RULES=[('ann(?=[aeiouéèò])','ɑ̃n'),('ann','an'),('enn','ɛn'),('onn(?=[aeiouéèò])','ɔn'),('onn','ɔn'),('ou','u'),('ch','ʃ'),('an(?![aeiouéèòy])','ɑ̃'),('en(?![aeiouéèò])','ɛ̃'),('on(?![aeiouéèò])','ɔ̃'),('é','e'),('è','ɛ'),('ò','ɔ'),('oy','ɔj'),('j','ʒ'),('y','j'),('r','ʁ'),('g','ɡ'),('ui','ɥi'),('h',''),("'",'')]
def ipa(t):
    out=[]
    for w in re.findall(r"[\w'’.]+|[!?,…]",t.lower().replace('’',"'").replace('-',' ')):
        if re.match(r'[!?,…]',w):
            if out: out[-1]+=w
            continue
        if w in WORDS: s=WORDS[w]
        else:
            s='';i=0
            while i<len(w):
                for a,b in RULES:
                    m=re.compile(a).match(w,i)
                    if m: s+=b;i=m.end();break
                else: s+=w[i];i+=1
        v=[m.start() for m in re.finditer('[aeiouɛɔœɑ]',s)]
        if v: s=s[:v[-1]]+'ˈ'+s[v[-1]:]
        out.append(s)
    return ' '.join(out)
# ---- who sounds like what: two stock voices and their mix, tempo, pitch, size of the throat (<1 larger), roughness, and how the fighter cries out
W=dict(
 toussaint=(('am_onyx','bm_george',.55),1.02,1.18,.95,.5,'ho','a','rɑ',"Pou zansèt la!","Péyi la doubout!"),
 leo=(('am_puck','am_onyx',.6),1.04,1.38,1.04,.25,'ja','ha','ɛ',"Zéklè pa ka atann!","Twò vit pou vou!"),
 anselm=(('bm_lewis','am_onyx',.6),.95,1.08,.93,.55,'ha','ʃa','a',"Mò la ka kouté.","Dòmi byen."),
 yana=(('af_kore','jf_alpha',.6),1.05,1.22,1.02,.1,'ja','ha','ɛ',"Lanmè la épi mwen!","Dlo la kalmé."),
 kairo=(('am_michael','am_onyx',.65),1.0,1.30,1.0,.35,'ʃa','ha','ja',"Van la ka lévé!","An ja lwen!"),
 zaria=(('af_bella','af_nova',.6),1.12,1.26,1.0,.2,'ha','je','a',"Annou dansé!","Kannaval pa fini!"),
 makoa=(('am_fenrir','am_santa',.7),1.0,1.24,.90,.7,'ho','wa','rɑ',"Volkan la lévé!","I cho, hein!"),
 amara=(('af_nicole','af_sarah',.35),1.1,1.18,.99,.3,'ʃa','ha','ja',"An ka vwè ou!","Twa grif, sé tout."),
 diego=(('em_alex','pm_alex',.6),1.18,1.40,1.06,.25,'ja','jip','a',"Vini, vini!","Ti bèt, gran so!"),
 jabari=(('am_adam','bm_daniel',.5),1.0,1.15,.93,.45,'ho','ha','a',"Pa ka pasé!","Résif pa ka kasé."),
 darius=(('zm_yunjian','am_onyx',.4),.96,1.12,.89,.75,'ho','rɑ','a',"Fè pa ka pléyé!","Enklim la gagné."),
 kalina=(('bf_emma','af_alloy',.6),1.04,1.18,1.0,.15,'ha','ja','a',"Klè kon kristal!","Pa touché!"),
 baptiste=(('bm_fable','bm_george',.55),.96,1.10,.95,.35,'ha','ho','a',"Bal la ouvè!","Bonswa, misyé."),
 taneisha=(('af_aoede','bf_isabella',.6),1.03,1.16,.97,.3,'ha','ho','ja',"Dèyè mwen!","Vag la pasé."),
 nyla=(('jf_tebukuro','af_river',.5),1.04,1.22,1.03,.1,'ha','ja','ɛ',"Kouté lanmè la!","Chan la fini."),
 malik=(('am_liam','am_onyx',.6),1.0,1.24,.99,.2,'ha','ja','a',"An pa ka manké!","An mitan!"),
 solene=(('bf_lily','bf_alice',.6),1.05,1.20,1.03,.08,'ha','ja','ɛ',"Gadé byen!","Ki yonn ki mwen?"),
 rafael=(('pm_santa','em_santa',.5),1.06,1.20,.96,.4,'ha','ja','a',"Razyé la sé tan mwen!","Koupé nèt!"),
 aaliyah=(('af_heart','af_jessica',.5),1.10,1.26,1.02,.15,'ha','ja','ɛ',"Solèy la lévé!","Midi sonné!"),
 imani=(('if_sara','af_aoede',.45),1.02,1.18,.98,.2,'ha','ho','a',"Tè la ka ba mwen fòs!","Jaden la ké pousé."),
 celeste=(('ff_siwis','bf_emma',.7),1.02,1.18,1.0,.06,'ha','ja','ɛ',"Dlo béni, pwotéjé nou!","Lapé."),
 kwame=(('hm_psi','am_michael',.4),1.12,1.26,.95,.3,'ho','he','a',"Mizik!","Ankò yon fwa!"),
 anya=(('jf_nezumi','ff_siwis',.45),1.16,1.30,1.08,.06,'ja','ha','ɛ',"Lèjè, lèjè!","Kon papiyon!"),
 lucien=(('bm_daniel','am_eric',.55),.98,1.14,.98,.15,'ha','ʃa','a',"Lalin la ka gadé nou!","Bonn nui."))
def shout(x,pitch,throat,rough,hold=1.6,wide=1.35,bright=7.,fall=.92,vib=0.):
    x=x.astype(np.float64);f0,t=pw.harvest(x,SR,f0_floor=65,f0_ceil=520);f0=pw.stonemask(x,f0,t,SR);sp=pw.cheaptrick(x,f0,t,SR);ap=pw.d4c(x,f0,t,SR);n=len(f0);v=f0>0
    if v.sum()<6: return x
    mean=np.exp(np.log(f0[v]).mean());e=np.sqrt(sp.sum(1));e/=e.max()
    # the last voiced stretch is held
    idx=np.where(v&(e>.18))[0];end=idx[-1];a=end
    while a>0 and v[a-1] and end-a<44: a-=1
    mid0=a+int((end-a)*.35);mid1=a+int((end-a)*.80);src=np.concatenate([np.arange(0,mid0),np.linspace(mid0,mid1,max(2,int((mid1-mid0)*hold))),np.arange(mid1,n)]);tail=np.clip((src-mid0)/max(1,end-mid0),0,1)
    lo=np.floor(src).astype(int);hi=np.minimum(lo+1,n-1);w=(src-lo)[:,None];S=np.exp(np.log(sp[lo]+1e-12)*(1-w)+np.log(sp[hi]+1e-12)*w);Ap=ap[lo]*(1-w)+ap[hi]*w;F=f0[lo].copy();m=len(src);k=np.arange(m)
    F=np.where(F>0,mean*pitch*(np.maximum(F,1)/mean)**wide,0);arc=1+.10*np.sin(np.pi*np.clip(k/m,0,1));F*=arc*(1+(fall-1)*tail**2);F*=1+vib*np.sin(k*5e-3*2*np.pi*5.6)*tail;F=np.where(F>0,np.clip(F,70,760),0)
    # effort: weight moves from the chest to the mouth, vowels open a little
    fr=np.linspace(0,SR/2,sp.shape[1]);g=bright*(np.clip((np.log2(np.maximum(fr,60)/500)),-2.2,2.6)/2.6);g-=5*np.clip((fr-7000)/5000,0,1);S*=10**(g/10)[None]
    warp=np.clip(fr/throat*(1-.035*np.exp(-((fr-650)/420)**2)),0,SR/2);S=np.stack([np.interp(warp,fr,q) for q in S]);Ap=np.clip(Ap*.96,1e-4,1)
    y=pw.synthesize(F,S.copy(order='C'),Ap.copy(order='C'),SR,5.)
    if rough: # a rasp: the folds skip, every second beat weaker
        ph=np.cumsum(np.interp(np.arange(len(y))/SR,k*5e-3,np.where(F>0,F,0)))/SR;y*=1-rough*.42*(.5+.5*np.sin(np.pi*ph))
    return y
def finish(y,rough,peak=.9,keep=None):
    b,a=sg.butter(2,105/(SR/2),'high');y=sg.lfilter(b,a,y);w=int(.012*SR);en=np.sqrt(np.convolve(y*y,np.ones(w)/w,'same'))+1e-6;top=np.percentile(en,95);y=y*np.minimum((top/en)**.38,3.2);y/=np.abs(y).max()+1e-9;d=1.6+1.4*rough;y=np.tanh(y*d)/np.tanh(d)
    en=np.convolve(np.abs(y),np.ones(240)/240,'same');q=np.where(en>.022)[0];y=y[max(0,q[0]-120):q[-1]+900];n=min(700,len(y)//4);y[-n:]*=np.linspace(1,0,n)**1.5;y[:60]*=np.linspace(0,1,60);return (y/np.abs(y).max()*peak).astype(np.float32)
def cast(K,id,names,out):
    (v1,v2,k),speed,pitch,throat,rough,c1,c2,c3,intro,won=W[id];speed=.92*min(speed,1.08);R=(lambda p:p) if 'ff_siwis' in (v1,v2) else (lambda p:p.replace('ʁ','ɾ')) # a tapped r is what the other stock voices say clearly
    style=K.get_voice_style(v1)*k+K.get_voice_style(v2)*(1-k);
    def say(p,sp=1.): return K.create(R(p),voice=style,speed=float(np.clip(speed*sp,.5,2)),is_phonemes=True)[0]
    import soundfile as sf;os.makedirs(out,exist_ok=True)
    def put(n,y): sf.write(f'{out}/{id}_{n}.wav',y,SR)
    for i,n in enumerate(names[:4]): put(f't{i}',finish(shout(say(ipa(n)+'!',1.05),pitch,throat,rough,1.7),rough))
    put('s',finish(shout(say(ipa(names[4])+'!'),pitch*.96,throat,rough,1.9,vib=.012),rough))
    put('u',finish(shout(say(ipa(names[5])+'!',.92),pitch*1.10,throat,rough*1.1,2.7,1.45,8.5,.94,.022),rough*1.15))
    put('i',finish(shout(say(ipa(intro)),1+(pitch-1)*.55,throat,rough*.6,1.2,1.25,4.5),rough*.6));put('v',finish(shout(say(ipa(won)),1+(pitch-1)*.35,throat,rough*.5,1.25,1.2,3.5),rough*.5))
    # cries: a stock syllable, driven harder and cut short
    for n,s,pi,ho,cut in (('a0',c1+'!',1.12,.8,.24),('a1',c2+'!',1.2,.8,.22),('a2',c1+'p!',1.05,.7,.2),('h0',c3+'ː!',1.22,2.0,.5),('d0','ˈaj!',1.18,.9,.34),('d1','wˈo!',1.08,.8,.3),('k0','wˈaaːː!',1.28,3.2,1.15)):
        p=s if 'ˈ' in s else re.sub('([aeioɛɑ])',r'ˈ\1',s,count=1);y=shout(say(p,1.05),pitch*pi,throat,min(1,rough*1.3+.12),ho,1.3,9.,.80 if n[0] in 'dk' else .9);y=finish(y,min(1,rough+.2));m=int(cut*SR)
        if len(y)>m: y=y[:m].copy();f=int(min(.12,cut*.45)*SR);y[-f:]*=np.linspace(1,0,f)**1.6
        put(n,y)
def crier(K,out): # the voice of the ring, and a crowd made of every stock voice
    import soundfile as sf;st=K.get_voice_style('am_onyx')*.55+K.get_voice_style('am_fenrir')*.45;say=lambda p,v,sp: K.create(p.replace('ʁ','ɾ'),voice=v,speed=sp,is_phonemes=True)[0]
    for n,t,sp in (('go','annou goumé!',.88),('ko','kao!',.8),('win','viktwa!',.85),('lose','défayit!',.85),('title','karukera!',.8)):
        y=finish(shout(say(ipa(t),st,sp),1.16,.92,.45,2.2,1.4,7.,.95,.015),.5);sf.write(f'{out}/ring_{n}.wav',y,SR)
    rs=np.random.RandomState(3);o=np.zeros(int(2.2*SR))
    for j,v in enumerate(K.get_voices()):
        if j%2: continue
        y=finish(shout(say('wuːlˈoː!',K.get_voice_style(v),rs.uniform(.85,1.05)),rs.uniform(1.15,1.5),1.,.3,rs.uniform(1.6,2.6)),.3);i=int(rs.uniform(0,.16)*SR);m=min(len(y),len(o)-i);o[i:i+m]+=y[:m]*rs.uniform(.3,1)
    n=int(.8*SR);ir=rs.randn(n)*np.exp(-np.arange(n)/SR/.18);ir/=np.sqrt((ir**2).sum());o=o+.5*np.convolve(o,ir)[:len(o)];sf.write(f'{out}/ring_crowd.wav',np.tanh(o/np.abs(o).max()*1.6)*.9,SR)
if __name__=='__main__':
    from kokoro_onnx import Kokoro;import subprocess
    K=Kokoro(sys.argv[1],sys.argv[2]);out=sys.argv[3];T=json.load(open(os.path.join(out,'names.json')));ids=sys.argv[4:] or [*T,'ring']
    for i in ids:
        if i=='ring': crier(K,out);print('ring',flush=True);continue
        cast(K,i,T[i],out);print(i,[ipa(n) for n in T[i]],flush=True)
