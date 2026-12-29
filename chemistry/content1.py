# Chemistry, part 1: The basics, The mole, Solutions, Quantities in a reaction
# Formulas are written in plain text: Cu^2+, SO4^2-, H2O, e^-, 10^-3, ->. chm() turns them into real ones.
from math import gcd
from functools import reduce
CSUB=str.maketrans('0123456789','₀₁₂₃₄₅₆₇₈₉');CSUP=str.maketrans('0123456789+-','⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻')
CFR=re.compile(r"(?<![A-Za-z_\\{^°])((?:[A-Z][a-z]?\d*|\((?:[A-Z][a-z]?\d*)+\)\d*)+)(\^\d*[+-])?(?![a-z])")
def _ct(s):
    s=re.sub(r'(?<![A-Za-z])e\^-','e⁻',s.replace('->','→'));s=re.sub(r'(?<![A-Za-z)\d])(\d+)\^(-?\d+)',lambda m:m[1]+m[2].translate(CSUP),s)
    s=re.sub(r'\bn([0-9])\b',lambda m:'n'+m[1].translate(CSUB),s)
    return CFR.sub(lambda m:m[1].translate(CSUB)+(m[2][1:].translate(CSUP) if m[2] else ''),s)
def ctx(s):                                                                # inside a formula (KaTeX)
    s=s.replace('->','→').replace('e^-','\\mathrm{e^-}')
    def f(m):
        a=m[1]
        if not m[2] and not re.search(r'\d|[A-Z][a-z]|[A-Z][A-Z]',a):return m[0]
        return '\\mathrm{'+re.sub(r'(\d+)',r'_{\1}',a)+('^{'+m[2][1:].replace('-','−')+'}' if m[2] else '')+'}'
    return CFR.sub(f,s)
def chm(s):
    return ''.join(p if p.startswith('[[') else '$'+ctx(p[1:-1])+'$' if p.startswith('$') else _ct(p) for p in re.split(r'(\[\[.*?\]\]|\$[^$]*\$)',s) if p)
def chmd(l):                                                               # a line of a lesson
    if l[:2]=='= ':return '= '+ctx(l[2:])
    if l[:2]=='- ' and ' || ' in l:a,b=l.split(' || ');return chm(a)+' || '+ctx(b)
    return chm(l)
def chall(o):
    return chm(o) if isinstance(o,str) else [chall(x) for x in o] if isinstance(o,list) else {k:(v if k in('t','g_') else chall(v)) for k,v in o.items()} if isinstance(o,dict) else o
# --- atoms, charge, balance: every equation of the course is checked here
def atoms(f):
    f=re.sub(r'\((s|g|l|aq)\)$','',f);q=0;m=re.search(r'\^(\d*)([+-])$',f)
    if m:q=int(m[1] or 1)*(1 if m[2]=='+' else -1);f=f[:m.start()]
    o={}
    if f=='e':return {'q':-1}
    def rd(t,k):
        for a,n in re.findall(r'([A-Z][a-z]?)(\d*)',t):o[a]=o.get(a,0)+k*int(n or 1)
    for a,b,c in re.findall(r'\(([^)]*)\)(\d*)|((?:[A-Z][a-z]?\d*)+)',f):rd(a or c,int(b or 1) if a else 1)
    if q:o['q']=q
    return o
def side(t):
    o={}
    for x in t.split(' + '):
        m=re.match(r'(\d*)(.*)$',x.strip())
        for a,n in atoms(m[2]).items():o[a]=o.get(a,0)+n*int(m[1] or 1)
    return {k:v for k,v in o.items() if v}
def ck(e):
    a,b=e.split(' -> ');assert side(a)==side(b),('NOT BALANCED',e,side(a),side(b));return e
def eqs(L,R):return ck(' + '.join((str(n) if n>1 else '')+f for n,f in L)+' -> '+' + '.join((str(n) if n>1 else '')+f for n,f in R))
def raw(L,R):return ' + '.join(f for n,f in L)+' -> '+' + '.join(f for n,f in R)
def cn(v,k=3):                                                             # a number with 3 significant digits
    v=float(f'{v:.{k}g}')
    if v==0:return '0'
    if .001<=abs(v)<1e5:return m_(f'{v:.6f}'.rstrip('0').rstrip('.'))
    a,b=f'{v:.{k-1}e}'.split('e');a=a.rstrip('0').rstrip('.') if '.' in a else a;return f'{m_(a)} × 10^{int(b)}'
def QC(q,v,u,al,st,typ=True,k=3):                                          # numeric question
    f=lambda x:(cn(x,k)+' '+u).strip();c=f(v);w=D3(c,[f(x) for x in al if x is not None and x==x and abs(x)<1e9]+[f(v*10),f(v/10),f(v*2),f(v/2)])
    x=float(f'{v:.{k}g}');ok=typ and (v==0 or .001<=abs(x)<1e5);return (q,c,w,st)+((['n',x,cn(v,k),'('+u+')' if u else ''],) if ok else ())
AM=dict(H=1,C=12,N=14,O=16,Na=23,Mg=24,Al=27,S=32,Cl=35.5,K=39,Ca=40,Fe=56,Ni=58.7,Cu=63.5,Zn=65.4,Ag=108,Sn=118.7,Pb=207,P=31)
MM=lambda f:round(sum(AM[a]*n for a,n in atoms(f).items() if a!='q'),1)
CAT=[('Na',1,'sodium'),('K',1,'potassium'),('Ag',1,'silver'),('Cu',2,'copper(II)'),('Fe',2,'iron(II)'),('Fe',3,'iron(III)'),('Zn',2,'zinc'),('Al',3,'aluminum'),('Pb',2,'lead(II)'),('Ca',2,'calcium'),('Mg',2,'magnesium'),('Ni',2,'nickel(II)')]
ANI=[('Cl',1,'chloride'),('NO3',1,'nitrate'),('SO4',2,'sulfate'),('OH',1,'hydroxide'),('CO3',2,'carbonate'),('PO4',3,'phosphate')]
qi=lambda n,s:'^'+(str(n) if n>1 else '')+s
def salt(c,a,x=0,y=0):
    g=gcd(c[1],a[1]);x=x or a[1]//g;y=y or c[1]//g;p=lambda f,n:f if n==1 else (f'({f}){n}' if re.search(r'\d$|[A-Z][A-Z]',f) else f'{f}{n}');return p(c[0],x)+p(a[0],y),x,y
def dis(c,a):F,x,y=salt(c,a);return eqs([(1,F)],[(x,c[0]+qi(c[1],'+')),(y,a[0]+qi(a[1],'-'))])
WS=[(c,a) for c in CAT for a in ANI if a[0] in('Cl','NO3','SO4') and (c[0],a[0]) not in(('Ag','Cl'),('Ag','SO4'),('Pb','Cl'),('Pb','SO4'),('Ca','SO4'))]
# --- The basics 1: ions and formulas
@gen
def qIo():
    m,n,nm=pk(CAT+[('Cr',3,'chromium'),('Co',2,'cobalt'),('Sn',2,'tin'),('Li',1,'lithium'),('Ba',2,'barium'),('Au',3,'gold')]);c=m+qi(n,'+');return f'An atom of {nm.split("(")[0]} ({m}) loses {n} electron{"s" if n>1 else ""}. Which ion does it become?',c,D3(c,[m+qi(n,'-'),m+qi(n%3+1,'+'),m+qi((n+1)%3+1,'+'),m]),['An electron has the charge −1',f'Lose {n} electron{"s" if n>1 else ""}: the charge becomes {n}+' if n>1 else 'Lose 1 electron: the charge becomes +']
@gen
def qIn():
    L=[(m+qi(n,'+'),nm) for m,n,nm in CAT]+[(a+qi(n,'-'),nm) for a,n,nm in ANI]+[('MnO4^-','permanganate'),('Cr2O7^2-','dichromate'),('NH4^+','ammonium')]
    f,nm=pk(L);f='HO^-' if f=='OH^-' else f;o=[('HO^-' if a=='OH^-' else a,b) for a,b in L]
    s=[x for x in o if x[0]!=f and x[0][-1]==f[-1]]
    if rn.random()<.5:return f'What is the formula of the {nm} ion?',f,[x[0] for x in rn.sample(s,3)],[f'{nm[0].upper()+nm[1:]}: {f}']
    return f'What is the name of the ion {f}?',nm,[x[1] for x in rn.sample(s,3)],[f'{f}: {nm}']
@gen
def qIf():
    c,a=pk(CAT),pk(ANI);F,x,y=salt(c,a);A=a[0].replace('OH','HO')
    w=[salt(c,a,i,j)[0] for i,j in((1,1),(y,x),(1,2),(2,1),(1,3),(2,3),(3,1)) if (i,j)!=(x,y)]
    return f'A solid contains the ions {c[0]+qi(c[1],"+")} and {A+qi(a[1],"-")}. What is its formula?',F,D3(F,w),['A solid has no charge: the + and the − must cancel',f'{x} × ({c[1]}+) and {y} × ({a[1]}−): total 0',f'So {F}']
@gen
def qId():
    c,a=pk(WS);F,x,y=salt(c,a);C_,A_1=c[0]+qi(c[1],'+'),a[0]+qi(a[1],'-');k=lambda n:str(n) if n>1 else '';R=lambda i,j:f'{F} -> {k(i)}{C_} + {k(j)}{A_1}'
    return f'We put {F} in water. It dissolves. Which equation is right?',dis(c,a),D3(dis(c,a),[R(1,1),R(y,x),R(2,1),R(1,2),R(1,3),f'{F} -> {c[0]} + {a[0]}'+('' if x==1 else ' + H2O')]),[f'{F} contains {x} {C_} and {y} {A_1}','The + and the − have the same total: '+f'{x*c[1]} and {y*a[1]}']
@gen
def qIc():
    f,e=pk([('Al2(SO4)3','O'),('Al2(SO4)3','S'),('Ca(OH)2','O'),('Fe(NO3)3','O'),('Fe(NO3)3','N'),('Cu(NO3)2','O'),('H2SO4','O'),('Mg3(PO4)2','O'),('Mg3(PO4)2','P'),('C6H12O6','H'),('Al(OH)3','H'),('Pb(NO3)2','N'),('Fe2(SO4)3','O'),('Na2CO3','O'),('Na3PO4','O'),('Zn(OH)2','H'),('Ca3(PO4)2','O'),('Al(NO3)3','O'),('KMnO4','O'),('K2Cr2O7','O')]);n=atoms(f)[e]
    return f'How many atoms of {e} are there in one formula {f}?',str(n),D3(str(n),[str(z) for z in (n+1,max(1,n-1),n+3,2*n)]),['The small number counts the atom before it','A number after ( ) multiplies all that is inside',f'So {n} atoms of {e}'],['n',n,str(n),'']
# --- The basics 2: balance
EQB=[([(2,'H2'),(1,'O2')],[(2,'H2O')]),([(1,'N2'),(3,'H2')],[(2,'NH3')]),([(2,'Mg'),(1,'O2')],[(2,'MgO')]),([(2,'Na'),(1,'Cl2')],[(2,'NaCl')]),([(4,'Al'),(3,'O2')],[(2,'Al2O3')]),([(1,'CH4'),(2,'O2')],[(1,'CO2'),(2,'H2O')]),([(1,'C3H8'),(5,'O2')],[(3,'CO2'),(4,'H2O')]),([(2,'Al'),(1,'Fe2O3')],[(1,'Al2O3'),(2,'Fe')]),([(1,'Fe2O3'),(3,'CO')],[(2,'Fe'),(3,'CO2')]),([(4,'Fe'),(3,'O2')],[(2,'Fe2O3')]),([(1,'CaCO3'),(2,'HCl')],[(1,'CaCl2'),(1,'CO2'),(1,'H2O')]),([(1,'Zn'),(2,'HCl')],[(1,'ZnCl2'),(1,'H2')]),([(2,'SO2'),(1,'O2')],[(2,'SO3')]),([(1,'C2H4'),(3,'O2')],[(2,'CO2'),(2,'H2O')]),([(2,'Na'),(2,'H2O')],[(2,'NaOH'),(1,'H2')]),([(2,'Al'),(6,'HCl')],[(2,'AlCl3'),(3,'H2')]),([(4,'NH3'),(5,'O2')],[(4,'NO'),(6,'H2O')]),([(2,'H2S'),(3,'O2')],[(2,'H2O'),(2,'SO2')]),([(2,'Al'),(3,'Cl2')],[(2,'AlCl3')]),([(1,'Mg'),(2,'HCl')],[(1,'MgCl2'),(1,'H2')])]
for z in EQB:eqs(*z)
@gen
def qBc():
    L,R=pk(EQB);n,f=pk(L+R);return f'Balance this equation with the smallest whole numbers: {raw(L,R)}. Which number do we put in front of {f}?',str(n) if n>1 else '1 (we do not write it)',D3(str(n) if n>1 else '1 (we do not write it)',[str(z) if z>1 else '1 (we do not write it)' for z in(n+1,n-1 or 4,n+2,n+3)]),['The same number of each atom on the two sides',f'{eqs(L,R)}',f'In front of {f}: {n}'],['n',n,str(n),'']
@gen
def qBe():
    L,R=pk(EQB);c=eqs(L,R);W=[]
    for _ in range(30):
        A=[(max(1,n+pk([0,0,1,-1])),f) for n,f in L];B=[(max(1,n+pk([0,0,1,-1])),f) for n,f in R];t=' + '.join((str(n) if n>1 else '')+f for n,f in A)+' -> '+' + '.join((str(n) if n>1 else '')+f for n,f in B);a,b=t.split(' -> ')
        if side(a)!=side(b):W.append(t)
    return f'Which equation is balanced?',c,D3(c,W),['Count each atom on the left and on the right']+[f'{a}: {side(c.split(" -> ")[0])[a]} on the left and {n} on the right' for a,n in side(c.split(' -> ')[1]).items()]
@gen
def qBa():
    f,e=pk([('Al2O3','O'),('H2O','H'),('Fe2O3','Fe'),('CO2','O'),('H2SO4','O'),('NH3','H'),('C3H8','H'),('AlCl3','Cl'),('O2','O'),('Cr2O7^2-','O'),('MnO4^-','O')]);k=ri(2,6);n=k*atoms(f)[e];return f'How many atoms of {e} are there in {k}{f}?',str(n),D3(str(n),[str(z) for z in (k,atoms(f)[e],k+atoms(f)[e],n+k,n+1)]),[f'One {f} has {atoms(f)[e]} {e}',f'{k} × {atoms(f)[e]} = {n}'],['n',n,str(n),'']
@gen
def qBq():
    a,b=pk([('Cu^2+',2),('Ag^+',1),('Fe^3+',3),('Al^3+',3),('Zn^2+',2),('H^+',1)]);c,d=pk([('Cl^-',-1),('SO4^2-',-2),('MnO4^-',-1),('Cr2O7^2-',-2),('e^-',-1)]);x,y=ri(1,6),ri(1,6);t=x*b+y*d;k=lambda n:str(n) if n>1 else '';f=lambda v:'0' if v==0 else f'{abs(v)}{"+" if v>0 else "−"}'
    return f'What is the total charge of {k(x)}{a} + {k(y)}{c}?',f(t),D3(f(t),[f(-t) if t else '2+',f(x*b-y*d),f(b+d),f(t+1),f(t-2)]),[f'{x} × ({b}+) = {x*b}+ and {y} × ({-d}−) = {-y*d}−',f'Total: {f(t)}']
@gen
def qBh():
    M,n=pk([('Ag',1),('Cu',2),('Zn',2),('Al',3),('Fe',2),('Pb',2),('Mg',2),('Cr',3),('Ni',2),('Sn',2)]);k=pk([1,2,3]);n2=k*n;s=lambda z:str(z) if z>1 else ''
    return f'How many electrons do we add to balance the charge? {s(k)}{M+qi(n,"+")} + … e^- -> {s(k)}{M}',str(n2),D3(str(n2),[str(z) for z in(n,k,n2+1,n2+2)]),[f'Right: the charge is 0',f'Left: {k} × ({n}+) = {n2}+. We need {n2} electrons'],['n',n2,str(n2),'']
# --- The basics 3: units
@gen
def qUv():
    v=pk([5,10,20,25,40,50,75,100,150,200,250,400,500,750]);return QC(f'Convert {v} mL to L.',v/1000,'L',[v/100,v*1000,v/10],['1 L = 1000 mL: divide by 1000',f'{v} ÷ 1000 = {cn(v/1000)} L']) if rn.random()<.6 else QC(f'Convert {cn(v/1000)} L to mL.',v,'mL',[v/10,v*10,v/100],['1 L = 1000 mL: multiply by 1000',f'{cn(v/1000)} × 1000 = {v} mL'])
@gen
def qUm():
    v=pk([20,50,120,250,300,635,800,1500]);return QC(f'Convert {v} mg to g.',v/1000,'g',[v/100,v*1000,v/10],['1 g = 1000 mg: divide by 1000',f'{v} ÷ 1000 = {cn(v/1000)} g']) if rn.random()<.5 else QC(f'Convert {cn(v/500)} kg to g.',v*2,'g',[v/5,v*20,v/50],['1 kg = 1000 g: multiply by 1000',f'{cn(v/500)} × 1000 = {v*2} g'])
@gen
def qUt():
    k=ri(0,2)
    if k==0:h=pk([.5,1,1.5,2,2.5,3,4,5]);return QC(f'Convert {cn(h)} h to seconds.',h*3600,'s',[h*60,h*360,h*1000],['1 h = 60 × 60 = 3600 s',f'{cn(h)} × 3600 = {cn(h*3600,5)} s'],k=5)
    if k==1:h=pk([2,5,10,15,20,25,30,40,45]);return QC(f'Convert {h} min to seconds.',h*60,'s',[h*3600,h/60,h*100],['1 min = 60 s',f'{h} × 60 = {h*60} s'],k=5)
    i=pk([5,20,50,120,134,200,300,450]);return QC(f'Convert {i} mA to A.',i/1000,'A',[i/100,i*1000,i/10],['1 A = 1000 mA: divide by 1000',f'{i} ÷ 1000 = {cn(i/1000)} A'])
S10=lambda a,b:f'{cn(a)} × 10^{b}'
@gen
def qUs():
    a=pk([1.5,2,2.5,3,4.8,5,6.4,7.5,8.2]);b=pk([-2,-3,-4,-5]);v=f'{a*10**b:.7f}'.rstrip('0');c=S10(a,b);return f'Write {v} with a power of 10.',c,D3(c,[S10(a,-b),S10(a,b-1),S10(a,b+1)]),[f'Move the point {-b} places to the right: {cn(a)}',f'To the right: the power is negative, {c}']
@gen
def qUp():
    a,b=pk([2,3,4,5,6]),pk([1.5,2,3,4]);x,y=pk([-2,-3,-4]),pk([-1,-2,-3,2,3]);v=a*b;e=x+y
    if v>=10:v/=10;e+=1
    c=S10(v,e);return f'Calculate {a} × 10^{x} × {cn(b)} × 10^{y}.',c,D3(c,[S10(v,x-y),S10(a+b,x+y),S10(v,e+1),S10(v,e-2)]),[f'The numbers: {a} × {cn(b)} = {cn(a*b)}',f'The powers: add, {m_(x)} + '+(f'({m_(y)})' if y<0 else str(y))+f' = {m_(x+y)}',f'So {cn(a*b)} × 10^{x+y}'+('' if a*b<10 else f' = {c}')]
# --- The mole 1
CP=['NaCl','KOH','NaOH','HCl','H2SO4','CuSO4','AgNO3','CaCl2','C6H12O6','KNO3','FeSO4','CuCl2','H2O','CO2','NH3','CaCO3','Fe2O3','MgO','Na2CO3','Al2O3','FeCl2']
@gen
def qMm():
    f=pk(CP);A=atoms(f);v=MM(f);g=', '.join(f'{a} = {cn(AM[a])}' for a in A);return QC(f'Calculate the molar mass M of {f}. Given in g/mol: {g}.',v,'g/mol',[sum(AM[a] for a in A),v+16,v-1,v*2],['Add the mass of all the atoms',' + '.join((f'{n} × ' if n>1 else '')+cn(AM[a]) for a,n in A.items())+f' = {cn(v,4)}'],k=4)
NN=[.01,.02,.05,.1,.2,.25,.3,.4,.5,1.5,2,2.5]
@gen
def qMn():
    f=pk(CP+['Fe','Cu','Zn','Mg','Ag']);n=pk(NN);M=MM(f);m=round(n*M,3);return QC(f'We have {cn(m,5)} g of {f} (M = {cn(M,4)} g/mol). Find the number of moles n.',n,'mol',[m*M,M/m,m/1000],['$n=\\f{m}{M}$',f'{cn(m,5)} ÷ {cn(M,4)} = {cn(n)} mol'])
@gen
def qMg():
    f=pk(CP+['Fe','Cu','Zn','Mg','Ag']);n=pk(NN);M=MM(f);return QC(f'Find the mass of {cn(n)} mol of {f} (M = {cn(M,4)} g/mol).',n*M,'g',[M/n,n/M,M],['m = n × M',f'{cn(n)} × {cn(M,4)} = {cn(n*M)} g'])
@gen
def qMf():
    f=pk(CP);n=pk([.1,.2,.4,.5,2]);M=MM(f);return QC(f'{cn(n)} mol of a substance has a mass of {cn(n*M,5)} g. Find its molar mass M.',M,'g/mol',[n*n*M,n/(n*M),n*M],['$M=\\f{m}{n}$',f'{cn(n*M,5)} ÷ {cn(n)} = {cn(M,4)} g/mol'],k=4)
@gen
def qMo():
    c,a=pk(WS);F,x,y=salt(c,a);n=pk([.1,.2,.3,.05,.5,.02]);i,k=pk([(c[0]+qi(c[1],'+'),x),(a[0]+qi(a[1],'-'),y)]);assert k>1 or rn.random()<.4;return QC(f'How many moles of {i} are there in {cn(n)} mol of {F}?',n*k,'mol',[n,n/k,n*(k+1),n*5],[dis(c,a),f'1 mol of {F} gives {k} mol of {i}',f'{k} × {cn(n)} = {cn(n*k)} mol'])
# --- The mole 2: gas and liquid
GS=['H2','O2','CO2','N2','NH3']
@gen
def qGn():
    g=pk(GS);vm=pk([24,22.4]);n=pk([.05,.1,.2,.25,.5,1.5,2]);return QC(f'A gas {g} has the volume {cn(n*vm,4)} L. The molar volume is Vm = {vm} L/mol. Find n.',n,'mol',[n*vm*vm,vm/(n*vm),n*vm/MM(g)],['$n=\\f{V}{V_m}$',f'{cn(n*vm,4)} ÷ {vm} = {cn(n)} mol'])
@gen
def qGv():
    g=pk(GS);vm=pk([24,22.4]);n=pk([.02,.05,.1,.2,.25,.4,.5,1.5]);return QC(f'Find the volume of {cn(n)} mol of the gas {g} (Vm = {vm} L/mol).',n*vm,'L',[vm/n,n*MM(g),n/vm],['V = n × Vm',f'{cn(n)} × {vm} = {cn(n*vm,4)} L'],k=4)
@gen
def qGm():
    g=pk(GS);vm=24;n=pk([.05,.1,.2,.25,.5,2]);M=MM(g);return QC(f'A gas {g} (M = {cn(M)} g/mol) has the volume {cn(n*vm,4)} L, with Vm = 24 L/mol. Find its mass.',n*M,'g',[n*vm*M,M/n,n*vm/M],[f'First n: {cn(n*vm,4)} ÷ 24 = {cn(n)} mol',f'Then m = n × M = {cn(n)} × {cn(M)} = {cn(n*M)} g'])
LQ=[('ethanol',.8,46),('water',1,18),('acetone',.79,58),('oil',.9,None),('mercury',13.6,None),('acetic acid',1.05,60)]
@gen
def qLm():
    l,d,M=pk(LQ);v=pk([5,10,20,25,50,100,200,250]);return QC(f'The density of {l} is {cn(d)} g/mL. Find the mass of {v} mL.',d*v,'g',[v/d,d/v,v],['$d=\\f{m}{V}$, so m = d × V',f'{cn(d)} × {v} = {cn(d*v,4)} g'],k=4)
@gen
def qLv():
    l,d,M=pk(LQ);v=pk([5,10,20,25,50,100,200]);assert d!=1;return QC(f'The density of {l} is {cn(d)} g/mL. Find the volume of {cn(d*v,4)} g.',v,'mL',[d*v*d,d/(d*v),d*v],['$V=\\f{m}{d}$',f'{cn(d*v,4)} ÷ {cn(d)} = {v} mL'])
@gen
def qLn():
    l,d,M=pk([z for z in LQ if z[2]]);v=pk([5,10,20,23,46,50,60,100,120]);return QC(f'Find n in {v} mL of {l} (d = {cn(d)} g/mL, M = {M} g/mol).',d*v/M,'mol',[v/M if d!=1 else v*M,d*v*M,v/(d*M) if d!=1 else M/v],[f'The mass: m = d × V = {cn(d)} × {v} = {cn(d*v,4)} g',f'n = m ÷ M = {cn(d*v,4)} ÷ {M} = {cn(d*v/M)} mol'])
# --- Solutions
SO=['NaCl','KOH','NaOH','HCl','CuSO4','AgNO3','KNO3','CaCl2','C6H12O6','FeSO4']
VV=[50,100,200,250,500,1000,2000];CV_=[.01,.02,.05,.1,.2,.25,.4,.5,1,2]
@gen
def qCc():
    s=pk(SO);v=pk(VV);c=pk(CV_);n=c*v/1000;return QC(f'We dissolve {cn(n)} mol of {s} in water. The solution has {v} mL. Find its concentration C.',c,'mol/L',[n/v,n*v/1000,v/1000/n],[f'V in L: {v} mL = {cn(v/1000)} L','$C=\\f{n}{V}$'+f' = {cn(n)} ÷ {cn(v/1000)} = {cn(c)} mol/L'])
@gen
def qCn():
    s=pk(SO);v=pk(VV);c=pk(CV_);return QC(f'Find n of {s} in {v} mL of a solution with C = {cn(c)} mol/L.',c*v/1000,'mol',[c*v,c/(v/1000),v/1000/c],[f'V = {cn(v/1000)} L',f'n = C × V = {cn(c)} × {cn(v/1000)} = {cn(c*v/1000)} mol'])
@gen
def qCv():
    s=pk(SO);v=pk(VV);c=pk(CV_);n=c*v/1000;return QC(f'A solution of {s} has C = {cn(c)} mol/L. Which volume contains {cn(n)} mol?',v,'mL',[v/1000,n*c*1000,c/n],['$V=\\f{n}{C}$'+f' = {cn(n)} ÷ {cn(c)} = {cn(v/1000)} L',f'{cn(v/1000)} L = {v} mL'],k=4)
@gen
def qCi():
    c,a=pk(WS);F,x,y=salt(c,a);C=pk([.01,.02,.05,.1,.2,.3,.5]);i,k=pk([(c[0]+qi(c[1],'+'),x),(a[0]+qi(a[1],'-'),y)]);assert k>1 or rn.random()<.4;return QC(f'A solution of {F} has C = {cn(C)} mol/L. Find [{i}].',C*k,'mol/L',[C,C/k,C*(k+1),C*5],[dis(c,a),f'1 {F} gives {k} {i}',f'[{i}] = {k} × {cn(C)} = {cn(C*k)} mol/L'])
@gen
def qKm():
    s=pk(SO);v=pk(VV);m=pk([1,2,4,5,8,10,20,25]);return QC(f'We dissolve {m} g of {s} to have {v} mL of solution. Find the mass concentration.',m/(v/1000),'g/L',[m/v,m*v/1000,v/1000/m],[f'V = {cn(v/1000)} L','$C_m=\\f{m}{V}$'+f' = {m} ÷ {cn(v/1000)} = {cn(m*1000/v,4)} g/L'],k=4)
@gen
def qKc():
    s=pk(SO);M=MM(s);c=pk([.01,.02,.05,.1,.2,.5]);return QC(f'A solution of {s} has the mass concentration {cn(c*M,4)} g/L. M = {cn(M,4)} g/mol. Find C.',c,'mol/L',[c*M*M,M/(c*M),c*M],['$C=\\f{C_m}{M}$',f'{cn(c*M,4)} ÷ {cn(M,4)} = {cn(c)} mol/L'])
@gen
def qKr():
    s=pk(SO);M=MM(s);c=pk([.01,.02,.05,.1,.2,.5]);return QC(f'A solution of {s} (M = {cn(M,4)} g/mol) has C = {cn(c)} mol/L. Find its mass concentration.',c*M,'g/L',[M/c,c/M,M],['$C_m=C×M$',f'{cn(c)} × {cn(M,4)} = {cn(c*M)} g/L'])
@gen
def qKg():
    s=pk(SO);M=MM(s);c=pk([.01,.02,.05,.1,.2,.5]);v=pk([100,200,250,500]);return QC(f'Find the mass of {s} (M = {cn(M,4)} g/mol) in {v} mL of a solution with C = {cn(c)} mol/L.',c*v/1000*M,'g',[c*v*M,c*M,c*v/1000/M],[f'n = C × V = {cn(c)} × {cn(v/1000)} = {cn(c*v/1000)} mol',f'm = n × M = {cn(c*v/1000)} × {cn(M,4)} = {cn(c*v/1000*M)} g'])
CO=[('HCl',37,1190),('H2SO4',98,1840),('H2SO4',96,1830),('KOH',45,1450),('NaOH',30,1330),('NaOH',50,1520),('HCl',30,1150),('HNO3',65,1400),('HNO3',68,1410),('NH3',25,910),('HCl',35,1180),('KOH',20,1180),('NaOH',20,1220),('H2SO4',50,1400),('HCl',25,1120),('HCl',36,1180),('HCl',20,1100),('H2SO4',30,1220),('H2SO4',70,1610),('H2SO4',80,1730),('HNO3',60,1370),('HNO3',50,1310),('HNO3',30,1180),('NaOH',40,1430),('NaOH',10,1110),('KOH',30,1290),('KOH',50,1510),('KOH',10,1090),('NH3',28,900),('NH3',20,920),('NaCl',10,1070),('NaCl',20,1150)]
@gen
def qPc():
    s,p,r=pk(CO);M=MM(s);c=p*r/100/M;return QC(f'A bottle of {s} says: {p}% by mass, density {r} g/L, M = {cn(M,4)} g/mol. Find C.',c,'mol/L',[p*r/M,r/M,100*M/(p*r),p*r/100],['$C=\\f{\\%×ρ}{100×M}$',f'({p} × {r}) ÷ (100 × {cn(M,4)}) = {cn(c)} mol/L'])
@gen
def qPm():
    p=pk([2,5,10,20,25,30,35,40]);m=pk([50,100,150,200,250,300,400,500]);s=pk(SO);return QC(f'A solution of {s} is {p}% by mass. Find the mass of {s} in {m} g of solution.',p*m/100,'g',[p*m,m/p,m-p*m/100],[f'{p}% means {p} g in 100 g of solution',f'{p} × {m} ÷ 100 = {cn(p*m/100)} g'])
@gen
def qPp():
    p=pk([2,4,5,8,10,20,25,30,40]);m=pk([50,100,200,250,300,400,500]);s=pk(SO);a=p*m/100
    return QC(f'We dissolve {cn(a)} g of {s} in {cn(m-a)} g of water. Find the percentage by mass of the solution.',p,'%',[a/(m-a)*100,m/a if a else 1,100-p],[f'The solution: {cn(a)} + {cn(m-a)} = {m} g',f'{cn(a)} ÷ {m} × 100 = {p}%'])
@gen
def qPl():
    s,p,r=pk(CO);v=pk([100,200,500,1000]);return QC(f'A solution of {s} is {p}% by mass, with the density {r} g/L. Find the mass of {s} in {v} mL.',p*r*v/1e5,'g',[r*v/1000,p*v/100,p*r*v/1000],[f'The solution: {r} × {cn(v/1000)} = {cn(r*v/1000,4)} g',f'{p}% of it: {cn(p*r*v/1e5,4)} g'],k=4)
@gen
def qDv():
    F=pk([2,4,5,10,20,50,100]);v2=pk([50,100,200,250,500,1000]);s=pk(SO);c1=pk([.1,.5,1,2]);v=v2/F;assert v>=1 and v==int(v*2)/2;return QC(f'We have {s} with C1 = {cn(c1)} mol/L. We want V2 = {v2} mL with C2 = {cn(c1/F)} mol/L. Which volume V1 do we take?',v,'mL',[v2*F,v2-v,c1/F*v2],['n does not change: C1 × V1 = C2 × V2','$V_1=\\f{C_2×V_2}{C_1}$'+f' = {cn(c1/F)} × {v2} ÷ {cn(c1)} = {cn(v)} mL'])
@gen
def qDf():
    F=pk([2,4,5,10,20,25,50,100]);k=pk([0,1]);v2=pk([50,100,200,250,500,1000]);v=v2/F;c=pk([.01,.02,.05,.1])
    assert v>=1 and v==int(v*2)/2
    return QC(f'We dilute {cn(v)} mL of a solution to {v2} mL. Find the dilution factor F.' if k else f'We dilute a solution from {cn(c*F)} mol/L to {cn(c)} mol/L. Find the dilution factor F.',F,'',[1/F,F+1,v2-v if k else c*F*c],['$F=\\f{C_1}{C_2}=\\f{V_2}{V_1}$',f'{v2} ÷ {cn(v)} = {F}' if k else f'{cn(c*F)} ÷ {cn(c)} = {F}'])
@gen
def qDc():
    F=pk([2,4,5,10,20,50,100]);v2=pk([50,100,200,250,500,1000]);c1=pk([.1,.2,.5,1,2,4]);v=v2/F;assert v>=1 and v==int(v*2)/2;s=pk(SO);return QC(f'We take {cn(v)} mL of {s} ({cn(c1)} mol/L) and add water until {v2} mL. Find the new concentration.',c1/F,'mol/L',[c1*F,c1*v/(v2-v) if v2!=v else None,c1],['C1 × V1 = C2 × V2','$C_2=\\f{C_1×V_1}{V_2}$'+f' = {cn(c1)} × {cn(v)} ÷ {v2} = {cn(c1/F)} mol/L'])
@gen
def qDw():
    F=pk([2,4,5,10,20]);v=pk([5,10,20,25,50]);s=pk(SO);c=pk([.1,.2,.5,1,2]);return QC(f'We have {v} mL of {s} with C = {cn(c)} mol/L. Which volume of <b>water</b> do we add to have {cn(c/F)} mol/L?',v*F-v,'mL',[v*F,v/F,v*F+v],[f'F = {cn(c)} ÷ {cn(c/F)} = {F}',f'The new volume: V2 = {F} × {v} = {v*F} mL',f'Water: {v*F} − {v} = {v*F-v} mL'],k=4)
@gen
def qWm():
    s=pk([z for z in SO if z!='HCl']);M=MM(s);v=pk([50,100,200,250,500]);c=pk([.01,.02,.05,.1,.2,.5]);return QC(f'We want {v} mL of {s} with C = {cn(c)} mol/L (M = {cn(M,4)} g/mol). Which mass do we weigh?',c*v/1000*M,'g',[c*v*M,c*M,M*v/1000],[f'n = C × V = {cn(c)} × {cn(v/1000)} = {cn(c*v/1000)} mol',f'm = n × M = {cn(c*v/1000)} × {cn(M,4)} = {cn(c*v/1000*M)} g'])
@gen
def qWc():
    s=pk([z for z in SO if z!='HCl']);M=MM(s);v=pk([50,100,200,250,500]);c=pk([.01,.02,.05,.1,.2,.5]);m=c*v/1000*M;return QC(f'We dissolve {cn(m,4)} g of {s} (M = {cn(M,4)} g/mol) in a flask of {v} mL. Find C.',c,'mol/L',[m/(v/1000),m/M,c*v/1000*c],[f'n = m ÷ M = {cn(m,4)} ÷ {cn(M,4)} = {cn(c*v/1000)} mol',f'C = n ÷ V = {cn(c*v/1000)} ÷ {cn(v/1000)} = {cn(c)} mol/L'])
@gen
def qWv():
    k=pk([0,1,2]);v=pk([50,100,200,250,500,1000]);s=pk([z for z in SO if z!='HCl']);F=pk([10,20,25,50]);p=v/F
    if k==0:return f'We want to make {v} mL of a solution of {s} from the solid. Which flask do we take?',f'a volumetric flask of {v} mL',[f'a beaker of {v} mL',f'a volumetric flask of {v*2} mL',f'a graduated cylinder of {v} mL'],['The volumetric flask is exact',f'Its volume is the volume of the solution: {v} mL']
    assert p==int(p) and p<=25;p=int(p)
    if k==1:return f'We dilute {s} {F} times to have {v} mL. Which pipet do we take?',f'a volumetric pipet of {p} mL',D3(f'a volumetric pipet of {p} mL',[f'a volumetric pipet of {F} mL' if F!=p else f'a volumetric pipet of {2*p} mL',f'a dropper of {p} mL',f'a volumetric pipet of {v} mL']),[f'V1 = {v} ÷ {F} = {p} mL','To take an exact volume: a volumetric pipet']
    return f'We take {p} mL of {s} to make {v} mL of a diluted solution. Which two tools give the exact volumes?',f'a pipet of {p} mL and a volumetric flask of {v} mL',[f'a pipet of {v} mL and a volumetric flask of {p} mL',f'a beaker of {p} mL and a beaker of {v} mL',f'a balance and a volumetric flask of {v} mL'],['The pipet takes V1','The volumetric flask has V2']
# --- Quantities in a reaction
RQ=[z for z in EQB if len(z[0])==2]
sq=lambda n:str(n) if n>1 else ''
@gen
def qRr():
    L,R=pk(RQ);(a,A),(b,B)=rn.sample(L+R,2);k=pk([.01,.02,.03,.05,.1,.2,.5]);w=lambda f:'reacted' if (f in [z[1] for z in L]) else 'formed';return QC(f'{eqs(L,R)}. n({A}) {w(A)} = {cn(a*k)} mol. Find n({B}) {w(B)}.',b*k,'mol',[a*k,a*k*a*b,a*k*a/b,b*k*b],[f'$\\f{{n({A})}}{{{a}}}=\\f{{n({B})}}{{{b}}}$',f'n({B}) = {b} × {cn(a*k)} ÷ {a} = {cn(b*k)} mol'])
@gen
def qRm():
    L,R=pk(RQ);(a,A),(b,B)=rn.sample(L+R,2);k=pk([.01,.02,.05,.1,.2,.5]);M=MM(B);w=lambda f:'reacted' if (f in [z[1] for z in L]) else 'formed';return QC(f'{eqs(L,R)}. n({A}) {w(A)} = {cn(a*k)} mol. Find the mass of {B} {w(B)} (M = {cn(M,4)} g/mol).',b*k*M,'g',[a*k*M,k*M if b>1 else 3*k*M,b*k/M],[f'The ratio: n({B}) = {b} × {cn(a*k)} ÷ {a} = {cn(b*k)} mol',f'm = n × M = {cn(b*k)} × {cn(M,4)} = {cn(b*k*M)} g'])
@gen
def qRt():
    L,R=pk(RQ);n0=pk([.1,.2,.3,.4,.5,.8,1,2]);r=pk([.02,.05,.08,.1,.15,.3]);assert r<n0;k=pk([0,1,2]);A=pk(L)[1];B=pk(R)[1]
    if k==0:return QC(f'A reactant {A} has n0 = {cn(n0)} mol at the start. {cn(r)} mol reacted. How many moles remain?',n0-r,'mol',[n0+r,r,n0*r],['Reactant: nt = n0 − nr',f'{cn(n0)} − {cn(r)} = {cn(n0-r)} mol'])
    if k==1:return QC(f'A reactant {A} has {cn(n0)} mol at the start and {cn(n0-r)} mol at the time t. How many moles reacted?',r,'mol',[2*n0-r,n0-r,n0],['nr = n0 − nt',f'{cn(n0)} − {cn(n0-r)} = {cn(r)} mol'])
    return QC(f'A product {B} has {cn(n0)} mol at the start. {cn(r)} mol are formed. How many moles are there at the time t?',n0+r,'mol',[n0-r,r,n0*r],['Product: nt = n0 + nf',f'{cn(n0)} + {cn(r)} = {cn(n0+r)} mol'])
def lim():
    L,R=pk(RQ);(a,A),(b,B)=L;x=pk([.02,.05,.1,.15,.2,.3,.5]);y=x+pk([.01,.02,.05,.1,.2])
    if rn.random()<.5:return L,R,A,a,B,b,round(a*x,4),round(b*y,4),x
    return L,R,A,a,B,b,round(a*y,4),round(b*x,4),x
@gen
def qLr():
    L,R,A,a,B,b,p,q,x=lim();c=A if p/a<q/b else B;o=B if c==A else A;return f'{eqs(L,R)}. At the start: {cn(p)} mol of {A} and {cn(q)} mol of {B}. Which one is the limiting reactant?',c,[o,'the two: the mixture is stoichiometric',R[0][1]],[f'R({A}) = {cn(p)} ÷ {a} = {cn(p/a)}',f'R({B}) = {cn(q)} ÷ {b} = {cn(q/b)}',f'The smallest ratio: {c} is the limiting reactant']
@gen
def qLx():
    L,R,A,a,B,b,p,q,x=lim();E,e,n=(B,b,q) if p/a<q/b else (A,a,p);l=A if E==B else B;return QC(f'{eqs(L,R)}. At the start: {cn(p)} mol of {A} and {cn(q)} mol of {B}. The reaction is complete. How many moles of {E} remain?',n-e*x,'mol',[e*x,n-x,n,abs(p-q)],[f'Ratios: {cn(p)} ÷ {a} = {cn(p/a)} and {cn(q)} ÷ {b} = {cn(q/b)}: {l} is limiting',f'{E} reacted: {e} × {cn(x)} = {cn(e*x)} mol',f'{E} left: {cn(n)} − {cn(e*x)} = {cn(n-e*x)} mol'])
@gen
def qLp():
    L,R,A,a,B,b,p,q,x=lim();c,C_=pk(R);y=max(p/a,q/b);l=A if p/a<q/b else B;return QC(f'{eqs(L,R)}. At the start: {cn(p)} mol of {A} and {cn(q)} mol of {B}. The reaction is complete. Find n({C_}) formed.',c*x,'mol',[c*y,x if c>1 else p+q,p+q],[f'Ratios: {cn(p)} ÷ {a} = {cn(p/a)} and {cn(q)} ÷ {b} = {cn(q/b)}',f'The smallest is {cn(x)}: {l} is limiting',f'n({C_}) = {c} × {cn(x)} = {cn(c*x)} mol'])
@gen
def qLs():
    L,R=pk(RQ);(a,A),(b,B)=L;x=pk([.01,.02,.05,.1,.2,.3]);return QC(f'{eqs(L,R)}. We have {cn(a*x)} mol of {A}. How many moles of {B} do we need for a stoichiometric mixture?',b*x,'mol',[a*x,a*x*a*b,a*x/b*a],['Stoichiometric: the two ratios are equal',f'{cn(a*x)} ÷ {a} = n({B}) ÷ {b}',f'n({B}) = {cn(b*x)} mol'])
@gen
def qTe():
    L,R=pk(RQ);k=ri(0,3);(a,A)=pk(L+R);r=(a,A) in L;n0=pk([.02,.05,.1,.2,.3]) if r else 0;s=sq(a);c=f'{cn(n0)} − {s}x' if r else f'{s}x';return f'{eqs(L,R)}. At the start: n({A}) = {cn(n0)} mol. In the table with x, what is n({A}) at the time t?',c,D3(c,[f'{cn(n0)} + {s}x' if r else f'−{s}x',f'{cn(n0)} − {sq(a+1)}x' if r else f'{sq(a+1)}x',f'{s}x' if r else f'x²',f'{cn(n0)}x' if r else '1 − x']),['A reactant goes down: n0 − (its number) × x' if r else 'A product goes up: (its number) × x',f'The number in front of {A} is {a}: {c}']
@gen
def qTx():
    L,R,A,a,B,b,p,q,x=lim();return QC(f'{eqs(L,R)}. At the start: {cn(p)} mol of {A} and {cn(q)} mol of {B}. Find x at the end.',x,'mol',[max(p/a,q/b),min(p,q) if min(p,q)!=x else p+q,p+q],[f'{A} is finished: {cn(p)} − {sq(a)}x = 0, x = {cn(p/a)}',f'{B} is finished: {cn(q)} − {sq(b)}x = 0, x = {cn(q/b)}',f'We keep the smallest: x = {cn(x)} mol'])
@gen
def qTt():
    L,R=pk(RQ);(a,A)=pk(L);n0=pk([.1,.2,.3,.4,.5]);x=pk([.01,.02,.03,.05,.08]);assert n0-a*x>0;return QC(f'{eqs(L,R)}. n({A}) is {cn(n0)} mol at the start and {cn(n0-a*x)} mol at the time t. Find x at the time t.',x,'mol',[a*x if a>1 else n0-x,n0-a*x,n0],[f'{cn(n0)} − {sq(a)}x = {cn(n0-a*x)}',f'{sq(a)}x = {cn(a*x)}, so x = {cn(x)} mol'])
@gen
def qTf():
    L,R=pk(RQ);(a,A)=L[0];(c,C_)=pk(R);n0=pk([.1,.2,.3,.4,.5]);x=pk([.01,.02,.03,.05]);assert n0-a*x>0;return QC(f'{eqs(L,R)}. n({A}) goes from {cn(n0)} mol to {cn(n0-a*x)} mol. There is no {C_} at the start. Find n({C_}) at the time t.',c*x,'mol',[a*x,x if c>1 else a*x*2,n0-a*x],[f'{cn(n0)} − {sq(a)}x = {cn(n0-a*x)}: x = {cn(x)} mol',f'n({C_}) = {sq(c)}x = {cn(c*x)} mol'])
CUN=[]   # units of the course
QH={}    # K -> (hand questions of 3 levels, generators of 3 levels)
AW={}    # K -> generators used for the written questions
def les(K,h1,g1,h2,g2,h3,g3,aw,wx,md):
    K='chemistry-'+K;f=lambda h:'\n'.join('hc | '+x for x in h.strip().split('\n'));p=lambda g:[(a.split(':')[0],int(a.split(':')[1])) for a in g.split()]
    QS[K]=[(f(h1),p(g1)),(f(h2),p(g2)),(f(h3),p(g3))];AW[K]=aw.split();WX[K]=wx;MD[K]=md
    for a in (g1+' '+g2+' '+g3).split():RN['@'+a.split(':')[0]]='Calculate' if a[1] in 'MGLCKPDWRTEFSUA' else 'Practice'
RN['hc']='The idea'
CUN.append({'k':1,'n':'The basics','l':['Atoms, ions, formulas','Balance an equation','Units and powers of 10']})
les('1-1','''
What is an ion? | an atom, or a group of atoms, with a charge | an atom with no charge ; a mix of two metals ; a very small molecule | It lost or it gained electrons
Which one is a cation? | Cu^2+ | Cl^- ; Cu ; SO4^2- | A cation has a + charge
Which one is an anion? | NO3^- | Na^+ ; Ag ; H2O | An anion has a − charge
Which one is copper metal (the solid)? | Cu | Cu^2+ ; CuSO4 ; CuO | A metal has no charge
What color is a solution with the ion Cu^2+? | blue | colorless ; red ; yellow | Cu^2+ makes the water blue
What color is a solution with the ion Zn^2+? | colorless | blue ; green ; red | Zn^2+, Al^3+, Ag^+ and Na^+ have no color
''','qIo:5 qIn:6 qIf:4','''
A solution of copper(II) sulfate contains which ions? | Cu^2+ and SO4^2- | Cu and SO4 ; Cu^+ and SO4^- ; Cu^2+ and S^2- | CuSO4 -> Cu^2+ + SO4^2-
A solution of hydrochloric acid (HCl) contains which ions? | H^+ and Cl^- | H2 and Cl2 ; HO^- and Cl^- ; H^- and Cl^+ | HCl -> H^+ + Cl^-
A solution of silver nitrate contains which ions? | Ag^+ and NO3^- | Ag^2+ and NO3^- ; Ag and NO3 ; Ag^+ and N^3- | AgNO3 -> Ag^+ + NO3^-
''','qIf:6 qId:7 qIc:5','''
In Fe2(SO4)3, what is the charge of the iron ion? | 3+ | 2+ ; 6+ ; 1+ | 3 × (2−) = 6− ; 2 iron ions make 6+: each one is 3+
In Cu2O, what is the charge of the copper ion? (O is 2−) | 1+ | 2+ ; 0 ; 4+ | 2 copper ions make 2+ ; Each one is 1+
We dissolve H2SO4 in water. How many H^+ does each H2SO4 give? | 2 | 1 ; 4 ; 0 | H2SO4 -> 2H^+ + SO4^2-
''','qId:8 qIf:6 qIc:5','qIc qIc',[
g_('Match the ion and its name.','SO4^2- ; NO3^- ; HO^- ; Cl^-','sulfate ; nitrate ; hydroxide ; chloride','These 4 are in most exercises'),
g_('Match the ion and the color of its solution.','Cu^2+ ; Fe^2+ ; MnO4^- ; Ag^+','blue ; pale green ; purple ; no color','Learn these colors'),
c_('Tap ALL the cations.','Na^+ ; Fe^3+ ; H^+','Cl^- ; Zn ; SO4^2-','A cation has a + charge'),
o_('Find the formula of a solid from its two ions.','Write the two charges ; Find how many of each ion make the total 0 ; Write the + ion first, with its small number ; Write the − ion, with ( ) if we need 2 or more','+ first, then −'),
s_('Write the equation when Al2(SO4)3 dissolves in water. Check the charge.','Al2(SO4)3 -> 2Al^3+ + 3SO4^2- ; Charge: 2 × 3 = 6+ and 3 × 2 = 6− ; Total 0'),
s_('Which ions are in a solution of calcium chloride? How many of each?','Calcium is Ca^2+, chloride is Cl^- ; We need 2 Cl^- for 1 Ca^2+: CaCl2 ; CaCl2 -> Ca^2+ + 2Cl^-')],
['# Atom or ion?','An atom has no charge. When it **loses** electrons, it becomes +. When it **gains** electrons, it becomes −.','| Cu || the metal, a solid. Charge 0','| Cu^2+ || an ion in the water. It lost 2 electrons','| Cl^- || an ion in the water. It gained 1 electron','! Cu and Cu^2+ are not the same. Cu is a red-brown solid. Cu^2+ makes the water blue.','# Learn these ions','| 1+ || Na^+, K^+, Ag^+, H^+','| 2+ || Cu^2+, Fe^2+, Zn^2+, Pb^2+, Mg^2+, Ca^2+','| 3+ || Al^3+, Fe^3+','| 1− || Cl^- chloride, NO3^- nitrate, HO^- hydroxide','| 2− || SO4^2- sulfate, CO3^2- carbonate','# The colors','| Cu^2+ || blue','| Fe^2+ || pale green','| Fe^3+ || yellow, rust','| MnO4^- || purple','| Cr2O7^2- || orange','| Ag^+, Zn^2+, Al^3+, Na^+ || no color','# The formula of a solid','A solid has no charge. The + and the − cancel.','- Al^3+ and Cl^-: we need 3 Cl^- || Al^3+ + 3Cl^- -> AlCl3','- Al^3+ and SO4^2-: 6+ and 6− || Al2(SO4)3','# In the water','The solid breaks into its ions.','- Copper sulfate || CuSO4 -> Cu^2+ + SO4^2-','- Copper chloride || CuCl2 -> Cu^2+ + 2Cl^-','- Hydrochloric acid || HCl -> H^+ + Cl^-'])
les('1-2','''
What does "balance an equation" mean? | the same number of each atom on the two sides | the same number of molecules on the two sides ; the same volume on the two sides ; the same color on the two sides | Atoms do not disappear
What can we change to balance an equation? | the big number in front of a formula | the small number inside a formula ; the letters of the formula ; the arrow | The small number changes the substance: H2O is not H2O2
In 3H2O, what does the number 3 say? | 3 molecules of water | 3 atoms of H ; 3 atoms of O and 1 of H ; water at 3 °C | The big number counts molecules
Which side has the reactants? | the left side | the right side ; the two sides ; above the arrow | Reactants -> products
With ions, what else must be the same on the two sides? | the total charge | the volume ; the number of + signs ; the number of ions | Atoms and charge
''','qBa:6 qBc:5 qBe:5','''
Is Al + Ag^+ -> Al^3+ + Ag balanced? | no, the charge is not balanced | yes, the atoms are balanced ; no, the atoms are not balanced ; yes, atoms and charge | Left: 1+. Right: 3+
Which one is balanced? | Cu + 2Ag^+ -> Cu^2+ + 2Ag | Cu + Ag^+ -> Cu^2+ + Ag ; Cu + 2Ag^+ -> Cu^2+ + Ag ; 2Cu + Ag^+ -> 2Cu^2+ + Ag | Left: 2+. Right: 2+ ; 1 Cu and 2 Ag on each side
''','qBc:7 qBq:5 qBh:5 qBe:3','''
Balance: Al + Cu^2+ -> Al^3+ + Cu. Which one is right? | 2Al + 3Cu^2+ -> 2Al^3+ + 3Cu | Al + Cu^2+ -> Al^3+ + Cu ; 3Al + 2Cu^2+ -> 3Al^3+ + 2Cu ; Al + 3Cu^2+ -> Al^3+ + 3Cu | Charge: 3 × 2 = 6+ and 2 × 3 = 6+
We balance the combustion of C3H8. Which atom do we balance last? | O | C ; H ; it is always the metal | O2 is alone: changing its number changes only O
''','qBc:7 qBe:4 qBq:4 qBh:4','qBc qBc qBc qBh',[
o_('Balance the combustion of a gas like C3H8.','Write the formulas: C3H8 + O2 -> CO2 + H2O ; Balance C ; Balance H ; Balance O ; Check all the atoms again','C, H, then O'),
c_('Tap ALL the equations that are balanced.','2H2 + O2 -> 2H2O ; Zn + 2H^+ -> Zn^2+ + H2 ; N2 + 3H2 -> 2NH3','H2 + O2 -> H2O ; Al + Ag^+ -> Al^3+ + Ag ; Mg + O2 -> MgO','Count the atoms and the charge'),
s_('Balance Fe + O2 -> Fe2O3. Show the steps.','O: 2 on the left and 3 on the right. Take 6: 3O2 and 2Fe2O3 ; Fe: 2 × 2 = 4 on the right, so 4Fe ; 4Fe + 3O2 -> 2Fe2O3'),
s_('Why can we not write H2 + O2 -> H2O2 to balance H2 + O2 -> H2O?','H2O2 is not water: it is another substance ; We change only the big numbers ; 2H2 + O2 -> 2H2O')],
['# The rule','Atoms do not appear and do not disappear.','= 2H2+O2 -> 2H2O','| left || 4 H and 2 O','| right || 4 H and 2 O','! Change only the **big** number in front. Never change the small number inside.','# How to do it','C3H8 + O2 -> CO2 + H2O','- 1. C: 3 on the left || C3H8+O2 -> 3CO2+H2O','- 2. H: 8 on the left, so 4 H2O || C3H8+O2 -> 3CO2+4H2O','- 3. O last: 6 + 4 = 10, so 5 O2 || C3H8+5O2 -> 3CO2+4H2O','# When there are ions','Balance the atoms, **and** the total charge.','- Not balanced: 1+ and 2+ || Cu+Ag^+ -> Cu^2++Ag','- Balanced: 2+ and 2+ || Cu+2Ag^+ -> Cu^2++2Ag','# With electrons','An electron has the charge −1. We add electrons on the side that has too much +.','- Left 2+, right 0 || Cu^2++2e^- -> Cu','- Left 0, right 3+ || Al -> Al^3++3e^-'])
les('1-3','''
In C = n ÷ V, which unit do we use for V? | L | mL ; g ; cm | C is in mol/L, so V is in L
How many mL are in 1 L? | 1000 mL | 100 mL ; 10 mL ; 60 mL | 1 L = 1000 mL
How many seconds are in 1 hour? | 3600 s | 60 s ; 360 s ; 1000 s | 60 × 60 = 3600
What is 10^-3? | 0.001 | 1000 ; 0.01 ; −1000 | A negative power gives a small number
1 cm³ is the same as which volume? | 1 mL | 1 L ; 10 mL ; 0.1 mL | 1 cm³ = 1 mL
''','qUv:6 qUm:4 qUt:4 qUs:4','''
We calculate C × V with V = 100 mL. What do we write for V? | 0.1 or 100 × 10^-3 | 100 ; 0.01 ; 100 × 10^3 | 100 ÷ 1000 = 0.1 L
A mass is 1.6 kg. What do we write in m ÷ M? | 1600 g | 1.6 g ; 160 g ; 16 000 g | M is in g/mol, so m is in g ; 1.6 × 1000 = 1600
''','qUv:5 qUt:4 qUs:5 qUp:5','''
A solution is 1.19 g/mL. What is it in g/L? | 1190 g/L | 1.19 g/L ; 119 g/L ; 0.00119 g/L | 1 L = 1000 mL ; 1.19 × 1000 = 1190
How do we write 7.5 × 10^-4 without a power? | 0.00075 | 0.0075 ; 7500 ; 0.000075 | Move the point 4 places to the left
''','qUp:7 qUs:5 qUt:4 qUv:4','qUv qUv qUm qUt qUt',[
g_('Match.','25 mL ; 2.5 mL ; 0.25 mL ; 250 mL','0.025 L ; 0.0025 L ; 0.00025 L ; 0.25 L','÷ 1000'),
c_('Tap ALL that is equal to 0.1 L.','100 mL ; 100 cm³ ; 100 × 10^-3 L','10 mL ; 1000 mL ; 0.1 mL','1 L = 1000 mL = 1000 cm³'),
s_('16 kg of Fe2O3 (M = 160 g/mol). Convert, then find n.','m = 16 × 1000 = 16 000 g ; n = 16 000 ÷ 160 = 100 mol'),
s_('Calculate Q = I × t with I = 20 mA and t = 2 h.','I = 0.02 A ; t = 2 × 3600 = 7200 s ; Q = 0.02 × 7200 = 144 C')],
['# The units of chemistry','| mass m || g','| volume of a solution V || **L**','| time t || s','| current I || A','# Convert','| mL → L || ÷ 1000','| mg → g || ÷ 1000','| kg → g || × 1000','| h → s || × 3600','| min → s || × 60','| mA → A || ÷ 1000','- Example || 250\\ \\text{mL}=0.25\\ \\text{L}','! The most common mistake: V in mL in C = n ÷ V. Always change it to L.','# Powers of 10','| 10^3 || 1000','| 10^-1 || 0.1','| 10^-3 || 0.001','- Small numbers || 0.0025=2.5×10^{−3}','- Multiply: add the powers || 2×10^{−3}×3×10^{−2}=6×10^{−5}','- Divide: subtract the powers || \\f{6×10^{−3}}{2×10^{−1}}=3×10^{−2}'])
CUN.append({'k':2,'n':'The mole','l':['n, m and M','Gas and liquid']})
les('2-1','''
What does n mean? | the number of moles | the mass ; the volume ; the number of neutrons | n is the quantity of matter, in mol
What is the unit of M? | g/mol | g ; mol ; g/L | M is the mass of 1 mol
What is the difference between m and M? | m is the mass of the sample, M is the mass of 1 mol | m is in kg, M is in g ; they are the same ; m is for solids, M is for gases | m changes with the sample. M does not
Which formula is right? | $n=\\f{m}{M}$ | $n=\\f{M}{m}$ ; $n=m×M$ ; $n=m+M$ | g ÷ (g/mol) = mol
''','qMm:6 qMn:6 qMg:5','''
We double the mass of a sample of iron. What happens to n? | it doubles | it does not change ; it becomes half ; it is 4 times more | n = m ÷ M, and M does not change
Which sample has more moles, 10 g of Mg (24) or 10 g of Cu (63.5)? | Mg | Cu ; the same ; we cannot know | The same m, and a smaller M gives a bigger n
''','qMn:6 qMg:5 qMf:4 qMo:4','''
We have 11.2 g of Fe (56 g/mol) and 13.08 g of Zn (65.4 g/mol). What can we say? | they have the same number of moles | they have the same mass ; Zn has more moles ; Fe has more moles | 11.2 ÷ 56 = 0.2 ; 13.08 ÷ 65.4 = 0.2
How many moles of O atoms are there in 0.5 mol of H2SO4? | 2 mol | 0.5 mol ; 4 mol ; 0.125 mol | 1 H2SO4 has 4 O ; 4 × 0.5 = 2
''','qMo:6 qMf:5 qMn:4 qMg:4','qMm qMm qMn qMn qMg qMf qMo',[
g_('Match the letter and its meaning.','n ; m ; M','number of moles (mol) ; mass of the sample (g) ; mass of 1 mol (g/mol)','m is small, for the sample'),
c_('M(Fe) = 56 g/mol. Tap ALL that is true.','56 g of Fe is 1 mol ; 5.6 g of Fe is 0.1 mol ; 2 mol of Fe is 112 g','56 mol of Fe is 1 g ; 28 g of Fe is 2 mol ; M changes if we take more iron','n = m ÷ M'),
s_('A ring has 6.35 g of Cu (63.5 g/mol). Find n, then the mass of 0.03 mol.','n = 6.35 ÷ 63.5 = 0.1 mol ; m = 0.03 × 63.5 = 1.905 g')],
['# What is a mole?','Atoms are too small to count. So we count them by big packets. **1 mol** is one packet.','| n || the number of moles, in **mol**','| m || the mass of the sample, in **g**','| M || the mass of **1 mol**, in **g/mol**','= n=\\f{m}{M}\\qquad m=n×M\\qquad M=\\f{m}{n}','# Find M','Add the mass of all the atoms. The numbers are given.','- Water: 2 H and 1 O || 2×1+16=18\\ \\text{g/mol}','- H2SO4 || 2×1+32+4×16=98\\ \\text{g/mol}','# Example','5.6 g of iron, M = 56 g/mol.','- The moles || n=\\f{5.6}{56}=0.1\\ \\text{mol}','- And back || m=0.1×56=5.6\\ \\text{g}','! m and M are not the same letter. m is what we have. M is for 1 mol.','# Moles of ions','1 mol of CuCl2 gives 1 mol of Cu^2+ and **2** mol of Cl^-.','- With 0.1 mol of CuCl2 || n(Cl^-)=2×0.1=0.2\\ \\text{mol}'])
les('2-2','''
What is the molar volume Vm? | the volume of 1 mol of a gas | the volume of 1 g of a gas ; the volume of the flask ; the volume of 1 mol of a solid | In L/mol
For which substances do we use n = V ÷ Vm? | gases only | liquids only ; solids only ; solutions | Vm is for gases
What is the density of a liquid? | $\\f{m}{V}$ | $\\f{V}{m}$ ; $m×V$ ; $\\f{n}{V}$ | The mass of 1 mL (or of 1 L)
We have a gas with V and Vm. Which formula gives n? | $n=\\f{V}{V_m}$ | $n=\\f{V_m}{V}$ ; $n=V×V_m$ ; $n=\\f{V}{M}$ | L ÷ (L/mol) = mol
''','qGn:6 qGv:5 qLm:5','''
Two gases, H2 and CO2, have the same volume (same T and P). What is the same for the two? | n | m ; M ; the density | n = V ÷ Vm, and Vm is the same for all the gases
We have the volume of a liquid. What do we do to find n? | find m with the density, then n = m ÷ M | divide by Vm ; multiply by M ; divide by 24 | Vm is not for liquids
''','qGm:5 qLv:4 qLn:5 qGn:4','''
A liquid has d = 0.8 g/mL, M = 46 g/mol. Which formula gives n in V mL? | $n=\\f{0.8×V}{46}$ | $n=\\f{V}{24}$ ; $n=\\f{46×V}{0.8}$ ; $n=\\f{V}{0.8×46}$ | m = d × V ; n = m ÷ M
4.4 g of CO2 (44 g/mol) has which volume, if Vm = 24 L/mol? | 2.4 L | 24 L ; 4.4 L ; 105.6 L | n = 0.1 mol ; V = 0.1 × 24 = 2.4 L
''','qLn:6 qGm:6 qGv:4 qLv:3','qGn qGn qGv qGm qLm qLv qLn',[
g_('Match the substance and the formula of n.','a solid ; a gas ; a pure liquid ; a solution','n = m ÷ M ; n = V ÷ Vm ; n = d × V ÷ M ; n = C × V','4 cases, 4 formulas'),
s_('We have 1.2 L of H2 (Vm = 24 L/mol, M = 2 g/mol). Find n and m.','n = 1.2 ÷ 24 = 0.05 mol ; m = 0.05 × 2 = 0.1 g'),
s_('Find n in 11.5 mL of ethanol (d = 0.8 g/mL, M = 46 g/mol).','m = 0.8 × 11.5 = 9.2 g ; n = 9.2 ÷ 46 = 0.2 mol')],
['# A gas','All the gases have the same volume for 1 mol. We call it **Vm**, in L/mol. The question gives it: often 24 or 22.4.','= n=\\f{V}{V_m}\\qquad V=n×V_m','- Example: 4.8 L of H2, Vm = 24 || n=\\f{4.8}{24}=0.2\\ \\text{mol}','# A liquid','The density is the mass of 1 mL. We write it d, ρ or μ.','= d=\\f{m}{V}\\qquad m=d×V','- So || n=\\f{m}{M}=\\f{d×V}{M}','- Example: 23 mL of ethanol, d = 0.8, M = 46 || n=\\f{0.8×23}{46}=0.4\\ \\text{mol}','! d in g/mL: V in mL. d in g/L: V in L.','# Which formula for n?','| a solid || $n=\\f{m}{M}$','| a gas || $n=\\f{V}{V_m}$','| a pure liquid || $n=\\f{d×V}{M}$','| a solution || $n=C×V$ (next unit)','! V ÷ Vm is **only** for a gas.'])
CUN.append({'k':3,'n':'Solutions','l':['Concentration C','Mass concentration','From % to C','Dilution','Make a solution from a solid']})
les('3-1','''
In salt water, what is the solute? | the salt | the water ; the glass ; the salt and the water | The solute is what we dissolve
In salt water, what is the solvent? | the water | the salt ; the flask ; the solution | The solvent dissolves the solute
What is an aqueous solution? | a solution where water is the solvent | a solution with no water ; pure water ; a solution with a gas | Aqua = water
Which formula gives C? | $C=\\f{n}{V}$ | $C=\\f{V}{n}$ ; $C=n×V$ ; $C=\\f{m}{V}$ | mol ÷ L = mol/L
What does [Cu^2+] mean? | the concentration of Cu^2+, in mol/L | the mass of Cu^2+ ; the charge of copper ; the number of moles of Cu | [ ] means concentration
''','qCc:6 qCn:6 qCi:4','''
We take half of a solution. What happens to C? | it does not change | it becomes half ; it doubles ; it becomes 0 | n and V are the two divided by 2
We take half of a solution. What happens to n? | it becomes half | it does not change ; it doubles ; it becomes 0 | n = C × V
''','qCn:6 qCv:5 qCi:7','''
A solution of Al2(SO4)3 has C = 0.1 mol/L. What is [Al^3+]? | 0.2 mol/L | 0.1 mol/L ; 0.3 mol/L ; 0.05 mol/L | 1 gives 2Al^3+ and 3SO4^2-
In a solution of CuCl2, [Cl^-] = 0.6 mol/L. What is C? | 0.3 mol/L | 0.6 mol/L ; 1.2 mol/L ; 0.2 mol/L | [Cl^-] = 2C
''','qCi:8 qCv:5 qCn:4 qCc:4','qCc qCc qCn qCn qCv qCi qCi',[
c_('A solution of Na2SO4 has C = 0.1 mol/L. Tap ALL that is true.','[Na^+] = 0.2 mol/L ; [SO4^2-] = 0.1 mol/L ; the total charge is 0','[Na^+] = 0.1 mol/L ; [SO4^2-] = 0.4 mol/L ; there is Na2SO4 solid in the water','Na2SO4 -> 2Na^+ + SO4^2-'),
s_('250 mL of CuSO4, C = 0.1 mol/L. Find n of Cu^2+ and n of SO4^2-.','n(CuSO4) = 0.1 × 0.25 = 0.025 mol ; CuSO4 -> Cu^2+ + SO4^2- ; n(Cu^2+) = n(SO4^2-) = 0.025 mol')],
['# The words','| solute || what we dissolve: salt, sugar, a gas','| solvent || the liquid that dissolves it: often water','| solution || solute + solvent','| aqueous || the solvent is water','# The concentration C','How many moles are in 1 L of solution.','= C=\\f{n}{V}\\qquad n=C×V\\qquad V=\\f{n}{C}','| C || mol/L','| n || mol','| V || **L**, the volume of the solution','- Example: 0.02 mol in 100 mL || C=\\f{0.02}{0.1}=0.2\\ \\text{mol/L}','! 100 mL is 0.1 L. Change the unit first.','# The concentration of an ion','We write [Cu^2+]. First write the equation in water.','- One to one || CuSO4 -> Cu^2++SO4^2-','- So || [Cu^2+]=[SO4^2-]=C','- One to two || CuCl2 -> Cu^2++2Cl^-','- So || [Cu^2+]=C,\\quad [Cl^-]=2C'])
les('3-2','''
What is the unit of the mass concentration? | g/L | mol/L ; g ; g/mol | mass ÷ volume
Which formula gives the mass concentration? | $C_m=\\f{m}{V}$ | $C_m=\\f{n}{V}$ ; $C_m=m×V$ ; $C_m=\\f{m}{M}$ | g ÷ L
How do we go from g/L to mol/L? | divide by M | multiply by M ; divide by V ; multiply by V | $C=\\f{C_m}{M}$
For NaCl, which number is bigger, C or the mass concentration? | the mass concentration | C ; they are equal ; it depends on V | Multiply C by 58.5
''','qKm:6 qKc:6 qKr:5','''
We have m, V and M. How do we find C? | $C=\\f{m}{M×V}$ | $C=\\f{m×M}{V}$ ; $C=\\f{m×V}{M}$ ; $C=\\f{M}{m×V}$ | n = m ÷ M ; C = n ÷ V
''','qKc:6 qKr:5 qKg:5 qKm:4','''
Which solution has more moles in 1 L: NaCl at 58.5 g/L or KOH (56 g/mol) at 112 g/L? | KOH | NaCl ; the same ; we cannot know | NaCl: 1 mol/L ; KOH: 2 mol/L
''','qKg:8 qKc:5 qKr:4 qKm:4','qKm qKm qKc qKc qKr qKg qKg',[
g_('Match.','C ; the mass concentration ; the density ; the molar mass','n of solute ÷ V of solution ; m of solute ÷ V of solution ; m of solution ÷ V of solution ; m of 1 mol','Look: solute or solution?'),
s_('Show that $C=\\f{C_m}{M}$.','$C=\\f{n}{V}$ and $n=\\f{m}{M}$ ; $C=\\f{m}{M×V}$ ; $\\f{m}{V}$ is $C_m$, so $C=\\f{C_m}{M}$'),
s_('Medical salt water has 9 g/L of NaCl (58.5 g/mol). Find C.','C = 9 ÷ 58.5 = 0.154 mol/L')],
['# In grams','Sometimes we know the mass in 1 L, not the moles.','= C_m=\\f{m}{V}','| m || g, the mass of the **solute**','| V || L, the volume of the **solution**','| $C_m$ || g/L','# From g/L to mol/L','= C=\\f{C_m}{M}\\qquad C_m=C×M','- NaCl at 5.85 g/L, M = 58.5 || C=\\f{5.85}{58.5}=0.1\\ \\text{mol/L}','# Do not mix','| mass concentration || mass of the **solute** ÷ V','| density || mass of the **solution** ÷ V','! The two are in g/L. But one counts only the solute. The other counts solute + water.','# From C to a mass','- First n || n=C×V','- Then m || m=n×M=C×V×M'])
les('3-3','''
A solution is 20% by mass. What does it mean? | 20 g of solute in 100 g of solution | 20 g of solute in 100 g of water ; 20 g of solute in 1 L ; 20 mol in 100 g | % by mass: in 100 g of solution
Which formula gives C from a label? | $C=\\f{\\%×ρ}{100×M}$ | $C=\\f{\\%×M}{100×ρ}$ ; $C=\\f{100×M}{\\%×ρ}$ ; $C=\\%×ρ×M$ | ρ is the density of the solution
In the formula $C=\\f{\\%×ρ}{100×M}$, which density do we use? | the density of the solution, in g/L | the density of water ; the density of the solute ; the density in g/mL | The mass of 1 L of solution
100 g of solution contain 30 g of NaOH. What is the mass of the water? | 70 g | 100 g ; 130 g ; 30 g | 100 − 30 = 70
''','qPm:7 qPp:6 qPc:4','''
A label says d = 1.84 g/mL. What do we write for ρ in g/L? | 1840 | 1.84 ; 184 ; 0.00184 | × 1000
''','qPp:6 qPm:4 qPl:5 qPc:5','''
We start with 1 L of a solution (ρ in g/L). What is the mass of solute in it? | $\\f{\\%×ρ}{100}$ | ρ ; $\\f{ρ}{\\%}$ ; $\\%×ρ$ | 1 L has the mass ρ ; Take % of it
''','qPc:8 qPl:7 qPp:3 qPm:3','qPm qPm qPp qPp qPc qPc qPl',[
o_('Find C from the label: %, ρ, M.','Take 1 L of the solution ; Its mass is ρ ; Take % of it: the mass of solute ; Divide by M: the moles in 1 L, so C','1 L, mass, %, moles'),
c_('A solution of NaOH is 10% by mass. Tap ALL that is true.','100 g of it contain 10 g of NaOH ; 50 g of it contain 5 g of NaOH ; 10 g of NaOH and 90 g of water make it','100 g of water with 10 g of NaOH make it ; 1 L of it contains 10 g of NaOH ; 100 g of it contain 10 mol','In 100 g of solution'),
s_('Show that $C=\\f{\\%×ρ}{100×M}$.','$\\%=\\f{m}{m_{solution}}×100$ and $m_{solution}=ρ×V$ ; $m=\\f{\\%×ρ×V}{100}$ ; $C=\\f{n}{V}=\\f{m}{M×V}=\\f{\\%×ρ}{100×M}$'),
s_('HCl: 36.5% by mass, ρ = 1200 g/L, M = 36.5 g/mol. Find C.','1 L has the mass 1200 g ; HCl: 36.5% of 1200 = 438 g ; n = 438 ÷ 36.5 = 12 mol, so C = 12 mol/L')],
['# What the label says','A bottle does not give C. It gives **%**, **density** and **M**.','| 37% by mass || 37 g of solute in 100 g of **solution**','| ρ = 1190 g/L || 1 L of this solution has the mass 1190 g','= \\%=\\f{m_{solute}}{m_{solution}}×100','# Find C: take 1 L','HCl: 37%, ρ = 1190 g/L, M = 36.5 g/mol.','- The mass of 1 L of solution || 1190\\ \\text{g}','- The mass of HCl in it || \\f{37}{100}×1190=440.3\\ \\text{g}','- The moles || n=\\f{440.3}{36.5}=12.1\\ \\text{mol}','- In 1 L, so || C=12.1\\ \\text{mol/L}','# In one formula','= C=\\f{\\%×ρ}{100×M}','! ρ in **g/L**. If the label says 1.19 g/mL, write 1190.','# To find %','- 20 g of salt in 80 g of water || \\%=\\f{20}{20+80}×100=20\\%','! Divide by the mass of the **solution**, not by the mass of the water.'])
les('3-4','''
What is a dilution? | we add water, and C goes down | we add solute, and C goes up ; we heat the solution ; we mix two metals | More volume, the same moles of solute
In a dilution, what does not change? | n of the solute | C ; V ; the color | We add only water
Which formula do we use? | C1 × V1 = C2 × V2 | C1 ÷ V1 = C2 ÷ V2 ; C1 + V1 = C2 + V2 ; C1 × C2 = V1 × V2 | n before = n after
The dilution factor F is 10. What is true? | C1 = 10 × C2 | C2 = 10 × C1 ; V1 = 10 × V2 ; C1 = C2 | $F=\\f{C_1}{C_2}=\\f{V_2}{V_1}$
Which solution is more concentrated in a dilution? | the first one (the mother solution) | the last one ; they are the same ; pure water | We add water: C goes down
''','qDf:6 qDv:5 qDc:5','''
We mix 50 mL of NaCl with 50 mL of a KNO3 solution. What happens to [Na^+]? | it becomes half | it does not change ; it doubles ; it becomes 0 | The volume doubles: Na^+ is diluted too
F = 100 and V2 = 200 mL. What is V1? | 2 mL | 20 mL ; 100 mL ; 20 000 mL | 200 ÷ 100 = 2
''','qDv:6 qDc:5 qDw:4 qWv:4','''
We dilute 10 times, then 5 times again. What is the total factor? | 50 | 15 ; 5 ; 2 | 10 × 5
We use a beaker, and not a volumetric flask, for the final volume. What is the problem? | the volume is not exact, so C is not exact | the solution changes its color ; the solute disappears ; nothing changes | Only the volumetric flask gives an exact volume
''','qDw:6 qDv:5 qDc:5 qDf:3','qDf qDv qDv qDc qDc qDw qDw',[
o_('Dilute a solution (KOH, 2 mL to 200 mL).','Take 2 mL of the first solution with a volumetric pipet and a rubber bulb ; Put it in a volumetric flask of 200 mL ; Add distilled water with a wash bottle ; Finish with a dropper until the line mark ; Close the flask and shake','Take, put, fill, line mark, shake'),
g_('Match the tool and its job.','volumetric pipet ; volumetric flask ; dropper ; rubber bulb','take V1 exactly ; make V2 exactly ; add the last drops ; pull the liquid up in the pipet','Never pull with the mouth'),
c_('Tap ALL the tools we need for a dilution.','volumetric pipet ; volumetric flask ; wash bottle ; dropper','balance ; spatula ; watch glass','No solid: no balance'),
s_('KOH: F = 100, V2 = 200 mL. Find V1 and give the material.','V1 = 200 ÷ 100 = 2 mL ; A volumetric pipet of 2 mL with a rubber bulb ; A volumetric flask of 200 mL ; A small beaker, a wash bottle, a dropper'),
s_('Why does n not change in a dilution?','We add only water ; No solute goes in, no solute goes out ; So n1 = n2, and C1V1 = C2V2')],
['# Add water','We add distilled water. The solute stays the same: only the volume grows.','@ cdil','= C_1×V_1=C_2×V_2','| C1, V1 || the first solution, concentrated. V1 is what we **take**','| C2, V2 || the new solution, diluted. V2 is what we **make**','# The dilution factor F','= F=\\f{C_1}{C_2}=\\f{V_2}{V_1}','F = 100 means: 100 times less concentrated.','# Example','KOH, F = 100. We want V2 = 200 mL.','- The volume to take || V_1=\\f{V_2}{F}=\\f{200}{100}=2\\ \\text{mL}','! V1 and V2 can stay in mL here, because the two have the same unit.','# The material','| a volumetric **pipet** of 2 mL || takes V1','| a rubber bulb || pulls the liquid','| a volumetric **flask** of 200 mL || makes V2','| a wash bottle, then a dropper || add the water','# The steps','| 1 || Take V1 with the pipet','| 2 || Put it in the flask','| 3 || Add distilled water until the line mark. The last drops with a dropper','| 4 || Close and shake'])
les('3-5','''
We want a solution from a powder. What do we calculate first? | the mass to weigh | the color ; the density of water ; the volume of the powder | m = C × V × M
Which tool weighs the powder? | a balance | a pipet ; a flask ; a dropper | The balance gives the mass
Which tool gives the exact volume of the solution? | a volumetric flask | a beaker ; a watch glass ; a spatula | It has one line mark
Where do we put the powder on the balance? | on a watch glass | on the balance directly ; in the pipet ; in the flask full of water | The balance stays clean
''','qWm:7 qWc:6 qWv:4','''
Why do we fill the flask only to the half first? | to shake and dissolve the powder | to save water ; to weigh it ; to cool it | Then we complete to the line mark
The water goes over the line mark. What do we do? | start again | take the extra water out ; add powder ; nothing | n of solute goes out with the water
''','qWm:7 qWc:6 qWv:6','''
We leave some powder in the funnel. What happens to C? | C is smaller than we want | C is bigger than we want ; C does not change ; C becomes 0 | Less n in the flask
We stop the water before the line mark. What happens to C? | C is bigger than we want | C is smaller than we want ; C does not change ; C becomes 0 | The same n in a smaller V
''','qWm:8 qWc:7 qWv:4','qWm qWm qWm qWc qWc',[
o_('Make 100 mL of a NaCl solution from the powder.','Weigh the powder on a watch glass ; Put it in the volumetric flask with a funnel ; Fill the flask to the half with distilled water, and shake ; Add water until the line mark, with a dropper at the end ; Close the flask and shake again','Weigh, put, half, line mark, shake'),
c_('Tap ALL the tools we need for a solution from a solid.','balance ; watch glass ; spatula ; volumetric flask ; funnel','volumetric pipet ; rubber bulb','No liquid to take: no pipet'),
s_('NaCl: V = 100 mL, C = 0.1 mol/L, M = 58.5 g/mol. Find the mass.','n = 0.1 × 0.1 = 0.01 mol ; m = 0.01 × 58.5 = 0.585 g'),
s_('Dilution or dissolution: how do we know?','We start with a **solid**: dissolution. Balance and flask ; We start with a **solution**: dilution. Pipet and flask')],
['# Start from a powder','This is a **dissolution**. We calculate a mass, then we weigh it.','- The moles we want || n=C×V','- The mass to weigh || m=n×M=C×V×M','# Example','NaCl: V = 100 mL, C = 0.1 mol/L, M = 58.5 g/mol.','- V in L || V=0.1\\ \\text{L}','- The moles || n=0.1×0.1=0.01\\ \\text{mol}','- The mass || m=0.01×58.5=0.585\\ \\text{g}','# The material','| a balance, a watch glass, a spatula || weigh','| a funnel || put the powder in the flask','| a volumetric flask of 100 mL || the exact volume','| a wash bottle, a dropper || the water','# The steps','| 1 || Weigh 0.585 g on the watch glass','| 2 || Put the powder in the flask with the funnel','| 3 || Fill to the half with distilled water. Shake to dissolve','| 4 || Add water until the line mark. The last drops with a dropper','| 5 || Close and shake','# Dilution or dissolution?','| from a **solid** || balance: m = C × V × M','| from a **solution** || pipet: C1 × V1 = C2 × V2'])
CUN.append({'k':4,'n':'Quantities in a reaction','l':['The stoichiometric ratio','The limiting reactant','The table with x']})
les('4-1','''
2H2 + O2 -> 2H2O. What do the numbers say? | 2 mol of H2 react with 1 mol of O2 | 2 g of H2 react with 1 g of O2 ; 2 L of water are formed ; O2 is 2 times heavier | The numbers count moles, not grams
What do we divide by in the stoichiometric ratio? | the number in front of the formula | M ; the volume ; the charge | $\\f{n(A)}{a}=\\f{n(B)}{b}$
What does n0 mean? | the moles at the start | the moles at the end ; the moles that reacted ; zero moles | 0 = at t = 0
What happens to n of a reactant? | it goes down | it goes up ; it does not change ; it goes up, then down | It is used
What happens to n of a product? | it goes up | it goes down ; it does not change ; it is always 0 | It is formed
''','qRr:7 qRt:6 qRm:3','''
Can we use the ratio with masses? | no, change the masses to moles first | yes, always ; yes, for metals ; only for gases | The numbers of the equation count moles
''','qRr:7 qRm:7 qRt:5','''
2Al + 3Cu^2+ -> 2Al^3+ + 3Cu. Which one is right? | $\\f{n(Al)}{2}=\\f{n(Cu^2+)}{3}$ | 2n(Al) = 3n(Cu^2+) ; n(Al) = n(Cu^2+) ; $\\f{n(Al)}{3}=\\f{n(Cu^2+)}{2}$ | Divide each n by its own number
''','qRm:9 qRr:6 qRt:4','qRr qRr qRr qRm qRm qRt qRt',[
o_('We have the mass of A and want the mass of B.','Write the balanced equation ; n(A) = m ÷ M ; Use the ratio to find n(B) ; m(B) = n(B) × M(B)','mass, moles, ratio, mass'),
g_('Match.','n0 ; nr ; nt ; nf','moles at the start ; moles of a reactant that reacted ; moles at the time t ; moles of a product that are formed','r = reacted, f = formed'),
s_('2Al + Fe2O3 -> Al2O3 + 2Fe. 16 g of Fe2O3 (160 g/mol) react. Find the mass of Fe (56 g/mol).','n(Fe2O3) = 16 ÷ 160 = 0.1 mol ; $\\f{n(Fe2O3)}{1}=\\f{n(Fe)}{2}$, so n(Fe) = 0.2 mol ; m(Fe) = 0.2 × 56 = 11.2 g')],
['# The numbers count moles','= 2Al+3Cu^2+ -> 2Al^3++3Cu','2 mol of Al react with 3 mol of Cu^2+. They give 2 mol of Al^3+ and 3 mol of Cu.','# The stoichiometric ratio','Divide each n by the number in front of it. All are equal.','= \\f{n(Al)_{r}}{2}=\\f{n(Cu^2+)_{r}}{3}=\\f{n(Al^3+)_{f}}{2}=\\f{n(Cu)_{f}}{3}','- Example: 0.06 mol of Cu^2+ reacted || n(Al)=\\f{2×0.06}{3}=0.04\\ \\text{mol}','! Never put grams in the ratio. Moles only.','# Start, reacted, now','| n0 || at the start','| nr || reacted (a reactant)','| nf || formed (a product)','| nt || at the time t','- A reactant goes down || n_t=n_0−n_r','- A product goes up || n_t=n_0+n_f','# From a mass to a mass','| 1 || mass of A → n(A) = m ÷ M','| 2 || n(A) → n(B) with the ratio','| 3 || n(B) → mass of B = n × M'])
les('4-2','''
What is the limiting reactant? | the one that is finished first | the one with the smallest mass ; the one with the biggest n ; the one that remains | It stops the reaction
How many moles of the limiting reactant remain at the end? | 0 | n0 ; half of n0 ; it depends on V | It is all used
How do we find the limiting reactant? | compare n0 ÷ (its number), take the smallest | compare the masses ; compare the volumes ; compare n0, take the biggest | $R=\\f{n_0}{\\text{its number}}$
The two ratios are equal. What do we call the mixture? | stoichiometric | limiting ; diluted ; saturated | The two reactants finish together
''','qLr:8 qLs:5 qLp:4','''
Which one gives the quantity of the product? | the limiting reactant | the reactant in excess ; the heaviest one ; the two together | When it is finished, the reaction stops
We add more of the reactant in excess. What happens to the quantity of product? | it does not change | it goes up ; it goes down ; it doubles | The limiting reactant decides
''','qLr:6 qLx:7 qLp:6','''
50B + 10C + G -> W. We have 200 B, 60 C and 5 G. Which one is limiting? | B | C ; G ; no one | 200 ÷ 50 = 4 ; 60 ÷ 10 = 6 ; 5 ÷ 1 = 5: the smallest is 4
Zn + Cu^2+ -> Zn^2+ + Cu. The blue color disappears completely, and some Zn is left. Which one was limiting? | Cu^2+ | Zn ; Cu ; Zn^2+ | No more blue: no more Cu^2+
''','qLx:8 qLp:7 qLr:4','qLx qLx qLx qLp qLp qLs qTx',[
o_('Find what is in the beaker at the end.','Calculate n0 of the two reactants ; Divide each one by its number ; The smallest ratio is limiting: it is 0 at the end ; Find what reacted of the other one ; Find what is formed','n0, R, limiting, excess, products'),
s_('Build bicycles: 50 balls, 10 chains and 1 gear make 1 wheel (50B + 10C + G -> W). We have 200 B, 60 C, 5 G. At one time, 1 W is made. What is left?','B: 200 − 50 = 150 ; C: 60 − 10 = 50 ; G: 5 − 1 = 4'),
s_('2 g of Mg (24.3 g/mol) in 150 mL of HCl, 0.5 mol/L. Mg + 2H^+ -> Mg^2+ + H2. Which one is limiting?','n(Mg) = 2 ÷ 24.3 = 0.082 mol, R = 0.082 ; n(H^+) = 0.5 × 0.15 = 0.075 mol, R = 0.075 ÷ 2 = 0.0375 ; The smallest is H^+: limiting')],
['# Who finishes first?','To make 1 sandwich we need 2 pieces of bread and 1 cheese. With 10 breads and 8 cheeses, the bread finishes first: 5 sandwiches. Bread is **limiting**. Cheese is **in excess**.','# Find it','For each reactant:','= R=\\f{n_0}{\\text{its number}}','| the smallest R || the **limiting** reactant. At the end: 0 mol','| the biggest R || in **excess**. Some of it stays','| R equal || a **stoichiometric** mixture. The two finish together','! Do not compare n0. Divide by the number first.','# Example','= Mg+2H^+ -> Mg^2++H2','0.082 mol of Mg and 0.075 mol of H^+.','- Mg || R=\\f{0.082}{1}=0.082','- H^+ || R=\\f{0.075}{2}=0.0375','- The smallest || H^+\\ \\text{is limiting}','# At the end','- H^+ || 0\\ \\text{mol}','- H2 formed || \\f{0.075}{2}=0.0375\\ \\text{mol}','- Mg reacted || 0.0375\\ \\text{mol}','- Mg left || 0.082−0.0375=0.0445\\ \\text{mol}'])
les('4-3','''
In the table, what is x? | how far the reaction went, in mol | the concentration ; the mass ; the time | It is 0 at the start, then it grows
What do we write for a reactant with the number 2? | −2x | +2x ; −x ; x² | It goes down 2 by 2
What do we write for a product with the number 3? | +3x | −3x ; +x ; 3 | It goes up 3 by 3
What is x at t = 0? | 0 | 1 ; n0 ; the biggest value | The reaction did not start
''','qTe:8 qTx:6 qTt:3','''
How do we find x at the end? | write that the limiting reactant is 0 | write x = 1 ; add all the n0 ; divide by the volume | n0 − ax = 0
''','qTe:5 qTx:5 qTt:5 qTf:5','''
2Al + 3Cu^2+ -> 2Al^3+ + 3Cu, with 0.045 mol of Al and 0.075 mol of Cu^2+. What is x at the end? | 0.0225 mol | 0.025 mol ; 0.045 mol ; 0.075 mol | Al: 0.045 ÷ 2 = 0.0225 ; Cu^2+: 0.075 ÷ 3 = 0.025 ; The smallest: 0.0225
''','qTf:8 qTt:6 qTx:6','qTx qTx qTt qTt qTf qTf qLx',[
o_('Fill the table.','Write the balanced equation ; Line t = 0: write the n0 ; Line change: −ax for reactants, +bx for products ; Line t: add the two lines ; Find x with what the question gives','Equation, start, change, now, x'),
s_('Cu^2+ + Mg -> Mg^2+ + Cu, with 0.02 mol of Cu^2+ and 0.083 mol of Mg. Find all the n at the end.','Cu^2+: 0.02 − x. Mg: 0.083 − x. Mg^2+: x. Cu: x ; Cu^2+ is limiting: 0.02 − x = 0, so x = 0.02 ; Mg: 0.063 mol. Mg^2+: 0.02 mol. Cu: 0.02 mol'),
s_('2Al + 3Cu^2+ -> 2Al^3+ + 3Cu, with 0.045 mol of Al and 0.075 mol of Cu^2+. At the time t, 0.3 g of Al (27 g/mol) are left. Find n(Cu^2+).','n(Al) = 0.3 ÷ 27 = 0.011 mol ; 0.045 − 2x = 0.011: x = 0.017 mol ; n(Cu^2+) = 0.075 − 3 × 0.017 = 0.024 mol')],
['# One letter for all','x says how far the reaction went. It is 0 at the start and it grows.','[[S %tb: 0]]','| a reactant || n0 − (its number) × x','| a product || n0 + (its number) × x','@ ctab','# Find x','| at the end || the limiting reactant is 0: n0 − ax = 0. Take the **smallest** x','| at the time t || the question gives one n. Write n0 − ax = this n','# Example at the end','2Al + 3Cu^2+ -> 2Al^3+ + 3Cu, with 0.03 mol of Al and 0.02 mol of Cu^2+.','- Al is 0 || 0.03−2x=0\\ ⟹\\ x=0.015','- Cu^2+ is 0 || 0.02−3x=0\\ ⟹\\ x=0.0067','- The smallest || x=0.0067:\\ Cu^2+\\ \\text{is limiting}','- Then || n(Al)=0.03−2×0.0067=0.0167\\ \\text{mol}','! Put the number in front of x: 2x for 2Al, 3x for 3Cu.'])
