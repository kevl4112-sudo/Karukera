/* KARUKERA anime finish: depth-based ink outlines, soft glow bloom, vivid grade and impact flash.
   Falls back to a plain render when render targets or depth textures are unavailable.
   {painted:true,cel:true} also lays the world down in flat steps of paint, blue-violet in the shade and warm in the sun.
   With {painted:true} the world is finished like a background painting (contact shadow, soft and hazy distance, thin coloured lines)
   and the fighters keep the full strength of their drawing, so figures stand out from what is behind them. */
(function(global){
'use strict';
const T=global.THREE;
global.KarukeraPost=function(renderer,scene,camera,options={}){
 const painted=!!options.painted;
 const api={enabled:false,supported:false,flash:0,boost:0,radial:0,speed:0,impact:0,cx:.5,cy:.5,render(){renderer.render(scene,camera);},setSize(){},setEnabled(){},update(){}};
 if(!T||!renderer||typeof renderer.setRenderTarget!=='function'||!T.DepthTexture||!T.WebGLRenderTarget)return api;
 let targets;
 try{
  const gl2=!!(renderer.capabilities&&renderer.capabilities.isWebGL2);
  const hdr=gl2?T.HalfFloatType:T.UnsignedByteType;
  const depth=new T.DepthTexture(1,1);depth.type=T.UnsignedIntType;
  const sceneRT=new T.WebGLRenderTarget(1,1,{type:hdr,depthTexture:depth,samples:gl2?4:0,minFilter:T.LinearFilter,magFilter:T.LinearFilter});
  const small=()=>new T.WebGLRenderTarget(1,1,{type:hdr,minFilter:T.LinearFilter,magFilter:T.LinearFilter,depthBuffer:false});
  targets={sceneRT,bloomA:small(),bloomB:small(),hdr:gl2};
  if(painted){targets.softA=small();targets.softB=small();targets.ao=new T.WebGLRenderTarget(1,1,{minFilter:T.LinearFilter,magFilter:T.LinearFilter,depthBuffer:false});}
 }catch(e){return api;}
 const quadCamera=new T.OrthographicCamera(-1,1,1,-1,0,1),geometry=new T.BufferGeometry();
 geometry.setAttribute('position',new T.Float32BufferAttribute([-1,-1,0,3,-1,0,-1,3,0],3));geometry.setAttribute('uv',new T.Float32BufferAttribute([0,0,2,0,0,2],2));
 const quad=new T.Mesh(geometry),quadScene=new T.Scene();quad.frustumCulled=false;quadScene.add(quad);
 const vertexShader='varying vec2 vUv;void main(){vUv=uv;gl_Position=vec4(position.xy,0.,1.);}';
 const bright=new T.ShaderMaterial({uniforms:{tColor:{value:null},threshold:{value:targets.hdr?1.45:.9}},vertexShader,depthTest:false,depthWrite:false,
  fragmentShader:'uniform sampler2D tColor;uniform float threshold;varying vec2 vUv;void main(){vec3 c=texture2D(tColor,vUv).rgb;float l=max(c.r,max(c.g,c.b));float k=smoothstep(threshold*.72,threshold*1.25,l);gl_FragColor=vec4(c*k,1.);}'});
 const blur=new T.ShaderMaterial({uniforms:{tColor:{value:null},direction:{value:new T.Vector2()}},vertexShader,depthTest:false,depthWrite:false,
  fragmentShader:'uniform sampler2D tColor;uniform vec2 direction;varying vec2 vUv;void main(){vec3 s=texture2D(tColor,vUv).rgb*.227;s+=(texture2D(tColor,vUv+direction*1.384).rgb+texture2D(tColor,vUv-direction*1.384).rgb)*.316;s+=(texture2D(tColor,vUv+direction*3.23).rgb+texture2D(tColor,vUv-direction*3.23).rgb)*.07;gl_FragColor=vec4(s,1.);}'});
 // ---- the painted finish. Reciprocal depth is linear across any flat face, so a pair of opposite samples that stands before the point between them means a crease or a contact.
 const DEPTH='uniform sampler2D tDepth;uniform float near,far;float w(vec2 uv){float z=texture2D(tDepth,uv).x*2.-1.;float l=2.*near*far/(far+near-z*(far-near));return 1./l;}';
 const contact=painted&&new T.ShaderMaterial({uniforms:{tDepth:{value:null},near:{value:.1},far:{value:260},lens:{value:1.6},aspect:{value:1.7}},vertexShader,depthTest:false,depthWrite:false,
  fragmentShader:DEPTH+'uniform float lens,aspect;varying vec2 vUv;void main(){float c=w(vUv),z=1./c;if(z>85.){gl_FragColor=vec4(0.);return;}float n=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715)))),a=n*6.2831,s=0.;for(int i=0;i<5;i++){float t=(float(i)+.3+n*.7)/5.,R=mix(.10,1.55,t*t),u=min(.20,R*lens*.5/z);vec2 o=vec2(cos(a)/aspect,sin(a))*u;a+=2.4;float p=w(vUv+o),q=w(vUv-o),e=(max(p,q)*z-1.)*z/R;s+=clamp((((p+q)*.5*z-1.)*z/R)*1.8-.12,0.,1.)*(1.-smoothstep(1.1,2.8,e));}gl_FragColor=vec4(s/5.*(1.-smoothstep(55.,85.,z)));}'});
 // the distance, blurred without what stands in front of it: colour is weighed by depth and by how little it belongs to a figure
 const distant=painted&&new T.ShaderMaterial({uniforms:{tColor:{value:null},tDepth:{value:null},near:{value:.1},far:{value:260}},vertexShader,depthTest:false,depthWrite:false,
  fragmentShader:DEPTH+'uniform sampler2D tColor;varying vec2 vUv;void main(){vec4 c=texture2D(tColor,vUv);float k=smoothstep(13.,30.,1./w(vUv))*smoothstep(.4,.9,c.a)+.0005;gl_FragColor=vec4(min(c.rgb,vec3(4.))*k,k);}'});
 const spread=painted&&new T.ShaderMaterial({uniforms:{tColor:{value:null},direction:{value:new T.Vector2()}},vertexShader,depthTest:false,depthWrite:false,
  fragmentShader:'uniform sampler2D tColor;uniform vec2 direction;varying vec2 vUv;void main(){gl_FragColor=texture2D(tColor,vUv)*.227+(texture2D(tColor,vUv+direction*1.384)+texture2D(tColor,vUv-direction*1.384))*.316+(texture2D(tColor,vUv+direction*3.23)+texture2D(tColor,vUv-direction*3.23))*.07;}'});
 // Ink lines come from the second derivative of reciprocal depth: flat planes vanish, silhouettes and ridges stay.
 const composite=new T.ShaderMaterial({uniforms:{tColor:{value:null},tDepth:{value:null},tBloom:{value:null},texel:{value:new T.Vector2()},near:{value:.1},far:{value:260},lineScale:{value:1},sun:{value:new T.Vector3(.5,1.2,0)},rays:{value:0},haze:{value:new T.Vector3(.80,.90,.98)},flash:{value:0},boost:{value:0},radial:{value:0},impact:{value:0},dim:{value:0},dimTint:{value:new T.Vector3(.42,.44,.62)},dimFar:{value:new T.Vector3(.12,.13,.24)},center:{value:new T.Vector2(.5,.5)},bloomStrength:{value:.85},ink:{value:new T.Color(0x14182a)},tContact:{value:null},tSoft:{value:null},contact:{value:0},fine:{value:new T.Vector2()},grade:{value:new T.Vector4(1,1,1,0)},streak:{value:new T.Vector3()},hue:{value:new T.Vector3(1,.8,.4)}},defines:painted?options.cel?{PAINTED:1,CEL:1}:{PAINTED:1}:{},vertexShader,depthTest:false,depthWrite:false,
  fragmentShader:[
  'uniform sampler2D tColor,tDepth,tBloom;uniform vec3 sun,haze;uniform float rays;uniform vec2 texel;uniform float near,far,lineScale,flash,boost,bloomStrength,radial,impact,dim;uniform vec3 dimTint,dimFar;uniform vec2 center;uniform vec3 ink;varying vec2 vUv;',
  'float w(vec2 uv){float z=texture2D(tDepth,uv).x*2.-1.;float l=2.*near*far/(far+near-z*(far-near));return 1./l;}',
  '#ifdef PAINTED\nuniform sampler2D tContact,tSoft;uniform float contact;uniform vec2 fine;uniform vec4 grade;\n#endif',
  '#ifdef CEL\nuniform vec3 streak,hue;float h1(float x){return fract(sin(x*127.1)*43758.5453);}\n#endif',
  'float shoulder(float x){return x<.8?x:.8+.2*(1.-exp(-(x-.8)/.2));}',
  'void main(){',
  ' vec4 src=texture2D(tColor,vUv);vec3 col=src.rgb;vec2 o=texel*lineScale;',
  // speed and impact blur: streaks away from the point of action, the centre stays sharp
  ' if(radial>.002){vec2 q=vUv-center;float a=smoothstep(.12,.62,length(q));vec2 st=q*radial*a*.16;vec3 sum=col;for(int i=1;i<8;i++)sum+=texture2D(tColor,vUv-st*float(i)/2.).rgb;col=sum/8.;}',
  ' float c=w(vUv),l=w(vUv-vec2(o.x,0.)),r=w(vUv+vec2(o.x,0.)),d=w(vUv-vec2(0.,o.y)),u=w(vUv+vec2(0.,o.y));',
  ' float sx=2.*c-l-r,sy=2.*c-d-u;',
  ' float e=(max(sx,0.)+max(sy,0.)+.3*(max(-sx,0.)+max(-sy,0.)))/max(c,1e-5);',
  ' float dist=1./max(c,1e-5);',
  // ink belongs to what is close: it thins and takes the colour of the thing it draws as the world recedes
  ' float back=smoothstep(11.,46.,dist),edge=smoothstep(.035+.04*back,.11+.09*back,e)*mix(1.,.34,back)*(1.-smoothstep(70.,150.,dist));',
  // the new fighters carry their own ink: they write how much of this line they still want (none on a face)
  // and a point that touches their ink leaves the line to them, or the rim would turn into dots
  ' if(edge>.004){float m=min(src.a,min(min(texture2D(tColor,vUv-vec2(o.x,0.)).a,texture2D(tColor,vUv+vec2(o.x,0.)).a),min(texture2D(tColor,vUv-vec2(0.,o.y)).a,texture2D(tColor,vUv+vec2(0.,o.y)).a)));edge*=clamp(m,0.,1.)*smoothstep(.0,.5,m);}',
  ' float open=step(far*.62,dist);if(open>.5)edge=0.;',
  // figures (and whatever burns before them) write a low alpha: the world is everything else
  '#ifdef PAINTED',
  ' float body=1.-smoothstep(.46,.86,src.a),world=1.-body;',
  ' {float k=smoothstep(38.,150.,dist)*world*(1.-open);if(k>.01){vec4 s=texture2D(tSoft,vUv);col=mix(col,s.rgb/max(s.a,1e-4),k*.62*smoothstep(.0008,.004,s.a));}}',
  ' if(contact>.5){vec2 g=fine*2.2;float a=(texture2D(tContact,vUv+fine).r+texture2D(tContact,vUv-fine).r+texture2D(tContact,vUv+vec2(fine.x,-fine.y)).r+texture2D(tContact,vUv+vec2(-fine.x,fine.y)).r+texture2D(tContact,vUv+vec2(g.x,0.)).r+texture2D(tContact,vUv-vec2(g.x,0.)).r+texture2D(tContact,vUv+vec2(0.,g.y)).r+texture2D(tContact,vUv-vec2(0.,g.y)).r)*.125;col*=mix(vec3(1.),vec3(.36,.33,.47),clamp(a*1.5,0.,1.)*(.30+.70*world));}',
  '#endif',
  ' float luma=dot(col,vec3(.2126,.7152,.0722));col=mix(vec3(luma),col,1.03+boost*.25);',
  ' col=mix(col,col*col*(3.-2.*clamp(col,0.,1.)),.22);',
  ' col*=mix(vec3(.90,.97,1.12),vec3(1.05,1.01,.93),smoothstep(.12,.72,luma));',
  '#ifdef PAINTED',
  // the world gives up some colour and contrast with distance; a figure keeps all of its own and a little more light
  ' {float r=smoothstep(14.,110.,dist)*world*(1.-open),g=dot(col,vec3(.2126,.7152,.0722));col=mix(col,vec3(g),world*(1.-open)*.10+r*.12);col=mix(col,col*.76+vec3(.12,.13,.15),r*.34);col*=1.+.09*body;}',
  // a deeper print: the world is exposed lower than the figures, its brightest patches are held back and its loudest colours calmed; grade = world, figures, colour, hold
  ' {float away=world*(1.-smoothstep(.95,1.7,max(src.r,max(src.g,src.b)))*.6);col*=mix(grade.y,grade.x,away);float g=dot(col,vec3(.2126,.7152,.0722)),h=max(col.r,max(col.g,col.b));col=mix(col,col/(1.+max(0.,h-.42)*.85),grade.w*away);float s=(h-min(col.r,min(col.g,col.b)))/max(h,.001);col=mix(vec3(g),col,mix(1.,mix(1.,grade.z,smoothstep(.25,.95,s)),away));col*=mix(vec3(1.),mix(vec3(.94,.98,1.06),vec3(1.05,1.,.92),smoothstep(.03,.4,g)),grade.w*away);}',
  '#ifdef CEL',
  // the background plate of an animation: few tones with an edge between them, clear colour, no brown in the shade
  ' if(world>.01&&open<.5){float g=max(dot(col,vec3(.2126,.7152,.0722)),.0015),p=sqrt(g)*8.,s=(floor(p)+smoothstep(.30,.70,fract(p)))/8.;vec3 c=col*mix(1.,s*s/g,.62)*mix(vec3(.84,.90,1.26),vec3(1.10,1.05,.94),smoothstep(.015,.22,g));c=max(mix(vec3(dot(c,vec3(.2126,.7152,.0722))),c,1.24),0.)+vec3(.004,.006,.018);float q=max(c.r,.001),e=smoothstep(.18,.62,(c.r-c.b)/q)*smoothstep(.34,.48,c.g/q)*step(c.g,c.r);c=mix(c,dot(c,vec3(.2126,.7152,.0722))*vec3(1.30,1.02,.74),e*.62);col=mix(col,c,world);}',
  // the background of a cut-in: the place is gone, only drawn lines of speed in the colour of the technique are left; streak = strength, 0 bands to 1 rays, frame
  ' if(streak.x>.003){vec2 q=vUv-vec2(.5,.52);q.x*=texel.y/texel.x;float n=streak.z,ray=step(.5,streak.y),a=ray>.5?atan(q.y,q.x)*9.:(q.y+q.x*.05)*22.,t=ray>.5?length(q):vUv.x+n*.37,lane=floor(a*3.),f=fract(a*3.),r1=h1(lane+n*1.7),r2=h1(floor(a)+n*3.1+9.);vec3 c=mix(hue*.36+vec3(.02,.01,.05),hue*1.7,smoothstep(.35,.9,.55*h1(floor(a*.7)+n)+.45*r2)*(ray>.5?smoothstep(.10,.75,t):1.));float line=step(.62,r1)*smoothstep(.0,.16*r1,min(f,1.-f)-.5+.5*r1*(ray>.5?smoothstep(.16+.4*r2,1.,t):.55+.45*sin(t*6.283+r2*6.)));c=mix(c,mix(hue,vec3(1.),.72)*1.15,line);float gone=streak.x*max(smoothstep(.135,.105,w(vUv)),world*(1.-ray))*(1.-smoothstep(.95,1.7,max(src.r,max(src.g,src.b))));col=mix(col,c,gone);}',
  '#endif',
  '#endif',
  // sea air between here and there, warmer towards the sun; shafts where the sky shows through
  '#ifdef PAINTED',
  ' float air=(1.-open)*smoothstep(28.,210.,dist)*.42*(1.-.62*body);',
  '#else',
  ' float air=(1.-open)*smoothstep(24.,far*.55,dist)*.52;',
  '#endif',
  'vec2 sd=(vUv-sun.xy)*vec2(1.6,1.);float glow=sun.z*exp(-dot(sd,sd)*1.7);',
  '#ifdef PAINTED',
  // the air is printed as deep as the world it lies on
  'col=mix(col,mix(haze,vec3(1.,.90,.70),glow*.8)*mix(1.,.74,grade.w),air);',
  '#else',
  'col=mix(col,mix(haze,vec3(1.,.90,.70),glow*.8),air);',
  '#endif',
  ' if(rays>.01&&sun.z>.01){vec2 st=(sun.xy-vUv)/11.;float s=0.;vec2 q=vUv+st*fract(sin(dot(vUv,vec2(12.98,78.23)))*43758.5);for(int i=0;i<10;i++){float z=texture2D(tDepth,q).x;s+=step(.9985,z);q+=st;}col+=vec3(1.,.86,.60)*pow(s*.1,1.6)*glow*rays*.34;}',
  ' col+=vec3(1.,.82,.52)*glow*.07;',
  // the world steps back while something burns: only what shines by itself keeps its strength
  ' if(dim>.004){float away=smoothstep(.16,.05,w(vUv))*smoothstep(.45,.85,dim);col*=mix(vec3(1.),mix(dimTint,dimFar,away),dim*(1.-smoothstep(mix(.95,1.25,away),1.6,max(src.r,max(src.g,src.b)))));}',
  ' col+=texture2D(tBloom,vUv).rgb*(bloomStrength+boost*.6);',
  '#ifdef PAINTED',
  // lines of the world: a darker shade of the thing itself, thinner than the ink of a figure
  ' col=mix(col,mix(col*.30+ink*.10,col*.52,back),clamp(edge,0.,1.)*mix(.86,.62,world));',
  '#else',
  ' col=mix(col,mix(ink,col*.34,back),clamp(edge,0.,1.)*.86);',
  '#endif',
  ' col*=1.04;col=vec3(shoulder(col.r),shoulder(col.g),shoulder(col.b));',
  ' col=mix(col,vec3(1.,.97,.88),clamp(flash,0.,1.));',
  // manga impact frame: two inks for a few hundredths of a second
  ' if(impact>.01){float g=dot(col,vec3(.3,.6,.1));vec3 two=mix(vec3(.05,.05,.10),vec3(1.,.96,.86),smoothstep(.36,.44,g));col=mix(col,two,clamp(impact,0.,1.));}',
  ' vec2 v=vUv-.5;col*=1.-.26*dot(v,v)*(1.+boost);',
  ' gl_FragColor=vec4(col,1.);',
  ' #include <colorspace_fragment>',
  '}'].join('\n')});
 let width=1,height=1,ratio=1;const V=new T.Vector3(),D=new T.Vector3();
 function pass(material,target){quad.material=material;renderer.setRenderTarget(target);renderer.render(quadScene,quadCamera);}
 api.supported=true;api.enabled=true;
 api.setEnabled=on=>{api.enabled=!!on&&api.supported;};
 api.setSize=(w,h,pr=1)=>{width=Math.max(1,Math.floor(w*pr));height=Math.max(1,Math.floor(h*pr));ratio=pr;targets.sceneRT.setSize(width,height);const bw=Math.max(1,width>>2),bh=Math.max(1,height>>2);targets.bloomA.setSize(bw,bh);targets.bloomB.setSize(bw,bh);if(painted){targets.softA.setSize(bw,bh);targets.softB.setSize(bw,bh);const hw=Math.max(1,width>>1),hh=Math.max(1,height>>1);targets.ao.setSize(hw,hh);composite.uniforms.fine.value.set(1/hw,1/hh);}composite.uniforms.texel.value.set(1/width,1/height);composite.uniforms.lineScale.value=Math.max(1,Math.min(2,pr*.95));};
 api.update=dt=>{api.flash=Math.max(0,api.flash-dt*4.5);api.radial=Math.max(0,api.radial-dt*3.2);api.impact=api.impact>0?api.impact-dt:0;};
 api.render=()=>{
  if(!api.enabled){renderer.setRenderTarget(null);renderer.render(scene,camera);return;}
  try{
   const tone=renderer.toneMapping;renderer.toneMapping=T.NoToneMapping;
   renderer.setRenderTarget(targets.sceneRT);renderer.render(scene,camera);
   bright.uniforms.tColor.value=targets.sceneRT.texture;pass(bright,targets.bloomA);
   for(let i=0;i<2;i++){const spread=1+i*1.5;blur.uniforms.tColor.value=targets.bloomA.texture;blur.uniforms.direction.value.set(spread/targets.bloomA.width,0);pass(blur,targets.bloomB);blur.uniforms.tColor.value=targets.bloomB.texture;blur.uniforms.direction.value.set(0,spread/targets.bloomA.height);pass(blur,targets.bloomA);}
   if(painted){const d=targets.sceneRT.depthTexture,on=api.contact!==false;if(on){const q=contact.uniforms;q.tDepth.value=d;q.near.value=camera.near;q.far.value=camera.far;q.lens.value=camera.projectionMatrix.elements[5];q.aspect.value=camera.aspect;pass(contact,targets.ao);}
    const q=distant.uniforms;q.tColor.value=targets.sceneRT.texture;q.tDepth.value=d;q.near.value=camera.near;q.far.value=camera.far;pass(distant,targets.softA);spread.uniforms.tColor.value=targets.softA.texture;spread.uniforms.direction.value.set(1.15/targets.softA.width,0);pass(spread,targets.softB);spread.uniforms.tColor.value=targets.softB.texture;spread.uniforms.direction.value.set(0,1.15/targets.softA.height);pass(spread,targets.softA);
    const c=composite.uniforms;c.tContact.value=targets.ao.texture;c.tSoft.value=targets.softA.texture;c.contact.value=on?1:0;}
   const u=composite.uniforms;u.tColor.value=targets.sceneRT.texture;u.tDepth.value=targets.sceneRT.depthTexture;u.tBloom.value=targets.bloomA.texture;if(api.sunDir){V.copy(camera.position).addScaledVector(api.sunDir,100).project(camera);D.set(0,0,-1).applyQuaternion(camera.quaternion);const f=D.dot(api.sunDir);u.sun.value.set(V.x*.5+.5,V.y*.5+.5,Math.max(0,Math.min(1,(f+.05)*2.2)));u.rays.value=api.rays===undefined?1:api.rays;}if(api.haze)u.haze.value.copy(api.haze);if(api.grade)u.grade.value.copy(api.grade);u.near.value=camera.near;u.far.value=camera.far;u.flash.value=api.flash;u.boost.value=api.boost;u.radial.value=Math.min(1.4,api.radial+api.speed);u.impact.value=api.impact>0?.88:0;u.dim.value=api.dim||0;if(api.dimFar)u.dimFar.value.copy(api.dimFar);if(api.streak)u.streak.value.copy(api.streak);if(api.hue)u.hue.value.copy(api.hue);u.center.value.set(api.cx,api.cy);
   pass(composite,null);renderer.toneMapping=tone;
  }catch(e){api.supported=false;api.enabled=false;renderer.setRenderTarget(null);renderer.render(scene,camera);}
 };
 return api;
};
})(window);
