// Zeichen-Bibliothek, Figuren, Untertitel, render(T). Szenen kommen aus folgen/<x>/scenes.js (const HIT, const S)
const W=1080,H=1920,cv=document.getElementById('c'),g=cv.getContext('2d');let TL;
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),sm=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)},mix=(a,b,t)=>a+(b-a)*t;
const rnd=s=>{let x=Math.sin(s*127.1+311.7)*43758.5453;return x-Math.floor(x)};
const lg=(x0,y0,x1,y1,...s)=>{const q=g.createLinearGradient(x0,y0,x1,y1);s.forEach(([o,c])=>q.addColorStop(o,c));return q};
const rg=(x,y,r,...s)=>{const q=g.createRadialGradient(x,y,0,x,y,r);s.forEach(([o,c])=>q.addColorStop(o,c));return q};
const rect=(x,y,w,h,f)=>{g.fillStyle=f;g.fillRect(x,y,w,h)};
const poly=(p,f)=>{g.beginPath();p.forEach(([x,y],i)=>i?g.lineTo(x,y):g.moveTo(x,y));g.closePath();g.fillStyle=f;g.fill()};
const glow=(x,y,r,c,a=1)=>{g.save();g.globalCompositeOperation='lighter';g.globalAlpha=a;g.fillStyle=rg(x,y,r,[0,c],[1,'rgba(0,0,0,0)']);g.fillRect(x-r,y-r,2*r,2*r);g.restore()};
const cam=(z,x,y,f)=>{g.save();g.translate(W/2,H/2);g.scale(z,z);g.translate(-W/2+x,-H/2+y);f();g.restore()};
const flick=t=>.88+.07*Math.sin(t*11)+.05*Math.sin(t*23.7+1);
// noise tiles
const tiles=[...Array(5)].map((_,k)=>{const c=document.createElement('canvas');c.width=c.height=270;const q=c.getContext('2d'),d=q.createImageData(270,270);for(let i=0;i<d.data.length;i+=4){const v=rnd(i*.37+k*91)*255;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=255}q.putImageData(d,0,0);return c});
function sky(a,b,c){rect(-200,-200,W+400,H+400,lg(0,0,0,H*.75,[0,a],[.65,b],[1,c]))}
function stars(n=90){for(let i=0;i<n;i++){g.globalAlpha=.15+.5*rnd(i+9);rect(rnd(i)*W,rnd(i+300)*800,2+2*rnd(i+5),2+2*rnd(i+5),'#cfe0ff')}g.globalAlpha=1}
function moon(x,y,r,c='#e8eefb',h='rgba(120,150,210,.5)'){glow(x,y,r*5,h);g.fillStyle=c;g.beginPath();g.arc(x,y,r,0,7);g.fill();g.fillStyle='rgba(60,80,120,.16)';[[-.3,-.2,.25],[.25,.15,.3],[-.1,.45,.18],[.35,-.4,.13]].forEach(([a,b,s])=>{g.beginPath();g.arc(x+a*r,y+b*r,s*r,0,7);g.fill()})}
function clouds(t,y,c,a){g.save();g.globalAlpha=a;for(let i=0;i<9;i++){const x=((rnd(i+40)*1700+t*(14+10*rnd(i)))%1700)-300,yy=y+rnd(i+70)*260;g.save();g.translate(x,yy);g.scale(1,.24);g.fillStyle=rg(0,0,340,[0,c],[1,'rgba(0,0,0,0)']);g.fillRect(-340,-340,680,680);g.restore()}g.restore()}
function pine(x,y,h,c,s){const w=h*.36;g.fillStyle=c;g.fillRect(x-h*.02,y-h*.1,h*.04,h*.12);g.beginPath();g.moveTo(x,y-h);const n=8;for(let i=1;i<=n;i++){const f=i/n,yy=y-h+h*.95*f,ww=w*f*(.75+.4*rnd(s+i));g.lineTo(x+ww/2,yy);g.lineTo(x+ww*.24,yy-h*.022)}g.lineTo(x,y-h*.04);for(let i=n;i>=1;i--){const f=i/n,yy=y-h+h*.95*f,ww=w*f*(.75+.4*rnd(s+i+20));g.lineTo(x-ww*.24,yy-h*.022);g.lineTo(x-ww/2,yy)}g.closePath();g.fill()}
function forest(y,h,c,s,n=22,am=40){for(let i=0;i<n;i++){const x=-80+(W+160)*(i+.6*rnd(s+i))/n;pine(x,y+am*Math.sin(x*.006+s),h*(.6+.6*rnd(s+i+50)),c,s+i*3)}}
function hill(y,am,s,f){g.beginPath();g.moveTo(-200,H+200);for(let x=-200;x<=W+200;x+=30)g.lineTo(x,y+am*Math.sin(x*.004+s)+am*.3*Math.sin(x*.011+s*2));g.lineTo(W+200,H+200);g.fillStyle=f;g.fill()}
function bare(x,y,l,a,w,s,c,d=0){if(d>6||l<8)return;const x2=x+Math.cos(a)*l,y2=y+Math.sin(a)*l;g.strokeStyle=c;g.lineWidth=w;g.lineCap='round';g.beginPath();g.moveTo(x,y);g.lineTo(x2,y2);g.stroke();const k=2+(rnd(s)>.6);for(let i=0;i<k;i++)bare(x2,y2,l*(.62+.2*rnd(s+i+1)),a+(i-(k-1)/2)*.75+(rnd(s+i*7)-.5)*.5,w*.64,s*1.7+i*13+1,c,d+1)}
function fog(t,y,c,a){g.save();g.globalAlpha=a;for(let i=0;i<8;i++){const x=((rnd(i+11)*1900+t*(22+26*rnd(i+3)))%1900)-400;g.save();g.translate(x,y+rnd(i+77)*220);g.scale(1,.28);g.fillStyle=rg(0,0,470,[0,c],[1,'rgba(0,0,0,0)']);g.fillRect(-470,-470,940,940);g.restore()}g.restore()}
function snow(t,n=130,w=60){g.fillStyle='#e9f1ff';for(let i=0;i<n;i++){const z=.35+rnd(i+1),y=(rnd(i+500)*2000+t*150*z)%2000-40,x=(rnd(i+900)*1200+t*w*z+22*Math.sin(t*1.3+i))%1200-60;g.globalAlpha=.25+.45*(z-.35);g.beginPath();g.arc(x,y,1.6+3.6*z*z,0,7);g.fill()}
for(let i=0;i<7;i++){const y=(((i*.377)%1)*2200+t*430)%2200-100,x=(((i*.618)%1)*1300+t*170)%1300-100;g.globalAlpha=.13;g.beginPath();g.arc(x,y,17+14*rnd(i),0,7);g.fill()}g.globalAlpha=1}
const AM='#ffb648';
function win(x,y,w,h,l,t,fig=0){ // window
 rect(x-6,y-6,w+12,h+12,'#0a0d14');rect(x,y,w,h,'#141c2a');if(l>0){g.globalAlpha=l*flick(t);rect(x,y,w,h,lg(x,y,x,y+h,[0,'#ffd98a'],[1,'#e8861f']));g.globalAlpha=1;
 if(fig>0){g.save();g.beginPath();g.rect(x,y,w,h);g.clip();g.fillStyle='#120a06';g.globalAlpha=fig;g.beginPath();g.ellipse(x+w/2,y+h*.45,w*.17,h*.19,0,0,7);g.fill();g.beginPath();g.ellipse(x+w/2,y+h*1.12,w*.4,h*.5,0,0,7);g.fill();rect(x+w*.27,y+h*.29,w*.46,h*.05,'#120a06');rect(x+w*.36,y+h*.14,w*.28,h*.17,'#120a06');g.restore()}
 glow(x+w/2,y+h/2,w*3.2,'rgba(255,150,50,.5)',l*flick(t))}
 rect(x+w/2-3,y,6,h,'#0a0d14');rect(x,y+h*.42,w,6,'#0a0d14');rect(x-10,y+h+5,w+20,9,'#c9d6ea')}
// farmhouse front, base at (x,y), scale s; L = [attic, 6 windows]
function house(x,y,s,t,L=[],fig=0,o={}){g.save();g.translate(x,y);g.scale(s,s);const wall=o.wall||'#2a3447',wd=o.wd||'#171e2c',sn=o.sn||'#b9c9e2';
 rect(250,-250,330,250,lg(0,-250,0,0,[0,wd],[1,'#0b0f18']));poly([[230,-240],[290,-400],[600,-400],[610,-240]],'#10151f');poly([[236,-258],[288,-404],[600,-404],[606,-258]],sn);for(let i=0;i<9;i++)rect(262+i*36,-238,3,238,'rgba(0,0,0,.4)');rect(370,-190,120,190,'#070a10');
 rect(-250,-330,500,330,lg(0,-330,0,0,[0,wall],[1,'#121826']));poly([[-250,-328],[0,-640],[250,-328]],lg(0,-640,0,-328,[0,'#10151f'],[1,wd]));for(let i=-6;i<7;i++){const h=312*(1-Math.abs(i*38)/250);if(h>0)rect(i*38,-328-h,3,h,'rgba(0,0,0,.35)')}
 rect(95,-690,62,170,'#1a202d');rect(88,-700,76,20,sn);
 poly([[-300,-280],[-280,-262],[0,-622],[280,-262],[300,-280],[0,-676]],sn);poly([[-280,-262],[-270,-250],[0,-598],[270,-250],[280,-262],[0,-622]],'#0a0d14');
 rect(-250,-336,500,10,'#0a0d14');
 win(-36,-492,72,86,L[0]||0,t,fig);[[-205,-285],[-36,-285],[133,-285],[-205,-140],[133,-140],[70,-140]].slice(0,5).forEach(([a,b],i)=>win(a,b,62,80,L[i+1]||0,t+i*3));
 rect(-48,-152,96,152,'#07090e');rect(-40,-144,80,144,o.door||'#1d1510');if(L[6]){g.globalAlpha=L[6]*flick(t);rect(-40,-144,80,144,lg(0,-144,0,0,[0,'#ffd98a'],[1,'#d8751a']));g.globalAlpha=1;glow(0,-70,240,'rgba(255,150,50,.5)',L[6])}
 rect(-270,-10,860,26,sn);g.restore()}
// person silhouette; feet at x,y ; h height
function man(x,y,h,o={}){const c=o.c||'#05070b',p=o.walk==null?0:Math.sin(o.walk),d=o.dir||1;if(o.lamp)glow(x+41*h/200*d,y-75*h/200,h*1.25,'rgba(255,160,60,.6)',flick(o.t||0));g.save();g.translate(x,y);g.scale(h/200*d,h/200);g.fillStyle=c;g.strokeStyle=c;g.lineCap='round';
 g.lineWidth=17;g.beginPath();g.moveTo(-6,-85);g.lineTo(-7-p*18,-4);g.moveTo(7,-85);g.lineTo(8+p*18,-4);g.stroke();g.lineWidth=12;g.beginPath();g.moveTo(-7-p*18,-4);g.lineTo(3-p*18,-3);g.moveTo(8+p*18,-4);g.lineTo(19+p*18,-3);g.stroke();
 if(o.woman){g.beginPath();g.moveTo(-14,-152);g.quadraticCurveTo(-26,-95,-37-p*3,-20);g.lineTo(37+p*3,-20);g.quadraticCurveTo(24,-95,14,-152);g.fill();g.beginPath();g.ellipse(0,-172,17,20,0,0,7);g.fill();g.beginPath();g.moveTo(-17,-176);g.quadraticCurveTo(-28,-150,-18,-140);g.lineTo(12,-148);g.fill();
 g.lineWidth=11;g.beginPath();g.moveTo(8,-142);g.lineTo(24,-88);g.stroke();g.fillRect(6,-88,46,32);g.lineWidth=4;g.strokeRect(20,-96,18,10)}
 else{g.beginPath();g.moveTo(-26,-146);g.quadraticCurveTo(0,-162,26,-146);g.lineTo(31+p*3,-52);g.lineTo(-31-p*3,-52);g.fill();g.beginPath();g.ellipse(0,-172,15,18,0,0,7);g.fill();if(!o.nohat){g.beginPath();g.ellipse(0,-181,29,5,0,0,7);g.fill();g.beginPath();g.roundRect(-16,-203,32,22,6);g.fill()}
 g.lineWidth=13;g.beginPath();g.moveTo(-23,-140);g.lineTo(-30+p*10,-82);g.moveTo(23,-140);g.lineTo(o.lamp?40:30-p*10,o.lamp?-100:-82);g.stroke();
 if(o.lamp){g.lineWidth=3;g.strokeRect(34,-98,14,12);rect(33,-86,17,22,'#ffca6a');rect(31,-64,21,5,c)}}
 g.restore();if(o.lamp)glow(x+41*h/200*d,y-75*h/200,h*.22,'rgba(255,170,70,.7)',flick(o.t||0))}
function planks(x,y,w,h,n,c1,c2,s=0){for(let i=0;i<n;i++){const v=rnd(i+s);rect(x+i*w/n,y,w/n-3,h,v>.5?c1:c2);g.globalAlpha=.25;for(let k=0;k<4;k++)rect(x+i*w/n+rnd(i*9+k+s)*(w/n-6),y+rnd(i*5+k)*h*.4,2,h*(.3+.5*rnd(k+i)),'#000');g.globalAlpha=1}}
function dust(t,n=60,c='#ffe3b0'){g.fillStyle=c;for(let i=0;i<n;i++){g.globalAlpha=.1+.4*rnd(i+4)*(.5+.5*Math.sin(t*1.5+i));g.beginPath();g.arc((rnd(i)*1100+t*13*(rnd(i+2)-.3)+1100)%1100,(rnd(i+80)*1900-t*16*rnd(i+3)+3800)%1900,1.5+3*rnd(i+8),0,7);g.fill()}g.globalAlpha=1}
const NS=['#050a18','#12213e','#2c4468'];
const fp=(x,y,s,a,f)=>{g.save();g.translate(x,y);g.scale(s*f,s*.62);g.rotate(a);g.globalAlpha=.9;g.fillStyle='#1b2c49';g.beginPath();g.ellipse(0,-16,11,20,0,0,7);g.fill();g.beginPath();g.ellipse(0,17,8,10,0,0,7);g.fill();g.globalAlpha=.7;g.strokeStyle='#dfeaff';g.lineWidth=2.5;g.beginPath();g.ellipse(1,-15,12,22,0,-.4,1.8);g.stroke();g.restore()};

const txt=(s,x,y,f,c,al='center')=>{g.font=f;g.textAlign=al;g.fillStyle=c;g.fillText(s,x,y)};
const rr=(x,y,w,h,r,f)=>{g.beginPath();g.roundRect(x,y,w,h,r);g.fillStyle=f;g.fill()};
const line=(p,c,w)=>{g.strokeStyle=c;g.lineWidth=w;g.lineCap=g.lineJoin='round';g.beginPath();p.forEach(([x,y],i)=>i?g.lineTo(x,y):g.moveTo(x,y));g.stroke()};
const el=(x,y,a,b,f,r=0)=>{g.beginPath();g.ellipse(x,y,a,b,r,0,7);g.fillStyle=f;g.fill()};
const rain=(t,n=130,a=.35,dx=.25)=>{g.strokeStyle='#bcd0ee';g.lineWidth=2.5;for(let i=0;i<n;i++){const y=(rnd(i+3)*2200+t*2300*(.7+.5*rnd(i)))%2200-150,x=(rnd(i+200)*1500-y*dx+400)%1500-150,l=50+60*rnd(i+8);g.globalAlpha=a*(.3+.7*rnd(i+5));g.beginPath();g.moveTo(x,y);g.lineTo(x-l*dx,y+l);g.stroke()}g.globalAlpha=1};
// Cooper bust, center x, chin at y, scale
function coop(x,y,s,o={}){g.save();g.translate(x,y);g.scale(s*(o.flip?-1:1),s);const sk=o.sk||'#c99b78',sd=o.sd||'#8f6448';
 g.beginPath();g.moveTo(-250,420);g.quadraticCurveTo(-240,120,-90,75);g.lineTo(90,75);g.quadraticCurveTo(240,120,250,420);g.closePath();g.fillStyle=lg(-250,0,250,0,[0,'#0c0f16'],[.6,'#272d3a'],[1,'#12151d']);g.fill();
 poly([[-60,60],[60,60],[42,240],[0,300],[-42,240]],'#e8e6df');rect(-48,-40,96,120,sd);poly([[-50,62],[0,110],[-34,140],[-72,70]],'#f6f4ee');poly([[50,62],[0,110],[34,140],[72,70]],'#f6f4ee');
 poly([[-17,104],[17,104],[12,132],[24,270],[0,306],[-24,270],[-12,132]],'#0a0b0f');rect(-20,190,44,7,'#d8b04a');poly([[-90,72],[-60,60],[-6,300],[-30,420],[-140,190]],'#1a1f2a');poly([[90,72],[60,60],[6,300],[30,420],[140,190]],'#1d2330');
 el(-100,-130,16,30,sd);el(100,-130,16,30,sk);g.beginPath();g.moveTo(-98,-210);g.quadraticCurveTo(-104,-60,-58,-14);g.quadraticCurveTo(0,28,58,-14);g.quadraticCurveTo(104,-60,98,-210);g.closePath();g.fillStyle=lg(-100,0,100,0,[0,sd],[.45,sk],[1,'#ddb18c']);g.fill();
 rect(-93,-240,186,36,'#15100e');g.fillStyle='#15100e';g.beginPath();g.moveTo(-106,-140);g.quadraticCurveTo(-130,-290,-10,-292);g.quadraticCurveTo(128,-290,106,-140);g.lineTo(94,-190);g.quadraticCurveTo(60,-225,-40,-232);g.quadraticCurveTo(-82,-215,-94,-180);g.closePath();g.fill();line([[-44,-234],[-20,-284]],'#3a302b',4);
 poly([[-4,-125],[8,-125],[17,-78],[-9,-76]],sd);line(o.smile?[[-30,-42],[0,-34],[34,-50]]:[[-28,-40],[30,-42]],'#6d3f30',7);
 [[-46],[46]].forEach(([q])=>{g.beginPath();g.roundRect(q-42,-164,84,54,[12,12,28,28]);g.fillStyle='#07080b';g.fill();g.globalAlpha=.3+.15*Math.sin((o.t||0)*1.3);poly([[q-28,-158],[q-6,-158],[q-22,-118],[q-34,-124]],'#a9c4ee');g.globalAlpha=1});rect(-8,-156,16,9,'#07080b');line([[-88,-152],[-102,-146]],'#07080b',8);line([[88,-152],[102,-146]],'#07080b',8);g.restore()}
// woman flight attendant bust
function lady(x,y,s,o={}){g.save();g.translate(x,y);g.scale(s*(o.flip?-1:1),s);el(0,-120,132,165,'#7a3f22');rect(-128,-120,256,130,'#7a3f22');g.beginPath();g.moveTo(-190,420);g.quadraticCurveTo(-190,120,-70,80);g.lineTo(70,80);g.quadraticCurveTo(190,120,190,420);g.fillStyle='#a8202c';g.fill();rect(-34,-30,68,120,'#c08a68');poly([[-60,76],[0,150],[60,76],[34,66],[-34,66]],'#f4efe6');
 el(0,-110,84,112,'#e3b08c');g.beginPath();g.moveTo(-92,-110);g.quadraticCurveTo(-70,-240,10,-226);g.quadraticCurveTo(96,-220,94,-100);g.quadraticCurveTo(60,-190,-20,-190);g.quadraticCurveTo(-70,-170,-92,-110);g.fillStyle='#8a4a29';g.fill();rr(-74,-268,148,54,22,'#a8202c');rect(-10,-258,20,20,'#e6bf55');
 const wide=o.shock||0,bl=(o.t%3.1)<.12?.15:1;[-34,34].forEach(q=>{el(q,-112,17,(11+7*wide)*bl,'#fff');el(q+(o.look||0)*6,-112,7,8*bl,'#2b1a12');line([[q-19,-142-10*wide],[q+17,-143-10*wide]],'#5a2f1a',6)});line([[2,-96],[8,-74],[-4,-72]],'#b97a5a',4);if(wide>.3)el(0,-42,12,16*wide,'#7d1f26');else line([[-22,-46],[0,-37],[22,-46]],'#b3262f',8);g.restore()}
// 727 side view facing left(dir 1), centered; o.stairs, o.lights
function plane(x,y,s,o={}){g.save();g.translate(x,y);g.scale(s*(o.flip?-1:1),s);if(o.rot)g.rotate(o.rot);const A=o.a||'#d9e0ea',B=o.b||'#6d7c94';
 poly([[300,-50],[400,-215],[490,-215],[450,-20]],lg(300,0,490,0,[0,'#b3222d'],[1,'#7e141d']));poly([[385,-228],[520,-240],[535,-222],[400,-208]],A);
 g.beginPath();g.moveTo(-500,12);g.quadraticCurveTo(-485,-52,-380,-56);g.lineTo(330,-56);g.quadraticCurveTo(460,-50,520,-22);g.quadraticCurveTo(420,28,300,46);g.lineTo(-400,46);g.quadraticCurveTo(-490,42,-500,12);g.fillStyle=lg(0,-56,0,46,[0,A],[.5,'#aab6c8'],[1,B]);g.fill();rect(-440,-6,870,9,'#b3222d');
 poly([[-468,-22],[-432,-40],[-408,-40],[-408,-20]],'#16202f');for(let i=0;i<19;i++)rr(-360+i*34,-32,16,20,5,o.lit===0?'#26364d':'#ffd383');
 rr(270,-52,170,46,22,'#8794a9');rr(262,-46,22,34,10,'#1c2432');poly([[-90,22],[90,22],[250,92],[180,96]],'#77869d');if(o.stairs){poly([[352,34],[392,28],[470,28+92*o.stairs],[448,34+100*o.stairs]],'#39455a');glow(385,42,70,'rgba(255,190,90,.8)',o.stairs)}
 if(o.gear){[[-360],[60],[90]].forEach(([q])=>{rect(q-4,40,8,44,'#39455a');el(q,92,17,17,'#0c1017')})}g.restore();if((o.t*1.4)%1<.13&&!o.gear)glow(x+(o.flip?-450:450)*s,y-215*s,130*s+30,'rgba(255,60,50,.95)')}
function faller(x,y,s,r,o={}){g.save();g.translate(x,y);g.rotate(r);g.scale(s,s);const c=o.c||'#05070c';line([[0,-20],[-60,-66]],c,17);line([[0,-20],[62,-60]],c,17);line([[-8,40],[-42,100],[-26,140]],c,20);line([[8,40],[40,92],[72,120]],c,20);rr(-26,-42,52,96,18,c);el(0,-66,19,22,c);rr(-34,-30,68,58,12,'#3b4a3a');rr(-22,34,44,30,6,'#c8b98c');line([[4,-38],[14+6*Math.sin((o.t||0)*20),-92]],'#0b0d12',9);g.restore()}
const bill=(x,y,s,r,a=1)=>{g.save();g.translate(x,y);g.rotate(r);g.scale(s,s*a);rect(-60,-27,120,54,'#9db58d');g.strokeStyle='#3f5b3c';g.lineWidth=4;g.strokeRect(-53,-20,106,40);el(0,0,15,17,'#5c7a56');txt('20',-38,8,'22px Anton','#3f5b3c');txt('20',38,8,'22px Anton','#3f5b3c');g.restore()};
const NG=['#040814','#0e1c38','#25406a'];
function clouds2(t,sp,y0,n,c1,c2,k=0){for(let i=0;i<n;i++){const x=((rnd(i+k)*1900+t*sp*(.7+.6*rnd(i+k+4)))%1900)-400,y=y0+rnd(i+k+9)*260,s=.7+rnd(i+k+2);[[0,0,130],[110,20,95],[-115,24,90],[45,-50,95],[-50,-38,85]].forEach(([a,b,r])=>el(x+a*s,y+b*s,r*s,r*s*.62,lg(0,y-90*s,0,y+90*s,[0,c1],[1,c2])))}}
function cabinBg(t){rect(-99,-99,1300,2150,lg(0,0,0,1500,[0,'#3a4a5e'],[.5,'#5b6d80'],[1,'#26313f']));poly([[-99,-99],[1200,-99],[1200,250],[-99,330]],'#2a3646');for(let i=0;i<4;i++){const x=70+i*290;rr(x,480,150,215,64,'#93a3b4');rr(x+16,498,118,178,52,lg(0,498,0,676,[0,'#0c1830'],[1,'#3b5a88']));g.save();g.beginPath();g.roundRect(x+16,498,118,178,52);g.clip();for(let k=0;k<3;k++)el(((rnd(k+i)*300+t*170)%300)-60+x,560+k*45,70,20,'rgba(190,210,240,.35)');g.restore()}glow(540,240,700,'rgba(255,215,150,.28)')}
const seat=(x,y,s,c='#31557a')=>{g.save();g.translate(x,y);g.scale(s,s);rr(-150,-330,300,560,60,lg(-150,0,150,0,[0,c],[1,'#17293f']));rr(-105,-300,210,110,34,'#d9dde2');rr(-190,20,56,250,24,'#1d2c40');rr(134,20,56,250,24,'#1d2c40');g.restore()};
function caption(T){for(const s of TL.scenes)for(const c of s.caps){if(T<c.t0-.03||T>c.t1+.12)continue;
 // group words into chunks of <=3, time by letters
 let hl=false;const ws=c.text.split(' ').map(w=>{const st=w.startsWith('*');if(st)hl=true;const h=hl;if(/\*[.,:?!]?$/.test(w))hl=false;w=w.replace(/\*/g,'');return{w:w.toUpperCase(),o:w,h,n:w.length+1.5}});
 const tot=ws.reduce((a,w)=>a+w.n,0);let a=0;ws.forEach(w=>{w.t=c.t0+(c.t1-c.t0)*a/tot;a+=w.n});const ch=[];let cur=[],len=0;ws.forEach(w=>{if(cur.length&&(/[.?!:“]$/.test(cur.at(-1).w)&&!/^\d/.test(cur.at(-1).w)||cur.length>=3||len+w.w.length>17)){ch.push(cur);cur=[];len=0}cur.push(w);len+=w.w.length});ch.push(cur);for(let i=1;i<ch.length;i++)if(ch[i].length==1&&ch[i-1].length>2&&!/[.?!:]$/.test(ch[i-1].at(-1).w))ch[i].unshift(ch[i-1].pop());
 let k=0;ch.forEach((q,i)=>{if(T>=q[0].t-.03)k=i});const q=ch[k],age=T-q[0].t+.03,sc=1+.16*(1-sm(0,.13,age));
 const kl=typeof STYLE!='undefined'&&STYLE.klein;
 if(kl){let f=66;const FN=()=>g.font='800 '+f+'px Inter',L=q.map(w=>({...w,w:w.o}));FN();const sp=17;let wd=L.reduce((a,w)=>a+g.measureText(w.w).width,0)+sp*(L.length-1);if(wd>880){f*=880/wd;FN();wd=880}g.save();g.textAlign='left';let x=W/2-wd/2;L.forEach(w=>{const a=cl((T-w.t+.05)/.12);g.globalAlpha=.38+.62*a;g.shadowColor='rgba(0,0,0,.9)';g.shadowBlur=18;g.fillStyle=w.h&&a>0?STYLE.akzent||'#ff4b46':'#fff';g.fillText(w.w,x,1430);x+=g.measureText(w.w).width+sp});g.restore();return}
 let fs=112;g.font=fs+'px Anton';const sp=26;let wd=q.reduce((a,w)=>a+g.measureText(w.w).width,0)+sp*(q.length-1);if(wd>860){fs*=860/wd;g.font=fs+'px Anton';wd=860}
 g.save();g.translate(W/2,1405);g.scale(sc,sc);g.textAlign='left';g.lineJoin='round';let x=-wd/2;q.forEach(w=>{g.lineWidth=22;g.strokeStyle='rgba(0,0,0,.92)';g.strokeText(w.w,x,0);g.fillStyle=w.h?'#ff3b3f':'#fff';g.globalAlpha=T>=w.t-.05?1:.5;g.fillText(w.w,x,0);g.globalAlpha=1;x+=g.measureText(w.w).width+sp*fs/112});g.restore();return}}
function render(T){g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.globalCompositeOperation='source-over';rect(0,0,W,H,'#000');const s=TL.scenes.find(s=>T<s.t1)||TL.scenes.at(-1),t=T-s.t0,d=s.t1-s.t0;
 g.save();const hit=HIT.includes(s.id)?Math.exp(-t*7)*16:0;g.translate(hit*Math.sin(t*70),hit*Math.cos(t*61));S[s.id](t,cl(t/d));g.restore();g.globalAlpha=1;
 rect(0,0,W,H,rg(W/2,H*.46,1180,[0,'rgba(0,0,0,0)'],[.55,'rgba(0,0,0,.12)'],[1,'rgba(0,0,0,.6)']));
 const f=Math.round(T*24);g.save();g.globalCompositeOperation='overlay';g.globalAlpha=.13;const m=tiles[(f>>1)%5];for(let y=0;y<H;y+=540)for(let x=0;x<W;x+=540)g.drawImage(m,x,y,540,540);g.restore();
 if(T>.1&&s.id!='hook'||t>0){const k=Math.exp(-t*16);if(s.t0>0&&k>.03&&!(typeof STYLE!='undefined'&&STYLE.fluss)){g.globalAlpha=k*.7;rect(0,0,W,H,'#000');g.globalAlpha=1}}
 caption(T)}
