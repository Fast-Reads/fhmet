"""Adds the Probability unit to the app page. Run it again after every new index.html:  python3 probability/build.py [index.html]"""
import json,random,re,sys,os
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H)
import lib,q1,q2,q3,nochoice
from lessons import MD
EX,SV,SM={},{},{}
def neg(o):       # same minus sign as the rest of the app
    if isinstance(o,str):return re.sub(r'-(?=[\d(P])|(?<=[\w)}])-(?=[\d\w(\\])',lambda m:'−',o) if '$' in o else o
    return o
for k in range(1,7):
    K='math-9-%d'%k;R=random.Random(100+k);EX[K],SV[K],SM[K]=[],[],{};fam={}
    pool=set()
    for v in (1,2,3):
        T=[]
        for t,(tag,n,fn) in enumerate(lib.LV[k][v]):
            if isinstance(fn,list):T.append([(tag,q,(v,t,'F')) for q in fn]);continue
            got=[];tries=0
            while len(got)<n+5 and tries<6000:
                tries+=1
                try:q=fn(R)
                except AssertionError:continue
                if q[0] in pool:continue
                pool.add(q[0]);got.append(q)
            assert len(got)>n,(k,v,t,len(got),n)
            fam[(v,t)]=len(SV[K]);SV[K].append([[list(q[:1])+[q[1]]+list(q[2])+[q[3]],q[4]] if q[4] else [[q[0],q[1],*q[2],q[3]]] for q in got[n:]])
            T.append([(tag,q,(v,t,'P')) for q in got[:n]])
        L=[]
        while any(T):
            for z in T:
                if z:L.append(z.pop(0))
        assert len(L)>=20,(k,v,len(L))
        EX[K].append([[q[0],q[1],*q[2],q[3]]+([tag] if v==1 else []) for tag,q,_ in L]);where=[w for _,_,w in L]
        SM[K][str(v)]=[]
        for i,w in enumerate(where):
            if w[2]=='P':SM[K][str(v)].append([fam[w[:2]]*10+j for j in range(1) ])
            else:
                o=[j for j,x in enumerate(where) if x==w and j!=i];o=o[o.index(min((j for j in o if j>i),default=o[0])):]+o[:o.index(min((j for j in o if j>i),default=o[0]))];SM[K][str(v)].append([f'{v}.{j}' for j in o[:3]])
        fam.update({('F',v,w[1]):[f'{v}.{j}' for j,x in enumerate(where) if x==w] for w in where if w[2]=='F'})
    EX[K]+=[None,[x for _,x in nochoice.W[k]]]
    SM[K]['5']=[]
    for ref,_ in nochoice.W[k]:
        a,b=map(int,ref.split('.'));SM[K]['5'].append([fam[(a,b)]*10] if (a,b) in fam else fam[('F',a,b)][:3])
if __name__=='__main__':
    f=sys.argv[1] if len(sys.argv)>1 else os.path.join(H,'..','index.html');s=open(f,encoding='utf-8').read()
    sys.path.insert(0,os.path.join(H,'..','space'));import clear as CL
    PLG=[];CL.walk(EX,0,PLG);CL.walk(SV,0,PLG)
    if os.environ.get('PLOG'):json.dump(PLG,open(os.environ['PLOG'],'w'),ensure_ascii=False)
    js=open(os.path.join(H,'unit.js'),encoding='utf-8').read()
    for n,o in(('MD',MD),('EX',EX),('SV',SV),('SM',SM)):js=js.replace(f'__{n}__',json.dumps(o,ensure_ascii=False).replace('</','<\\/'))
    if '/*PROB-START' in s:s=s[:s.index('/*PROB-START')]+s[s.index('/*PROB-END*/')+13:]
    a='const lesson=(c,u,l)=>{';assert s.count(a)==1;s=s.replace(a,js.strip()+'\n'+a)
    p="if(k==='P'||k==='p')return plot(PG[p],k==='p');";w="if(k==='W')return PFIG(p,q);"
    assert s.count(p)==1
    if w not in s:s=s.replace(p,w+p)
    # draft paper: "Clear all" (empty page) is the first button
    m=re.search(r"\$\{B\('c','Clear all','[^']*'\)\}",s);h='<div class="pt">';assert m and s.count(h)==1
    s=s.replace(m[0],'').replace(h,h+m[0])
    open(f,'w',encoding='utf-8').write(s)
    print('ok',{k:[len(z or []) for z in v] for k,v in EX.items()},round(len(js)/1000),'KB')
    # the space units go back in the page too
    sp=os.path.join(H,'..','space','build.py')
    if os.path.exists(sp):
        import subprocess;subprocess.run([sys.executable,sp,os.path.abspath(f)],check=True)
