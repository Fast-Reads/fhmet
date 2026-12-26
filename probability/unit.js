/*PROB-START  Unit: Probability. Made by probability/build.py. Do not edit here. */
C[0].u.push({k:9,n:'Probability',l:['Events and sets','Counting: n!, nPr, nʳ','Groups and anagrams','Rules of probability','Draws and trees','Tables and “given that”']});
// Figures: v<mask> Venn (1 only A, 2 both, 4 only B, 8 outside), n<a,b,c,d> numbers in the 4 parts, sub, dis, x<boxes;under>, t<letters+numbers> tree, b<rows;columns;numbers...> table
const PT=(s,x,y,z=17,c='#171f5c',a='middle')=>`<text x="${x}" y="${y}" text-anchor="${a}" style="font:600 ${z}px Plex,system-ui,sans-serif;fill:${c};stroke:none">${s}</text>`;
const VN={1:'M150 45.6A55 55 0 1 0 150 130.4A55 55 0 0 1 150 45.6Z',2:'M150 45.6A55 55 0 0 1 150 130.4A55 55 0 0 1 150 45.6Z',4:'M150 45.6A55 55 0 1 1 150 130.4A55 55 0 0 0 150 45.6Z',8:'M20 8H280V168H20ZM150 45.6A55 55 0 1 0 150 130.4A55 55 0 1 0 150 45.6Z'};
const PSV=(h,l,g)=>`<svg class="fig" style="max-width:340px" viewBox="0 0 300 ${h}" role="img" aria-label="${l}">${g}</svg>`;
const PFIG=(p,q_)=>{const k=p[0],r=p.slice(1),R='<rect x="20" y="8" width="260" height="160" fill="none" stroke="#5b606b" stroke-width="2"/>',ci=(x,y,q)=>`<circle cx="${x}" cy="${y}" r="${q}" fill="none" stroke="#171f5c" stroke-width="2.4"/>`;
if(p==='sub')return PSV(176,'B is inside A',R+`<circle cx="150" cy="96" r="30" fill="#fbc455" stroke="none"/>`+ci(150,88,66)+ci(150,96,30)+PT('A',94,40,19,'#1f56d6')+PT('B',150,102,19,'#d42f3c'));
if(p==='dis')return PSV(176,'A and B do not touch',R+ci(95,88,46)+ci(205,88,46)+PT('A',95,95,19,'#1f56d6')+PT('B',205,95,19,'#d42f3c'));
if(k==='v'||k==='n'){const m=k==='v'?+r:0,n=k==='n'?r.split(','):[],s=[1,2,4,8].filter(i=>m&i).map(i=>`<path d="${VN[i]}" fill="#fbc455" fill-rule="evenodd" stroke="none"/>`).join('');
return PSV(176,k==='v'?'Venn diagram with a colored part':'Venn diagram with numbers',s+R+ci(115,88,55)+ci(185,88,55)+PT('A',62,40,19,'#1f56d6')+PT('B',238,40,19,'#d42f3c')+(n.length?[[92,95],[150,95],[208,95],[262,158]].map(([x,y],i)=>n[i]?PT(n[i],x,y,18):'').join(''):''))}
if(k==='x'){const[a,b]=r.split(';').map(z=>z.split(',')),n=a.length,w=Math.min(54,270/n),x0=150-n*w/2;return PSV(b?86:58,'Boxes',a.map((z,i)=>`<rect x="${x0+i*w}" y="6" width="${w}" height="44" fill="none" stroke="#1f56d6" stroke-width="2.4"/>`+PT(z==='_'?'':z,x0+i*w+w/2,35,20)+(b?PT(b[i],x0+i*w+w/2,76,18,'#d42f3c')+(i?PT('×',x0+i*w,76,16,'#5b606b'):''):'')).join(''))}
if(k==='t'){const[q,rep]=r.split(';'),L=q.split(',').map(z=>[z[0],+z.slice(1)]),n=L.length,st=26,H=n*n*st+(n-1)*12+14;let g='';const yy=(i,j)=>20+i*(n*st+12)+j*st;
L.forEach(([a,c],i)=>{const y=(yy(i,0)+yy(i,n-1))/2;g+=`<path d="M16 ${H/2}L96 ${y}" stroke="#5b606b" stroke-width="2"/>`+PT(c,y>H/2+4?48:62,H/2+(y-H/2)*(y>H/2+4?.4:.575)+(y>H/2+4?22:-6),16,'#d42f3c')+PT(a,110,y+6,18);
L.forEach(([b,d],j)=>{const v=rep?d:d-(i===j),y2=yy(i,j);g+=`<path d="M124 ${y}L236 ${y2}" stroke="#5b606b" stroke-width="2"/><rect x="185" y="${y+(y2-y)*.66-9}" width="26" height="18" fill="#fff" stroke="none"/>`+PT(v,198,y+(y2-y)*.66+5.5,15,'#d42f3c')+PT(b,250,y2+6,17)})});return PSV(H,'Tree diagram',g)}
if(k==='b'){const S=r.split(';').map(z=>z.replace(/_/g,' ').split(',')),[W,K,...N]=S,c=K.length+1,w=(296-66)/c,h=34,X=i=>68+i*w+w/2;let g='';const T_=K.map((_,j)=>N.reduce((s,z)=>s+ +z[j],0));
g+=K.map((z,j)=>PT(z,X(j),24,14,'#1f56d6')).join('')+PT('Total',X(K.length),24,14,'#5b606b');const tq=v=>q_==='1'?'?':v;N.forEach((z,i)=>{const y=24+(i+1)*h;g+=PT(W[i],62,y,14,'#1f56d6','end')+z.map((v,j)=>PT(v,X(j),y,17)).join('')+PT(tq(z.reduce((s,v)=>s+ +v,0)),X(K.length),y,17,'#5b606b')});
const y=24+(N.length+1)*h;g+=PT('Total',62,y,14,'#5b606b','end')+T_.map((v,j)=>PT(tq(v),X(j),y,17,'#5b606b')).join('')+PT(T_.reduce((s,v)=>s+v,0),X(K.length),y,17);
for(let i=0;i<=N.length+1;i++)g+=`<path d="M4 ${36+i*h-0}H298" stroke="#d9dce3" stroke-width="1.6"/>`;g+=`<path d="M68 2V${y+10}" stroke="#d9dce3" stroke-width="1.6"/>`;return PSV(y+14,'Table',g)}
return ''};
const VNT=[['$A\\cup B$',7,'A <b>or</b> B: at least one of them'],['$A\\cap B$',2,'A <b>and</b> B: the two together'],['$A\\cap\\bar{B}$',1,'A and <b>not</b> B: only A'],['$\\bar{A}\\cap B$',4,'B and <b>not</b> A: only B'],['$\\bar{A}$',12,'<b>not</b> A: all that is out of A'],['$\\overline{A\\cup B}$',8,'<b>neither</b> A nor B'],['$\\overline{A\\cap B}$',13,'<b>not</b> the two together: at least one is missing'],['$(A\\cap\\bar{B})\\cup(\\bar{A}\\cap B)$',5,'<b>only one</b> of them']];
Object.assign(XP,{
venn:{s:[],b:VNT.map(z=>[z[0]]).map(z=>z[0]),d:(_,k)=>PFIG('v'+VNT[k][1]),y:(_,k)=>VNT[k][2]},
boxs:{s:[['n',3,7,1,6],['r',1,3,1,2]],b:['With repetition','No repetition'],d:([n,r],k)=>PFIG('x'+Array(r).fill('_')+';'+Array.from({length:r},(_,i)=>k?n-i:n)),y:([n,r],k)=>{let p=1;for(let i=0;i<r;i++)p*=k?n-i:n;return`${n} letters, words of ${r}: <b>${p}</b><br>${k?'A used letter is out: one less each time':'Every box has all the letters'}`}},
rule4:{s:[['P(A) %',10,60,5,45],['P(B) %',10,60,5,30],['P(A∩B) %',0,30,5,10]],d:([a,b,c])=>c>Math.min(a,b)||a+b-c>100?PFIG('v0'):PFIG('n'+[a-c,c,b-c,100-a-b+c]),y:([a,b,c])=>c>Math.min(a,b)?ok_('Impossible: A∩B is inside A and inside B',0):a+b-c>100?ok_('Impossible: the total is over 100%',0):`At least one: ${a} + ${b} − ${c} = <b>${a+b-c}%</b><br>None: 100 − ${a+b-c} = <b>${100-a-b+c}%</b><br>Only one: ${a-c} + ${b-c} = <b>${a+b-2*c}%</b>`},
draw2:{s:[['Red',1,6,1,3],['Blue',1,6,1,2]],b:['Put it back','Keep it out'],d:([a,b],k)=>PFIG(`tR${a},B${b}${k?'':';r'}`),y:([a,b],k)=>{const n=a+b,N=n*(n-k),s=a*(a-k)+b*(b-k);return`Total: ${n} × ${n-k} = ${N}<br>Same color: ${a} × ${a-k} + ${b} × ${b-k} = ${s}<br>P(same color) = <b>${s} / ${N}</b>`}}});
const PMD=__MD__;
for(const k in PMD)LES[k]={html:()=>mdH(k,PMD[k]),init:()=>PMD[k].filter(l=>l.startsWith('@ ')).forEach(l=>xpI(l.slice(2)))};
Object.assign(EX,__EX__);Object.assign(SIMD.SV,__SV__);Object.assign(SIMD.SM,__SM__);
/*PROB-END*/
