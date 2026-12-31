# Reads math.txt, biology.txt and figs.txt, checks them, and gives the JavaScript of the section Exams. Called by space/build.py
import os,re,json,math
H=os.path.dirname(os.path.abspath(__file__));RD_=lambda f:open(os.path.join(H,f),encoding='utf-8').read()
ENV=dict(sqrt=math.sqrt,exp=math.exp,abs=abs)
def fn(e):return eval('lambda x:'+e,ENV)
def num(s):
    s=s.replace('−','-').replace('½','0.5');m=re.fullmatch(r'(-?)√(\d+)',s)
    if m:return (-1 if m[1] else 1)*math.sqrt(int(m[2]))
    return math.inf if s=='+∞' else -math.inf if s=='-∞' else float(s)
def near(v,w):return (v>1e3 and w>0) if w==math.inf else (v<-1e3) if w==-math.inf else abs(v-w)<.02
def js(e):return re.sub(r'\b(sqrt|exp|abs)\(',r'Math.\1(',e)
def tab(parts,name=None):
    x,s,z,*f=[p.split() for p in parts];assert len(s)==len(x)-1 and len(z)==len(x),parts
    o=dict(x=x,s=s,z=['' if q=='.' else q for q in z])
    if f:assert len(f[0])==len(x),parts;o['f']=[q.split('/') if '/' in q else q for q in f[0]]
    if name:o['n']=name
    return o
def checkV(e,o):
    """The table must agree with the function: signs of f', values, limits."""
    f=fn(e);X=[num(q) for q in o['x']]
    for i,s in enumerate(o['s']):
        a,b=X[i],X[i+1];a=b-8 if a==-math.inf else a;b=a+8 if b==math.inf else b
        for t in(.1,.35,.6,.9):
            x=a+(b-a)*t;d=(f(x+1e-6)-f(x-1e-6))/2e-6;assert (d>0)==(s=='+'),(e,x,d,s)
    for i,q in enumerate(o['f']):
        if isinstance(q,list):
            for w,k in zip(q,(-1,1)):assert near(f(X[i]+k*1e-6),num(w)),(e,q)
        else:assert near(f(max(-1e7,min(1e7,X[i]))),num(q)) ,(e,o['x'][i],q)
def texts(LES,c,used):
    A=[]
    for l in RD_(c+'.txt').strip().split('\n'):
        t,r=l[:1],l[2:]
        assert l.count('$')%2==0,l
        if l.startswith('== '):
            g,n,m,*i=[z.strip() for z in l[3:].split(' | ')];A.append(dict(g=g,n=n,m=int(m),i=i[0] if i else '',b=[]));q=0;continue
        b=A[-1]['b']
        if t=='?':
            a,x,k=[z.strip() for z in r.split(' | ')];k=[c+'-'+z for z in k.split()];assert all(z in LES for z in k),l;b.append(['?',a,x,q,[z[len(c)+1:] for z in k]]);q+=1
        elif t=='V':e,*p=r.split(' ; ');o=tab(p,'f′(x)');checkV(e,o);b.append(['V',o])
        elif t=='S':
            p=r.split(' ; ');b.append(['V',tab(p[:3]+p[4:5],p[3].strip())])
        elif t=='F':used.add(r);b.append(['F',r])
        elif t=='D':b.append(['D',r])                                        # a drawing of biology/fig.js
        elif t=='T':
            w=[[y.strip() for y in x.split('|')] for x in r.split(' ; ')];assert len({len(x) for x in w})==1,l;b.append(['T',w])
        else:assert t in '#.-=',l;b.append([t,r])
    for x in A:
        for i,y in enumerate(x['b']):
            if y[0]=='?':
                j=i+1
                while j<len(x['b']) and x['b'][j][0] not in '?#':j+=1
                assert any(z[0]=='=' for z in x['b'][i+1:j]),(x['n'],y)
    return A
def load(LES):
    used=set();A={c:texts(LES,c,used) for c in('math','biology')}
    F={}
    for l in RD_('figs.txt').strip().split('\n'):
        n,w,c,v,ln,p=[z.strip() for z in (l+' ').split('|')] ;x0,x1,y0,y1=map(float,w.split())
        def cu(s,m):
            o=[]
            for q in filter(None,(z.strip() for z in s.split(' ; '))):
                k=q[0]==m;q=q.lstrip(m);e,*d=q.split(' @ ');a,b=map(float,d[0].split()) if d else(x0,x1);o.append((e.strip(),a,b,k))
            return o
        C=cu(c,'~');L=cu(ln,'=')
        P=[z.split(',') for z in re.findall(r'\S+,\S+?(?:,\S+(?: −?\d+\))?)?(?=\s|$)',p)]
        on=[(fn(e),a,b) for e,a,b,k in C+L if not k or 1]
        for q in P:
            x,y=float(q[0]),float(q[1]);ctr=any(abs(float(z)-x)<1e-9 for z in v.split())
            assert ctr or any(a-1e-9<=x<=b+1e-9 and abs(f(x)-y)<.02 for f,a,b in on),(n,q)
        J=lambda o:'['+','.join(f'[x=>{js(e)},{a:g},{b:g},{int(k)}]' for e,a,b,k in o)+']'
        F[n]=f"{n}:{{x:[{x0:g},{x1:g}],y:[{y0:g},{y1:g}],c:{J(C)},v:{json.dumps([float(z) for z in v.split()])},l:{J(L)},p:{json.dumps([[float(q[0]),float(q[1])]+q[2:] for q in P],ensure_ascii=False)}}}"
    assert used==set(F),used^set(F)
    return 'const XMSA='+json.dumps(A,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')+';\nconst XFG={'+',\n'.join(F.values())+'};\n'+RD_('exams.js')
if __name__=='__main__':
    class E:__contains__=lambda s,k:1
    print(len(load(E())))
