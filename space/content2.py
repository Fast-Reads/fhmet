# Unit "Vectors in space" (notebook pages 36-38)
UNIT={'k':21,'n':'Vectors in space','l':['Vectors','System and coordinates','Points with coordinates']}
A_=lambda s:'$\\overrightarrow{%s}$'%s
u_,v_,w_='$\\vec u$','$\\vec v$','$\\vec w$'
m_=lambda x:str(x).replace('-','−')
P_=lambda t:'('+', '.join(map(m_,t))+')'
R3=lambda a=-5,b=6:tuple(rn.randint(a,b) for _ in range(3))
add=lambda a,b:tuple(x+y for x,y in zip(a,b));mul=lambda k,a:tuple(k*x for x in a)
DV=[(a,b) for a in V for b in V if a!=b];dv=lambda p:sb(V[p[1]],V[p[0]])
cs_=lambda k,t='':('' if k==1 else '−' if k==-1 else m_(k))+t
pm=lambda k,t:('+ ' if k>0 else '− ')+('' if abs(k)==1 else str(abs(k)))+t
def T3(c,al):
    w=[];[w.append(x) for x in al if x!=c and x not in w];assert len(w)>=3;return P_(c),[P_(x) for x in w[:3]]
@gen
def eqE():
    p=pk(DV);s=[q for q in DV if q!=p and dv(q)==dv(p)];assert s;c=pk(s);w=W([],[q for q in DV if dv(q)!=dv(p) and dt(dv(q),dv(q))==dt(dv(p),dv(p))]);w[0]=(c[1],c[0]);assert len(set(w))==3
    return CB+f'Which vector is equal to {A_("".join(p))}?'+fig('>'+''.join(p)+'.r'),A_(''.join(c)),[A_(''.join(q)) for q in w],['Same direction, same sense, same length',f'{A_(c[1]+c[0])} has the opposite sense']
@gen
def chE():
    a,b,c=rn.sample('ABCDEFGH',3);assert dt(sb(V[b],V[a]),sb(V[b],V[a]))<3 and dt(sb(V[c],V[b]),sb(V[c],V[b]))<3;r=(a,c);w=[(c,a)]+W([],[q for q in DV if dv(q) not in(dv(r),dv((c,a))) and q[0] in r+(b,)],2)
    return CB+f'{A_(a+b)} + {A_(b+c)} = ?'+fig(f'>{a}{b}.b',f'>{b}{c}.g'),A_(a+c),[A_(''.join(q)) for q in w],[f'The end of the first is the start of the second: {b}',f'Chasles: from {a} to {c}']
@gen
def suE():
    a=pk('ABCDEFGH');n=[x for x in 'ABCDEFGH' if dt(sb(V[x],V[a]),sb(V[x],V[a]))==1];rn.shuffle(n);n=n[:pk([2,2,3])];s=(0,0,0)
    for x in n:s=add(s,sb(V[x],V[a]))
    e=add(V[a],s);c=next(k for k in V if V[k]==e);w=[(c,a)]+W([],[q for q in DV if a in q and dv(q) not in(s,mul(-1,s))],2)
    return CB+' + '.join(A_(a+x) for x in n)+' = ?'+fig(*(f'>{a}{x}.{k}' for x,k in zip(n,'bgr'))),A_(a+c),[A_(''.join(q)) for q in w],['Same start: '+('the diagonal of the square' if len(n)==2 else 'the diagonal of the cube'),f'It goes from {a} to {c}']
@gen
def diE():
    a,b,c=rn.sample('ABCDEFGH',3);r=dv((c,b));w=[(b,c)]+W([],[q for q in DV if dv(q) not in(r,mul(-1,r)) and q[0] in(a,b,c)],2)
    return CB+f'{A_(a+b)} − {A_(a+c)} = ?'+fig(f'>{a}{b}.b',f'>{a}{c}.r'),A_(c+b),[A_(''.join(q)) for q in w],[f'−{A_(a+c)} = {A_(c+a)}',f'{A_(c+a)} + {A_(a+b)} = {A_(c+b)}']
@gen
def kvS():
    k=pk([-5,-4,-3,-2,2,3,4,5]);l=rn.randint(2,9);w=rn.randint(0,1);c=f'opposite sense, length {abs(k)*l}' if k<0 else f'same sense, length {k*l}'
    al=[f'same sense, length {abs(k)*l}',f'opposite sense, length {abs(k)*l}',f'same sense, length {l}',f'opposite sense, length {abs(k)+l}']
    return f'{u_} = {m_(k)}{v_} and ‖{v_}‖ = {l}. {u_} has, with {v_}:',c,[x for x in al if x!=c][:3],[f'k = {m_(k)} is '+('+: same sense' if k>0 else '−: opposite sense'),f'‖{u_}‖ = |{m_(k)}| × {l} = {abs(k)*l}']
@gen
def kuC():
    u=R3();k=pk([-3,-2,2,3,4]);assert 0 not in u;c,w=T3(mul(k,u),[mul(-k,u),(k*u[0],u[1],u[2]),add(u,(k,k,k)),mul(k+1,u)])
    return f'{u_}{P_(u)}. {m_(k)}{u_} = ?',c,w,['Multiply the three numbers by '+m_(k),c]
@gen
def abC():
    u,v=R3(),R3();a,b=pk([1,2,3,-1,-2]),pk([1,-1,2,-2,3,-3]);c,w=T3(add(mul(a,u),mul(b,v)),[add(mul(a,u),mul(-b,v)),add(u,v),add(mul(b,u),mul(a,v)),add(mul(a,u),v),mul(-1,add(mul(a,u),mul(b,v)))])
    return f'{u_}{P_(u)} and {v_}{P_(v)}. {cs_(a,u_)} {pm(b,v_)} = ?',c,w,[f'{cs_(a,u_)} = {P_(mul(a,u))} and {cs_(b,v_)} = {P_(mul(b,v))}','Add x with x, y with y, z with z']
@gen
def kfC():
    u=R3();k=pk([-4,-3,-2,2,3,4,5]);assert 0 not in u and math.gcd(*u)==1
    return f'{u_}{P_(u)} and {v_}{P_(mul(k,u))}. {v_} = k{u_}. k = ?',m_(k),[m_(x) for x in dict.fromkeys([-k,k+1,k-1,k+2]) if x!=k][:3],[f'{m_(k*u[0])} ÷ {m_(u[0])} = {m_(k)}','The same for y and z'],['n',k,m_(k),'k =']
@gen
def mfC():
    u=R3();k=pk([-3,-2,2,3,4]);assert 0 not in u;v=list(mul(k,u));i=rn.randint(0,2);r=v[i];t=[m_(x) for x in v];t[i]='m';j=(i+1)%3
    return f'{u_}{P_(u)} and {v_}({", ".join(t)}) have the same direction. m = ?',m_(r),[m_(x) for x in dict.fromkeys([-r,u[i],r+k,r-1]) if x!=r][:3],[f'k = {m_(v[j])} ÷ {m_(u[j])} = {m_(k)}',f'm = {m_(k)} × {m_(u[i]) if u[i]>0 else "("+m_(u[i])+")"} = {m_(r)}'],['n',r,m_(r),'m =']
@gen
def cpC():
    u,v=R3(-3,3),R3(-3,3);assert cr(u,v)!=Z;a,b=pk([-2,-1,1,2,3]),pk([-2,-1,1,2,3]);w=add(mul(a,u),mul(b,v));o=lambda x,y:f'a = {m_(x)}, b = {m_(y)}';al=[o(*z) for z in dict.fromkeys([(b,a),(-a,b),(a,-b),(-a,-b)]) if z!=(a,b)]
    return f'{u_}{P_(u)}, {v_}{P_(v)}, {w_}{P_(w)}. {w_} = a{u_} + b{v_} for:',o(a,b),al[:3],[f'Test: {cs_(a,u_)} = {P_(mul(a,u))}, {cs_(b,v_)} = {P_(mul(b,v))}',f'The sum is {P_(w)}. So the three vectors are coplanar']
@gen
def abV():
    a,b=R3(),R3();c,w=T3(sb(b,a),[sb(a,b),add(a,b),(b[0]-a[0],b[1]-a[1],b[2]+a[2])])
    return f'A{P_(a)} and B{P_(b)}. {A_("AB")} = ?',c,w,['End minus start: B − A',f'x: {m_(b[0])} − ({m_(a[0])}) = {m_(b[0]-a[0])}' if a[0]<0 else f'x: {m_(b[0])} − {a[0]} = {m_(b[0]-a[0])}',c]
Q4=[(1,2,2,3),(2,3,6,7),(1,4,8,9),(4,4,7,9),(2,6,9,11),(6,6,7,11),(3,4,12,13),(2,4,4,6)]
@gen
def leN():
    q=pk(Q4);t=list(q[:3]);rn.shuffle(t);t=tuple(x*pk([1,-1]) for x in t);a=R3();b=add(a,t);l=q[3];s=sum(map(abs,t))
    return f'A{P_(a)} and B{P_(b)}. AB = ?',str(l),[str(x) for x in dict.fromkeys([s,l*l,l+1,l+2]) if x!=l][:3],[f'{A_("AB")}{P_(t)}',f'AB² = {" + ".join(str(x*x) for x in t)} = {l*l}'],['n',l,str(l),'AB =']
@gen
def noN():
    q=pk(Q4);t=list(q[:3]);rn.shuffle(t);t=tuple(x*pk([1,-1]) for x in t);l=q[3];s=sum(t)
    return f'{u_}{P_(t)}. ‖{u_}‖ = ?',str(l),[m_(x) for x in dict.fromkeys([s,l*l,sum(map(abs,t)),l+1]) if x!=l][:3],[f'‖{u_}‖² = {" + ".join(str(x*x) for x in t)} = {l*l}',f'‖{u_}‖ = {l}'],['n',l,str(l),'‖u‖ =']
@gen
def miP():
    a,i=R3(),R3();b=sb(mul(2,i),a);c,w=T3(i,[sb(b,i),add(a,b),sb(b,a),mul(-1,i),add(i,(1,0,0))])
    return f'A{P_(a)} and B{P_(b)}. The midpoint of [AB]:',c,w,['Add, then divide by 2',f'x: ({m_(a[0])} + {m_(b[0]) if b[0]>=0 else "("+m_(b[0])+")"}) ÷ 2 = {m_(i[0])}']
@gen
def miB():
    a,i=R3(),R3();b=sb(mul(2,i),a);c,w=T3(b,[sb(i,a),sb(mul(2,a),i),add(a,i),mul(-1,b)])
    return f'I{P_(i)} is the midpoint of [AB] and A{P_(a)}. B = ?',c,w,['B = 2I − A',f'x: 2 × {m_(i[0]) if i[0]>=0 else "("+m_(i[0])+")"} − {m_(a[0]) if a[0]>=0 else "("+m_(a[0])+")"} = {m_(b[0])}']
@gen
def ceG():
    a,b,g=R3(),R3(),R3(-3,4);c=sb(mul(3,g),add(a,b));assert max(map(abs,c))<12;k,w=T3(g,[mul(3,g),mul(-1,g),add(g,(1,1,0)),add(g,(0,-1,1))])
    return f'A{P_(a)}, B{P_(b)}, C{P_(c)}. The center of gravity G of ABC:',k,w,['Add the three, then divide by 3',f'x: {m_(3*g[0])} ÷ 3 = {m_(g[0])}']
@gen
def paD():
    a,b,c=R3(),R3(),R3();e=sb(b,a);assert cr(e,sb(c,a))!=Z;dd=sb(c,e);k,w=T3(dd,[add(c,e),add(a,sb(b,c)),add(b,c),mul(-1,dd)])
    return f'A{P_(a)}, B{P_(b)}, C{P_(c)}. ABCD is a parallelogram. D = ?',k,w,[f'{A_("AB")} = {A_("DC")}, so D = C − {A_("AB")}',f'{A_("AB")}{P_(e)}']
@gen
def coL():
    a=R3();u=R3(-3,3);assert u!=Z and math.gcd(*u)==1;b=add(a,u);k=pk([-2,-1,2,3]);c=add(a,mul(k,u));al=[add(c,x) for x in rn.sample([(1,0,0),(0,1,0),(0,0,1),(0,-1,0),(1,-1,0),(-1,0,0)],6)];al=[x for x in al if cr(sb(x,a),u)!=Z];k_,w=T3(c,al)
    return f'A{P_(a)} and B{P_(b)}. Which point C is on the line (AB)?',k_,w,[f'{A_("AB")}{P_(u)}',f'For C{P_(c)}: {A_("AC")}{P_(sb(c,a))} = {m_(k)}{A_("AB")}']
@gen
def orT():
    o,m=R3(),R3();x=sb(m,o);c,w=T3(x,[add(m,o),sb(o,m),mul(-1,add(m,o))])
    return f'M{P_(m)} in the system with O. The new origin is O′{P_(o)}. The new coordinates of M:',c,w,['x = a + x′, so x′ = x − a',f'x′: {m_(m[0])} − {m_(o[0]) if o[0]>=0 else "("+m_(o[0])+")"} = {m_(x[0])}']
@gen
def cuS():
    if rn.random()<.45:
        x=pk('BCDEFGH');t=V[x];q=x
    else:
        e=pk(ED+FD);t=tuple((p+r)/2 for p,r in zip(V[e[0]],V[e[1]]));q=f'the midpoint of [{e}]'
    f=lambda z:'('+', '.join('$\\f{1}{2}$' if y==.5 else str(int(y)) for y in z)+')';al=[z for z in it.product((0,.5,1),repeat=3) if z!=t and sorted(z)==sorted(t)]+[z for z in it.product((0,.5,1),repeat=3) if z!=t and sorted(z)!=sorted(t) and sum(p!=r for p,r in zip(z,t))==1];w=al[:2]+al[-1:];assert len({f(z) for z in w})==3
    return f'Cube ABCDEFGH, system (A, {A_("AB")}, {A_("AD")}, {A_("AE")}). The coordinates of {q}:'+fig('>AB.r','>AD.b','>AE.g'),f(t),[f(z) for z in w],[f'From A: x on {A_("AB")}, y on {A_("AD")}, z on {A_("AE")}',f(t)]
@gen
def zpC():
    u,v=(1,0,rn.randint(-3,3)),(0,1,rn.randint(-3,3));a,b=pk([-2,-1,1,2,3]),pk([-2,-1,1,2,3]);z=a*u[2]+b*v[2];assert u[2] and v[2]
    return f'{A_("AB")}{P_(u)}, {A_("AC")}{P_(v)}, {A_("AD")}({m_(a)}, {m_(b)}, z). A, B, C, D are coplanar. z = ?',m_(z),[m_(x) for x in dict.fromkeys([-z,a*u[2]-b*v[2],z+1,z-2,a+b]) if x!=z][:3],[f'{A_("AD")} = α{A_("AB")} + β{A_("AC")}',f'x: α = {m_(a)}. y: β = {m_(b)}',f'z = {m_(a)} × ({m_(u[2])}) + {m_(b)} × ({m_(v[2])}) = {m_(z)}'],['n',z,m_(z),'z =']
@gen
def baS():
    p,q,r=[pk([-2,-1,1,2,3]) for _ in range(3)];s=(p+r,q+r,r);o=lambda *z:P_(z);c=o(p,q,r);w=[x for x in dict.fromkeys([o(*s),o(q,p,r),o(p,q,-r),o(p+r,q,r)]) if x!=c][:3];assert len(w)==3
    return f'{u_}(1, 0, 0), {v_}(0, 1, 0), {w_}(1, 1, 1). $\\vec s${P_(s)} = α{u_} + β{v_} + γ{w_}. (α, β, γ) = ?',c,w,[f'z: γ = {m_(r)}',f'y: β + γ = {m_(s[1])}, so β = {m_(q)}',f'x: α + γ = {m_(s[0])}, so α = {m_(p)}']
RN.update({'ve':'What is a vector','eq':'Equal vectors','ch':'Chasles','ku':'k times a vector','co':'Coplanar vectors','@eqE':'Equal vectors','@chE':'Chasles','@suE':'Chasles','@kvS':'k times a vector',
'sy':'System','pt':'Coordinates of a point','ax':'Axis of a circle','no':'Length','@kuC':'k times a vector','@abC':'Sum of vectors','@cuS':'Coordinates of a point','@noN':'Length','cl':'Same direction',
'fo':'Formulas','@abV':'Vector AB','@leN':'Length AB','@miP':'Midpoint','@coL':'Points on one line'})
TG.update({'eq':'eqE','ch':'chE','ku':'kvS','no':'noN','cl':'kfC'})
QS={**QS,'math-21-1':[(rf"""
ve | A vector has: | a direction, a sense and a length | only a length ; only a direction ; a start point that never moves | Direction: the line. Sense: from A to B. Length: ‖{u_}‖
ve | The sense of {A_('AB')} is: | from A to B | from B to A ; the line (AB) ; the length AB | The arrow starts at A and ends at B
ve | {A_('AB')} and {A_('BA')} have: | the same direction, opposite senses | different directions ; the same sense ; different lengths | The same line, the same length ; {A_('BA')} = −{A_('AB')}
eq | {A_('AB')} = {A_('DC')}. Then ABCD is:[[S pg:>AB.r,>DC.r 0]] | a parallelogram | a trapezoid that is not a parallelogram ; always a rectangle ; always a square | (AB) // (DC) and AB = DC
ch | {A_('AB')} + {A_('BC')} = ? | {A_('AC')} | {A_('CA')} ; {A_('BA')} ; {A_('CB')} | Chasles: the end B is the next start
ch | {A_('AB')} + {A_('BA')} = ? | $\vec 0$ | {A_('AB')} ; 2{A_('AB')} ; {A_('BA')} | From A to B, then back to A
ku | {u_} = −2{v_}. Then ‖{u_}‖ = ? | 2‖{v_}‖ | −2‖{v_}‖ ; ‖{v_}‖ ; 4‖{v_}‖ | ‖k{v_}‖ = |k| × ‖{v_}‖ ; |−2| = 2. A length is never negative
co | {u_}, {v_}, {w_} are coplanar when: | {w_} = a{u_} + b{v_} | they have the same length ; {u_} + {v_} = $\vec 0$ always ; they are all ⊥ | {w_} is in the plane of {u_} and {v_}
""",[('eqE',4),('chE',4),('suE',3),('kvS',3)]),(rf"""
ch | {A_('AB')} − {A_('AC')} = ? | {A_('CB')} | {A_('BC')} ; {A_('AB')} ; {A_('CA')} | −{A_('AC')} = {A_('CA')} ; {A_('CA')} + {A_('AB')} = {A_('CB')}
mi | I is the midpoint of [BC]. {A_('AB')} + {A_('AC')} = ?[[S tr:>AB.b,>AC.g,AI.r 0]] | 2{A_('AI')} | {A_('AI')} ; {A_('BC')} ; 3{A_('AI')} | The parallelogram on {A_('AB')} and {A_('AC')} has the diagonal 2{A_('AI')}
mi | I is the midpoint of [AC]. {A_('AB')} + {A_('BC')} = ? | 2{A_('AI')} | {A_('AI')} ; 2{A_('BI')} ; $\vec 0$ | {A_('AB')} + {A_('BC')} = {A_('AC')} ; I is the midpoint: {A_('AC')} = 2{A_('AI')}
mi | I is the midpoint of [AB]. {A_('IA')} + {A_('IB')} = ? | $\vec 0$ | {A_('AB')} ; 2{A_('IA')} ; {A_('BA')} | Same length, opposite senses
ge | G is the center of gravity of ABC. {A_('GA')} + {A_('GB')} + {A_('GC')} = ? | $\vec 0$ | 3{A_('GA')} ; {A_('AB')} ; 3{A_('AG')} | This is the definition of G
co | Two vectors with the same start are always: | coplanar | collinear ; equal ; orthogonal | Two lines that cut, or one line: there is always a plane
co | Cube. {A_('AB')}, {A_('AD')} and {A_('AC')} are:[[S c:>AB.r,>AD.b,>AC.g 0]] | coplanar | not coplanar ; collinear ; equal | {A_('AC')} = {A_('AB')} + {A_('AD')} ; They are in the plane (ABC)
co | Cube. {A_('AB')}, {A_('AD')} and {A_('AE')} are:[[S c:>AB.r,>AD.b,>AE.g 0]] | not coplanar | coplanar ; collinear ; equal | E is not in the plane (ABD)
""",[('diE',5),('suE',4),('kvS',3)]),(rf"""
ge | G is the center of gravity of ABC and O is any point. {A_('OA')} + {A_('OB')} + {A_('OC')} = ? | 3{A_('OG')} | {A_('OG')} ; $\vec 0$ ; 3{A_('GO')} | {A_('OA')} = {A_('OG')} + {A_('GA')}, the same for B and C ; {A_('GA')} + {A_('GB')} + {A_('GC')} = $\vec 0$
ge | G is the center of gravity of ABC, I the midpoint of [BC]. {A_('AG')} = ?[[S tr:AI.r 0]] | $\f{{2}}{{3}}\overrightarrow{{AI}}$ | $\f{{1}}{{3}}\overrightarrow{{AI}}$ ; $\f{{1}}{{2}}\overrightarrow{{AI}}$ ; $\f{{3}}{{2}}\overrightarrow{{AI}}$ | G is at 2/3 of the median from A
mi | I is the midpoint of [AB]. M is any point. {A_('MA')} + {A_('MB')} = ? | 2{A_('MI')} | {A_('MI')} ; {A_('AB')} ; 2{A_('IM')} | {A_('MA')} = {A_('MI')} + {A_('IA')} and {A_('MB')} = {A_('MI')} + {A_('IB')} ; {A_('IA')} + {A_('IB')} = $\vec 0$
mi | {A_('AB')} = 2{A_('AC')}. Then: | C is the midpoint of [AB] | B is the midpoint of [AC] ; A is the midpoint of [BC] ; A, B, C are not on one line | {A_('AC')} is half of {A_('AB')}, same sense
cv | {A_('AB')} = −3{A_('AC')}. Then A, B, C are: | on one line, A between B and C | on one line, B between A and C ; not on one line ; on one line, C between A and B | Collinear vectors with the same start A: one line ; k < 0: B and C are on the two sides of A
cv | {A_('AB')} = k{A_('CD')}. Then: | (AB) // (CD) or the same line | (AB) ⊥ (CD) ; (AB) and (CD) are skew ; AB = CD always | Same direction ; The length is multiplied by |k|
co | {A_('AD')} = 2{A_('AB')} − {A_('AC')}. Then A, B, C, D are: | in one plane | on one line always ; the vertices of a tetrahedron ; not coplanar | {A_('AD')} = α{A_('AB')} + β{A_('AC')} ; So D is in the plane (ABC)
co | Cube. {A_('AG')}, {A_('AC')} and {A_('AE')} are:[[S c:>AG.r,>AC.b,>AE.g 0]] | coplanar | not coplanar ; collinear ; orthogonal two by two | {A_('AG')} = {A_('AC')} + {A_('CG')} = {A_('AC')} + {A_('AE')}
mi | Cube. I is its center. {A_('AI')} = ?[[S c:AG.r,I 0]] | $\f{{1}}{{2}}(\overrightarrow{{AB}}+\overrightarrow{{AD}}+\overrightarrow{{AE}})$ | $\overrightarrow{{AB}}+\overrightarrow{{AD}}+\overrightarrow{{AE}}$ ; $\f{{1}}{{3}}(\overrightarrow{{AB}}+\overrightarrow{{AD}}+\overrightarrow{{AE}})$ ; $\f{{1}}{{2}}(\overrightarrow{{AB}}+\overrightarrow{{AD}})$ | {A_('AB')} + {A_('AD')} + {A_('AE')} = {A_('AG')} ; I is the midpoint of [AG]
""",[('diE',6),('suE',5)])],
'math-21-2':[(rf"""
sy | A base in space is made of: | 3 vectors that are not coplanar | 2 vectors ; 3 coplanar vectors ; 3 equal vectors | In a plane 2 vectors are enough. In space we need 3
sy | The system (O, $\vec i$, $\vec j$, $\vec k$) is orthonormal when the three vectors are: | orthogonal, and of length 1 | only orthogonal ; only of length 1 ; coplanar | Orthogonal + normal = orthonormal
sy | In (O, $\vec i$, $\vec j$, $\vec k$), the origin O is: | (0, 0, 0) | (1, 1, 1) ; (1, 0, 0) ; (0, 0, 1) | {A_('OO')} = $\vec 0$
pt | M(x, y, z). The number z is: | the elevation | the abscissa ; the ordinate ; the origin | x: abscissa, y: ordinate, z: elevation
pt | Which point is on the axis (O, $\vec k$)? | (0, 0, 5) | (5, 0, 0) ; (0, 5, 0) ; (1, 1, 5) | On this axis x = 0 and y = 0
pt | Which point is in the plane (O, $\vec i$, $\vec j$)? | (2, 3, 0) | (2, 0, 3) ; (0, 2, 3) ; (0, 0, 3) | On this plane z = 0
sy | $\vec v$ = 2$\vec i$ − $\vec j$ + 3$\vec k$. Its coordinates: | (2, −1, 3) | (2, 1, 3) ; (2, 0, 3) ; (−2, 1, −3) | The numbers in front of $\vec i$, $\vec j$, $\vec k$
""",[('kuC',4),('abC',4),('cuS',3),('noN',3)]),(rf"""
sy | $\vec v$ = 4$\vec i$ − $\vec k$. Its coordinates: | (4, 0, −1) | (4, −1, 0) ; (0, 4, −1) ; (4, 1, −1) | There is no $\vec j$: y = 0
sy | {u_}(1, 2, 3) = {v_}(a, 2, b). Then: | a = 1 and b = 3 | a = 3 and b = 1 ; a = 2 and b = 2 ; we cannot know | Equal vectors: same x, same y, same z
cl | {u_}(1, 2, 3) and {v_}(2, 4, 5) are: | not collinear | collinear, k = 2 ; equal ; collinear, k = 3 | 2 ÷ 1 = 2, 4 ÷ 2 = 2, but 5 ÷ 3 ≠ 2 ; We need the same k three times
sy | O′(a, b, c) is the new origin. M is (x, y, z) with O and (x′, y′, z′) with O′. Then: | x = a + x′ | x = a − x′ ; x′ = a + x ; x = a × x′ | {A_('OM')} = {A_('OO′')} + {A_('O′M')}
""",[('abC',4),('kfC',4),('mfC',4),('orT',4)]),(rf"""
sy | To show that (A, {A_('AB')}, {A_('AC')}, {A_('AD')}) is a system in space, we show that {A_('AB')}, {A_('AC')}, {A_('AD')} are: | not coplanar | coplanar ; orthogonal ; equal | A base needs 3 vectors that are not coplanar
cl | {u_}(2, 0, −4) and {v_}(−1, 0, 2). {v_} = k{u_}. k = ? | $−\f{{1}}{{2}}$ | $\f{{1}}{{2}}$ ; $−2$ ; $2$ | −1 ÷ 2 = −1/2 and 2 ÷ (−4) = −1/2 ; y: 0 = k × 0, no problem
no | ‖{u_}‖ = 5. ‖−3{u_}‖ = ? | 15 | −15 ; 5 ; 45 | |−3| × 5 = 15
no | {u_}(a, 2, 2) and ‖{u_}‖ = 3, a > 0. a = ? | 1 | 3 ; 2 ; 5 | a² + 4 + 4 = 9 ; a² = 1, a = 1
sy | {u_}(1, 0, 0), {v_}(0, 1, 0), {w_}(2, 5, 0) are: | coplanar | a base ; collinear ; orthogonal two by two | {w_} = 2{u_} + 5{v_}
""",[('cpC',5),('mfC',4),('orT',3),('baS',4)])],
'math-21-3':[(rf"""
fo | {A_('AB')} has the coordinates: | $(x_B−x_A,\ y_B−y_A,\ z_B−z_A)$ | $(x_A−x_B,\ y_A−y_B,\ z_A−z_B)$ ; $(x_A+x_B,\ y_A+y_B,\ z_A+z_B)$ ; $(x_Ax_B,\ y_Ay_B,\ z_Az_B)$ | End minus start
fo | AB² = ? | $(x_B−x_A)^2+(y_B−y_A)^2+(z_B−z_A)^2$ | $(x_B+x_A)^2+(y_B+y_A)^2+(z_B+z_A)^2$ ; $(x_B−x_A)+(y_B−y_A)+(z_B−z_A)$ ; $x_B^2−x_A^2+y_B^2−y_A^2$ | The square of the length of {A_('AB')}
fo | I is the midpoint of [AB]. $z_I$ = ? | $\f{{1}}{{2}}(z_A+z_B)$ | $\f{{1}}{{2}}(z_B−z_A)$ ; $z_A+z_B$ ; $\f{{1}}{{3}}(z_A+z_B)$ | The middle: add, then divide by 2
fo | G is the center of gravity of ABC. $x_G$ = ? | $\f{{1}}{{3}}(x_A+x_B+x_C)$ | $\f{{1}}{{2}}(x_A+x_B+x_C)$ ; $x_A+x_B+x_C$ ; $\f{{1}}{{3}}(x_A−x_B−x_C)$ | Add the three, then divide by 3
cv | A, B, C are on one line when: | {A_('AB')} = k{A_('AC')} | AB = AC ; {A_('AB')} + {A_('AC')} = $\vec 0$ always ; $x_A=x_B=x_C$ | Same direction and one common point A
cp | A, B, C, D are in one plane when: | {A_('AD')} = α{A_('AB')} + β{A_('AC')} | {A_('AD')} = {A_('BC')} always ; AB = AC = AD ; {A_('AB')} = {A_('CD')} always | {A_('AD')} is in the plane of {A_('AB')} and {A_('AC')}
""",[('abV',5),('leN',4),('miP',4),('coL',2)]),(rf"""
cv | {A_('AB')}(1, 2, −1) and {A_('AC')}(3, 6, −3). A, B, C are: | on one line | the vertices of a triangle ; equal points ; we cannot know | {A_('AC')} = 3{A_('AB')}
cv | {A_('AB')}(1, 2, 0) and {A_('CD')}(2, 4, 0), C is not on (AB). Then (AB) and (CD) are: | parallel | skew ; the same line ; cutting each other | {A_('CD')} = 2{A_('AB')} and C is not on (AB)
tr | AB = 5, AC = 5, BC = 7. The triangle ABC is: | isosceles at A | equilateral ; isosceles at B ; right at A | AB = AC ; 25 + 25 = 50, not 49: no right angle
tr | AB² = 9, AC² = 16, BC² = 25. The triangle ABC is: | right at A | right at B ; right at C ; equilateral | 9 + 16 = 25: AB² + AC² = BC² ; The right angle is opposite [BC]
""",[('leN',4),('ceG',4),('miB',4),('paD',4),('coL',2)]),(rf"""
tr | A(1, 0, 0), B(0, 1, 0), C(0, 0, 1). The triangle ABC is: | equilateral | right at A ; only isosceles ; flat: one line | AB² = 1 + 1 = 2 ; AC² = 2 and BC² = 2
di | M(x, 0, 0) is at the same distance from A(1, 2, 0) and B(3, 0, 0). x = ? | 1 | 2 ; 3 ; 0 | MA² = (x − 1)² + 4 and MB² = (x − 3)² ; −2x + 5 = −6x + 9 ; x = 1
di | M(0, 0, z) and A(3, 4, 0). MA = 13 and z > 0. z = ? | 12 | 8 ; 5 ; 144 | 9 + 16 + z² = 169 ; z² = 144
cp | {A_('AB')}(1, 0, 0), {A_('AC')}(0, 1, 0), {A_('AD')}(2, 3, 1). A, B, C, D are: | not coplanar: a tetrahedron | coplanar ; on one line ; the vertices of a square | {A_('AB')} and {A_('AC')} always give z = 0 ; {A_('AD')} has z = 1
cv | A(1, 1, 1), B(2, 3, 4). Which value of t gives C(1 + t, 1 + 2t, 1 + 3t) = B? | 1 | 2 ; 0 ; 3 | 1 + t = 2: t = 1 ; Check: 1 + 2 = 3 and 1 + 3 = 4
""",[('zpC',5),('paD',4),('miB',3),('ceG',3),('coL',2)])]}
RN.update({'cv':'Points on one line','cp':'Points in one plane'})
rn3=lambda a,b,c:f'({m_(a)}, {m_(b)}, {m_(c)})'
def n3(q,t,s,l=('x =','y =','z ='),**k):return dict(t='n',q=q,a=[[a,v,m_(v)] for a,v in zip(l,t)],s=s.split(' ; '),**k)
WX['math-21-1']=[
g_('Match the word and its meaning, for '+A_('AB')+'.','direction ; sense ; length','the line (AB) ; from A to B ; the distance AB','The three things that make a vector'),
c_('Cube ABCDEFGH. Tap ALL the vectors equal to '+A_('AB')+'.[[S c:>AB.r 0]]',f"{A_('DC')} ; {A_('EF')} ; {A_('HG')}",f"{A_('BA')} ; {A_('CD')} ; {A_('AD')}",'Same direction, same sense, same length ; '+A_('CD')+' has the opposite sense'),
n(f'{u_} = −4{v_} and ‖{v_}‖ = 3. Find ‖{u_}‖.',12,'|−4| × 3 = 12',g_='kvS'),
g_('Cube ABCDEFGH. Match the sum and the result.',f"{A_('AB')} + {A_('BC')} ; {A_('AB')} + {A_('AE')} ; {A_('AB')} − {A_('AD')} ; {A_('AB')} + {A_('AD')} + {A_('AE')}",f"{A_('AC')} ; {A_('AF')} ; {A_('DB')} ; {A_('AG')}",'Chasles: AC ; Diagonal of the square ABFE ; −AD + AB = DA + AB ; Diagonal of the cube'),
n(f'I is the midpoint of [BC]. {A_("AB")} + {A_("AC")} = k{A_("AI")}. Find k.',2,'The diagonal of the parallelogram is 2'+A_('AI'),'k ='),
n(f'G is the center of gravity of ABC. {A_("MA")} + {A_("MB")} + {A_("MC")} = k{A_("MG")}. Find k.',3,A_('GA')+' + '+A_('GB')+' + '+A_('GC')+' = $\\vec 0$ ; Three times '+A_('MG'),'k ='),
c_('Cube ABCDEFGH. Tap ALL the groups of coplanar vectors.',f"{A_('AB')}, {A_('AD')}, {A_('AC')} ; {A_('AC')}, {A_('AE')}, {A_('AG')} ; {A_('AB')}, {A_('AE')}, {A_('AF')}",f"{A_('AB')}, {A_('AD')}, {A_('AE')} ; {A_('AB')}, {A_('AD')}, {A_('AG')}",'One is a sum of the two others: AC = AB + AD, AG = AC + AE, AF = AB + AE'),
o_(f'Show that {A_("MA")} + {A_("MB")} = 2{A_("MI")}, I the midpoint of [AB].',f"{A_('MA')} = {A_('MI')} + {A_('IA')} ; {A_('MB')} = {A_('MI')} + {A_('IB')} ; The sum is 2{A_('MI')} + {A_('IA')} + {A_('IB')} ; {A_('IA')} + {A_('IB')} = $\\vec 0$ ; So the sum is 2{A_('MI')}",'Put I in the middle with Chasles'),
c_(f'{u_} = −2{v_}. Tap ALL that is true.',f'the same direction ; opposite senses ; ‖{u_}‖ = 2‖{v_}‖',f'the same sense ; ‖{u_}‖ = −2‖{v_}‖','k < 0: opposite sense ; The length uses |k|'),
s_(f'Cube ABCDEFGH. Write {A_("AG")} with {A_("AB")}, {A_("AD")}, {A_("AE")}.[[S c:>AG.r 0]]',f"Chasles: {A_('AG')} = {A_('AB')} + {A_('BC')} + {A_('CG')} ; {A_('BC')} = {A_('AD')} and {A_('CG')} = {A_('AE')} ; {A_('AG')} = {A_('AB')} + {A_('AD')} + {A_('AE')}"),
s_(f'Cube ABCDEFGH, I is the midpoint of [EG]. Write {A_("AI")} with {A_("AB")}, {A_("AD")}, {A_("AE")}.',f"{A_('AI')} = {A_('AE')} + {A_('EI')} ; {A_('EI')} is half of {A_('EG')}, and {A_('EG')} = {A_('AC')} = {A_('AB')} + {A_('AD')} ; $\\overrightarrow{{AI}}=\\overrightarrow{{AE}}+\\f{{1}}{{2}}\\overrightarrow{{AB}}+\\f{{1}}{{2}}\\overrightarrow{{AD}}$"),
s_(f'{A_("AM")} = 2{A_("AB")} + 3{A_("AC")} − 4{A_("AM")}. Show that M is in the plane (ABC).',f"Put {A_('AM')} on one side: 5{A_('AM')} = 2{A_('AB')} + 3{A_('AC')} ; $\\overrightarrow{{AM}}=\\f{{2}}{{5}}\\overrightarrow{{AB}}+\\f{{3}}{{5}}\\overrightarrow{{AC}}$ ; {A_('AM')}, {A_('AB')}, {A_('AC')} are coplanar with the same start A ; So M is in (ABC)")]
WX['math-21-2']=[
g_('Match the system and its meaning.','normal ; orthogonal ; orthonormal','the vectors have length 1 ; the vectors are ⊥ two by two ; ⊥ and of length 1','orthonormal = orthogonal + normal'),
g_('Match the point and where it is.','(3, 0, 0) ; (0, 0, 3) ; (2, 3, 0) ; (0, 2, 3)','on the axis (O, $\\vec i$) ; on the axis (O, $\\vec k$) ; in the plane (O, $\\vec i$, $\\vec j$) ; in the plane (O, $\\vec j$, $\\vec k$)','Look at the zeros: a zero means no move in this direction'),
n3(f'{u_}(2, −1, 3) and {v_}(1, 4, −2). Find 2{u_} − {v_}.',(3,-6,8),f'2{u_} = (4, −2, 6) ; (4 − 1, −2 − 4, 6 + 2) = (3, −6, 8)',g_='abC'),
n(f'{u_}(6, −2, 3). Find ‖{u_}‖.',7,'36 + 4 + 9 = 49','‖u‖ =',g_='noN'),
n(f'{u_}(2, −3, 5) and {v_}(−4, 6, m) have the same direction. Find m.',-10,'k = −4 ÷ 2 = −2 ; m = −2 × 5 = −10','m =','−10',g_='mfC'),
n3('M(4, 1, −2) with O. The new origin is O′(1, 3, 2). Find the new coordinates of M.',(3,-2,-4),'x′ = 4 − 1 = 3 ; y′ = 1 − 3 = −2 ; z′ = −2 − 2 = −4',('x′ =','y′ =','z′ ='),g_='orT'),
n3(f'{w_}(7, 1, 5) = a{u_} + b{v_}, with {u_}(2, 1, 1) and {v_}(1, −1, 1). Find a and b. (Only two boxes.)',(0,0),'','')if 0 else dict(t='n',q=f'{w_}(7, 2, 5) = a{u_} + b{v_}, with {u_}(2, 1, 1) and {v_}(1, −1, 2). Find a and b.',a=[['a =',3,'3'],['b =',1,'1']],s=['x: 2a + b = 7. y: a − b = 2','Add: 3a = 9, so a = 3 and b = 1','Check z: 3 + 2 = 5'],g_='cpC'),
c_(f'Tap ALL the vectors with the same direction as {u_}(1, −2, 3).','(2, −4, 6) ; (−1, 2, −3) ; (−3, 6, −9)','(1, 2, 3) ; (2, −4, 5) ; (3, −2, 1)','The same k for x, y and z'),
n3(f'Cube ABCDEFGH, system (A, {A_("AB")}, {A_("AD")}, {A_("AE")}). Find the coordinates of G.[[S c:>AB.r,>AD.b,>AE.g 0]]',(1,1,1),A_('AG')+' = '+A_('AB')+' + '+A_('AD')+' + '+A_('AE'),g_='cuS'),
o_(f'Are {u_}(1, 0, 1), {v_}(0, 1, 1), {w_}(2, 3, 5) coplanar?',f'Write {w_} = a{u_} + b{v_} ; x gives a = 2 ; y gives b = 3 ; z: check a + b = 5 ; It works: coplanar','Two equations find a and b, the third one checks'),
s_(f'Show that {u_}(1, 0, 1), {v_}(0, 1, 1), {w_}(1, 1, 0) make a base.',f'Suppose {w_} = a{u_} + b{v_} ; x: a = 1. y: b = 1 ; z: a + b = 2, but it must be 0. Impossible ; {u_} and {v_} are not collinear ; So the three vectors are not coplanar: a base'),
s_(f'{u_}(m, 2, −1) and {v_}(6, 2m, −3). Find m so that they have the same direction.',f'{v_} = k{u_}. z: −3 = −k, so k = 3 ; x: 6 = 3m, so m = 2 ; y: 2m = 6 gives m = 3 ; Not the same m: it is impossible')]
WX['math-21-3']=[
n3('A(2, −1, 4) and B(5, 3, 1). Find '+A_('AB')+'.',(3,4,-3),'End minus start ; 5 − 2 = 3, 3 + 1 = 4, 1 − 4 = −3',g_='abV'),
n('A(1, 2, 3) and B(3, 5, 9). Find AB.',7,A_('AB')+'(2, 3, 6) ; 4 + 9 + 36 = 49','AB =',g_='leN'),
n3('A(1, −3, 5) and B(7, 1, −1). Find the midpoint I of [AB].',(4,-1,2),'(1 + 7) ÷ 2 = 4 ; (−3 + 1) ÷ 2 = −1 ; (5 − 1) ÷ 2 = 2',g_='miP'),
n3('A(1, 0, 2), B(3, 4, −1), C(2, 2, 5). Find the center of gravity G of ABC.',(2,2,2),'(1 + 3 + 2) ÷ 3 = 2 ; (0 + 4 + 2) ÷ 3 = 2 ; (2 − 1 + 5) ÷ 3 = 2',g_='ceG'),
n3('A(1, 1, 0), B(4, 2, 1), C(5, 5, 3). ABCD is a parallelogram. Find D.',(2,4,2),A_('AB')+'(3, 1, 1) = '+A_('DC')+' ; D = C − '+A_('AB')+' = (2, 4, 2)',g_='paD'),
n3('I(2, 0, 3) is the midpoint of [AB] and A(5, −1, 2). Find B.',(-1,1,4),'B = 2I − A ; (4 − 5, 0 + 1, 6 − 2)',g_='miB'),
dict(t='n',q='A(1, 2, 1), B(2, 4, 0), C(4, m, n) are on one line. Find m and n.',a=[['m =',8,'8'],['n =',-2,'−2']],s=[A_('AB')+'(1, 2, −1) and '+A_('AC')+'(3, m − 2, n − 1)','k = 3: m − 2 = 6 and n − 1 = −3','m = 8, n = −2']),
n('A(1, 0, 0), B(0, 1, 0), C(0, 0, 1), D(2, 2, z) are in one plane. Find z.',-3,A_('AB')+'(−1, 1, 0), '+A_('AC')+'(−1, 0, 1), '+A_('AD')+'(1, 2, z) ; y: α = 2. x: −α − β = 1, so β = −3 ; z = β = −3','z =','−3',g_='zpC'),
c_('A(0, 0, 0), B(1, 2, 2), C(2, −2, 1). Tap ALL that is true.','AB = 3 ; AC = 3 ; ABC is isosceles at A ; ABC is right at A','BC = 3 ; A, B, C are on one line','AB² = 9, AC² = 9 ; '+A_('BC')+'(1, −4, −1): BC² = 18 = 9 + 9'),
o_('Show that A, B, C are on one line, with coordinates.',f"Find {A_('AB')}: end minus start ; Find {A_('AC')} ; Divide: the same k for x, y and z ; Write {A_('AC')} = k{A_('AB')} ; The vectors have the common point A: one line",'Two vectors from the same point A'),
s_('A(1, 2, 3), B(2, 3, 5), C(3, 4, 7), D(5, 6, 11). Show that the four points are on one line.',f"{A_('AB')}(1, 1, 2) ; {A_('AC')}(2, 2, 4) = 2{A_('AB')} ; {A_('AD')}(4, 4, 8) = 4{A_('AB')} ; So C and D are on (AB)"),
s_('A(1, 0, 1), B(2, 1, 1), C(1, 2, 3), D(3, 4, 3). Are they in one plane?',f"{A_('AB')}(1, 1, 0), {A_('AC')}(0, 2, 2), {A_('AD')}(2, 4, 2) ; {A_('AD')} = α{A_('AB')} + β{A_('AC')}. x: α = 2 ; y: 2 + 2β = 4, so β = 1 ; z: 2β = 2. It works ; Yes, the four points are in one plane")]
assert cr((1,2,-1),(3,6,-3))==Z and dt((1,2,2),(2,-2,1))==0
MD['math-21-1']=['# What is a vector?','| direction || the line','| sense || from A to B (the arrow)','| length || $\\|\\overrightarrow{AB}\\|=AB$','! '+A_('BA')+' = −'+A_('AB')+': the same line, the opposite sense.',
'# Equal vectors','Same direction, same sense, same length. They can be at two places.','[[S pg:>AB.r,>DC.r 0]]',A_('AB')+' = '+A_('DC')+' means: **ABCD is a parallelogram**. Look at the order: A, B, C, D.',
'# Sum: Chasles','= \\overrightarrow{AB}+\\overrightarrow{BC}=\\overrightarrow{AC}','The end of the first is the start of the second.','Same start? Draw the parallelogram, or the box in space:','@ vch','| minus || '+A_('AB')+' − '+A_('AC')+' = '+A_('CB'),
'# Midpoint and center of gravity','[[S tr:>AB.b,>AC.g,AI.r 0]]','| I midpoint of [BC] || '+A_('AB')+' + '+A_('AC')+' = 2'+A_('AI'),'| I midpoint of [AB] || '+A_('IA')+' + '+A_('IB')+' = $\\vec 0$','| G center of ABC || '+A_('GA')+' + '+A_('GB')+' + '+A_('GC')+' = $\\vec 0$','| O any point || '+A_('OA')+' + '+A_('OB')+' + '+A_('OC')+' = 3'+A_('OG'),
'# k times a vector','@ vkv','= \\|k\\vec v\\|=|k|\\times\\|\\vec v\\|','| a('+u_+' + '+v_+') || a'+u_+' + a'+v_,'| (a + b)'+u_+' || a'+u_+' + b'+u_,'| a(b'+u_+') || ab'+u_,
'# Coplanar vectors','Three vectors are coplanar when one is made with the two others:','= \\vec w=a\\vec u+b\\vec v','Cube: '+A_('AC')+' = '+A_('AB')+' + '+A_('AD')+', so they are coplanar. '+A_('AB')+', '+A_('AD')+', '+A_('AE')+' are not.','[[S c:>AB.r,>AD.b,>AC.o,>AE.g 0]]']
MD['math-21-2']=['# The system','Three vectors that are **not coplanar** make a base. Add an origin O: a system.','[[S ij 0]]','| normal || the vectors have length 1','| orthogonal || they are ⊥ two by two','| orthonormal || the two together','| direct || $\\vec i$ to you, $\\vec j$ to the right, $\\vec k$ up',
'# M(x, y, z)','@ vco','= \\overrightarrow{OM}=x\\vec i+y\\vec j+z\\vec k','| on the axis (O, $\\vec k$) || x = 0 and y = 0','| in the plane (O, $\\vec i$, $\\vec j$) || z = 0',
'# Vectors with numbers',u_+'(x, y, z) and '+v_+'(x′, y′, z′)','| '+u_+' = '+v_+' || x = x′, y = y′, z = z′','| '+u_+' + '+v_+' || (x + x′, y + y′, z + z′)','| k'+u_+' || (kx, ky, kz)','| ‖'+u_+'‖ || $\\r{x^2+y^2+z^2}$ (orthonormal)',
'# Same direction',v_+' = k'+u_+': the same k three times.','= \\f{x\'}{x}=\\f{y\'}{y}=\\f{z\'}{z}=k','- (2, −1, 3) and (−4, 2, −6) || \\f{-4}{2}=\\f{2}{-1}=\\f{-6}{3}=-2','! Check the three numbers. Two are not enough.',
'# Are three vectors coplanar?',u_+'(1, 0, 1), '+v_+'(0, 1, 1), '+w_+'(2, 3, 5)','- Write '+w_+' = a'+u_+' + b'+v_,'- x and y || a=2,\\quad b=3','- z: check || a+b=5','- It works, so they are coplanar',
'# A new origin O′(a, b, c)','= x=a+x\',\\quad y=b+y\',\\quad z=c+z\'','- M(4, 1, −2) and O′(1, 3, 2) || x\'=4-1=3,\\quad y\'=-2,\\quad z\'=-4']
MD['math-21-3']=['# The vector AB','End minus start:','= \\overrightarrow{AB}(x_B−x_A,\\ y_B−y_A,\\ z_B−z_A)','# Length, midpoint, center','= AB^2=(x_B−x_A)^2+(y_B−y_A)^2+(z_B−z_A)^2','| midpoint I || $x_I=\\f{1}{2}(x_A+x_B)$, the same for y and z','| center of gravity G || $x_G=\\f{1}{3}(x_A+x_B+x_C)$, the same for y and z','! The length formula needs an orthonormal system.',
'# Example: A(1, 2, 3), B(3, 5, 9)','- The vector || \\overrightarrow{AB}(2, 3, 6)','- The length || AB=\\r{4+9+36}=7','- The midpoint || I(2, \\f{7}{2}, 6)',
'# Points on one line','A, B, C are on one line when '+A_('AC')+' = k'+A_('AB')+'.','- A(1, 1, 2), B(2, 3, 1), C(4, 7, −1)','- '+A_('AB')+'(1, 2, −1) and '+A_('AC')+'(3, 6, −3)','- '+A_('AC')+' = 3'+A_('AB')+': one line','For 4 points, do it two times: with C, then with D.',
'# Points in one plane','A, B, C, D are in one plane when:','= \\overrightarrow{AD}=α\\overrightarrow{AB}+β\\overrightarrow{AC}','- '+A_('AB')+'(1, 0, 2), '+A_('AC')+'(0, 1, −1), '+A_('AD')+'(2, 3, 1)','- x and y || α=2,\\quad β=3','- z: check || 2×2+3×(-1)=1','- It works: one plane','If it does not work, ABCD is a tetrahedron: 4 planes.',
'# Find D: a parallelogram','[[S pg: 0]]','- '+A_('AB')+' = '+A_('DC'),'- D = C − '+A_('AB'),'- A(1, 1, 0), B(4, 2, 1), C(5, 5, 3) || D(2, 4, 2)']
