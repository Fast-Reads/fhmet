from lib import *
# ---------------- 5 Draws and trees
def bag(d):return [c for c,n in d for _ in range(n)]
def pr(d,k,rep,ok):       # true value: list every draw
    b=bag(d);I=range(len(b));T=product(I,repeat=k) if rep else permutations(I,k);n=g=0
    for t in T:n+=1;g+=bool(ok([b[i] for i in t]))
    return Fr(g,n)
CO=[('red','R'),('blue','B'),('green','G')]
def show(d):return ' and '.join(f'{n} {dict((b,a) for a,b in CO)[c]}' for c,n in d) if len(d)==2 else ', '.join(f'{n} {dict((b,a) for a,b in CO)[c]}' for c,n in d)
def how(x):return 'with replacement' if x else 'without replacement'
@P(5,1,'With or without',3)
def a(r):
    n,k=r.randint(5,12),2;z=r.random()<.5;c=n*n if z else n*(n-1);return num(f'A bag has {n} balls. We take 2, one after the other, {how(z)}. How many outcomes?',c,[n*n,n*(n-1),2*n,n*(n-1)//2],['We put it back: the number stays' if z else 'We keep it out: one less',f'{n} × {n if z else n-1} = {c}'])
@P(5,1,'Two draws',5)
def a(r):
    a,b=r.randint(2,6),r.randint(2,6);z=r.random()<.5;n=a+b;m=n if z else n-1;c=Fr(a*(a if z else a-1),n*m);assert c==pr([('R',a),('B',b)],2,z,lambda t:t==['R','R']);return frac(f'A bag has {a} red and {b} blue balls. We take 2, one after the other, {how(z)}. P(2 red) = ?',c,[Fr(a*a,n*n),Fr(a*(a-1),n*(n-1)),Fr(a,n),Fr(a*b,n*m)],[f'All: {n} × {m} = {n*m}',f'Red, red: {a} × {a if z else a-1} = {a*(a if z else a-1)}',f'${ft(c)}$'])
@P(5,1,'Read the tree',4)
def a(r):
    a,b=r.randint(2,6),r.randint(2,6);z=r.random()<.5;s=0 if z else 1;q,v,t=r.choice([('RR',a*(a-s),f'{a} × {a-s}'),('RB',a*b,f'{a} × {b}'),('BR',a*b,f'{b} × {a}'),('BB',b*(b-s),f'{b} × {b-s}')]);return num(f'The tree of 2 draws. How many outcomes has the path {q}?[[W tR{a},B{b}{";r" if z else ""} 0]]',v,[a+b,a*b,a*a,b*b,a*(a-1)],['Along a path: multiply',f'{t} = {v}'])
@P(5,1,'Same color',3)
def a(r):
    a,b=r.randint(2,5),r.randint(2,5);z=r.random()<.5;s=0 if z else 1;n=a+b;g=a*(a-s)+b*(b-s);c=Fr(g,n*(n-s));assert c==pr([('R',a),('B',b)],2,z,lambda t:t[0]==t[1]);return frac(f'{a} red and {b} blue balls. We take 2, {how(z)}. P(same color) = ?',c,[1-c,Fr(a*(a-s),n*(n-s)),Fr(a*b,n*(n-s)),Fr(1,2)],['Same color: RR or BB',f'{a} × {a-s} + {b} × {b-s} = {g}',f'Divide by {n} × {n-s} = {n*(n-s)}: ${ft(c)}$'])
F(5,1,'Know the method',('Without replacement, the second time there is:','one less',['the same number','one more','half'],'The first one is out'),('Along one path of the tree we:','multiply',['add','subtract','divide'],'Path = first and then second'),('We have two different paths. We:','add them',['multiply them','keep the biggest','subtract them'],'Path 1 <b>or</b> path 2'),('The opposite of “at least one red” is:','no red',['only one red','all red','at most one red'],'At least one: 1, 2, 3… ; The opposite: 0'),('We take 2 balls. “R then B” and “B then R” are:','two different paths',['the same path','impossible','one path of 3'],'RB and BR: count the two'))
@P(5,2,'',4)
def a(r):
    a,b=r.randint(2,6),r.randint(2,6);z=r.random()<.5;s=0 if z else 1;n=a+b;c=Fr(2*a*b,n*(n-s));assert c==pr([('R',a),('B',b)],2,z,lambda t:t[0]!=t[1]);return frac(f'{a} red and {b} blue balls. We take 2, {how(z)}. P(2 different colors) = ?',c,[Fr(a*b,n*(n-s)),1-c,Fr(1,2),Fr(2,n)],['Two paths: RB and BR',f'2 × {a} × {b} = {2*a*b}',f'Divide by {n} × {n-s}: ${ft(c)}$'])
@P(5,2,'',5)
def a(r):
    a,b=r.randint(2,5),r.randint(3,6);z=r.random()<.5;s=0 if z else 1;n=a+b;k=r.choice([2,2,3]);T=1;N_=1
    for i in range(k):T*=n-i*s;N_*=b-i*s
    c=1-Fr(N_,T);assert c==pr([('R',a),('B',b)],k,z,lambda t:'R' in t);return frac(f'{a} red and {b} blue balls. We take {k}, {how(z)}. P(at least one red) = ?',c,[Fr(N_,T),Fr(a,n),Fr(a*b,n*(n-s)),Fr(k,n)],['The opposite: no red, only blue',f'P(no red) = $\\f{{{N_}}}{{{T}}}$',f'1 − {fr(Fr(N_,T))} = ${ft(c)}$'])
@P(5,2,'',4)
def a(r):
    a,b,c_=r.randint(2,8),r.randint(3,12),r.randint(4,12);n=a+b+c_;q,v,s=r.choice([('no carp',(n-a)*(n-a-1),[f'{n-a} fish are not carps',f'{n-a} × {n-a-1}']),('at least one carp',n*(n-1)-(n-a)*(n-a-1),[f'All: {n} × {n-1} = {n*(n-1)}',f'No carp: {n-a} × {n-a-1} = {(n-a)*(n-a-1)}','All − no carp']),('one carp and one trout',2*a*b,['Two orders: CT and TC',f'2 × {a} × {b}'])]);return num(f'A pond has {n} fish: {a} carps, {b} trouts, {c_} red fish. We take 2, one after the other, without replacement. How many outcomes have {q}?',v,[a*b,a*(a-1),n*(n-1),(n-a)**2,(n-a)*(n-a-1)],s[:-1]+[s[-1]+f' = {v}'])
@P(5,2,'',4)
def a(r):
    a,b,c_=r.choice([(3,2,2),(2,3,4),(3,3,2),(4,2,2),(2,2,3),(1,2,3),(4,3,2),(2,2,2)]);n=a+b+c_;z=r.random()<.6;s=0 if z else 1;T=n*(n-s)*(n-2*s);D=[('R',a),('B',b),('G',c_)];c=Fr(6*a*b*c_,T);assert c==pr(D,3,z,lambda t:len(set(t))==3);return frac(f'{show(D)} ties. We take 3, {how(z)}. P(3 different colors) = ?',c,[Fr(a*b*c_,T),1-c,Fr(3*a*b*c_,T)],['R, B, G in any order: 3! = 6 ways',f'6 × {a} × {b} × {c_} = {6*a*b*c_}',f'Divide by {n} × {n-s} × {n-2*s} = {T}: ${ft(c)}$'])
F(5,2,'',('3 red and 2 blue balls, 2 draws without replacement. Find the mistake.<br>① all: 5 × 4 = 20<br>② one red and one blue: 3 × 2 = 6<br>③ P = 6/20','step ②',['step ①','step ③ only','no mistake'],'RB and BR: two orders ; 2 × 3 × 2 = 12, so P = 12/20'),('We toss a coin 3 times. P(at least one head) = ?','$\\f{7}{8}$',['$\\f{1}{8}$','$\\f{3}{8}$','$\\f{1}{2}$'],'All: 2 × 2 × 2 = 8 ; No head: only TTT, 1/8 ; 1 − 1/8 = 7/8'),('We roll a die 2 times. P(the same number) = ?','$\\f{1}{6}$',['$\\f{1}{36}$','$\\f{2}{6}$','$\\f{5}{6}$'],'All: 36 ; Same: (1,1), (2,2)… 6 of them ; 6/36 = 1/6'))
@P(5,3,'',5)
def a(r):
    a,b,c_=r.choice([(3,2,2),(2,3,4),(3,3,2),(4,2,2),(2,2,3),(4,3,2),(3,3,3)]);n=a+b+c_;D=[('R',a),('B',b),('G',c_)];z=r.random()<.6;s=0 if z else 1;T=n*(n-s)*(n-2*s)
    e=lambda x:x*(x-s)*(x-2*s);g=e(a)+e(b)+e(c_);q,ok,st_=r.choice([('same color',lambda t:len(set(t))==1,['RRR or BBB or GGG',f'{e(a)} + {e(b)} + {e(c_)} = {g}']),('not 3 different colors',lambda t:len(set(t))<3,['The opposite: 3 different colors',f'6 × {a} × {b} × {c_} = {6*a*b*c_}',f'{T} − {6*a*b*c_} = {T-6*a*b*c_}'])]);assert g
    c=pr(D,3,z,ok);return frac(f'{show(D)} ties. We take 3, {how(z)}. P({q}) = ?',c,[Fr(6*a*b*c_,T),Fr(a*b*c_,T),Fr(g,T),1-c],st_+[f'Divide by {n} × {n-s} × {n-2*s} = {T}: ${ft(c)}$'])
@P(5,3,'',5)
def a(r):
    a,b=r.randint(2,5),r.randint(2,5);n=a+b;z=r.random()<.5;s=0 if z else 1;T=n*(n-s)*(n-2*s);g=3*a*(a-s)*b;c=Fr(g,T);assert c==pr([('R',a),('B',b)],3,z,lambda t:t.count('R')==2);return frac(f'{a} red and {b} blue balls. We take 3, {how(z)}. P(exactly 2 red) = ?',c,[Fr(a*(a-s)*b,T),Fr(2,3),1-c,Fr(a*(a-s),n*(n-s))],['3 paths: RRB, RBR, BRR',f'Each one: {a} × {a-s} × {b} = {a*(a-s)*b}',f'3 × {a*(a-s)*b} = {g}. Divide by {T}: ${ft(c)}$'])
@P(5,3,'',4)
def a(r):
    a=r.randint(2,6);n=r.randint(a+2,a+7);return num(f'A bag has {n} balls, some are red. 2 draws with replacement: $P(2\\text{{ red}})={ft(Fr(a*a,n*n))}$. How many are red?',a,[n-a,a*a,a+1,a-1],[f'x red: $\\f{{x^2}}{{{n}^2}}={ft(Fr(a*a,n*n))}$',f'$\\f{{x}}{{{n}}}={ft(Fr(a,n))}$, so x = {a}'])
@P(5,3,'',4)
def a(r):
    a,b=r.randint(2,6),r.randint(2,6);n=a+b;c=Fr(a,n);assert c==pr([('R',a),('B',b)],2,False,lambda t:t[1]=='R');return frac(f'{a} red and {b} blue balls, 2 draws without replacement. P(the <b>second</b> is red) = ?',c,[Fr(a-1,n-1),Fr(a,n-1),Fr(a*(a-1),n*(n-1)),Fr(a*b,n*(n-1))],['Two paths: RR or BR',f'{a} × {a-1} + {b} × {a} = {a*(a-1)+a*b}',f'Divide by {n} × {n-1} = {n*(n-1)}: ${ft(c)}$'])
F(5,3,'',('A coin 4 times. P(exactly one head) = ?','$\\f{1}{4}$',['$\\f{1}{16}$','$\\f{1}{2}$','$\\f{3}{16}$'],'All: 2⁴ = 16 ; The head can be 1st, 2nd, 3rd or 4th: 4 ; 4/16 = 1/4'),('“Not 3 different colors” with 3 ties. Which draw is in this event?','R, R, B',['R, B, W','W, B, R','B, R, W'],'R, B, W in any order: 3 different colors ; RRB has only 2 colors'))
# ---------------- 6 Tables
CX=[('Boy,Girl','Black,Brown,Blue','students','eyes'),('Boy,Girl','Bus,Car,Walk','students','to school'),('Boy,Girl','Math,Bio,Art','students','favorite'),('Adult,Child','Tea,Juice,Milk','people','drink')]
def tab(r,lo=3,hi=16):
    c=r.choice(CX);x=[r.randint(lo,hi) for _ in range(6)];w,k=c[0].split(','),c[1].split(',');return w,k,x,sum(x),f'[[W b{c[0]};{c[1]};{",".join(map(str,x[:3]))};{",".join(map(str,x[3:]))} 0]]'
@P(6,1,'Total of a line or a column',4)
def a(r):
    w,k,x,n,t=tab(r)
    if r.random()<.5:i=r.randrange(2);v=sum(x[3*i:3*i+3]);e=w[i]
    else:i=r.randrange(3);v=x[i]+x[i+3];e=k[i]
    return frac(f'We take one person at random. P({e}) = ?{t}',Fr(v,n),[Fr(x[0],n),Fr(x[4],n),Fr(n-v,n)],[f'Total of {e}: {v}. All: {n}',f'${ft(Fr(v,n))}$'])
@P(6,1,'And: one cell',4)
def a(r):
    w,k,x,n,t=tab(r);i,j=r.randrange(2),r.randrange(3);v=x[3*i+j];L=sum(x[3*i:3*i+3]);K=x[j]+x[j+3];return frac(f'We take one person at random. P({w[i]} and {k[j]}) = ?{t}',Fr(v,n),[Fr(v,L),Fr(v,K),Fr(L,n),Fr(K,n)],[f'One cell: {v}. All: {n}',f'${ft(Fr(v,n))}$'])
@P(6,1,'Given that',7)
def a(r):
    w,k,x,n,t=tab(r);i,j=r.randrange(2),r.randrange(3);v=x[3*i+j];L=sum(x[3*i:3*i+3]);K=x[j]+x[j+3];z=r.random()<.5;g,e,b=(w[i],k[j],L) if z else(k[j],w[i],K);return frac(f'Given: {g}. P({e} / {g}) = ?{t}',Fr(v,b),[Fr(v,n),Fr(v,K if z else L),Fr(b,n)],[f'Only the {g} group: {b}',f'In it, {e}: {v}',f'${ft(Fr(v,b))}$'])
F(6,1,'Know the method',('P(A / B) means:','P of A, given that B happened',['P of B, given A','P(A) ÷ 2','P(A or B)'],'After the line: what we know'),('Given a boy, the bottom of the fraction is:','the number of boys',['the number of all students','the number of girls','100 always'],'“Given” makes the group smaller'),('P(A / B) = ?','$\\f{P(A\\cap B)}{P(B)}$',['$\\f{P(A\\cap B)}{P(A)}$','$P(A)×P(B)$','$\\f{P(B)}{P(A)}$'],'The bottom is what is given: B'),('P(black / boy) and P(boy / black):','are not the same in general',['are always equal','have sum 1','are always 1/2'],'The first: only boys ; The second: only black eyes'),('In the table, “boy <b>or</b> blue eyes” is:','boys + blue − (boy and blue)',['boys + blue','boy and blue','all − boys'],'The cell boy-blue is counted two times'))
@P(6,2,'',4)
def a(r):
    w,k,x,n,t=tab(r);i,j=r.randrange(2),r.randrange(3);v=x[3*i+j];L=sum(x[3*i:3*i+3]);K=x[j]+x[j+3];u=L+K-v;return frac(f'We take one person. P({w[i]} <b>or</b> {k[j]}) = ?{t}',Fr(u,n),[Fr(min(L+K,n-1),n),Fr(v,n),Fr(L,n)],[f'{w[i]}: {L}. {k[j]}: {K}. The two: {v}',f'{L} + {K} − {v} = {u}',f'${ft(Fr(u,n))}$'])
@P(6,2,'',4)
def a(r):
    b,c=r.choice([(.5,.2),(.4,.1),(.8,.2),(.6,.3),(.5,.15),(.25,.1),(.4,.3),(.8,.6)]);return deci(f'P(B) = {dec(b)}, P(A ∩ B) = {dec(c)}. P(A / B) = ?',c/b,[b*c,b-c,c,b],['P(A ∩ B) ÷ P(B)',f'{dec(c)} ÷ {dec(b)} = {dec(c/b)}'])
@P(6,2,'',3)
def a(r):
    b,c=r.choice([(.5,.4),(.6,.5),(.4,.3),(.8,.5),(.3,.2),(.7,.5),(.2,.9)]);return deci(f'P(B) = {dec(b)} and P(A / B) = {dec(c)}. P(A ∩ B) = ?',b*c,[b+c,c/b if c<b else b/c,abs(b-c)],['P(A ∩ B) = P(B) × P(A / B)',f'{dec(b)} × {dec(c)} = {dec(b*c)}'])
@P(6,2,'',4)
def a(r):
    b,g=r.randint(3,9),r.randint(3,9);n=b+g;c=Fr(b*(b-1)+g*(g-1),n*(n-1));return frac(f'A class: {b} boys, {g} girls. We choose 2 students, without replacement. P(same sex) = ?',c,[1-c,Fr(b*b+g*g,n*n),Fr(b*(b-1),n*(n-1)),Fr(b*g,n*(n-1))],['2 boys or 2 girls',f'{b} × {b-1} + {g} × {g-1} = {b*(b-1)+g*(g-1)}',f'Divide by {n} × {n-1} = {n*(n-1)}: ${ft(c)}$'])
@P(6,2,'',2)
def a(r):
    w,k,x,n,t=tab(r);i=r.randrange(2);j=r.randrange(3);L=sum(x[3*i:3*i+3]);v=L-x[3*i+j];return frac(f'Given: {w[i]}. P(<b>not</b> {k[j]}) = ?{t}',Fr(v,L),[Fr(v,n),Fr(x[3*i+j],L),Fr(L,n)],[f'Only {w[i]}: {L}',f'Not {k[j]}: {L} − {x[3*i+j]} = {v}',f'${ft(Fr(v,L))}$'])
F(6,2,'',('55 boys, 24 of them have black eyes. 100 students, 50 with black eyes. Find the mistake.<br>① given a boy: 55<br>② black eyes: 50<br>③ P(black / boy) = 50/55','step ②',['step ①','step ③ only','no mistake'],'Count the black eyes among the boys only: 24 ; 24/55'),('A die. Given that the number is even, P(it is 6) = ?','$\\f{1}{3}$',['$\\f{1}{6}$','$\\f{1}{2}$','$\\f{2}{3}$'],'Even: {2, 4, 6}, 3 outcomes ; Only one is 6'),('A die. Given that the number is more than 3, P(even) = ?','$\\f{2}{3}$',['$\\f{1}{2}$','$\\f{1}{3}$','$\\f{2}{6}$'],'More than 3: {4, 5, 6} ; Even: 4 and 6'))
@P(6,3,'',5)
def a(r):
    w,k,x,n,t=tab(r,2,7);T=n*(n-1);C=[x[j]+x[j+3] for j in range(3)];e=lambda z:z*(z-1)
    q,g,s=r.choice([(f'the same column ({", ".join(k)})',sum(map(e,C)),' + '.join(f'{z} × {z-1}' for z in C)),('the same column and the same line',sum(map(e,x)),'6 cells: '+' + '.join(f'{z} × {z-1}' for z in x)),('the same column but different lines',2*sum(x[j]*x[j+3] for j in range(3)),'2 × ('+' + '.join(f'{x[j]} × {x[j+3]}' for j in range(3))+')')])
    b=[(i,j) for i in range(2) for j in range(3) for _ in range(x[3*i+j])];ok=(lambda p,q_:p[1]==q_[1]) if '(' in q else(lambda p,q_:p==q_) if 'and' in q else(lambda p,q_:p[1]==q_[1] and p[0]!=q_[0]);assert g==sum(ok(b[u],b[v]) for u in range(n) for v in range(n) if u!=v)
    return frac(f'We choose 2 people, without replacement. P({q}) = ?{t}',Fr(g,T),[Fr(sum(map(e,C)),T),Fr(sum(map(e,x)),T),Fr(sum(x[j]*x[j+3] for j in range(3)),T),1-Fr(g,T)],[f'All: {n} × {n-1} = {T}',s+f' = {g}',f'${ft(Fr(g,T))}$'])
@P(6,3,'',4)
def a(r):
    w,k,x,n,t=tab(r,2,8);i=r.randrange(2);y=x[3*i:3*i+3];L=sum(y);g=sum(z*(z-1) for z in y);c=Fr(g,L*(L-1));return frac(f'We choose 2 people, without replacement. Given that the two are “{w[i]}”, P(they are in the same column) = ?{t}',c,[Fr(g,n*(n-1)),1-c,Fr(1,3)],[f'Only {w[i]}: {L} × {L-1} = {L*(L-1)}',' + '.join(f'{z} × {z-1}' for z in y)+f' = {g}',f'${ft(c)}$'])
@P(6,3,'',4)
def a(r):
    p,u,v=r.choice([(.6,.5,.2),(.4,.3,.5),(.5,.4,.6),(.7,.2,.4),(.3,.6,.2),(.8,.5,.1)]);c=p*u+(1-p)*v;return deci(f'{round(p*100)}% of the students are girls. {round(u*100)}% of the girls and {round(v*100)}% of the boys play music. P(a student plays music) = ?',c,[(u+v)/2,p*u,u+v,(1-p)*v],[f'Girls: {dec(p)} × {dec(u)} = {dec(p*u)}',f'Boys: {dec(1-p)} × {dec(v)} = {dec((1-p)*v)}',f'Two paths, add: {dec(c)}'])
@P(6,3,'',4)
def a(r):
    a,b=r.randint(3,7),r.randint(2,6);n=a+b;k=r.random()<.5;c=Fr(a-1,n-1) if k else Fr(a,n-1);assert c==pr([('R',a),('B',b)],2,False,lambda t:t==(['R','R'] if k else ['B','R']))/pr([('R',a),('B',b)],2,False,lambda t:t[0]==('R' if k else 'B'));return frac(f'{a} red and {b} blue balls, 2 draws without replacement. Given that the first is {"red" if k else "blue"}, P(the second is red) = ?',c,[Fr(a,n),Fr(a-1,n-1),Fr(a,n-1),Fr(b,n-1)],[f'After the first draw: {n-1} balls',f'Red balls now: {a-1 if k else a}',f'${ft(c)}$'])
F(6,3,'',('P(A) = 0.5, P(B) = 0.4 and P(A / B) = 0.5. P(A ∪ B) = ?','0.7',['0.9','0.2','0.5'],'P(A ∩ B) = 0.4 × 0.5 = 0.2 ; 0.5 + 0.4 − 0.2 = 0.7'),('$A\\subset B$ (A is inside B), P(A) = 0.2, P(B) = 0.5. P(A / B) = ?','0.4',['1','0.1','0.2'],'A ∩ B = A, so 0.2 ; 0.2 ÷ 0.5 = 0.4'),('$A\\subset B$ (A is inside B). P(B / A) = ?','1',['0','P(A)','P(B)'],'If A happens, B happens too ; It is sure'))
