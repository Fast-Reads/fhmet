// Lessons that belong to other units, then the order of the units with their group names. A unit that is not listed stays at the end.
for(const[k,n,t,a]of/*PLACE*/){const u=C[0].u.find(x=>x.k===k);if(!u)continue;u.i=u.i||u.l.map((_,j)=>j+1);const p=u.i.indexOf(a)+1||u.i.length;u.i.splice(p,0,n);u.l.splice(p,0,t)}
{const G=[['Equations and lines',6,7],['Functions',5,2,1,3,4],['Space geometry',20,21],['Probability',9]],O=G.flatMap(g=>g.slice(1)),at=u=>O.includes(u.k)?O.indexOf(u.k):99;C[0].u.sort((a,b)=>at(a)-at(b));for(const g of G){const u=C[0].u.find(x=>g.includes(x.k,1));if(u)u.g=g[0]}}
{const O=[20,1,2,21],at=u=>O.includes(u.k)?O.indexOf(u.k):99;C[1].u.sort((a,b)=>at(a)-at(b))} // Physics: Motion, Forces, Newton, Projectiles
