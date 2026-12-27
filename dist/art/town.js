/* KARUKERA · LA VILLE AUX ANCÊTRES: a dense Creole town of four- and five-storey houses under coloured roofs. The main street climbs from a gate
   between two round towers to the great red hall; over it all, three ancestors' faces are cut into the cliff. */
(function(global){
'use strict';const T=global.THREE,A=global.KarukeraArt=global.KarukeraArt||{},PI=Math.PI;
A.buildTown=function(scene,gradient){
 const root=new T.Group();root.name='Ville aux Ancêtres';scene.add(root);const solids=[],k=A.terrainKit(root,solids,gradient,[0xf2dcc8,0xe8ccb0]),L=A.lushKit(k,root,solids,gradient),{K,H,live,moving,toon,put,box,solid,cliff,fall,deck,bridge,zip,draft,spring,string,finish,V,rr,rand,poolMat}=k;
 const RED=0xd0563c,TEAL=0x2f9a96,GREEN=0x5a9e5e,GOLD=0xeab042,BLUE=0x4a7fc0,walls=[0xfff0d4,0xffcfa0,0xf6a98c,0xbfe2cc,0xa8d6e6,0xffe29a,0xf4b8c0,0xe8dcc8];
 // ---- streets
 const inStreet=(x,z)=>Math.abs(x)<11.5&&z<62&&z>-31||Math.abs(z-1)<5&&Math.abs(x)<54||Math.abs(Math.abs(x)-25.2)<2.2&&z>-30&&z<50||Math.abs(Math.abs(x)-40)<1.8&&z>-30&&z<50||Math.abs(z-46)<4&&Math.abs(x)<54||Math.abs(z+29)<4&&Math.abs(x)<54;
 const at=(x,z)=>{const n=K.fbm(x*.13,z*.13),n2=K.fbm(x*.34+40,z*.34);let q=0;for(const [a,b] of [[0,0],[1.6,0],[-1.6,0],[0,1.6],[0,-1.6]])q+=inStreet(x+a,z+b)?.2:0;const s=q+(n2-.5)*.5-(n>.60&&Math.abs(x)>4?.34:0);return [Math.max(0,Math.min(1,.55+(n-.5)*2)),Math.max(0,Math.min(1,s))];};
 const g0=put(new T.PlaneGeometry(156,156),K.groundMaterial(gradient,{at,W:156,D:156,res:2})||toon(0xd8c8a8),0,0,0);g0.rotation.x=-PI/2;g0.castShadow=false;g0.userData.dynamic=true;solid(0,-.7,0,156,1.4,156,false,{ground:true});
 // ---- the cliff of the ancestors
 cliff(-54,-75,30,30,14);cliff(-34,-76,18,38,14);cliff(-17,-78,20,45,14);cliff(4,-79,24,52,14);cliff(20,-77,14,42,14);cliff(35,-76,20,33,14);cliff(56,-75,26,38,14);cliff(-24.5,-70,8,22,9);cliff(24.5,-70,8,26,9);cliff(-61,-64,12,20,10);cliff(61,-64,12,23,10);[[-70,-96,15,64,2],[-40,-100,17,82,4],[-8,-104,18,96,6],[30,-100,16,78,8],[66,-97,15,66,9]].forEach(a=>k.crag(...a));
 L.ancestor(1,-68.6,24,40,10,0,3,0xffe6c2);L.ancestor(-38,-66.4,18,29,7,.16,1,0xf6d2b4);L.ancestor(39,-66.4,18,29,6,-.16,2,0xe4dccc);
 fall(-17.5,5.2,45,-70.6,3,.4);fall(19.5,5.2,42,-69.6,2.6,.4);
 // ---- the great red hall on its terrace
 {const terrace=(x,z,w,d,h,b=0)=>{box(x,(h+b)/2,z,w,h-b,d,0xfff0dc,'stone');box(x,h-.02,z,w+.5,.34,d+.5,0xffffff,'stone');solid(x,(h+b)/2,z,w,h-b,d,true);};
  terrace(0,-50,64,28,5);L.stairs(0,-36,0,11,18);for(const s of [-1,1]){L.stairs(s*32.2,-47,s*PI/2,6,18);box(s*8,5.6,-36.6,2,1.4,2,0xffffff,'stone');solid(s*8,5.6,-36.6,2,1.4,2);}
  const X=0,Z=-52,y=5,red=0xd9422f,cream=0xfff3dc,ring=(r0,r1,h,Y,c,t)=>{const m=L.cyl(X,Y,Z,r0,r1,h,c,t,40,5);return m;};
  A.unit(root,solids,{hp:420,mat:'plaster',kind:'hall',roof:0xe8a52c,tint:red},()=>{const S=A.sheet();let Y=y;for(const [r,h,m,over] of [[10,6.4,22,1.24],[7.4,5.2,16,1.30],[4.6,4.8,10,1.42]]){ring(r,r*.97,h,Y,red,'plaster');ring(r*1.03,r*1.03,.5,Y,cream,'stone');ring(r*1.02,r*1.02,.34,Y+h-1.2,cream);solid(X,Y+h/2,Z,r*1.72,h,r*1.72,true);for(let i=0;i<m;i++){const a=(i+.5)/m*PI*2;if(r>9&&(Math.abs(a-PI*2)<.36||a<.36))continue;L.card(S,i%2?A.FRONT.arch[1]:A.FRONT.eye,X+Math.sin(a)*r*.985,Y+h*.47,Z+Math.cos(a)*r*.985,1.5,i%2?2.2:1.5,a,.10);}
    const n=40,E=A.sheet(),r1=r*over,r2=r*.70,h2=1.5;for(let i=0;i<n;i++){const a=i/n*PI*2,b=(i+1)/n*PI*2,p=(t,q,e)=>V(X+Math.sin(t)*q,Y+h+e,Z+Math.cos(t)*q);E.quad(p(a,r1,-.45),p(b,r1,-.45),p(b,r2,h2),p(a,r2,h2),i/n*r*1.4,0,(i+1)/n*r*1.4,1);}put(E.geometry(),toon(GOLD,'tiles'),0,0,0);ring(r1,r1*.985,.22,Y+h-.62,cream);solid(X,Y+h,Z,r1*1.7,.5,r1*1.7);solid(X,Y+h+.6,Z,r1*1.36,.9,r1*1.36);Y+=h+1.0;}
   L.cone(X,Y,Z,3.4,4.2,GOLD,28);for(const s of [-1,1])L.card(S,A.FRONT.door[1],X+s*.95,y+2.1,Z+10,1.9,4.0,0,.22);L.nail(S);const disc=put(new T.CylinderGeometry(2.0,2.0,.4,30),toon(cream),X,y+8.6,Z+8.0);disc.rotation.x=PI/2;const d2=put(new T.CylinderGeometry(1.65,1.65,.46,30),toon(0x1f4f6a),X,y+8.6,Z+8.0);d2.rotation.x=PI/2;const sp=[];for(let i=0;i<=44;i++){const t=i/44,a=t*PI*4.4,q=1.35*(1-t*.88);sp.push(V(X+Math.cos(a)*q,y+8.6+Math.sin(a)*q,Z+8.3));}put(new T.TubeGeometry(new T.CatmullRomCurve3(sp),60,.13,6,false),toon(GOLD),0,0,0);});
  for(const s of [-1,1]){L.tower({x:s*22,y:5,z:-55,r:3.4,h:11,c:0xfff0d4,rc:TEAL,rh:7});L.house({x:s*22,y:5,z:-45,w:7,d:6,fl:2,c:s>0?0xffcfa0:0xbfe2cc,rc:RED,arch:true});}
  L.garland(V(-8,7.6,-36.4),V(8,7.6,-36.4),.7,12);for(const s of [-1,1])box(s*8,6.9,-36.6,.3,1.6,.3,0xf0b62c);}
 // ---- the houses. x, z, w, d, floors, wall, roof, extras; f: which way the door looks (0 south, 1 east, 2 north, 3 west)
 const R=[RED,TEAL,GREEN,RED,GOLD,BLUE];let q=0;const home=(x,z,w,d,fl,f,o={})=>L.house(Object.assign({x,z,w,d,fl,face:f,c:walls[(q*5+2)%8],rc:R[(q++*7+1)%6],mix:false},o));
 for(const s of [-1,1]){const E=s<0?1:3,O=s<0?3:1;
  // along the main street
  home(s*17.4,39.4,9,7,3,E,{balcony:[1],shop:true,arch:true});home(s*17.6,30.6,9,8.4,s>0?4:2,E,{balcony:[1,2],shop:true});home(s*17.4,21.4,8.6,8,s>0?2:4,E,{balcony:s>0?[1]:[1,3],shop:true,roof:s>0?'flat':null});home(s*17.6,11.4,9,8.4,3,E,{balcony:[1],shop:true,arch:true});
  home(s*17.6,-9,9,8.4,s>0?4:3,E,{balcony:[1,2],shop:true,arch:s>0});home(s*17.4,-19,8.6,8.4,s>0?2:4,E,{balcony:[1],shop:true,roof:s<0?null:'flat'});
  // second row
  home(s*32.6,38,9.6,8,2,O,{roof:s<0?'flat':null});home(s*32.8,27,9.6,9,4,E,{arch:true,balcony:[2]});home(s*32.6,15.6,9.4,8,3,O,{});home(s*32.8,-10,9.6,8,3,E,{balcony:[1]});home(s*32.6,-20.6,9.4,8.4,5,O,{arch:true});
  // third row, up against the terrace
  home(s*47,36,8.6,8.6,4,E,{balcony:[1]});home(s*47,24,8.6,8,2,E,{roof:'flat'});home(s*47,13,8.4,8,5,E,{arch:true,balcony:[3]});home(s*47,-11,8.4,8.4,2,E,{});home(s*47,-22,8.6,8.4,4,E,{balcony:[2]});
  // the terrace that shuts the town in, with more houses on its back
  box(s*63,4.5,8,14,9,104,0xf6e6d0,'stone');box(s*63,9,8,14.4,.4,104.4,0xffffff,'stone');solid(s*63,4.5,8,14,9,104,true);for(let i=0;i<8;i++){const z=52-i*12.4,fl=[3,2,4,2,3,5,2,3][(i+(s>0?3:0))%8];if(i===3||i===6)L.tower({x:s*63.5,y:9,z,r:3.6,h:8+fl*1.6,c:walls[(i*3)%8],rc:i===3?TEAL:RED});else home(s*63.6,z,9,9.4,fl,E,{y:9,arch:i%2===0});}
 
  L.tower({x:s*40.6,z:47,r:3.1,h:17,c:s<0?0xfff0d4:0xffcfa0,rc:s<0?TEAL:GREEN,rh:8});L.tower({x:s*40.4,z:-31.5,r:2.9,h:14,c:0xbfe2cc,rc:s<0?RED:TEAL,rh:7});
 }
 // ---- the south side and the gate between two round towers
 box(0,4,69,130,8,12,0xf6e6d0,'stone');box(0,8,69,130.4,.4,12.4,0xffffff,'stone');solid(0,4,69,130,8,12,true);for(let i=0;i<9;i++)home(-50+i*12.5,69.6,9.4,8,[3,4,2,5,3,2,4,3,2][i],2,{y:8,arch:i%2===1});
 for(const s of [-1,1])L.tower({x:s*9.4,z:43.4,r:2.7,h:10.5,c:0xe05a42,rc:GOLD,rh:6.4,win:1});
 A.unit(root,solids,{hp:160,mat:'stone',kind:'gate'},()=>{const y=9.4,s=new T.Shape();s.moveTo(-7,0);s.lineTo(-7,-3.4);s.absarc(0,-3.4,6.2,PI,0,true);s.lineTo(7,-3.4);s.lineTo(7,0);s.lineTo(-7,0);box(0,y+.3,43.4,14.4,.6,3.4,0xffffff,'stone');solid(0,y+.3,43.4,14.4,.6,3.4);for(const e of [-1,1])box(0,y+1.1,43.4+e*1.5,14.4,1,.3,0xe05a42,'plaster');const arc=[];for(let i=0;i<=24;i++){const a=PI*i/24;arc.push(V(Math.cos(a)*6.5,y-3.2+Math.sin(a)*3.1,43.4));}for(const e of [-1.2,0,1.2])put(new T.TubeGeometry(new T.CatmullRomCurve3(arc),30,.55,8,false),toon(e?0xfff3dc:0xe05a42,'plaster'),0,0,e);});
 L.garland(V(-6.8,8.4,41.6),V(6.8,8.4,41.6),1.4,13);
 // ---- square: a fountain with four spouts, round trees, light stone
 {const X=0,Z=-14;L.cyl(X,0,Z,4.6,4.4,.7,0xffffff,'stone',28,3);const w=new T.Mesh(new T.CircleGeometry(3.9,28),poolMat);w.rotation.x=-PI/2;w.position.set(X,.74,Z);moving(w);solid(X,.35,Z,7.6,.7,7.6);L.cyl(X,.6,Z,.7,.5,2.6,0xfff0dc,'stone',12,3);L.cyl(X,3.0,Z,.5,1.9,.5,0xfff0dc,'stone',20,3);solid(X,1.9,Z,1.4,3,1.4);for(const a of [0,PI/2,PI,PI*1.5]){const f=fall(0,.75,3.4,0,.9,.5);f.position.set(X+Math.sin(a)*1.35,2.1,Z+Math.cos(a)*1.35);f.rotation.y=a;live.pop();}const b=put(new T.SphereGeometry(.7,16,12),toon(0xf0b62c),X,4.2,Z);b.scale.y=1.1;}
 for(const [x,z,s,q] of [[-9.6,4.6,.95,'mango'],[9.6,4.6,.95,'flamboyant'],[-9.4,-28.6,1,'flamboyant'],[9.4,-28.6,1,'mango'],[-29,1.4,1.0,'mango'],[29,1.4,1.0,'flamboyant'],[-52,-32,1.1,'mango'],[52,-32,1.1,'mango'],[-24,46.6,.95,'flamboyant'],[25,46.6,.95,'mango'],[-52,47,1,'mango'],[52,47,1,'flamboyant']])A.tree(root,solids,x,z,q,gradient,s);
 for(const [x,z,y,s] of [[-16,-62,5,.8],[16,-62,5,.8],[-29,-60,5,.9],[29,-60,5,.9]]){const g=A.palm(root,x,z,s,gradient);g.position.y=y;}for(const [x,z,s] of [[-55,1,1],[55,1,1],[-7.5,52,.8],[7.5,52,.8]])A.palm(root,x,z,s,gradient);
 for(const [x,z,y,s] of [[-60,-73,30,.9],[-34,-74,38,.8],[-18,-77,45,.9],[8,-78,52,.8],[20,-76,42,.9],[36,-74,33,.8],[58,-73,38,.9]]){const g=A.tree(root,null,x,z,rand()<.4?'flamboyant':'mango',gradient,s);g.position.y=y;}
 // ---- ways over the roofs: footbridges, copper pipes, cisterns
 bridge(V(-13,13.9,30.8),V(13,13.9,30.8),1.2,2);bridge(V(-13,7.6,20.6),V(13,7.6,20.6),.8,2);bridge(V(-13,10.8,-9.4),V(13,13.9,-9.4),1.2,2);bridge(V(-22.4,10.6,10.8),V(-27.8,10.6,13.4),.3);bridge(V(22.4,10.6,10.8),V(27.8,10.6,13.4),.3);bridge(V(37.6,10.6,15),V(42.6,13.6,14),.3);bridge(V(-37.6,10.6,15),V(-42.6,13.6,14),.3);
 const cistern=(x,y,z)=>A.unit(root,solids,{hp:40,mat:'wood',kind:'cistern'},()=>{for(const a of [-1,1])for(const b of [-1,1])box(x+a*.9,y+.8,z+b*.9,.18,1.6,.18,0xffffff,'planks');L.cyl(x,y+1.5,z,1.5,1.4,2.3,0xffffff,'planks',14,3);L.cone(x,y+3.8,z,1.75,1.1,TEAL,14,false);solid(x,y+2.5,z,2.4,2.4,2.4);});
 cistern(17.8,7.9,21.6);cistern(18,7.9,-19);cistern(-32.6,7.9,38);cistern(-47,7.9,24);cistern(47,7.9,24);
 for(const s of [-1,1]){L.pipe([V(s*27.4,3.2,34.6),V(s*27.4,3.2,22),V(s*27.4,7,22),V(s*27.4,7,10.4)],.34,0xe0986a,true);L.pipe([V(s*37.8,2.6,-6),V(s*37.8,2.6,-17),V(s*37.8,8.4,-17),V(s*37.8,8.4,-24.6)],.36,0xe0986a,true);L.pipe([V(s*56,9.6,40),V(s*56,9.6,20),V(s*56,9.6,-30)],.55,0xb8a8a0,true);}
 for(const [z,h] of [[36,9.4],[26,8.6],[15,9.2],[7,8.4],[-5,8.4],[-15,8.8],[-23.5,8.6]]){if((z*7|0)%2)L.garland(V(-13.2,h,z),V(13.2,h,z+1.4),2.0,17);else string(V(-13.2,h,z),V(13.2,h,z-1),12);}
 for(const s of [-1,1]){string(V(s*22,8,2),V(s*42,8.4,0),8);L.garland(V(s*28,8,1),V(s*28,8,-6),.5,4);string(V(s*22,6.6,44),V(s*38,7,46),7);}
 zip(V(0,54.6,-73),V(-46.6,20.8,14));zip(V(4,54.6,-73),V(46.6,20.8,14));zip(V(-32.6,20.6,-21),V(-9.4,14.4,39.6));zip(V(32.6,20.6,-21),V(9.4,14.4,39.6));
 for(const [x,z,t,y] of [[-24.8,-4,20,0],[24.8,-4,24,0],[-24.8,34,19,0],[24.8,34,17,0],[-40,4,22,0],[40,4,22,0],[-53,-34,20,0],[53,-34,20,0],[-9.6,-38.4,20,5],[9.6,-38.4,20,5],[-15,-62.5,55,5],[15.4,-62.5,50,5],[0,55,16,0]])draft(x,z,t,y);
 for(const [x,z,y,p] of [[-10.4,14,0,21],[10.4,14,0,21],[-10.2,-24,0,21],[10.2,-24,0,21],[-40,34,0,24],[40,34,0,24],[-25,18,0,24],[25,18,0,24],[-40,-26,0,24],[40,-26,0,24],[-27,-39.4,5,23],[27,-39.4,5,23]])spring(x,z,y,p);
 const free=(x,z,m=.6)=>!solids.some(s=>!s.ground&&s.y-s.h/2<1&&Math.abs(x-s.x)<s.w/2+m&&Math.abs(z-s.z)<s.d/2+m);
 const P=A.makeProps&&A.makeProps(root,solids);if(P){for(const s of [-1,1]){for(const [z,r] of [[34.4,1],[25,1],[7.2,1],[-3.6,1],[-13.8,1]])P.stall(s*10.9,z,s<0?PI/2:-PI/2);for(const z of [37.5,28,17.6,3,-5,-22.6])P.lamp(s*8.6,z);for(const z of [40,31,22,-1,-18])P.tub(s*12.3,z,0,1.1);for(const z of [29.8,11,-10.4]){P.basket(s*10.8,z+1.9);P.pots(s*11.4,z-.5);}for(const [x,z] of [[24.6,40],[24.9,26],[25.4,8],[24.8,-15],[40.2,20],[40.2,-14],[53,38],[53.6,-5]])if(free(s*x,z,1.2))P.cluster(s*x,z);P.drum(s*5.4,48.6);P.drum(s*6.6,49.4,0,.85);P.post(s*6,-33.4);P.lamp(s*14,-38,5);P.lamp(s*27,-38,5);P.tub(s*10,-39.4,5,1.2);P.cart(s*36,-28.6,PI/2);P.cart(s*31,46,PI/2);P.scaffold(s*25,-24,6.4);}}
 L.cover({at,free,W:128,D:120,grass:900,ferns:90,flowers:240,limit:1.1,scale:.8});
 H.perches.push(V(0,10.8,43.4),V(-17.4,11,39.4),V(17.6,15,30.6),V(-47,17.4,13),V(0,5.2,-14),V(22,24,-55),V(-22,24,-55));
 H.homes={birds:true,edge:72,egrets:[[0,-20],[-6,30],[6,-6],[-30,-2],[30,46]],flowers:[[-12.6,41],[12.6,41],[-12.6,1.4],[12.6,-1],[-11,-29],[11,-29],[-28,4],[28,4],[-9,-40,5],[9,-40,5]],iguanas:[[17.6,22,8.4],[-32.6,36,8.4],[47,22,8.4],[0,43.4,10.4],[4,-8]],goats:[[-46,2],[46,46]],crabs:[[-8,46],[9,-28],[-50,-30]],nuts:[[-7,50],[7,50],[-52,2],[52,2],[4,8],[-5,18]],mimosa:[[-52,-30],[52,-30],[-50,46],[50,46]]};
 finish();const batch=A.batchScenery(root,72,solids.units);
 const places=[[p=>p.z<-60&&p.y>14,'LES ANCÊTRES'],[p=>p.z<-35,'LA MAISON ROUGE'],[p=>p.y>9.5,'LES TOITS'],[p=>p.z>38&&Math.abs(p.x)<12,'LA PORTE DU BOURG'],[p=>Math.abs(p.x)<12&&p.z<-4,'PLACE DE LA FONTAINE'],[p=>Math.abs(p.x)<12,'LA GRAND-RUE'],[p=>p.x<0,'QUARTIER DES TANNEURS'],[p=>p.x>0,'QUARTIER DU MARCHÉ']];
 return {root,solids,H,batch,limits:{x:66,z:72},fog:[170,560],far:470,title:'LA VILLE AUX ANCÊTRES',duel:[[0,30],[0,15]],water:p=>Math.hypot(p.x,p.z+14)<3.9&&p.y<1,
  mood:{sun:[0xfff0d0,2.8,[30,48,30]],hemi:[0xdcf0ff,0xd0b890,2.0],fog:0xc4e8ee,haze:[.80,.93,.98],top:0x1f8ee6,low:0xc2e4ea,rays:.8},
  place:p=>{for(const [t,n] of places)if(t(p))return n;return 'LA VILLE AUX ANCÊTRES';},spawns:[[[0,36],[-5,38],[5,38],[0,48]],[[0,-26],[5,-28],[-5,-28],[0,-31]]]};};
})(window);
