// Stilprobe: eine durchgehende Welt, Kamera folgt der leuchtenden Figur. Welt: Zelle 0-900, Tunnel, Schacht hoch, Dach y=-1500, Ufer ab 3700, Wasser
const HIT=[],STYLE={fluss:true,klein:true,akzent:'#ff4b46'};
const at=id=>TL.scenes.find(s=>s.id==id).t0,key=(T,K)=>{if(T<=K[0][0])return K[0][1];for(let i=1;i<K.length;i++)if(T<K[i][0]){const e=sm(K[i-1][0],K[i][0],T);return Array.isArray(K[i][1])?K[i][1].map((v,j)=>mix(K[i-1][1][j],v,e)):mix(K[i-1][1],K[i][1],e)}return K.at(-1)[1]};
// Gliederfigur: Fuesse bei 0, Groesse 200. Posen als Gelenkpunkte [Kopf,Hals,Huefte,KnieL,FussL,KnieR,FussR,EllL,HandL,EllR,HandR]
const PO={
 sit:q=>[[14,-118],[6,-96],[-12,-34],[34,-66],[40,0],[26,-60],[28,0],[30,-70],[46,-58],[22,-66],[44,-50]],
 dig:q=>{const s=Math.sin(q*13)*7;return[[16,-140],[8,-114],[-8,-50],[30,-44],[24,0],[-22,-14],[-56,0],[40,-92],[74+s,-100+s*.5],[36,-82],[66+s,-94]]},
 crawl:q=>{const s=Math.sin(q*7)*16;return[[74,-74],[50,-58],[-26,-52],[-12+s,-4],[-54+s,0],[-22-s,-4],[-62-s,0],[56-s,-28],[66-s,0],[48+s,-28],[58+s,0]]},
 climb:q=>{const s=Math.sin(q*7)*20;return[[4,-186],[2,-160],[-4,-92],[24,-66+s],[14,-26+s],[20,-62-s],[12,-18-s],[28,-172-s],[38,-206-s],[26,-168+s],[38,-200+s]]},
 stand:q=>[[2,-186],[0,-160],[0,-92],[8,-46],[9,0],[-6,-46],[-9,0],[15,-126],[17,-92],[-13,-126],[-16,-92]],
 walk:q=>{const s=Math.sin(q*6.5),c=Math.cos(q*6.5);return[[10,-184],[6,-158],[0,-92],[20*s+8,-48],[34*s,-Math.max(0,c)*16],[-20*s+8,-48],[-34*s,-Math.max(0,-c)*16],[-18*s,-124],[-26*s+14,-94],[18*s,-124],[26*s+14,-94]]},
 row:q=>{const s=Math.sin(q*3)*12;return[[8+s,-104],[4+s*.7,-80],[-8,-18],[26,-36],[44,-4],[22,-32],[40,-4],[28+s,-58],[48+s,-44],[24+s,-54],[46+s,-40]]}};
function fig(x,y,s,pose,q,o={}){let P=PO[pose](q);if(o.to){const B=PO[o.to](q);P=P.map((a,i)=>[mix(a[0],B[i][0],o.k),mix(a[1],B[i][1],o.k)])}const c=o.c||'#f7f8fb';g.save();g.translate(x,y);g.scale(s*(o.dir||1),s);if(o.glow!==0)glow(0,-90,300,'rgba(190,210,255,.34)',o.glow||1);if(o.glow!==0){g.shadowColor='rgba(215,228,255,.85)';g.shadowBlur=22}const L=(a,w)=>line(a.map(i=>P[i]),c,w);L([2,3,4],14);L([2,5,6],14);L([1,2],20);L([1,7,8],11);L([1,9,10],11);el(P[0][0],P[0][1],24,25,c);g.shadowBlur=0;
 // Straeflingsstreifen + Auge als eigenes Merkmal
 const [n,h]=[P[1],P[2]];for(let i=1;i<4;i++){const u=i/4.2,a=Math.atan2(h[1]-n[1],h[0]-n[0])+1.571,X=mix(n[0],h[0],u),Y=mix(n[1],h[1],u);line([[X-Math.cos(a)*9,Y-Math.sin(a)*9],[X+Math.cos(a)*9,Y+Math.sin(a)*9]],o.st||'#11151f',5)}el(P[0][0]+10,P[0][1]-3,3.6,5,o.st||'#11151f');g.restore();return P}
const cop=(x,y,s,q,dir)=>{g.save();fig(x,y,s,'walk',q,{c:'#a2343a',st:'#3d0d12',glow:0,dir});g.translate(x,y);g.scale(s*dir,s);poly([[-20,-200],[-26,-222],[10,-232],[44,-220],[40,-200]],'#7d1f26');rect(8,-203,46,6,'#5a1218');g.globalCompositeOperation='lighter';g.globalAlpha=.3;poly([[30,-96],[30,-90],[560,40],[560,-230]],lg(30,0,560,0,[0,'#ffb3a8'],[1,'rgba(0,0,0,0)']));g.restore()};
const wall='#1b2230',edge='#3b475e';
function world(T){const a=at('a'),b=at('b'),c=at('c'),d=at('d'),e=at('e'),f=at('f'),G=at('g'),h=at('h'),E=TL.dur;
 // Kamera [x,y,zoom]
 const K=key(T,[[0,[470,-420,1.35]],[b-.3,[640,-200,1.75]],[c-.2,[760,-190,2.5]],[c+1.2,[900,-150,1.9]],[d-.15,[1180,-150,1.75]],[d+.55,[215,-190,2.35]],[e-.75,[225,-185,2.6]],[e+.15,[1900,-1600,1.5]],[f-.1,[2350,-1600,1.0]],[f+.9,[2900,-1500,.72]],[f+2.4,[3650,-250,1.05]],[G,[4150,-120,1.25]],[G+2.4,[4750,-110,1.15]],[h-.1,[5500,-260,.8]],[E,[5650,-330,.62]]]);
 rect(0,0,W,H,lg(0,0,0,H,[0,'#05070d'],[.45,'#0d1320'],[.7,'#090c14'],[1,'#020306']));
 g.save();g.globalAlpha=.8;for(let i=0;i<46;i++)el((rnd(i)*2400-K[0]*.05+5000)%1200-60,rnd(i+60)*760,1.5+1.5*rnd(i+2),1.5+1.5*rnd(i+2),'rgba(220,230,255,'+(.25+.45*rnd(i+4))+')');g.restore();clouds(T,240,'#26334f',.4);
 g.save();g.translate(W/2,860);g.scale(K[2],K[2]);g.translate(-K[0],-K[1]);
 // ferne Stadt + Berge
 g.save();g.translate(K[0]*.55,0);poly([[-2000,0],[-600,-240],[0,-120],[700,-330],[1500,-140],[2300,-290],[3200,-90],[4200,-250],[5200,0]],'#0e1522');g.restore();
 // Gefaengnis
 rect(-700,-1500,3400,1500,wall);rect(-700,-1512,3400,14,edge);for(let r=0;r<4;r++)for(let i=0;i<13;i++){if(r==0&&i<5)continue;const x=-560+i*245,y=-330-r*300;if(x>1420&&x<1700)continue;rect(x,y,110,150,'#0c1018');for(let k=0;k<4;k++)rect(x+16+k*26,y,5,150,'#2a3447')}
 rect(60,-620,850,620,'#0f1521');glow(480,-560,560,'rgba(150,175,225,.35)');rect(60,-12,850,12,edge);for(let i=0;i<9;i++)rect(80+i*36,-620,7,608,'#2f3a50');rect(60,-330,330,7,'#2f3a50');
 rect(110,-120,270,16,edge);rect(120,-104,8,96,edge);rect(362,-104,8,96,edge);rr(112,-150,86,32,14,'#8b94a6');
 const hole=sm(b,c+.3,T);if(T>c+1.4){const A=1;el(160,-166,26,29,'#d9b98f');el(160,-186,27,13,'#4b3020');line([[148,-164],[154,-162]],'#4b3020',3);line([[164,-162],[172,-164]],'#4b3020',3);g.beginPath();g.moveTo(180,-120);g.quadraticCurveTo(210,-178,290,-160);g.quadraticCurveTo(370,-150,384,-120);g.fillStyle='#46526a';g.fill();if(T>d&&T<e+.3)glow(175,-160,230,'rgba(255,90,80,.55)',sm(d+.6,d+1.1,T)*(.8+.2*Math.sin(T*8)))}
 rect(905,-620,34,620,edge);el(922,-72,20+20*hole,18+58*hole,'#05070c');rect(935,-130,640,130,'#070a10');rect(1440,-1512,200,1512,'#070a10');line([[1500,-1500],[1500,0]],'#39455c',9);line([[1585,-1500],[1585,0]],'#39455c',9);for(let i=0;i<18;i++)rect(1500,-1440+i*82,85,6,'#39455c');
 for(let i=0;i<10;i++){const u=(T*1.4+rnd(i))%1;if(T>b&&T<c)el(895-rnd(i+2)*40,-95+u*u*90,3,3,'#93a1ba')}
 // Turm mit Suchscheinwerfer
 rect(3010,-760,16,760,'#28324a');rect(3090,-760,16,760,'#28324a');rect(2975,-850,166,100,'#28324a');g.save();g.globalCompositeOperation='lighter';g.globalAlpha=.34;g.translate(3058,-800);g.rotate(.75+.45*Math.sin(T*1.1));poly([[0,-8],[0,8],[1900,260],[1900,-260]],lg(0,0,1900,0,[0,'#dfe8ff'],[1,'rgba(0,0,0,0)']));g.restore();glow(3058,-800,150,'rgba(230,238,255,.9)');
 // Boden, Ufer, Wasser
 poly([[-900,0],[3500,0],[3900,70],[4060,150],[4060,900],[-900,900]],'#0b0f18');line([[-900,0],[3500,0],[3900,70],[4060,150]],edge,6);
 const wv=x=>110+9*Math.sin(x*.012+T*1.7)+5*Math.sin(x*.03-T*2.3);g.beginPath();g.moveTo(3960,1400);for(let x=3960;x<9000;x+=25)g.lineTo(x,wv(x));g.lineTo(9000,1400);g.closePath();g.fillStyle=lg(0,100,0,800,[0,'#123050'],[1,'#02050b']);g.fill();g.beginPath();for(let x=3960;x<9000;x+=25)g.lineTo(x,wv(x));g.strokeStyle='#5f86b8';g.lineWidth=5;g.stroke();for(let i=0;i<26;i++){g.globalAlpha=.25;rect(4050+rnd(i)*3400+30*Math.sin(T+i),160+rnd(i+3)*330,70+90*rnd(i+5),3,'#9cc0ee');g.globalAlpha=1}
 // Hauptfigur
 if(T<b-.4)fig(560,-12,1.15,'sit',T);else if(T<b+.2)fig(mix(560,800,sm(b-.4,b+.2,T)),-12,1.15,'sit',T,{to:'dig',k:sm(b-.4,b+.1,T)});else if(T<c+.35)fig(800,-12,1.15,'dig',T);else if(T<d+.4)fig(mix(800,1330,sm(c+.35,d+.4,T)),-14,1.0,'dig',T,{to:'crawl',k:sm(c+.3,c+.6,T)});
 else if(T<e-.05)fig(1535,mix(-20,-1380,sm(d+.6,e,T)),1.1,'climb',T);
 else if(T<f+1.0){const x=key(T,[[e-.05,1640],[e+.5,1900],[f-.3,2080],[f+1,2680]]),m=T<e+.5||T>f-.35;fig(x,-1512,1.2,m?'walk':'stand',T*1.4)}
 else if(T<G-.1){const x=key(T,[[f+1,2720],[f+1.7,2900],[G-.1,3950]]),y=T<f+1.7?mix(-1512,-8,sm(f+1,f+1.7,T)):x>3500?(x-3500)*.18-4:-4;fig(x,y,1.2,T<f+1.7?'climb':'walk',T*1.7)}
 if(T>f&&T<G+2){for(let i=0;i<3;i++){const u=T-f-.1;cop(T<f+1.5?1500+i*150+u*200:2500+i*150+(T-f-1.5)*190,T<f+1.5?-1512:-2,1.1,T*1.5+i,1)}}
 // Floss
 if(T>G-.1){const x=key(T,[[G-.1,4200],[h,5250],[E,5900]]),y=wv(x)-4,fd=1-.75*sm(h+1,E,T);g.save();g.globalAlpha=fd;g.translate(x,y);g.rotate(.05*Math.sin(T*1.6));g.scale(.95,.95);[-105,0,105].forEach((q,i)=>fig(q,-22,.98,'row',T+i*.3,{c:i==1?'#f7f8fb':'#aeb9cd',glow:i==1?1:.4}));line([[60,-70],[150,26]],'#c9a06a',9);line([[-170,-60],[-95,-66]],'#c9a06a',9);rr(-205,-34,400,54,27,'#69775a');rr(-205,-34,400,14,7,'#94a37f');g.restore()}
 g.restore();
 // Nebel zum Schluss + Schlusstext
 fog(T,820,'#6f86ac',.12+.4*sm(h-.5,E,T));const q=TL.scenes.at(-1).caps[0].t0;if(T>q-.1){const A=sm(q,q+.3,T),B=sm(q+1.15,q+1.45,T);g.save();g.textAlign='center';g.globalAlpha=A;g.shadowColor='rgba(255,70,60,.6)';g.shadowBlur=40;txt('ERTRUNKEN?',540,430-(1-A)*30,'900 128px Inter','#ff4b46');g.globalAlpha=B;g.shadowColor='rgba(255,200,90,.7)';txt('ODER FREI?',540,570-(1-B)*30,'900 128px Inter','#f4bd4f');g.restore()}
}
const S={};'abcdefgh'.split('').forEach(k=>S[k]=(t,p)=>world(TL.scenes.find(s=>s.id==k).t0+t));
