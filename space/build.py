# Puts the Space units into index.html: lessons, questions (answers computed from coordinates), similar questions after a mistake
import json,random,math,itertools as it
import os,re,sys
HERE=os.path.dirname(os.path.abspath(__file__));RD=lambda f:open(os.path.join(HERE,f),encoding='utf-8').read()
V={'A':(0,0,0),'B':(1,0,0),'C':(1,1,0),'D':(0,1,0),'E':(0,0,1),'F':(1,0,1),'G':(1,1,1),'H':(0,1,1)}
sb=lambda a,b:tuple(x-y for x,y in zip(a,b));dt=lambda a,b:sum(x*y for x,y in zip(a,b));cr=lambda a,b:(a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
d=lambda l:sb(V[l[1]],V[l[0]]);Z=(0,0,0)
N=lambda p:cr(sb(V[p[1]],V[p[0]]),sb(V[p[2]],V[p[0]]))
LN=[a+b for a,b in it.combinations('ABCDEFGH',2)];n2=lambda l:dt(d(l),d(l))
ED=[l for l in LN if n2(l)==1];FD=[l for l in LN if n2(l)==2];SDG=[l for l in LN if n2(l)==3]
FC=['ABC','EFG','ABF','DCG','ADH','BCG'];DP=['ACG','BDH','ABG','DCF','BCH','ADG'];TP=['BDE','CFH','ACF','ACH','BEG','DEG','BDG','AFH']
on=lambda x,p:dt(N(p),sb(V[x],V[p[0]]))==0
par=lambda a,b:cr(d(a),d(b))==Z
def ll(a,b):
    if par(a,b):return 'p'
    return 'c' if dt(cr(d(a),d(b)),sb(V[a[0]],V[b[0]]))==0 else 's'
orth=lambda a,b:dt(d(a),d(b))==0
def lp(l,p):return 'i' if on(l[0],p) and on(l[1],p) else 'p' if dt(d(l),N(p))==0 else 'c'
perp=lambda l,p:cr(d(l),N(p))==Z
ppar=lambda p,q:cr(N(p),N(q))==Z
pperp=lambda p,q:dt(N(p),N(q))==0
ang=lambda a,b:round(math.degrees(math.acos(abs(dt(d(a),d(b)))/math.sqrt(n2(a)*n2(b)))),2)
fig=lambda *t:'[[S c:'+','.join(t)+' 0]]'
face=lambda p:max((''.join(o) for o in [[x for x in 'ABCDEFGH' if on(x,p)]]),key=len)
def poly(p):  # vertices of the section in order
    q=[x for x in 'ABCDEFGH' if on(x,p)];c=[sum(V[x][i] for x in q)/len(q) for i in range(3)];n=N(p);u=sb(V[q[0]],c);w=cr(n,u)
    return ''.join(sorted(q,key=lambda x:math.atan2(dt(sb(V[x],c),w)/math.sqrt(dt(w,w)),dt(sb(V[x],c),u)/math.sqrt(dt(u,u)))))
L=lambda l:f'({l})'
CB='Cube ABCDEFGH. '
rn=random.Random(7);pk=rn.choice
G={}
def gen(f):G[f.__name__]=f;return f
def W(ok,pool,k=3):
    p=[x for x in dict.fromkeys(pool) if x not in ok];rn.shuffle(p);assert len(p)>=k;return p[:k]
LLO={'p':'parallel','c':'they cut each other','s':'skew: not in one plane'}
def _ll(P1,P2):
    k=pk('pcs');a,b=pk(P1),pk(P2);assert a!=b and ll(a,b)==k
    cm=set(a)&set(b);st={'p':['Same direction','No common point: parallel, so they form one plane'],'c':[('Common point: '+cm.pop()) if cm else 'They are in the same plane and not parallel','So they cut each other'],'s':['No common point, and not parallel','No plane contains the two lines: skew']}[k]
    return CB+f'({a}) and ({b}) are:'+fig(a+'.r',b+'.b'),LLO[k],[LLO[x] for x in 'pcs' if x!=k]+['the same line'],st
@gen
def llE():return _ll(ED,ED)
@gen
def llF():return _ll(ED+FD,FD+SDG)
LPO={'i':'inside the plane: (d) ⊂ (P)','p':'parallel to the plane','c':'cuts the plane in one point'}
def _lp(A,B):
    k=pk('ipc');l,p=pk(A),pk(B);assert lp(l,p)==k
    x=[z for z in l if on(z,p)];st={'i':[f'{l[0]} and {l[1]} are both in the plane','So the whole line is in the plane'],'p':['No common point with the plane','So the line is parallel to the plane'],'c':[(f'{x[0]} is in the plane, {[z for z in l if z!=x[0]][0]} is not' if x else 'The two points are not in the plane, and the line is not parallel to it'),'One common point']}[k]
    return CB+f'({l}) and the plane ({p}):'+fig(poly(p)+'.y',l+'.r'),LPO[k],[LPO[z] for z in 'ipc' if z!=k]+['cuts the plane in two points'],st
@gen
def lpE():return _lp(ED,FC)
@gen
def lpF():return _lp(FD+ED,DP+FC)
@gen
def ppC():
    p,q=pk(FC+DP),pk(FC+DP);assert p!=q and not ppar(p,q);c=[x for x in 'ABCDEFGH' if on(x,p) and on(x,q)];assert len(c)==2;l=''.join(c)
    al=[z for z in LN if (lp(z,p)=='i')!=(lp(z,q)=='i') and z!=l]
    return CB+f'The planes ({p}) and ({q}) cut in:'+fig(poly(p)+'.y',poly(q)+'.b'),L(l),[L(z) for z in W([l],al)],[f'{l[0]} is in the two planes. {l[1]} too',f'Two planes cut in a line: ({l})']
@gen
def ppP():
    p=pk(FC+['BDE','ACF','ACH','BEG','CFH','DEG']);al=[q for q in FC+DP+TP if q!=p];o=[q for q in al if ppar(p,q) and poly(q)!=poly(p)];assert o;c=pk(o)
    return CB+f'Which plane is parallel to ({p})?'+fig(poly(p)+'.y'),L(c),[L(z) for z in W([c],[q for q in al if not ppar(p,q)])],[f'No common point with ({p})',f'Two intersecting lines of ({c}) are parallel to ({p})']
@gen
def orE():
    a=pk(ED);c=pk([z for z in LN if orth(a,z) and ll(a,z)=='s']);w=W([],[z for z in ED+FD+SDG if not orth(a,z) and z!=a])
    f=next((p for p in FC if perp(a,p)))
    return CB+f'Which line is orthogonal to ({a})?'+fig(a+'.r'),L(c),[L(z) for z in w],[f'({a}) ⊥ the plane ({f})',f'({c}) is parallel to this plane, or in it',f'So ({c}) is orthogonal to ({a})']
@gen
def orF():
    a=pk(FD);c=pk([z for z in FD+SDG+ED if orth(a,z) and not set(a)&set(z)]);w=W([],[z for z in FD+SDG+ED if not orth(a,z) and z!=a])
    p=next((q for q in FC+DP+TP if perp(a,q)),None);assert p
    return CB+f'Which line is orthogonal to ({a})?'+fig(a+'.r'),L(c),[L(z) for z in w],[f'({a}) ⊥ the plane ({p})',f'({c}) is in this plane or parallel to it']
@gen
def pE():
    p=pk(FC);c=pk([l for l in ED if perp(l,p)]);w=W([],[l for l in LN if not perp(l,p)])
    e=[z for z in ED if lp(z,p)=='i' and set(z)&set(c)][:2]
    return CB+f'Which line is ⊥ to the plane ({p})?'+fig(poly(p)+'.y'),L(c),[L(z) for z in w],[f'({c}) ⊥ ({e[0]}) and ({c}) ⊥ ({e[1]})','Two intersecting lines of the plane: enough']
@gen
def pD():
    p=pk(DP+TP);c=pk([l for l in FD+SDG if perp(l,p)]);w=W([],[l for l in FD+SDG if not perp(l,p)])
    e=[z for z in LN if lp(z,p)=='i' and orth(z,c)][:2]
    return CB+f'Which line is ⊥ to the plane ({p})?'+fig(poly(p)+'.y'),L(c),[L(z) for z in w],[f'({c}) is orthogonal to ({e[0]}) and to ({e[1]})',f'They cut each other in ({p}), so ({c}) ⊥ ({p})']
@gen
def pL():
    l=pk(ED+FD);c=pk([p for p in FC+DP+TP if perp(l,p)]);w=W([],[p for p in FC+DP+TP if not perp(l,p)])
    return CB+f'Which plane is ⊥ to ({l})?'+fig(l+'.r'),L(c),[L(z) for z in w],[f'({l}) must be orthogonal to two intersecting lines of the plane',f'Here ({poly(c)[:2]}) and ({poly(c)[1:3]}) of ({c})']
@gen
def aL():
    a,b=pk(ED+FD),pk(ED+FD);k=ang(a,b);assert k in(45,60,90) and a!=b
    if k==90 and rn.random()<.6:raise AssertionError
    t=[(x,y,z) for x,y,z in it.permutations('ABCDEFGH',3) if par(x+y,a) and par(x+z,b)];x,y,z=t[0];s=lambda u,v:''.join(sorted(u+v))
    T_=f'triangle {x}{y}{z}';st=[]
    if s(x,y)!=a:st.append(f'({a}) // ({s(x,y)})')
    if s(x,z)!=b:st.append(f'({b}) // ({s(x,z)})')
    st.append({45:f'{T_}: a side and a diagonal of a square',60:f'{T_}: three diagonals of faces, equilateral',90:f'The angle at {x} is right'}[int(k)])
    if len(st)<2:st.append(f'The angle is {int(k)}°')
    return CB+f'The angle of ({a}) and ({b}):'+fig(a+'.r',b+'.b'),f'{int(k)}°',[f'{v}°' for v in (30,45,60,90) if v!=k],st
@gen
def aP():
    p=pk(FC);l=pk(FD+SDG);i=[x for x in l if on(x,p)];assert len(i)==1;i=i[0];a=[x for x in l if x!=i][0];h=[x for x in 'ABCDEFGH' if on(x,p) and perp(a+x,p)][0]
    c=f'∠{h}{i}{a}';o=[x for x in 'ABCDEFGH' if on(x,p) and x not in(i,h)]
    return CB+f'The angle of ({l}) and the plane ({p}):'+fig(poly(p)+'.y',l+'.r'),c,[f'∠{i}{h}{a}',f'∠{o[0]}{i}{a}',f'∠{h}{a}{i}'],[f'({l}) cuts the plane at {i}',f'({a}{h}) ⊥ ({p}): {h} is the projection of {a}',f'The angle is at {i}: {c}']
TR=[(3,4,5),(6,8,10),(5,12,13),(8,15,17),(9,12,15),(20,21,29)]
fr=lambda a,b:(lambda g:str(a//g) if b//g==1 else r'\f{%d}{%d}'%(a//g,b//g))(math.gcd(a,b))
@gen
def nP():
    h,b,y=pk(TR);h,b=pk([(h,b),(b,h)]);w=pk(['tan','sin','cos']);v={'tan':(h,b),'sin':(h,y),'cos':(b,y)}
    g={'tan':f'AH = {h} and IH = {b}','sin':f'AH = {h} and IA = {y}','cos':f'IH = {b} and IA = {y}'}[w];x=v[w];al=['$'+fr(*z)+'$' for z in [(h,b),(b,h),(h,y),(b,y),(y,h),(y,b)]];c='$'+fr(*x)+'$'
    o={'tan':[(b,h),(h,y),(b,y)],'sin':[(b,y),(h,b),(y,h)],'cos':[(h,y),(b,h),(y,b)]}[w]
    return f'{g}. α is the angle of (d) and (P). ${chr(92)}{w} α$ = ?[[S an 0]]',c,['$'+fr(*z)+'$' for z in o],['Triangle AHI has a right angle at H, and α is at I',{'tan':'tan = opposite ÷ adjacent = AH ÷ IH','sin':'sin = opposite ÷ hypotenuse = AH ÷ IA','cos':'cos = adjacent ÷ hypotenuse = IH ÷ IA'}[w]],['n',x[0]/x[1],fr(*x),'']
@gen
def nD():
    a=2*rn.randint(2,9);h=rn.randint(2,12);assert a!=2*h
    return f'Regular pyramid: base ABCD is a square of side {a}, height SO = {h}, I is the midpoint of [BC]. The tan of the angle of (SBC) and (ABC):[[S p:SO.b,OI.g,SI.r 0]]','$'+fr(h,a//2)+'$',['$'+z+'$' for z in dict.fromkeys([fr(h,a),fr(a//2,h),fr(2*h,a//2)])],['(SI) ⊥ (BC) and (OI) ⊥ (BC): the angle is ∠SIO',f'OI = {a} ÷ 2 = {a//2}',f'tan = SO ÷ OI'],['n',2*h/a,fr(h,a//2),'']
@gen
def ppO():
    p=pk(FC+DP);c=pk([q for q in FC+DP if pperp(p,q)]);w=W([],[q for q in FC+DP+TP if not pperp(p,q) and poly(q)!=poly(p)]);l=[z for z in LN if lp(z,c)=='i' and perp(z,p)]
    assert l;return CB+f'Which plane is ⊥ to ({p})?'+fig(poly(p)+'.y'),L(c),[L(z) for z in w],[f'({l[0]}) ⊥ ({p})',f'({l[0]}) is in ({c}), so the two planes are ⊥']
D2=lambda x,s:dt(sb(V[x],V[s]),sb(V[x],V[s]))
@gen
def mE():
    s=pk(ED+FD+SDG);e=[x for x in 'ABCDEFGH' if D2(x,s[0])==D2(x,s[1])];n=[x for x in 'ABCDEFGH' if x not in e];r=pk([0,1]) if len(e)>=3 and len(n)>=3 else (0 if e else 9);assert r!=9
    if r==0:
        assert len(n)>=3;c=pk(e);q={1:'a',2:'a√2',3:'a√3'}[D2(c,s[0])];return CB+f'Which point is in the mediator plane of [{s}]?'+fig(s+'.r'),c,rn.sample(n,3),[f'We need the same distance to {s[0]} and {s[1]}',f'{c}{s[0]} = {c}{s[1]} = {q}']
    n=[x for x in n if x not in s];assert n;c=pk(n);return CB+f'Which point is <b>not</b> in the mediator plane of [{s}]?'+fig(s+'.r'),c,rn.sample(e,3),[f'In the plane: same distance to {s[0]} and {s[1]}',f'{c}{s[0]} ≠ {c}{s[1]}']
@gen
def cP():
    a=pk(ED);b=pk(ED);assert ll(a,b)=='s';c=[z for z in ED if set(z)&set(a) and set(z)&set(b)][0];assert orth(c,a) and orth(c,b);w=W([c,a,b],[z for z in LN if (set(z)&set(a) or set(z)&set(b))])
    return CB+f'The common perpendicular of ({a}) and ({b}):'+fig(a+'.r',b+'.b'),L(c),[L(z) for z in w],[f'It must cut the two lines: {c[0]} and {c[1]}',f'({c}) ⊥ ({a}) and ({c}) ⊥ ({b})']
@gen
def vT():
    B=3*rn.randint(2,12);h=rn.randint(2,15);return f'A tetrahedron has a base of area {B} cm² and a height of {h} cm. Its volume:',f'{B*h//3} cm³',[f'{B*h} cm³',f'{B*h/2:g} cm³',f'{B+h} cm³'],['V = base × height ÷ 3',f'{B} × {h} ÷ 3 = {B*h//3}'],['n',B*h//3,str(B*h//3),'V =']
def draw(name,k,seen,soft=0):                                                # soft: a small bank of words. When no new question is left, take old ones again
    o=[];t=0
    while len(o)<k:
        t+=1;assert t<20000 or soft,name
        if soft and t==3000:seen={z[0][0]+z[0][1] for z in o}
        if soft and t>5000:break
        try:r=G[name]()
        except AssertionError:continue
        q,c,w=r[0],r[1],r[2]
        if len({c,*w})!=4 or q+c in seen or (rn.random()<.7 and o and o[-1][0][1]==c and t%7):continue
        seen.add(q+c);o.append([[q,c,*w,r[3]],r[4] if len(r)>4 else None])
    return o
EX={};WX={};SV={};SM={};MD={}
exec(RD('content.py'));UNITS=[UNIT];exec(RD('content2.py'));UNITS.append(UNIT);XTRA='';exec(RD('content3.py'));PH=os.path.join(HERE,'..','physics','')
for f in sorted(z for z in os.listdir(PH) if re.match(r'content\d+\.py$',z)):exec(open(PH+f,encoding='utf-8').read())
CHM=os.path.join(HERE,'..','chemistry','');CRD=lambda f:open(CHM+f,encoding='utf-8').read()       # the course Chemistry
_g0=set(G);_ns=dict(globals())                                               # its own names: nothing of Math or Physics changes
for f in('content1.py','content2.py'):exec(CRD(f),_ns)
AW,CUN,chm,chmd,chall=(_ns[k] for k in('AW','CUN','chm','chmd','chall'))
assert _ns['QS'] is QS and _ns['G'] is G
BIO=os.path.join(HERE,'..','biology','');BRD=lambda f:open(BIO+f,encoding='utf-8').read()       # the course Biology: also its own names
_nb={k:v for k,v in globals().items() if k not in('AW','CUN','_ns')}
for f in('lib.py','content1.py','content2.py'):exec(BRD(f),_nb)
assert _nb['QS'] is QS and _nb['G'] is G and _nb['RN'] is RN;BUN,CHK=_nb['BUN'],set(AW);AW.update(_nb['AW'])          # CHK: the lessons of Chemistry
ENG=os.path.join(HERE,'..','english','');ERD=lambda f:open(ENG+f,encoding='utf-8').read()       # the course English: also its own names
_ne={k:v for k,v in globals().items() if k not in('AW','CUN','_ns','BUN','_nb')}
for f in('g_','o_','c_'):_ne[f]=_ns[f]
for f in('lib.py','content.py'):exec(ERD(f),_ne)
assert _ne['QS'] is QS and _ne['G'] is G;EUN,VOC,STO=_ne['EUN'],_ne['VOC'],_ne['STO'];AW.update(_ne['AW'])
for K,LV in QS.items():
    seen=set();EX[K]=[];SM[K]={};SV[K]=[];fam={}
    def famo(g):
        if g not in fam:fam[g]=len(SV[K]);SV[K].append(g if K[0] in "be" else draw(g,5 if g in("ppP","opQ") or K[0]=="c" else 8,seen))
        return fam[g]*10
    for v,(txt,gs) in enumerate(LV,1):
        A=[]
        for b in filter(None,txt.strip().split('\n')):
            tag,q,c,w,s=[z.strip() for z in b.split(' | ')];w=[z.strip() for z in w.split(' ; ')];assert len(w)==3 and len({c,*w})==4,(K,v,q,w)
            A.append(([q,c,*w,[z.strip() for z in s.split(' ; ')]],tag))
        B=[(z[0],'@'+g) for g,n in gs for z in draw(g,n,seen)]
        M=[];i=j=0
        while i<len(A) or j<len(B):
            if j*len(A)<i*len(B) or i>=len(A):M.append(B[j]);j+=1
            else:M.append(A[i]);i+=1
        assert len(M)>=(6 if K.startswith('english-10') else 20),(K,v,len(M));o=[];sm=[]
        for i,(q,t) in enumerate(M):
            o.append(q+[RN[t]] if v==1 else q)
            if t[0]=='@':sm.append([famo(t[1:])])
            elif t in TG:sm.append(['0',famo(TG[t])])
            else:sm.append(['0']+[f'{v}.{j}' for j,(p,u) in enumerate(M) if u==t and j!=i][:2])
        EX[K].append(o);SM[K][str(v)]=sm
    if K in AW:                                                            # chemistry and biology: written questions with a number, made by the question makers
        W_=[]
        for g in AW[K]:
            for _ in range(3000):
                try:z=G[g]()
                except AssertionError:continue
                if len(z)>4 and z[0]+z[1] not in seen:break
            else:raise SystemExit('no number: '+g)
            seen.add(z[0]+z[1]);W_.append(dict(t='n',q=z[0],a=[[z[4][3],z[4][1],z[4][2]]],s=z[3],g_=g))
        WX[K]=[x for p in it.zip_longest(W_,WX[K]) for x in p if x]
        for x in WX[K]:x['e']=2
    EX[K]+=[None,WX[K]];sm=[]
    for q in WX[K]:sm.append(['0']+([famo(q.pop('g_'))] if 'g_' in q else []))
    SM[K]['5']=sm
    if K[0] in 'be':SV[K]=[draw(g,5,seen,1) for g in SV[K]]                       # biology, English: the similar questions at the end, so the levels get the new ones first
    print(K,[len(z) if z else 0 for z in EX[K]])
AFX=[]
for K in WX:
    for q in WX[K]:
        if q['t']=='f' and q['a'][0][0]=='@':AFX.append(f"sp{len(AFX)}:x=>{q['a'][0][1:]}");q['a'][0]=f'sp{len(AFX)-1}'
XTRA+='Object.assign(AF,{'+','.join(AFX)+'});\n'
sys.path.insert(0,HERE);import clear as CL
for K in CHK:EX[K],SV[K],WX[K],MD[K]=chall(EX[K]),chall(SV[K]),None,[chmd(l) for l in MD[K]];WX[K]=EX[K][4]
CLG=[];CL.walk(EX,0,CLG);CL.walk(SV,0,CLG)
for K in WX:
    for q in WX[K]:q['q']=q['q'] if K in AW else (lambda t:t if K.startswith('physics') else CL.curve(t))(CL.clear(q['q'],'',K.startswith('physics')))
if os.environ.get('CLEARLOG'):json.dump(CLG,open(os.environ['CLEARLOG'],'w'),ensure_ascii=False)
J=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
js='/*SPACE-START  Units: Space, Vectors in space. Lessons: |x|, Biggest and smallest, Tangent from a point, Roots of a cubic. Order of the units. Made by space/build.py. Do not edit here. */\n'+RD('fig.js').replace("SPF=(s,ang)=>{","SPF=(s,ang)=>{if(s[0]==='~')return PHF(s.slice(1));if(s[0]==='^')return TNF(s.slice(1));if(s[0]==='%')return CHF(s.slice(1));if(s[0]==='=')return BIF(s.slice(1));if(s[0]==='&')return ENF(s.slice(1));")+f"C[0].u.push({','.join(map(J,UNITS))});C[1].u.push({','.join(map(J,PUN))});C.push({{id:'chemistry',n:'Chemistry',u:{J(CUN)}}},{{id:'biology',n:'Biology',u:{J(BUN)}}},{{id:'english',n:'English',u:{J(EUN)}}});\n"+RD('order.js').replace('/*PLACE*/',J(PLACE))+f"Object.assign(EX,{J(EX)});\nfor(const[k,v]of Object.entries({J(SV)}))SIMD.SV[k]=v;\nfor(const[k,v]of Object.entries({J(SM)}))SIMD.SM[k]=v;\n"+RD('xp.js')+open(PH+'fig.js',encoding='utf-8').read()+open(PH+'fig2.js',encoding='utf-8').read()+open(PH+'fig3.js',encoding='utf-8').read()+RD('tan.js')+CRD('fig.js')+BRD('fig.js')+f'const VOC={J(VOC)},STO={J(STO)};\n'+ERD('fig.js')+XTRA+f"\nfor(const[k,v]of Object.entries({J(MD)})){{MD[k]=v;LES[k]={{html:()=>mdH(k,v),init:()=>v.filter(l=>l.startsWith('@ ')).forEach(l=>xpI(l.slice(2)))}}}}\n/*SPACE-END*/\n"
js=re.sub(r'(\d) °"',r'\1°"',js)
js=re.sub(r'([A-Za-zε])<sub>(\w+)(?:</sub>|<\\/sub>)',r'$\1_{\2}$',js);assert '<sub' not in js
# The summary "if this, do this" of every lesson: under the lesson (before the exercises) and in the exercise pages. Text: summary.txt
SUMS={}
for b in RD('summary.txt').split('== ')[1:]+chm(CRD('summary.txt')).split('== ')[1:]+BRD('summary.txt').split('== ')[1:]+ERD('summary.txt').split('== ')[1:]:
    k,*r=b.strip().split('\n');assert k not in SUMS,k;SUMS[k]=[x if x[:2]=='! ' else '| '+x for x in r]
    assert all(x[0]=='!' or x.count(' || ')==1 for x in SUMS[k]) and all(x.count('$')%2==0 for x in SUMS[k]),k
# One worked example for each summary: examples.txt (key || question || step >> step)
SUMQ={}
for x in RD('examples.txt').strip().split('\n')+chm(CRD('examples.txt')).strip().split('\n')+BRD('examples.txt').strip().split('\n')+ERD('examples.txt').strip().split('\n'):
    k,q,w=x.split(' || ');assert k in SUMS and k not in SUMQ and x.count('$')%2==0,x;SUMQ[k]=[q,w.split(' >> ')]
assert set(SUMQ)==set(SUMS),set(SUMS)-set(SUMQ)
# "All the tricks": the question says this -> the steps -> the lessons. Text: tricks.txt
TR_={}
for b in RD('tricks.txt').split('== ')[1:]+chm(CRD('tricks.txt')).split('== ')[1:]+BRD('tricks.txt').split('== ')[1:]+ERD('tricks.txt').split('== ')[1:]:
    c,*r=b.strip().split('\n');TR_[c]=[]
    for x in r:
        if x[:2]=='# ':TR_[c].append([x[2:],[]]);continue
        q,w,k,ex_=x.split(' || ');k=k.split();assert all(f'{c}-{z}' in SUMS or f'{c}-{z}' in MD for z in k) and x.count('$')%2==0,x
        TR_[c][-1][1].append([q,w.split(' ; '),k,ex_])
# Exams (#math-exams): text and drawings in the folder exams
import importlib.util as iu
_sp=iu.spec_from_file_location('exams_build',os.path.join(HERE,'..','exams','build.py'));XB=iu.module_from_spec(_sp);_sp.loader.exec_module(XB)
js=js.replace('/*SPACE-END*/',f"const TRICKS={J(TR_)};\nconst SUMQ={J(SUMQ)},SUMS={J(SUMS)};\n"+RD('summary.js')+RD('tricks.js')+XB.load(SUMS)+'const{NJ,NJ_P,NJ_L}=(()=>{\n'+''.join(open(os.path.join(HERE,'..','enjoy',f),encoding='utf-8').read() for f in('enjoy.js','lessons.js'))+'return{NJ,NJ_P,NJ_L}})();\n'+'/*SPACE-END*/')
F=sys.argv[1] if len(sys.argv)>1 else os.path.join(HERE,'..','index.html');s=open(F,encoding='utf-8').read()
s=re.sub(r"/\*SPACE-START.*?/\*SPACE-END\*/\n",'',s,flags=re.S).replace("if(k==='S')return SPF(p);",'')
MOVE=RD('move.js').strip()+'\n'
UG="${u.g?`<p class=\"ug\">${u.g}</p>`:''}";CSS='.ug{font-weight:700;font-size:20px;margin:26px 0 12px;color:var(--c)}.unit .sq{flex-wrap:wrap;justify-content:flex-end;max-width:104px;flex:none}.unit summary h2{min-width:0}\n'
s=s.replace(UG,'');s=re.sub(r'\.ug\{font-weight.*\n','',s)
s=re.sub(r"/\*MOVE\*/.*\n",'',s)
for a,b in(("if(k==='P'||k==='p')return plot(","if(k==='S')return SPF(p);if(k==='P'||k==='p')return plot("),("const lesson=(c,u,l)=>",js+"const lesson=(c,u,l)=>"),("const KEY='fhemet-v1',",MOVE+"const KEY='fhemet-v1',"),("<details class=\"unit\" id=\"u${i}\"",UG+"<details class=\"unit\" id=\"u${i}\""),("</style>\n<dialog",CSS+"</style>\n<dialog")):
    assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
# The last step: every question is clear alone (wording.py)
import wording as WD
s=WD.run(s,{f"biology-{u['k']}-{i+1}":n for u in BUN for i,n in enumerate(u['l'])})
open(F,'w',encoding='utf-8').write(s)
if os.environ.get('DUMP'):json.dump(WX,open(os.environ['DUMP'],'w'),ensure_ascii=False)
