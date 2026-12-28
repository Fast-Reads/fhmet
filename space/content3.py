# Lessons added to units of the app (see PLACE):
# Graphs with |x|, Biggest and smallest, Tangent from a point, Roots of a cubic
# (unit, lesson number, name, after which lesson number)
PLACE=[(6,21,'Roots of a cubic',4),(1,21,'Tangent from a point',6),(1,22,'Biggest and smallest',4),(4,21,'Graphs with |x|',1)]
AB=json.loads(RD('abs.json'));K_='math-4-21'
EX[K_]=AB['EX'];SV[K_]=AB['SV'];SM[K_]=AB['SM']
MD[K_]=['# The curve of |f(x)|','Example: $f(x)=\\f{1}{2}x^2−x−1$ and $g(x)=|f(x)|$.','- Draw C first. The vertex is S(1, −1.5), the zeros are $1−\\r{3}$ and $1+\\r{3}$','- f(x) ≥ 0, over the x-axis: g = f. Keep this part','- f(x) < 0, under the x-axis: g = −f. Turn it up (mirror in the x-axis)','- S(1, −1.5) goes to (1, 1.5): the min becomes a local max','@ absn','! |f(x)| is never under the x-axis.']+AB['MD']
def po(c,v='x'):            # coefficients -> TeX
    o='';n_=len(c)-1
    for i,a in enumerate(c):
        p=n_-i
        if a==0:continue
        t=('' if abs(a)==1 and p else str(abs(a)))+('' if p==0 else v if p==1 else f'{v}^{p}')
        o+=('−' if a<0 else '+' if o else '')+t
    return o or '0'
ev=lambda c,x:sum(a*x**(len(c)-1-i) for i,a in enumerate(c))
mul_=lambda a,b:[sum(a[i]*b[k-i] for i in range(len(a)) if 0<=k-i<len(b)) for k in range(len(a)+len(b)-1)]
pn=lambda x:m_(x) if x>=0 else f'({m_(x)})'
D3=lambda c,al:[z for z in dict.fromkeys(al) if z!=c][:3]
def ln(s,q):return '$y='+po([s,q])+'$'
# --- biggest / smallest
@gen
def opA():
    k=rn.randint(2,25);P=4*k;c=f'{k*k} cm²';return f'A rectangle is made with a wire of {P} cm. The biggest area:',c,D3(c,[f'{P*P} cm²',f'{2*k*k} cm²',f'{4*k} cm²',f'{k*k-1} cm²']),[f'L + w = {2*k}, so L = {2*k} − w',f'A = {2*k}w − w², A′ = {2*k} − 2w = 0: w = {k}',f'L = {k}: A = {k*k}'],['n',k*k,str(k*k),'A =']
@gen
def opL():
    k=rn.randint(3,40);c=f'{k} − w';return f'A rectangle has the perimeter {2*k}. The length L, with w:',c,[f'{2*k} − w',f'{k} + w',f'{2*k} − 2w'],[f'2L + 2w = {2*k}',f'L + w = {k}, so L = {k} − w']
@gen
def opD():
    k=rn.randint(3,40);return f'$A(w)={2*k}w−w^2$. A is the biggest for:',f'w = {k}',[f'w = {2*k}','w = 0',f'w = {k+1}'],[f'A′(w) = {2*k} − 2w',f'= 0 for w = {k}, and the sign goes from + to −'],['n',k,str(k),'w =']
@gen
def opP():
    k=rn.randint(2,20);c=f'{4*k}';return f'A rectangle has the area {k*k}. The smallest perimeter:',c,D3(c,[str(k*k),str(2*k),str(4*k+4),str(8*k)]),[f'L = {k*k} ÷ w, so P = 2w + {2*k*k} ÷ w',f'P′ = 2 − {2*k*k} ÷ w² = 0: w = {k}',f'L = {k}: P = {4*k}'],['n',4*k,c,'P =']
@gen
def opR():
    k=rn.randint(2,15);return f'$P(w)=2w+\\f{{{2*k*k}}}{{w}}$, w > 0. P is the smallest for:',f'w = {k}',D3(f'w = {k}',[f'w = {k*k}',f'w = {2*k}',f'w = {2*k*k}']),[f'$P\'(w)=2−\\f{{{2*k*k}}}{{w^2}}$',f'w² = {k*k}, and w > 0: w = {k}'],['n',k,str(k),'w =']
@gen
def opV():
    a=rn.randint(2,60)*2;return f'$P(w)=\\f{{{a}}}{{w}}+2w$. P′(w) = ?',f'$−\\f{{{a}}}{{w^2}}+2$',[f'$\\f{{{a}}}{{w^2}}+2$',f'$−\\f{{{a}}}{{w}}+2$',f'$−\\f{{{a}}}{{w^2}}+2w$'],["$(\\f{1}{w})'=−\\f{1}{w^2}$","(2w)′ = 2"]
@gen
def opN():
    k=rn.randint(2,30);w=rn.random()<.5
    if w:return f'Two numbers have the sum {2*k}. Their biggest product:',str(k*k),D3(str(k*k),[str(2*k),str(4*k*k),str(k*k-1)]),[f'The numbers are x and {2*k} − x',f'P = {2*k}x − x²: P′ = 0 for x = {k}',f'{k} × {k} = {k*k}'],['n',k*k,str(k*k),'']
    assert k<21;return f'x > 0 and y > 0, xy = {k*k}. The smallest sum x + y:',str(2*k),D3(str(2*k),[str(k*k),str(k),str(k*k+1),str(4*k)]),[f'$S=x+\\f{{{k*k}}}{{x}}$',f'S′ = 0 for x² = {k*k}: x = {k}',f'{k} + {k} = {2*k}'],['n',2*k,str(2*k),'']
@gen
def opW():
    k=rn.randint(2,25);P=4*k;c=f'{k} and {2*k}';return f'A garden is along a wall. The fence is {P} m, on 3 sides only. For the biggest area, the sides are:',c,[f'{2*k} and {2*k}' if k!=2*k else '',f'{k} and {k}',f'{2*k} and {4*k}'],[f'Two sides x, and one side {P} − 2x',f'A = {P}x − 2x², A′ = {P} − 4x = 0: x = {k}',f'The other side: {P} − {2*k} = {2*k}']
@gen
def opB():
    k=rn.randint(1,25);a=6*k;V=k*(a-2*k)**2;c=f'{k}';return f'A square paper of side {a}. We cut a square of side x in each corner and make a box. The volume is the biggest for x = ?',c,D3(c,[str(2*k),str(3*k),str(a),str(k+1)]),[f'V = x({a} − 2x)², 0 < x < {3*k}',f'V′ = ({a} − 2x)({a} − 6x)',f'= 0 for x = {k} (x = {3*k} gives V = 0)'],['n',k,c,'x =']
@gen
def opQ():
    k=rn.randint(1,12);return f'A rectangle is under $y={3*k*k}−x^2$, over the x-axis, with corners (x, 0) and (−x, 0). The biggest area:',str(4*k**3),D3(str(4*k**3),[str(2*k**3),str(6*k*k+1),str(3*k*k),str(k),str(8*k**3)]),[f'A = 2x({3*k*k} − x²) = {6*k*k}x − 2x³',f'A′ = {6*k*k} − 6x² = 0: x = {k}',f'A = 2 × {k} × {2*k*k} = {4*k**3}'],['n',4*k**3,str(4*k**3),'A =']
# --- tangent from a point: f = ax²+bx+c, touch points p and q
def tg():
    a=pk([1,1,-1]);b,c=rn.randint(-4,4),rn.randint(-4,5);xA=rn.randint(-3,3);h=rn.randint(1,3);p,q=xA-h,xA+h;f=[a,b,c];yA=a*p*q+b*xA+c;s=[2*a*p+b,2*a*q+b];assert yA!=ev(f,xA) and all(ev(f,t)+(xA-t)*z==yA for t,z in zip((p,q),s));return f,xA,yA,(p,q),s
A0=lambda f,x,y:f'C is the curve of $f(x)={po(f)}$, and A is the point ({m_(x)}, {m_(y)}). '
NO=lambda f,x,y:f'Check A: f({m_(x)}) = {m_(ev(f,x))}, but the y of A is {m_(y)}. So A is not on C'
LA=lambda x,y:f'y = s(x {"−" if x>0 else "+"} {abs(x)}) {"+" if y>0 else "−"} {abs(y)}' if x and y else f'y = sx {"+" if y>0 else "−"} {abs(y)}' if y else f'y = s(x {"−" if x>0 else "+"} {abs(x)})' if x else 'y = sx'
def EQ(f,x,y):
    a,b,c=f;k=c-y;B=f'({m_(b)}−s)' if b else '−s';K=(m_(k) if k else '')+(('+' if x>0 and k else '−' if x<0 else '')+('' if abs(x)==1 else str(abs(x)))+'s' if x else '')
    return f'{"−" if a<0 else ""}x^2'+('+' if b else '')+f'{B}x'+((f'+({K})' if x else ('+' if k>0 else '')+m_(k)) if K else '')+'=0'
FT=lambda R,v:''.join(f'({v}{"−" if z>0 else "+"}{abs(z)})' if z else v for z in sorted(R,key=lambda z:(z!=0,z)))
two=lambda s,u:f'{u} = {m_(min(s))} or {u} = {m_(max(s))}'
@gen
def tOn():
    f=[pk([1,-1,2]),rn.randint(-4,4),rn.randint(-5,5)];x=rn.randint(-3,3);y=ev(f,x)
    if rn.random()<.5:return A0(f,x,y)+'Is the point A on C?',f'yes: f({m_(x)}) = {m_(y)}',[f'no: f({m_(x)}) = {m_(y+1)}',f'no: f({m_(x)}) = {m_(-y if y else 3)}' if -y!=y+1 else f'no: f({m_(x)}) = {m_(y+2)}','we cannot know'],[f'f({m_(x)}) = {m_(y)}','It is the y of A: A is on C']
    d_=pk([1,2,-1,3]);return A0(f,x,y+d_)+'Is the point A on C?',f'no: f({m_(x)}) = {m_(y)}',[f'yes: f({m_(x)}) = {m_(y+d_)}',f'no: f({m_(x)}) = {m_(y+d_+1)}' if d_!=-1 else f'no: f({m_(x)}) = {m_(y-3)}','we cannot know'],[f'f({m_(x)}) = {m_(y)}',f'The y of A is {m_(y+d_)}: A is not on C']
@gen
def tLi():
    x,y=rn.randint(-5,5),rn.randint(-6,6);assert x and y and x!=y;s=lambda v:f'− {v}' if v>0 else f'+ {-v}';return f'A line passes through the point A({m_(x)}, {m_(y)}). We do not know its slope: we call it s. Find the equation of this line.',f'y {s(y)} = s(x {s(x)})',[f'y {s(x)} = s(x {s(y)})',f'y {s(-y)} = s(x {s(-x)})',f'y {s(y)} = x {s(x)} + s'],['$y−y_A=s(x−x_A)$',f'y {s(y)} = s(x {s(x)})']
@gen
def tSl():
    f,x,y,t_,s=tg();c=two(s,'s');return A0(f,x,y)+'We draw the tangents to C that pass through A. Find their slopes s.',c,D3(c,[two([-z for z in s],'s'),two(t_,'s'),two([z+1 for z in s],'s'),two([s[0],s[1]+2],'s')]),[NO(f,x,y),f'We ask for the slope: way 1. A line through A with slope s: {LA(x,y)}','It meets C when f(x) = y: $'+EQ(f,x,y)+'$','A tangent has only one common point with C: Δ = 0','Δ = $'+po([1,-2*f[1]-4*f[0]*x,f[1]**2-4*f[0]*(f[2]-y)],'s')+'=0$','$'+FT(s,'s')+'=0$',c]
@gen
def tPt():
    f,x,y,t_,s=tg();c=two(t_,'x');return A0(f,x,y)+'We draw the tangents to C that pass through A. At which x do they touch C?',c,D3(c,[two(s,'x'),two([-z for z in t_],'x'),f'x = {m_(x)} only',two([z+1 for z in t_],'x')]),[NO(f,x,y),'So the tangent starts at A and touches C at another point M. We call t the x of M: way 2',"Tangent at M: $y=f'(t)(x−t)+f(t)$",f'Here $f\'(t)={po([2*f[0],f[1]],"t")}$ and $f(t)={po(f,"t")}$',f'The line passes through A. Put x = {m_(x)} and y = {m_(y)}:',f'${m_(y)}=({po([2*f[0],f[1]],"t")})({m_(x) if x else ""}−t)$ $+({po(f,"t")})$',f'Expand, and put all on one side: ${po([1,-2*x,-(f[1]*x+f[2]-y)*f[0]],"t")}=0$','$'+FT(t_,'t')+'=0$',c.replace('x','t')]
@gen
def tEq():
    f,x,y,t_,s=tg();E=[(z,y-z*x) for z in s];i=pk([0,1]);c=ln(*E[i]);w=D3(c,[ln(E[i][0],-E[i][1]) if E[i][1] else ln(E[i][0],2),ln(-E[i][0],E[i][1]) if E[i][0] else ln(1,E[i][1]),ln(E[i][0]+1,E[i][1]),ln(E[i][0],E[i][1]+1)]);w=[z for z in w if z!=ln(*E[1-i])];assert len(w)==3
    return A0(f,x,y)+f'One of the tangents to C that pass through A has the slope {m_(E[i][0])}. Find its equation.',c,w,['The line passes through A and we know its slope: $y−y_A=s(x−x_A)$',f'y − {pn(y)} = {m_(E[i][0])}(x − {pn(x)})',c]
@gen
def tQu():
    f,x,y,t_,s=tg();a,b,c0=f;assert a==1;lin=lambda k,u:('' if k==0 else u if k==1 else '−'+u if k==-1 else m_(k)+u)
    co=f'({m_(b)}−s)' if b else '(−s)';K=c0-y;cst=lambda k,u:(m_(k) if k else '')+(('+' if u>0 and k else '−' if u<0 else '')+('' if abs(u)==1 else str(abs(u)))+'s' if u else '')
    assert x and K;c=f'$x^2+{co}x+({cst(K,x)})=0$';co2=f'({m_(b)}+s)' if b else '(s)';return A0(f,x,y)+f'The line through A with the slope s is {LA(x,y)}. It meets C when f(x) = y. Write this equation in the form ax² + bx + c = 0.',c,[f'$x^2+{co2}x+({cst(K,x)})=0$',f'$x^2+{co}x+({cst(K,-x)})=0$',f'$x^2+{co}x+({cst(-K,x)})=0$'],[f'f(x) = y: ${po(f)}=s(x{"−" if x>0 else "+"}{abs(x)}){"+" if y>0 else "−" if y else ""}{abs(y) if y else ""}$','Put all on the left side',f'With x: {m_(b)} − s',f'Without x: {m_(c0)} − {pn(y)} + {pn(x) if x!=1 else ""}s = {cst(K,x)}']
@gen
def tNb():
    f=[pk([1,-1]),rn.randint(-4,4),rn.randint(-4,4)];x=rn.randint(-3,3);k=pk([0,1,2]);g=rn.randint(1,4);y=ev(f,x)+(0 if k==1 else -f[0]*g if k==2 else f[0]*g);return A0(f,x,y)+'How many tangents to C pass through A?',str(k),[str(z) for z in (0,1,2,3) if z!=k],[f'f({m_(x)}) = {m_(ev(f,x))} and the y of A is {m_(y)}',['A is inside the parabola: no tangent','A is on C: one tangent, at A','A is outside the parabola: two tangents'][k]],['n',k,str(k),'']
# --- cubic
def cu(dbl=False):
    r,p,q=[pk([-4,-3,-2,-1,1,2,3,4]) for _ in range(3)];a=pk([1,1,1,2,-1])
    if dbl:q=r
    else:assert len({r,p,q})==3
    assert r!=0 and p!=r or dbl;assert p!=r;Q_=mul_([a,-a*p],[1,-q]);return mul_([1,-r],Q_),Q_,r,sorted({r,p,q})
fx=lambda c:f'$f(x)={po(c)}$. '
S_=lambda R:', '.join(m_(z) for z in R)
bi=lambda r:f'(x−{r})' if r>0 else f'(x+{-r})'
@gen
def cRo():
    c,Q_,r,R=cu();r=pk(R);w=[z for z in (-4,-3,-2,-1,1,2,3,4,5,6) if ev(c,z)];rn.shuffle(w);return fx(c)+'Which number is a root?',m_(r),[m_(z) for z in w[:3]],['A root gives f(x) = 0',f'f({m_(r)}) = 0. But f({m_(w[0])}) = {m_(ev(c,w[0]))}']
@gen
def cDi():
    c,Q_,r,R=cu();d_=abs(c[-1]);assert c[0]==1 and 3<d_<31;dv_=[z for z in range(1,d_+1) if d_%z==0];assert len(dv_)>2;f_=lambda l:', '.join('±'+str(z) for z in l);o=[z for z in range(1,12) if d_%z];return fx(c)+'The whole numbers to try first:',f_(dv_),D3(f_(dv_),[f_(sorted(dv_[:-1]+[o[0]])),f_(dv_[1:]),f_(o[:len(dv_)]),'±1 only']),[f'Look at the number without x: {m_(c[-1])}',f'Its divisors: {f_(dv_)}']
@gen
def cVa():
    c,Q_,r,R=cu();x=pk([-3,-2,-1,1,2,3]);v=ev(c,x);assert abs(v)<90;t=[a*x**(3-i) for i,a in enumerate(c)];return fx(c)+f'f({m_(x)}) = ?',m_(v),[m_(z) for z in dict.fromkeys([-v,v-2*t[0],v-2*t[2],v+2,v-1]) if z!=v][:3],[' + '.join(pn(z) for z in t if z)+f' = {m_(v)}',f'{m_(x)} is a root' if v==0 else f'{m_(x)} is not a root'],['n',v,m_(v),'']
@gen
def cQu():
    c,Q_,r,R=cu();C_=f'${po(Q_)}$';w=[f'${po(z)}$' for z in ([Q_[0],-Q_[1],Q_[2]],[Q_[0],Q_[1],-Q_[2]],[Q_[0],c[1],Q_[2]],[Q_[0],Q_[1]+1,Q_[2]])];return fx(c)+f'{m_(r)} is a root. ${po(c)}={bi(r)}(\\;?\\;)$',C_,D3(C_,w),[f'Divide by {bi(r).strip("()").replace("−"," − ").replace("+"," + ")}',f'First: {po([c[0],0,0,0])} ÷ x = {po([c[0],0,0])}'.replace('^2','²').replace('^3','³'),f'Last: {m_(c[-1])} ÷ {pn(-r)} = {m_(Q_[2])}']
@gen
def cAl():
    c,Q_,r,R=cu();C_=S_(R);return f'${po(c)}={bi(r)}({po(Q_)})$. All the roots:',C_,D3(C_,[S_(sorted(-z for z in R)),S_([z for z in R if z!=r]),S_([r]),S_(sorted({r,*[-z for z in R if z!=r]}))]),[f'{bi(r).strip("()").replace("−"," − ").replace("+"," + ")} = 0: x = {m_(r)}',f'${po(Q_)}=0$: x = {" or x = ".join(m_(z) for z in R if z!=r)}']
@gen
def cSo():
    c,Q_,r,R=cu();C_=S_(R);return f'Solve ${po(c)}=0$.',C_,D3(C_,[S_(sorted(-z for z in R)),S_(R[:2]),S_([r]),S_(sorted([R[0],R[1],R[2]+1]))]),[f'Try the divisors of {m_(c[-1])}: f({m_(r)}) = 0',f'$={bi(r)}({po(Q_)})$',f'Then Δ: {S_([z for z in R if z!=r])}']
@gen
def cDb():
    c,Q_,r,R=cu(True);o=[z for z in R if z!=r][0];C_=f'touches at x = {m_(r)}, cuts at x = {m_(o)}';return f'$f(x)={"" if c[0]==1 else "−" if c[0]==-1 else c[0]}{bi(r)}^2{bi(o)}$. C and the x-axis: C',C_,[f'cuts at x = {m_(r)}, touches at x = {m_(o)}',f'cuts at x = {m_(r)} and x = {m_(o)}',f'touches at x = {m_(-r)}, cuts at x = {m_(-o)}'],[f'{m_(r)} is a double root: C touches the axis',f'{m_(o)} is a simple root: C cuts it']
@gen
def cPt():
    c,Q_,r,R=cu();C_=', '.join(f'({m_(z)}, 0)' for z in R);return fx(c)+f'{m_(r)} is a root. C cuts the x-axis at:',C_,D3(C_,[', '.join(f'(0, {m_(z)})' for z in R),', '.join(f'({m_(-z)}, 0)' for z in reversed(R)),f'({m_(r)}, 0) only']),[f'$={bi(r)}({po(Q_)})$',f'Roots: {S_(R)}','On the x-axis, y = 0']
RN.update({'st':'The steps','ex':'Write the formula','mx':'Find the max or the min','@opA':'Find the max or the min','@opL':'Write the formula','@opD':'Find the max or the min','@opV':'Derive','@opP':'Find the max or the min',
'on':'Is A on C?','li':'The line through A','de':'Δ = 0','@tOn':'Is A on C?','@tLi':'The line through A','@tNb':'How many tangents?',
'rt':'What is a root?','di':'The divisors','dv':'Divide','@cRo':'What is a root?','@cDi':'The divisors','@cVa':'What is a root?','@cQu':'Divide'})
TG.update({'ex':'opL','mx':'opA','on':'tOn','li':'tLi','rt':'cRo','di':'cDi','dv':'cQu'})
QS={**QS,'math-1-22':[("""
st | "Find the dimensions so that the area is the biggest." First we: | write the area with one letter | derive L × w with two letters ; try some numbers ; draw a curve | One letter only: use the given condition ; Then derive
st | At the biggest area, inside the interval, A′ is: | 0 | the biggest ; negative ; positive | At a max or a min, the derivative is 0
st | A′(w) = 0 for w = 10. How do we know it is a max? | A′ goes from + to − | A′ goes from − to + ; A′ is always + ; 10 is a big number | + then −: goes up, then down
st | P′(w) goes from − to + at w = 9. Then P has at 9: | a minimum | a maximum ; no extremum ; a root | Goes down, then up
ex | A rectangle has the area 81. L with w: | $\\f{81}{w}$ | $81−w$ ; $\\f{w}{81}$ ; $\\f{81}{2w}$ | L × w = 81 ; Divide by w
ex | L = 81/w. The perimeter P = 2L + 2w is: | $\\f{162}{w}+2w$ | $\\f{162}{w}+\\f{2}{w}$ ; $\\f{81}{w}+w$ ; $\\f{81}{2w}+2w$ | 2 × 81/w = 162/w ; 2w stays 2w
""",[('opL',4),('opD',4),('opA',3),('opV',4)]),("""
st | A rectangle has the perimeter 40. The width w is in: | ]0, 20[ | ]−∞, +∞[ ; ]0, 40[ ; ]0, 10[ | w > 0 and L = 20 − w > 0
mx | With the same perimeter, the rectangle with the biggest area is: | a square | very long ; L = 2w ; we cannot know | L = w: a square
mx | With the same area, the rectangle with the smallest perimeter is: | a square | very long ; L = 2w ; there is none | L = w: a square
st | Find the mistake (area 81).<br>① L = 81/w<br>② P = 162/w + 2/w<br>③ P′ = 0 gives w | step ② | step ① ; step ③ ; no mistake | P = 2 × 81/w + 2 × w ; It is 162/w + 2w
""",[('opP',5),('opR',5),('opN',6)]),("""
mx | A box has a square base of side x, no lid, and the volume 32. The paper: $S=x^2+\\f{128}{x}$. S is the smallest for: | x = 4 | x = 2 ; x = 8 ; x = 32 | $S'=2x−\\f{128}{x^2}$ ; x³ = 64: x = 4
mx | $x+\\f{1}{x}$, x > 0. The smallest value: | 2 | 1 ; 0 ; $\\f{1}{2}$ | 1 − 1/x² = 0: x = 1 ; 1 + 1 = 2
mx | M is on $y=x^2$ and A(0, 1). $AM^2=x^4−x^2+1$. AM is the smallest for x² = ? | $\\f{1}{2}$ | 1 ; 0 ; $\\f{1}{4}$ | 4x³ − 2x = 2x(2x² − 1) ; x² = 1/2, and then AM² = 3/4 < 1
st | V(x) = x(12 − 2x)² and V′ = 0 for x = 2 or x = 6. We take 2 because: | x = 6 gives V = 0 | 2 is smaller ; 6 is not a root ; V(2) = 0 | 12 − 2 × 6 = 0: no box ; V(2) = 2 × 64 = 128
""",[('opW',6),('opB',5),('opQ',5)])],
'math-1-21':[("""
on | C is the curve of f. We want the tangents to C that pass through a point A. What do we do first? | check if A is on C | find f″ ; draw the axis ; find the vertex | Calculate $f(x_A)$ and look at the y of A ; Equal: A is on C, the slope is $f'(x_A)$ ; Not equal: A is not on C, the line touches C at another point
on | A is a point <b>on</b> the curve C of f. What is the slope of the tangent at A? | $f'(x_A)$ | $f(x_A)$ ; f′(0) ; $x_A$ | A is on C, so the line touches C at A ; The slope is the derivative at the x of A
de | A line touches a parabola at one point only. We solve f(x) = y. What do we find? | one double root, Δ = 0 | Δ > 0 ; Δ < 0 ; no root | Each root is the x of a common point ; Tangent: one common point only, so one double root
de | We solve f(x) = y for a line and a parabola, and we find Δ > 0. How many common points do they have? | 2 common points | 1 common point ; no common point ; 3 common points | Two roots: the line cuts the parabola at two points ; It is not a tangent
li | A line passes through A: $y−y_A=s(x−x_A)$. What is s? | the slope of the line | the x of A ; the root ; the y of A | It is the number that we look for
""",[('tOn',5),('tLi',6),('tNb',4)]),("""
de | C is the curve of $f(x)=−x^2+x+3$. The line y = sx − s + 4 passes through A(1, 4). It meets C when $−x^2+(1−s)x−1+s=0$. Find Δ. | $(1−s)^2−4(1−s)$ | $(1−s)^2+4(1−s)$ ; $(1−s)^2−4$ ; $(1+s)^2−4(1−s)$ | Δ = b² − 4ac with a = −1, b = 1 − s and c = −1 + s ; −4 × (−1)(−1 + s) = −4(1 − s)
de | The line with slope s is a tangent when $(1−s)^2−4(1−s)=0$. Find s. | 1 or −3 | 1 or 5 ; −1 or 3 ; 1 only | Factor: (1 − s)(1 − s − 4) = 0 ; (1 − s)(−3 − s) = 0 ; s = 1 or s = −3
de | C is the curve of $f(x)=−x^2+x+3$. The two tangents to C that pass through A(1, 4) have the slopes 1 and −3. Find their equations. | y = x + 3 and y = −3x + 7 | y = x + 4 and y = −3x + 4 ; y = −x + 3 and y = 3x + 7 ; y = x + 3 only | The line passes through A(1, 4): y − 4 = s(x − 1) ; s = 1: y − 4 = x − 1, so y = x + 3 ; s = −3: y − 4 = −3(x − 1), so y = −3x + 7
de | We solve $(1−s)^2=4(1−s)$. Why can we not divide by (1 − s)? | we lose the root s = 1 | it is too long ; s is negative ; the result is wrong for s = −3 | 1 − s can be 0 ; Do not divide: factor
""",[('tQu',5),('tSl',6),('tEq',5)]),("""
de | f is a function of degree 3, and the point A is not on its curve. How do we find the tangents that pass through A? | with t, the x of the point where the line touches the curve | with Δ = 0 ; with the slope $f'(x_A)$ ; with the vertex | Δ is only for degree 2: way 1 does not work ; Way 2: write y = f′(t)(x − t) + f(t), and put A in it
de | C is the curve of $f(x)=x^3$. The point A(0, 2) is not on C. We draw the tangent to C that passes through A. At which x does it touch C? | x = −1 | x = 1 ; x = 0 ; x = −2 | We call t the x of the point where it touches C ; Tangent: y = 3t²(x − t) + t³ ; Put A in it, x = 0 and y = 2: 2 = −3t³ + t³ = −2t³ ; t³ = −1: t = −1
de | C is the curve of $f(x)=\\f{1}{x}$. The point A(1, 0) is not on C. We draw the tangent to C that passes through A. At which x does it touch C? | $x=\\f{1}{2}$ | $x=1$ ; $x=2$ ; $x=−1$ | We call t the x of the point where it touches C ; Tangent: $y=−\\f{1}{t^2}(x−t)+\\f{1}{t}$ ; Put A in it: $0=−\\f{1}{t^2}(1−t)+\\f{1}{t}$ ; Multiply by t²: 0 = −1 + t + t, so t = 1/2
de | The line y = 2x + k is a tangent to the curve $y=x^2$. Find the number k. | −1 | 1 ; 0 ; −2 | Common points: x² = 2x + k, so x² − 2x − k = 0 ; Tangent: Δ = 0 ; Δ = 4 + 4k = 0, so k = −1
de | The line y = mx − 4 is a tangent to the curve $y=x^2$. Find all the values of m. | 4 or −4 | 4 only ; 2 or −2 ; 16 | Common points: x² = mx − 4, so x² − mx + 4 = 0 ; Tangent: Δ = 0 ; Δ = m² − 16 = 0, so m = 4 or m = −4
""",[('tPt',6),('tSl',4),('tEq',4),('tQu',2)])],
'math-6-21':[("""
rt | r is a root of f when: | f(r) = 0 | f(0) = r ; f′(r) = 0 ; f(r) = r | C cuts or touches the x-axis at x = r
rt | f(1) = 0. Then f(x) has the factor: | x − 1 | x + 1 ; x ; 1 − 1 | Root r gives the factor (x − r)
rt | f(−2) = 0. Then f(x) has the factor: | x + 2 | x − 2 ; 2x ; −2x | x − (−2) = x + 2
di | $2x^3−6x+4=0$. The whole numbers to try: | ±1, ±2, ±4 | ±1, ±2, ±3, ±6 ; ±2 only ; ±3, ±6 | The number without x is 4 ; Its divisors: 1, 2, 4
rt | The sum of the coefficients of f is 0. Then a root is: | 1 | 0 ; −1 ; 2 | f(1) = the sum of the coefficients ; 2 − 6 + 4 = 0
""",[('cRo',5),('cVa',5),('cDi',5)]),("""
dv | $2x^3−6x+4=(x−1)(\\;?\\;)$ | $2x^2+2x−4$ | $2x^2−2x−4$ ; $2x^2−4$ ; $2x^2+2x+4$ | 2x³ ÷ x = 2x². Take away 2x³ − 2x²: 2x² stays ; 2x² ÷ x = 2x. Then −4x ÷ x = −4 ; Check: (−1) × (−4) = 4
dv | To divide $2x^3−6x+4$, we write it: | $2x^3+0x^2−6x+4$ | $2x^3−6x^2+4$ ; $2x^3−6x+4x^2$ ; $2x^2−6x+4$ | There is no x²: write 0x² ; So the columns stay in order
dv | We divide f(x) by (x − r) and r is a root. The rest is: | 0 | 1 ; r ; f(0) | The rest is f(r) = 0
rt | A cubic has at most how many roots? | 3 | 2 ; 1 ; 4 | (x − r) gives 1, and the degree 2 part gives 2 at most
""",[('cQu',8),('cAl',8)]),("""
dv | $2x^3−6x+4=2(x−1)^2(x+2)$. C and the x-axis: | touches at 1, cuts at −2 | cuts at 1, touches at −2 ; cuts at 1 and −2 ; touches at 1 and 2 | 1 is a double root ; f changes sign at −2 only
dv | $2x^3−6x+4≥0$ for: | x ≥ −2 | x ≥ 1 ; −2 ≤ x ≤ 1 ; every x | = 2(x − 1)²(x + 2) ; The square is ≥ 0: the sign is the sign of x + 2
dv | $x^3−x^2+x−1=0$. The real roots: | 1 only | 1 and −1 ; 1, −1 and 0 ; none | f(1) = 0 ; (x − 1)(x² + 1), and x² + 1 is never 0
dv | $x^3−3x+m=0$ has the root 2. m = ? | −2 | 2 ; 14 ; −14 | 8 − 6 + m = 0
""",[('cSo',7),('cPt',5),('cDb',5)])]}
WX['math-1-22']=[
o_('Find the biggest rectangle with a wire of 40 cm.','2L + 2w = 40, so L = 20 − w ; A = Lw = 20w − w² ; A′ = 20 − 2w ; A′ = 0 for w = 10 ; A′ goes from + to −: a max ; L = 10 and w = 10','Condition, formula, derivative, zero, sign, answer'),
dict(t='n',q='A wire of 40 cm makes a rectangle. Find L and w for the biggest area.',a=[['L =',10,'10'],['w =',10,'10']],s=['A = 20w − w²','A′ = 20 − 2w = 0: w = 10','L = 20 − 10 = 10'],g_='opA'),
dict(t='n',q='A rectangle has the area 81 cm². Find L and w for the smallest perimeter.',a=[['L =',9,'9'],['w =',9,'9']],s=['P = 162/w + 2w','P′ = −162/w² + 2 = 0: w² = 81','w = 9 and L = 81 ÷ 9 = 9'],g_='opP'),
dict(t='t',q='P(w) = 162/w + 2w, w > 0. Fill the signs of P′.',x=['0','9','+∞'],s_=0,z=['','0',''],f=None,k=[],s=['P′ = 2 − 162/w²','w < 9: 162/w² > 2, so −','w > 9: +. A min at 9'],n='P′(w)',sg=['−','+']),
n('Two numbers have the sum 14. Find their biggest product.',49,'x(14 − x) = 14x − x² ; 14 − 2x = 0: x = 7 ; 7 × 7 = 49',g_='opN'),
n('A garden along a wall: fence of 60 m on 3 sides. Find the biggest area.',450,'A = x(60 − 2x) = 60x − 2x² ; 60 − 4x = 0: x = 15 ; 15 × 30 = 450','A =',g_='opW'),
n('A square paper of side 12. Cut squares of side x in the corners and make a box. Find the biggest volume.',128,'V = x(12 − 2x)² ; V′ = (12 − 2x)(12 − 6x): x = 2 ; V = 2 × 64 = 128','V =',g_='opB'),
g_('Match the problem and its function.','rectangle, perimeter 40, area ; rectangle, area 81, perimeter ; two numbers, sum 40, product','20w − w² ; 162/w + 2w ; 40x − x²','Replace the second letter with the condition'),
c_('Tap ALL that is true for the area A(w) = 20w − w².','A′(w) = 20 − 2w ; the max is 100 ; w is between 0 and 20','the max is 10 ; A′ goes from − to + ; A has a min at w = 10','A(10) = 200 − 100 = 100'),
s_('A rectangle has the area 81. Show that P has a <b>minimum</b> at w = 9, with inequalities.','P′ = −162/w² + 2 ; w < 9: w² < 81, so 1/w² > 1/81 and 162/w² > 2: P′ < 0 ; w > 9: w² > 81, so 162/w² < 2: P′ > 0 ; P′ goes from − to +: a minimum'),
s_('A can has the volume 16π cm³: V = πr²h. Find r for the smallest surface S = 2πr² + 2πrh.','h = 16/r² ; S = 2πr² + 32π/r ; S′ = 4πr − 32π/r² = 0 ; r³ = 8: r = 2 ; S′ goes from − to +: a min. h = 4'),
s_('M(x, y) is on y = 4 − x², with x > 0 and y > 0. Find the biggest area of the rectangle with the corners O and M.','A = xy = 4x − x³ ; A′ = 4 − 3x² = 0 ; $x=\\f{2}{\\r{3}}$ ; $A=\\f{2}{\\r{3}}×\\f{8}{3}=\\f{16}{3\\r{3}}$ ; A′ goes from + to −: a max')]
WX['math-1-21']=[
o_('C is the curve of $f(x)=−x^2+x+3$. We want the tangents to C that pass through A(1, 4). Put the steps in order.','f(1) = 3 ≠ 4: A is not on C ; The line through A: y − 4 = s(x − 1) ; f(x) = y: −x² + (1 − s)x − 1 + s = 0 ; Tangent: Δ = 0 ; (1 − s)(−3 − s) = 0: s = 1 or s = −3 ; y = x + 3 and y = −3x + 7','A on C? Then line, equation, Δ = 0, s'),
dict(t='n',q='C is the curve of $f(x)=−x^2+x+3$. The point A(1, 4) is not on C. Two tangents to C pass through A. Find their slopes s (the small one first).',a=[['s =',-3,'−3'],['s =',1,'1']],s=['−x² + (1 − s)x − 1 + s = 0','Δ = (1 − s)² − 4(1 − s) = 0','(1 − s)(−3 − s) = 0'],g_='tSl'),
dict(t='n',q='C is the curve of $f(x)=x^2$. The point A(1, −3) is not on C. Two tangents to C pass through A. Find their slopes s (the small one first).',a=[['s =',-2,'−2'],['s =',6,'6']],s=['y = s(x − 1) − 3','x² − sx + s + 3 = 0','Δ = s² − 4s − 12 = 0: s = −2 or 6'],g_='tSl'),
dict(t='f',q='C is the curve of $f(x)=−x^2+x+3$. B is the point of C with x = 1. Write the equation of the tangent at B.',a=['@4-x','−x+4'],l='$y=$',s=['f(1) = 3','f′(x) = −2x + 1: f′(1) = −1','y = −(x − 1) + 3 = −x + 4']),
n('The line y = 3x + k is a tangent to the curve $y=x^2+x$. Find the number k.',-1,'x² − 2x − k = 0 ; Δ = 4 + 4k = 0 ; k = −1','k =','−1'),
n('C is the curve of $f(x)=x^2−4x+5$, and A is the point (2, 3). How many tangents to C pass through A?',0,'f(2) = 1 and the y of A is 3 ; A is inside the parabola ; No tangent',g_='tNb'),
c_('C is the curve of $f(x)=x^2$, and A is the point (0, −1). Tap ALL that is true.','A is not on C ; y = 2x − 1 is tangent to C ; y = −2x − 1 is tangent to C ; there are 2 tangents through A','y = x − 1 is tangent to C ; A is on C','y = sx − 1: x² − sx + 1 = 0 ; Δ = s² − 4 = 0: s = ±2'),
g_('We solve f(x) = y for a parabola C and a line. Match Δ and the line.','Δ > 0 ; Δ = 0 ; Δ < 0','the line cuts C at 2 points ; the line is tangent to C ; the line does not touch C','f(x) = y, then count the roots'),
dict(t='n',q='C is the curve of $f(x)=x^3$. The point A(0, 16) is not on C. The tangent to C that passes through A touches C at x = t. Find t.',a=[['t =',-2,'−2']],s=['Tangent at t: y = 3t²(x − t) + t³','It passes through A(0, 16): 16 = −3t³ + t³ = −2t³','t³ = −8: t = −2']),
s_('C is the curve of $f(x)=x^2−6x+5$. Find the tangents to C that pass through the point A(3, −8).','f(3) = −4: A is not on C ; y = s(x − 3) − 8 ; x² − (6 + s)x + 13 + 3s = 0 ; Δ = (6 + s)² − 4(13 + 3s) = s² − 16 = 0 ; s = 4: y = 4x − 20. s = −4: y = −4x + 4'),
s_('C is the curve of $f(x)=−\\f{1}{2}x^2+2x−\\f{3}{2}$, and (d) is the line x − 2y − 7 = 0. The point A(4, −3/2) is on C. Show that the tangent to C at A is perpendicular to (d).','f′(x) = −x + 2, so the slope of T is f′(4) = −2 ; (d): y = x/2 − 7/2, slope 1/2 ; −2 × 1/2 = −1 ; So T ⊥ (d)'),
s_('C is the curve of $f(x)=−x^2+x+3$. Find the tangents to C that pass through A(1, 4) with way 2: call t the x of the point where the line touches C.','Tangent at t: y = (−2t + 1)(x − t) − t² + t + 3 ; It passes through A(1, 4): 4 = (−2t + 1)(1 − t) − t² + t + 3 ; t² − 2t = 0: t = 0 or t = 2 ; t = 0: y = x + 3. t = 2: y = −3x + 7')]
WX['math-6-21']=[
o_('Solve $2x^3−6x+4=0$.','Divisors of 4: ±1, ±2, ±4 ; f(1) = 2 − 6 + 4 = 0: 1 is a root ; Divide by x − 1: 2x² + 2x − 4 ; Solve 2x² + 2x − 4 = 0: x = 1 or x = −2 ; The roots are 1 and −2','Try, divide, then degree 2'),
dict(t='n',q='$2x^3−6x+4=0$. Find the two different roots (small first).',a=[['x =',-2,'−2'],['x =',1,'1']],s=['f(1) = 0','(x − 1)(2x² + 2x − 4) = 0','2x² + 2x − 4 = 0: 1 and −2']),
dict(t='f',q='$x^3−7x+6=(x−1)(\\;?\\;)$. Write the missing part.',a=['@x*x+x-6','x^{2}+x−6'],l='= ',s=['x³ ÷ x = x²','x² stays: + x','6 ÷ (−1) = −6'],g_='cQu'),
dict(t='n',q='$x^3−7x+6=0$. Find the three roots, from small to big.',a=[['x =',-3,'−3'],['x =',1,'1'],['x =',2,'2']],s=['f(1) = 0','(x − 1)(x² + x − 6)','x² + x − 6 = 0: 2 and −3'],g_='cSo'),
c_('$f(x)=x^3+2x^2−5x−6$. Tap ALL the roots.','−1 ; 2 ; −3','1 ; 3 ; −2','f(−1) = −1 + 2 + 5 − 6 = 0 ; (x + 1)(x² + x − 6)'),
n('$x^3+ax−8=0$ has the root 2. Find a.',0,'8 + 2a − 8 = 0 ; a = 0','a ='),
n('Find the rest when we divide $x^3−2x+5$ by x − 2.',9,'The rest is f(2) ; 8 − 4 + 5 = 9'),
g_('Match the root and the factor.','1 ; −2 ; 4','x − 1 ; x + 2 ; x − 4','Root r: factor x − r'),
dict(t='t',q='$f(x)=2(x−1)^2(x+2)$. Fill the signs of f.',x=['−∞','−2','1','+∞'],s_=0,z=['','0','0',''],f=None,k=[],s=['(x − 1)² is never negative','The sign is the sign of x + 2','−, then +, then +'],n='f(x)',sg=['−','+','+']),
s_('Solve $x^3−4x^2+x+6=0$.','Divisors of 6: ±1, ±2, ±3, ±6 ; f(−1) = −1 − 4 − 1 + 6 = 0 ; (x + 1)(x² − 5x + 6) = 0 ; x² − 5x + 6 = 0: 2 and 3 ; Roots: −1, 2, 3'),
s_('C: $y=x^3−3x$ and (d): y = 2. Find the common points.','x³ − 3x − 2 = 0 ; f(2) = 8 − 6 − 2 = 0: x = 2 ; (x − 2)(x² + 2x + 1) = (x − 2)(x + 1)² ; x = 2 and x = −1 (double: tangent) ; Points (2, 2) and (−1, 2)'),
s_('$f(x)=2x^3−6x+4$. Study f and say where C is with the x-axis.','f′ = 6x² − 6 = 0: x = ±1 ; Max f(−1) = 8, min f(1) = 0 ; f = 2(x − 1)²(x + 2) ; C cuts the axis at −2 and touches it at 1')]
MD['math-1-22']=['# The question','"Find the dimensions so that the area is the biggest", or "so that the perimeter is the smallest".','# 5 steps','| 1 || Write what you know (the condition)','| 2 || Write the area or the perimeter with **one letter**','| 3 || Derive','| 4 || Solve: derivative = 0','| 5 || Check the sign: + then − is a max, − then + is a min',
'# Example 1: the biggest area','A wire of 40 cm makes a rectangle.','- The condition || 2L+2w=40\\ ⟹\\ L=20−w','- The area || A=Lw=20w−w^2','- Derive || A\'=20−2w','- Zero || 20−2w=0\\ ⟹\\ w=10,\\quad L=10','- A′ goes from + to −: a max. The area is 100 cm²','@ opt','! w is a length: 0 < w < 20. Not from −∞ to +∞.',
'# Example 2: the smallest perimeter','A rectangle has the area 81 cm².','- The condition || L=\\f{81}{w}','- The perimeter || P=2L+2w=\\f{162}{w}+2w','- Derive || P\'=−\\f{162}{w^2}+2','- Zero || w^2=81\\ ⟹\\ w=9,\\quad L=9','- w < 9 || \\f{162}{w^2}>2,\\quad P\'<0','- w > 9 || \\f{162}{w^2}<2,\\quad P\'>0','- P′ goes from − to +: a min. The perimeter is 36 cm','! It is + 2w, not + 2/w.','# Remember','Same perimeter: the square has the biggest area. Same area: the square has the smallest perimeter.']
MD['math-1-21']=['# The words','| C || the curve of f','| A || a point that the question gives. It can be on C, or **not on C**','| tangent through A || a line that passes through A and touches C','| M || the point where the line touches C',
'# Why a point A that is not on C?','Many lines pass through A. We look for the ones that touch C. They start at A and touch C **at another point M**.','Here A(1, 4) is not on C. Move s, the slope. Stop when the line touches C:','@ tanp',
'# Summary: what do I do?','First, calculate $f(x_A)$ and look at the y of A.','| $f(x_A)=y_A$ || A **is on C**. The line touches C at A. The slope is $f\'(x_A)$','| $f(x_A)≠y_A$ || A **is not on C**. Use way 1 or way 2','A is not on C. Which way?','| f has degree 2, and we want the slope or the equation || **Way 1**: the slope s, then Δ = 0','| we want the x where it touches C || **Way 2**: t, the x of M','| f does not have degree 2 ($x^3$, $\\f{1}{x}$…) || **Way 2** only','! "Tangent **at** A": A is on C. "Tangent **through** A": check first.',
'# If A is on C','$f(x)=x^2$ and A(3, 9).','- Check || f(3)=9=y_A','- The slope || f\'(x)=2x\\ ⟹\\ f\'(3)=6','- The tangent || y=6(x−3)+9=6x−9',
'# Way 1: the slope s','$f(x)=−x^2+x+3$ and A(1, 4).','- Check: A is not on C || f(1)=3≠4','- A line through A with slope s || y=s(x−1)+4','- It meets C: f(x) = y || −x^2+(1−s)x−1+s=0','- Tangent: only one common point || Δ=0','- Calculate Δ || (1−s)^2−4(1−s)=0','- Factor || (1−s)(−3−s)=0','- Two slopes || s=1\\ \\text{or}\\ s=−3','- s = 1 || y=x+3','- s = −3 || y=−3x+7','! Do not divide by (1 − s): you lose s = 1. Factor.',
'# Way 2: the point M','The same f and the same A(1, 4). We call **t** the x of M.','- The tangent at M || y=f\'(t)(x−t)+f(t)','- With our f || y=(−2t+1)(x−t)−t^2+t+3','- It passes through A: x = 1, y = 4 || 4=(−2t+1)(1−t)−t^2+t+3','- Expand || t^2−2t=0','- It touches C at || t=0\\ \\text{or}\\ t=2','- The slopes || f\'(0)=1,\\quad f\'(2)=−3',
'# Way 2 with x³','$f(x)=x^3$ and A(0, 2).','- Check: A is not on C || f(0)=0≠2','- The tangent at M || y=3t^2(x−t)+t^3','- It passes through A || 2=−3t^3+t^3=−2t^3','- So || t=−1','- The tangent || y=3x+2']
MD['math-6-21']=['# The question','Find where C cuts the x-axis: solve f(x) = 0. Here f has degree 3.','# Step 1: find one root','Look at the number without x. Try its **divisors**, + and −.','- $2x^3−6x+4=0$. Divisors of 4 || ±1,\\ ±2,\\ ±4','- Try 1 || f(1)=2−6+4=0','- 1 is a root, so (x − 1) is a factor','@ cub','! Fast: if the sum of the coefficients is 0, then 1 is a root.',
'# Step 2: divide by (x − 1)','Write 0x² for the missing term: 2x³ + 0x² − 6x + 4.','- 2x³ ÷ x = **2x²**. Take away 2x³ − 2x² || 2x^2−6x+4','- 2x² ÷ x = **2x**. Take away 2x² − 2x || −4x+4','- −4x ÷ x = **−4**. Take away −4x + 4 || 0','= 2x^3−6x+4=(x−1)(2x^2+2x−4)','! The rest must be 0. If not, look for the mistake.',
'# Step 3: solve the degree 2 part','- $2x^2+2x−4=0$ || x=1\\ \\text{or}\\ x=−2','- The roots || x=1\\ \\text{(double)},\\quad x=−2','- The points || A(1, 0),\\quad B(−2, 0)','# On the graph','| simple root || C **cuts** the x-axis','| double root || C **touches** the x-axis','Here C touches at 1 and cuts at −2.']
XTRA=RD('abs.js')+r'''Object.assign(XP,{absn:{s:[],b:['f(x)','|f(x)|'],d:(v,k)=>{const f=t=>t*t/2-t-1,r=Math.sqrt(3);return k?{c:[[t=>Math.abs(f(t)),'r'],[f,'b',1-r,1+r,1]],p:[[1,1.5,'','o'],[1,-1.5,'S','k',1,12,18]]}:{c:[[f,'b']],p:[[1,-1.5,'S','k',1,12,18]]}},y:(_,k)=>k?'The part under the x-axis goes up':'C: under the x-axis between the two zeros'},
opt:{s:[['w',1,19,1,4]],d:([w])=>{const l=20-w,k=11,W=l*k,H=w*k,x=(300-W)/2,m=w===10;return `<svg class="fig" style="max-width:340px" viewBox="0 0 300 250" role="img" aria-label="Rectangle"><rect x="${x}" y="${120-H/2}" width="${W}" height="${H}" fill="${m?'#e8a800':CB}" fill-opacity=".25" stroke="${m?'#e8a800':CB}" stroke-width="3"/><text x="150" y="${H>40?126:120-H/2-8}" text-anchor="middle" class="lb">${l} × ${w}</text></svg>`},y:([w])=>`L = 20 − ${w} = ${20-w}<br>Area = ${20-w} × ${w} = ${(20-w)*w}<br>${w===10?ok_('The biggest: a square',1):w<10?'A′ > 0: w must be bigger':'A′ < 0: w must be smaller'}`},
tanp:{s:[['s',-6,4,1,-6]],d:([s])=>({c:[[t=>-t*t+t+3,'b'],[t=>4+s*(t-1),s===1||s===-3?'g':'r']],p:[[1,4,'A','o',1,14,-6],...(s===1?[[0,3,'M','k']]:s===-3?[[2,1,'M','k']]:[])]}),y:([s])=>{const d=(1-s)**2-4*(1-s);return `Δ = ${r2(d)}<br>${d===0?ok_('The line touches C at M: tangent',1):d>0?'2 common points: not a tangent':'No common point: not a tangent'}`}},
cub:{s:[['x',-4,4,1,2]],d:([x])=>({c:[[t=>t**3-3*t+2,'b']],p:Math.abs(x)<=2?[[x,x**3-3*x+2,'','o']]:[]}),y:([x])=>{const f=2*x**3-6*x+4;return `f(${r2(x)}) = ${r2(f)}<br>${f?ok_('Not 0: not a root',0):ok_(r2(x)+' is a root',1)}<br><small>The drawing is y = f(x) ÷ 2</small>`}}});
'''
