// ---------- Space figures: [[S solid:tokens 0]]. Tokens: AB line, >AB vector, ABC area, A point, ^ABC right angle at B; .r color, * dashed ----------
const SD={c:{P:{A:[0,0,0],B:[1,0,0],C:[1,1,0],D:[0,1,0],E:[0,0,1],F:[1,0,1],G:[1,1,1],H:[0,1,1],I:[.5,.5,.5],O:[.5,.5,0],M:[.5,0,0]},F:['ABCD','EFGH','ABFE','DCGH','ADHE','BCGF']},
t:{P:{A:[.5,-.2887,.8165],B:[0,0,0],C:[.5,-.866,0],D:[1,0,0],I:[.25,-.433,0],J:[.75,-.1443,.4082],H:[.5,-.2887,0]},F:['ABC','ACD','ABD','BCD']},
p:{P:{S:[.5,.5,.95],A:[0,0,0],B:[1,0,0],C:[1,1,0],D:[0,1,0],O:[.5,.5,0],I:[1,.5,0]},F:['ABCD','SAB','SBC','SCD','SDA']},
k:{P:{S:[0,0,1],A:[0,0,0],B:[.9,-.5,0],C:[1.25,.13,0],H:[.4369,-.2427,.5146]},F:['ABC','SAB','SBC','SAC']},
lp:{P:{a:[0,0,0],b:[1.3,0,0],c:[1.3,1,0],d:[0,1,0],u:[.1,.4,.5],v:[1.3,.4,.5],p:[.13,.14,0]},T:'abcd.y,uv.r',N:{v:'(d)',p:'P'}},
lc:{P:{a:[0,0,0],b:[1.3,0,0],c:[1.3,1,0],d:[0,1,0],u:[.8,.5,.6],v:[.45,.5,-.5],I:[.609,.5,0],p:[.13,.14,0]},T:'abcd.y,uI.r,Iv.r*,I',N:{u:'(d)',p:'P'}},
li:{P:{a:[0,0,0],b:[1.3,0,0],c:[1.3,1,0],d:[0,1,0],u:[.25,.65,0],v:[1.2,.4,0],p:[.13,.14,0]},T:'abcd.y,uv.r',N:{v:'(d)',p:'P'}},
an:{P:{a:[-.15,0,0],b:[1.45,0,0],c:[1.45,1,0],d:[-.15,1,0],I:[.15,.5,0],A:[1,.5,.65],H:[1,.5,0],u:[1.21,.5,.81],p:[-.02,.14,0]},T:'abcd.y,Iu.r,AH.b,IH.g,^AHI',N:{u:'(d)',p:'P'}},
di:{P:{a:[0,0,0],b:[0,1.2,0],c:[1.2,1.2,0],d:[1.2,0,0],e:[.42,0,.95],f:[.42,1.2,.95],A:[0,.6,0],u:[1.2,.6,0],v:[.42,.6,.95]},T:'abcd.y,abfe.b,ab.k,Au.r,Av.r,^uAb,^vAb',N:{b:'(d)'}},
me:{P:{a:[-.2,-.1,0],b:[1.2,-.1,0],c:[1.2,1,0],d:[-.2,1,0],A:[.5,.45,.65],B:[.5,.45,-.65],I:[.5,.45,0],M:[1,.3,0],p:[-.07,.04,0]},T:'abcd.y,AI.k,IB.k*,MA.r,MB.r,^AIM,I,M',N:{p:'P'}},
pg:{P:{A:[0,0,.2],B:[1,0,.75],C:[1.7,0,.55],D:[.7,0,0]},T:'AB.k,BC.k,CD.k,DA.k'},
tr:{P:{A:[.45,0,.95],B:[0,0,0],C:[1.4,0,.1],I:[.7,0,.05]},T:'AB.k,BC.k,AC.k'},
ij:{P:{O:[0,0,0],x:[-.28,-.95,0],y:[1.25,0,0],z:[0,0,1.05],i:[-.13,-.44,0],j:[.5,0,0],k:[0,0,.5]},T:'Ox.k,Oy.k,Oz.k,>Oi.r,>Oj.b,>Ok.g',N:{x:'x',y:'y',z:'z',i:'i',j:'j',k:'k'}},
mc:{P:{},T:'Ox.k,Oy.k,Oz.k,OA.r,AH.b,HM.g,>OM.o,AB.k*',N:{x:'x',y:'y',z:'z',B:' '}},
kv:{P:{A:[0,0,1],B:[.5,0,1.25],C:[.6,0,.3],D:[0,0,0],m:[-1.6,0,-.3],n:[1.7,0,1.35]},T:'>AB.b,>CD.r',N:{B:'v',D:'u',A:' ',C:' '}},
cp:{P:{u:[-.1,0,.8],v:[1.3,0,.8],w:[.3,-.6,0],x:[.9,.6,0],H:[.6,0,.8],K:[.6,0,0]},T:'uv.b,wx.g,HK.r,^HKx,^KHv',N:{v:'(d)',x:'(d′)',K:'H′'}}};
const SPF=(s,ang)=>{const[k,more='']=s.split(':'),o=SD[k],rot=ang!==undefined,t=(ang||0)*Math.PI/180,q=.36;
const all=Object.values(o.P),mv=i=>{const v=[...new Set((o.F||[]).join(''))];return v.length?v.reduce((u,n)=>u+o.P[n][i],0)/v.length:0},cx=mv(0),cy=mv(1),pj=([x,y,z])=>{if(!rot)return[x+.46*y,-(z+.34*y)];const a=x-cx,b=y-cy,X=a*Math.cos(t)-b*Math.sin(t),Y=a*Math.sin(t)+b*Math.cos(t);return[X,-(z*Math.cos(q)+Y*Math.sin(q))]};
const TK=[...(o.T?o.T.split(','):[]),...(more?more.split(','):[])].map(z=>{const m=z.match(/^([\^>]?)([A-Za-z]+)(?:\.(\w))?(\*?)$/);return{r:m[1]==='^',a:m[1]==='>',n:[...m[2]],c:m[3],d:!!m[4]}});
const V=o.F?[...new Set(o.F.join(''))]:Object.keys(o.P),used=new Set([...V,...TK.flatMap(z=>z.n)]),R={};for(const n of used)R[n]=pj(o.P[n]);
let x0=1/0,x1=-1/0,y0=1/0,y1=-1/0;for(const n of used){const[x,y]=R[n];x0=Math.min(x0,x);x1=Math.max(x1,x);y0=Math.min(y0,y);y1=Math.max(y1,y)}
const S=rot?(k==='c'?150:200):Math.min(236/(x1-x0),188/(y1-y0)),dx=rot?150:150-S*(x0+x1)/2,dy=rot?(k==='c'?190:178):118-S*(y0+y1)/2;for(const n of used)R[n]=[dx+S*R[n][0],dy+S*R[n][1]];
const at=n=>R[n].map(v=>v.toFixed(1)).join(' '),col=c=>c==='y'?'#e8a800':COL[c]||'#171f5c',cr=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],sb=(a,b)=>a.map((v,i)=>v-b[i]),dt=(a,b)=>a.reduce((u,v,i)=>u+v*b[i],0);
let g='',vis=[];const seg=(a,b,c,w,d)=>`<path d="M${at(a)}L${at(b)}" stroke="${c}" stroke-width="${w}" ${d?'stroke-dasharray="6 6"':''} stroke-linecap="round"/>`;
for(const z of TK)if(!z.r&&z.n.length>2)g+=`<path d="M${z.n.map(at).join('L')}Z" fill="${col(z.c)}" fill-opacity=".22" stroke="${col(z.c)}" stroke-width="1.6"/>`;
if(o.F){const m=[0,1,2].map(i=>V.reduce((u,n)=>u+o.P[n][i],0)/V.length),E={};for(let f of o.F){let p=[...f];const N=cr(sb(o.P[p[1]],o.P[p[0]]),sb(o.P[p[2]],o.P[p[0]]));if(dt(N,sb(o.P[p[0]],m))<0)p.reverse();
let ar=0;p.forEach((n,i)=>{const a=R[n],b=R[p[(i+1)%p.length]];ar+=a[0]*b[1]-a[1]*b[0]});const v=ar<-1;if(v)vis.push([o.P[p[0]],N]);p.forEach((n,i)=>{const e=[n,p[(i+1)%p.length]].sort().join('');E[e]=E[e]||v})}
for(const e in E)g+=seg(e[0],e[1],'#171f5c',2.1,!E[e])}
for(const z of TK)if(!z.r&&z.n.length===2){const[a,b]=z.n,on=!o.F||vis.some(([p,N])=>[a,b].every(n=>Math.abs(dt(N,sb(o.P[n],p)))<.002));g+=seg(a,b,col(z.c),3.6,z.d||!on);if(z.a){const[x,y]=R[b],[u,w]=R[a],l=Math.hypot(x-u,y-w)||1,i=(x-u)/l,j=(y-w)/l;g+=`<path d="M${x} ${y}L${x-13*i+6*j} ${y-13*j-6*i}L${x-13*i-6*j} ${y-13*j+6*i}Z" fill="${col(z.c)}"/>`}}
for(const z of TK)if(z.r){const[a,b,c]=z.n,u=n=>{const v=sb(o.P[n],o.P[b]),l=Math.sqrt(dt(v,v));return v.map(w=>w/l*.11)},p=u(a),r=u(c),B=o.P[b],F=v=>{const w=pj(v);return[(dx+S*w[0]).toFixed(1),(dy+S*w[1]).toFixed(1)].join(' ')};g+=`<path d="M${F(B.map((v,i)=>v+p[i]))}L${F(B.map((v,i)=>v+p[i]+r[i]))}L${F(B.map((v,i)=>v+r[i]))}" stroke="#d42f3c" stroke-width="2"/>`}
const mx=[...used].reduce((u,n)=>u+R[n][0],0)/used.size,my=[...used].reduce((u,n)=>u+R[n][1],0)/used.size;
for(const n of used){const lab=(o.N||{})[n]||(/[A-Z]/.test(n)?n:'');if(TK.some(z=>z.n.length===1&&z.n[0]===n)||(!V.includes(n)&&/[A-Z]/.test(n)))g+=`<circle cx="${R[n][0]}" cy="${R[n][1]}" r="4.5" fill="#e8630a" stroke="none"/>`;if(!lab)continue;
let ux=R[n][0]-mx,uy=R[n][1]-my;const l=Math.hypot(ux,uy);if(n==='p')ux=uy=0;else if(l<14){ux=.8;uy=-.6}else{ux/=l;uy/=l}const X=R[n][0]+ux*(lab.length>2?24:15),Y=R[n][1]+uy*15+6;g+=['hw',''].map(c=>`<text x="${X.toFixed(1)}" y="${Y.toFixed(1)}" text-anchor="middle" class="lb ${c}">${lab}</text>`).join('')}
return `<svg class="fig" style="max-width:340px" viewBox="0 ${rot||k==='an'?0:(dy+S*y0-32).toFixed(0)} 300 ${rot||k==='an'?236:(S*(y1-y0)+64).toFixed(0)}" role="img" aria-label="Space figure"><g fill="none">${g}</g></svg>`};
