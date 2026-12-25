/* KARUKERA anime finish: depth-based ink outlines, soft glow bloom, vivid grade and impact flash.
   Falls back to a plain render when render targets or depth textures are unavailable. */
(function(global){
'use strict';
const T=global.THREE;
global.KarukeraPost=function(renderer,scene,camera){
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
 }catch(e){return api;}
 const quadCamera=new T.OrthographicCamera(-1,1,1,-1,0,1),geometry=new T.BufferGeometry();
 geometry.setAttribute('position',new T.Float32BufferAttribute([-1,-1,0,3,-1,0,-1,3,0],3));geometry.setAttribute('uv',new T.Float32BufferAttribute([0,0,2,0,0,2],2));
 const quad=new T.Mesh(geometry),quadScene=new T.Scene();quad.frustumCulled=false;quadScene.add(quad);
 const vertexShader='varying vec2 vUv;void main(){vUv=uv;gl_Position=vec4(position.xy,0.,1.);}';
 const bright=new T.ShaderMaterial({uniforms:{tColor:{value:null},threshold:{value:targets.hdr?1.45:.9}},vertexShader,depthTest:false,depthWrite:false,
  fragmentShader:'uniform sampler2D tColor;uniform float threshold;varying vec2 vUv;void main(){vec3 c=texture2D(tColor,vUv).rgb;float l=max(c.r,max(c.g,c.b));float k=smoothstep(threshold*.72,threshold*1.25,l);gl_FragColor=vec4(c*k,1.);}'});
 const blur=new T.ShaderMaterial({uniforms:{tColor:{value:null},direction:{value:new T.Vector2()}},vertexShader,depthTest:false,depthWrite:false,
  fragmentShader:'uniform sampler2D tColor;uniform vec2 direction;varying vec2 vUv;void main(){vec3 s=texture2D(tColor,vUv).rgb*.227;s+=(texture2D(tColor,vUv+direction*1.384).rgb+texture2D(tColor,vUv-direction*1.384).rgb)*.316;s+=(texture2D(tColor,vUv+direction*3.23).rgb+texture2D(tColor,vUv-direction*3.23).rgb)*.07;gl_FragColor=vec4(s,1.);}'});
 // Ink lines come from the second derivative of reciprocal depth: flat planes vanish, silhouettes and ridges stay.
 const composite=new T.ShaderMaterial({uniforms:{tColor:{value:null},tDepth:{value:null},tBloom:{value:null},texel:{value:new T.Vector2()},near:{value:.1},far:{value:260},lineScale:{value:1},sun:{value:new T.Vector3(.5,1.2,0)},rays:{value:0},haze:{value:new T.Vector3(.80,.90,.98)},flash:{value:0},boost:{value:0},radial:{value:0},impact:{value:0},dim:{value:0},dimTint:{value:new T.Vector3(.42,.44,.62)},dimFar:{value:new T.Vector3(.12,.13,.24)},center:{value:new T.Vector2(.5,.5)},bloomStrength:{value:.85},ink:{value:new T.Color(0x14182a)}},vertexShader,depthTest:false,depthWrite:false,
  fragmentShader:[
  'uniform sampler2D tColor,tDepth,tBloom;uniform vec3 sun,haze;uniform float rays;uniform vec2 texel;uniform float near,far,lineScale,flash,boost,bloomStrength,radial,impact,dim;uniform vec3 dimTint,dimFar;uniform vec2 center;uniform vec3 ink;varying vec2 vUv;',
  'float w(vec2 uv){float z=texture2D(tDepth,uv).x*2.-1.;float l=2.*near*far/(far+near-z*(far-near));return 1./l;}',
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
  ' float luma=dot(col,vec3(.2126,.7152,.0722));col=mix(vec3(luma),col,1.03+boost*.25);',
  ' col=mix(col,col*col*(3.-2.*clamp(col,0.,1.)),.22);',
  ' col*=mix(vec3(.90,.97,1.12),vec3(1.05,1.01,.93),smoothstep(.12,.72,luma));',
  // sea air between here and there, warmer towards the sun; shafts where the sky shows through
  ' float air=(1.-open)*smoothstep(24.,far*.55,dist)*.52;vec2 sd=(vUv-sun.xy)*vec2(1.6,1.);float glow=sun.z*exp(-dot(sd,sd)*1.7);col=mix(col,mix(haze,vec3(1.,.90,.70),glow*.8),air);',
  ' if(rays>.01&&sun.z>.01){vec2 st=(sun.xy-vUv)/11.;float s=0.;vec2 q=vUv+st*fract(sin(dot(vUv,vec2(12.98,78.23)))*43758.5);for(int i=0;i<10;i++){float z=texture2D(tDepth,q).x;s+=step(.9985,z);q+=st;}col+=vec3(1.,.86,.60)*pow(s*.1,1.6)*glow*rays*.34;}',
  ' col+=vec3(1.,.82,.52)*glow*.07;',
  // the world steps back while something burns: only what shines by itself keeps its strength
  ' if(dim>.004){float away=smoothstep(.16,.05,w(vUv))*smoothstep(.45,.85,dim);col*=mix(vec3(1.),mix(dimTint,dimFar,away),dim*(1.-smoothstep(mix(.95,1.25,away),1.6,max(src.r,max(src.g,src.b)))));}',
  ' col+=texture2D(tBloom,vUv).rgb*(bloomStrength+boost*.6);',
  ' col=mix(col,mix(ink,col*.34,back),clamp(edge,0.,1.)*.86);',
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
 api.setSize=(w,h,pr=1)=>{width=Math.max(1,Math.floor(w*pr));height=Math.max(1,Math.floor(h*pr));ratio=pr;targets.sceneRT.setSize(width,height);const bw=Math.max(1,width>>2),bh=Math.max(1,height>>2);targets.bloomA.setSize(bw,bh);targets.bloomB.setSize(bw,bh);composite.uniforms.texel.value.set(1/width,1/height);composite.uniforms.lineScale.value=Math.max(1,Math.min(2,pr*.95));};
 api.update=dt=>{api.flash=Math.max(0,api.flash-dt*4.5);api.radial=Math.max(0,api.radial-dt*3.2);api.impact=api.impact>0?api.impact-dt:0;};
 api.render=()=>{
  if(!api.enabled){renderer.setRenderTarget(null);renderer.render(scene,camera);return;}
  try{
   const tone=renderer.toneMapping;renderer.toneMapping=T.NoToneMapping;
   renderer.setRenderTarget(targets.sceneRT);renderer.render(scene,camera);
   bright.uniforms.tColor.value=targets.sceneRT.texture;pass(bright,targets.bloomA);
   for(let i=0;i<2;i++){const spread=1+i*1.5;blur.uniforms.tColor.value=targets.bloomA.texture;blur.uniforms.direction.value.set(spread/targets.bloomA.width,0);pass(blur,targets.bloomB);blur.uniforms.tColor.value=targets.bloomB.texture;blur.uniforms.direction.value.set(0,spread/targets.bloomA.height);pass(blur,targets.bloomA);}
   const u=composite.uniforms;u.tColor.value=targets.sceneRT.texture;u.tDepth.value=targets.sceneRT.depthTexture;u.tBloom.value=targets.bloomA.texture;if(api.sunDir){V.copy(camera.position).addScaledVector(api.sunDir,100).project(camera);D.set(0,0,-1).applyQuaternion(camera.quaternion);const f=D.dot(api.sunDir);u.sun.value.set(V.x*.5+.5,V.y*.5+.5,Math.max(0,Math.min(1,(f+.05)*2.2)));u.rays.value=api.rays===undefined?1:api.rays;}if(api.haze)u.haze.value.copy(api.haze);u.near.value=camera.near;u.far.value=camera.far;u.flash.value=api.flash;u.boost.value=api.boost;u.radial.value=Math.min(1.4,api.radial+api.speed);u.impact.value=api.impact>0?.88:0;u.dim.value=api.dim||0;if(api.dimFar)u.dimFar.value.copy(api.dimFar);u.center.value.set(api.cx,api.cy);
   pass(composite,null);renderer.toneMapping=tone;
  }catch(e){api.supported=false;api.enabled=false;renderer.setRenderTarget(null);renderer.render(scene,camera);}
 };
 return api;
};
})(window);
