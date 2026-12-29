# Chemistry, part 2: Oxidation and reduction, Redox potential, Balancing redox reactions
MT=dict(Mg=(2,24,'magnesium'),Al=(3,27,'aluminum'),Zn=(2,65.4,'zinc'),Fe=(2,56,'iron'),Ni=(2,58.7,'nickel'),Sn=(2,118.7,'tin'),Pb=(2,207,'lead'),Cu=(2,63.5,'copper'),Ag=(1,108,'silver'))
E0=dict(Mg=-2.37,Al=-1.66,Zn=-.76,Fe=-.44,Ni=-.23,Sn=-.14,Pb=-.13,H=0,Cu=.34,Ag=.80)      # weak -> strong oxidizing agent
OR_=list(E0);ML=[m for m in OR_ if m!='H']
I_=lambda m:'H^+' if m=='H' else m+qi(MT[m][0],'+');RD_=lambda m:'H2' if m=='H' else m;CPL=lambda m:f'{I_(m)}/{RD_(m)}'
lcm=lambda a,b:a*b//gcd(a,b)
def net(r,o):                                                              # metal r (or H2) is oxidized, ion of o is reduced
    assert r!='H';a,b=MT[r][0],(2 if o=='H' else MT[o][0]);k=lcm(a,b);x,y=k//a,k//b
    return (eqs([(x,r),(2*y if o=='H' else y,I_(o))],[(x,I_(r)),(y,RD_(o))]),x,(2*y if o=='H' else y),x,y,k)
he=lambda n:sq(n)+'e^-'
oxh=lambda m:ck('H2 -> 2H^+ + 2e^-') if m=='H' else ck(f'{m} -> {I_(m)} + {he(MT[m][0])}');rdh=lambda m:ck(f'2H^+ + 2e^- -> H2') if m=='H' else ck(f'{I_(m)} + {he(MT[m][0])} -> {m}')
def two(ok=True,H=False):
    a,b=rn.sample([m for m in OR_ if H or m!='H'],2);i,j=OR_.index(a),OR_.index(b);r,o=(a,b) if i<j else (b,a);return r,o          # r reacts with the ion of o
AX=lambda *m:'[[S %gam:'+','.join(sorted(m,key=lambda z:-E0[z]))+' 0]]'
CLR=dict(Cu='blue',Fe='pale green',Ni='green');NOC='no color'
AMT=lambda n:cn(n)+' mol'
# --- 5-1 half reactions
@gen
def qOh():
    m=pk(OR_);k=pk([0,1]);assert not(m=='H' and k==0);t=rdh(m) if k else oxh(m);c='a reduction' if k else 'an oxidation';return f'What is this half-reaction? {t}',c,['an oxidation' if k else 'a reduction','a dissolution','a complete redox reaction'],['The electrons are on the left: they are gained' if k else 'The electrons are on the right: they are lost','Gain of e^- = reduction' if k else 'Loss of e^- = oxidation']
@gen
def qOw():
    m=pk(ML);n=MT[m][0];k=pk([0,1]);i=I_(m)
    c=rdh(m) if k else oxh(m);o=[f'{m} -> {i} + {he(n)}',f'{i} + {he(n)} -> {m}',f'{i} -> {m} + {he(n)}',f'{m} + {he(n)} -> {i}'];return f'Write the {"reduction" if k else "oxidation"} half-reaction with {m} and {i}.',c,[z for z in o if z!=c],['Reduction: the ion gains electrons' if k else 'Oxidation: the metal loses electrons',c]
@gen
def qOa():
    r,o=two(H=True);e=net(r,o)[0];k=ri(0,3);A=[('the oxidizing agent',I_(o),'It gains electrons'),('the reducing agent',r,'It loses electrons'),('oxidized',r,'It loses electrons'),('reduced',I_(o),'It gains electrons')][k]
    return f'{e}. Which one is {A[0]}?',A[1],D3(A[1],[r,I_(o),I_(r),RD_(o)]),[A[2],oxh(r) if k in(1,2) else rdh(o)]
@gen
def qOc():
    r,o=two(H=True);e=net(r,o)[0];c=f'{CPL(o)} and {CPL(r)}';return f'{e}. Which two redox couples are in this reaction?',c,[f'{RD_(o)}/{I_(o)} and {r}/{I_(r)}',f'{I_(o)}/{r} and {I_(r)}/{RD_(o)}',f'{CPL(o)} and {r}/{I_(r)}'],['A couple is written Ox/Red: the ion first',f'{I_(o)} becomes {RD_(o)}: {CPL(o)}',f'{r} becomes {I_(r)}: {CPL(r)}']
@gen
def qOe():
    m=pk(ML+['Cr3','Co2','Au3','K1','Na1','Pt2','Hg2','Cd2']);a=re.match(r'([A-Z][a-z]?)(\d?)',m);n=int(a[2] or MT.get(a[1],(0,))[0]);M=a[1];k=pk([1,2,3]);t=f'{sq(k)}{M+qi(n,"+")} + … e^- -> {sq(k)}{M}';return f'How many electrons are missing? {t}',str(k*n),D3(str(k*n),[str(z) for z in(n,k,n+k,k*n+1,k*n+2)]),[f'Left without e^-: {k*n}+. Right: 0',f'We add {k*n} e^-'],['n',k*n,str(k*n),'']
# --- 5-2 net equation
@gen
def qNe():
    r,o=two();e,x,y,x2,y2,k=net(r,o);R=lambda a,b,c,d:f'{sq(a)}{r} + {sq(b)}{I_(o)} -> {sq(c)}{I_(r)} + {sq(d)}{o}';w=[R(1,1,1,1),R(y,x,y,x),R(1,2,1,2),R(2,1,2,1),R(2,3,2,3),R(3,2,3,2),R(1,3,1,3)];ok=[z for z in w if side(z.split(' -> ')[0])!=side(z.split(' -> ')[1])]
    return f'{r} reacts with {I_(o)}. Write the net equation.',e,D3(e,ok),[oxh(r)+(f' (× {x})' if x>1 else ''),rdh(o)+(f' (× {y})' if y>1 else ''),f'Now {k} e^- are lost and {k} e^- are gained. Add']
@gen
def qNk():
    r,o=two();e,x,y,x2,y2,k=net(r,o)
    if rn.random()<.5:
        j=pk([0,1]);h=(rdh(o),oxh(r))[j];v=(y,x)[j];return f'{r} reacts with {I_(o)}. By which number do we multiply the half-reaction {h} before we add?',str(v),D3(str(v),['1','2','3','4','6']),[f'{r} loses {MT[r][0]} e^-. {I_(o)} gains {MT[o][0]} e^-',f'The same number for the two: {k} e^-',f'{k} ÷ {(MT[o][0],MT[r][0])[j]} = {v}'],['n',v,str(v),'']
    assert k>2 or MT[r][0]!=MT[o][0];return f'We add the two half-reactions of {r} and {I_(o)}. How many electrons do we have in each one, after we multiply?',str(k),D3(str(k),[str(z) for z in(MT[r][0],MT[o][0],MT[r][0]+MT[o][0],k+1,k*2,1)]),[f'{r} loses {MT[r][0]} e^-. {I_(o)} gains {MT[o][0]} e^-',f'The same number for the two: {k}'],['n',k,str(k),'']
@gen
def qNq():
    r,o=two(H=True);e,x,y,x2,y2,k=net(r,o);z=pk([1,2,3,4]);assert x<=2;v=y*z;q=x*z;return f'{r} reacts with {I_(o)}. How many {I_(o)} react with {q} {r}?',str(v),D3(str(v),[str(t) for t in(q,v+1,2*v,x*z*x,v-1) if t>0]),[e,f'{x} {r} for {y} {I_(o)}',f'{q} {r} for {v} {I_(o)}'],['n',v,str(v),'']
# --- 5-3 gamma
@gen
def qGy():
    a,b=rn.sample(ML,2);y=E0[b]>E0[a];return f'We put a strip of {a} in a solution of {I_(b)}. Is there a reaction?'+AX(a,b),('yes: '+I_(b)+' is above '+a) if y else ('no: '+I_(b)+' is below '+a),[('no: ' if y else 'yes: ')+I_(b)+(' is above ' if y else ' is below ')+a,'yes, all metals react with all ions','no, a metal never reacts with an ion'],['Gamma rule: the oxidizing agent (left) must be above the reducing agent (right)',f'{I_(b)} is {"above" if y else "below"} {a}: {"reaction" if y else "no reaction"}']
@gen
def qGs():
    m=rn.sample(OR_,4);m.sort(key=lambda z:E0[z]);k=pk([0,1]);c=I_(m[-1]) if k else RD_(m[0]);return f'Which one is the strongest {"oxidizing" if k else "reducing"} agent?'+AX(*m),c,[(I_ if k else RD_)(z) for z in (m[:-1] if k else m[1:])],['Oxidizing agents are on the left. The strongest is at the top' if k else 'Reducing agents are on the right. The strongest is at the bottom',f'So {c}']
@gen
def qGe():
    r,o=two(H=True);e=net(r,o)[0];w=[f'{I_(r)} and {RD_(o)}',f'{I_(r)} and {I_(o)}',f'{r} and {RD_(o)}'];c=f'{I_(o)} and {r}';return f'Between the couples {CPL(o)} and {CPL(r)}, which two react together?'+AX(r,o),c,w,['The strongest oxidizing agent: top left','The strongest reducing agent: bottom right',e]
@gen
def qGo():
    a,b=two();k=pk([0,1])                                                  # a is more reducing
    c=f'{CPL(b)} is above {CPL(a)}';return (f'A strip of {a} reacts with {I_(b)}.' if k else f'A strip of {b} does <b>not</b> react with {I_(a)}.')+' What do we know?',c,[f'{CPL(a)} is above {CPL(b)}',f'{b} is a stronger reducing agent than {a}',f'{I_(a)} is a stronger oxidizing agent than {I_(b)}'],([f'Reaction: {I_(b)} is above {a}'] if k else [f'No reaction: {I_(a)} is below {b}'])+[f'So {c}']
@gen
def qGt():
    b=pk(ML[2:]);y=[m for m in ML if E0[m]<E0[b]];n=[m for m in ML if E0[m]>E0[b]];k=pk([0,1])
    if k:assert len(n)>=3;c=pk(y);w=rn.sample(n,3)
    else:assert len(y)>=3 and n;c=pk(n);w=rn.sample(y,3)
    return f'Which metal {"reacts" if k else "does not react"} with {I_(b)}?'+AX(b,c,*w),c,w,[f'A metal reacts with {I_(b)} if it is below it',f'{c} is {"below" if k else "above"}: {"yes" if k else "no reaction"}']
# --- 5-4 observations
@gen
def qVo():
    r,o=two();x,y=CLR.get(o,NOC),CLR.get(r,NOC);assert x!=y
    if rn.random()<.45:return f'{r} is in a solution of {I_(o)}, and all the {I_(o)} is used. What is the color of the solution at the end?',y,D3(y,[x,'yellow','purple','red','orange']),[net(r,o)[0],f'{I_(o)} is 0 at the end: its color is gone',f'{I_(r)} is in the water: {y}']
    f=lambda a,b:f'from {a} to {b}';c=f(x,y);return f'A strip of {r} is in a solution of {I_(o)}. It reacts. How does the color of the solution change?',c,D3(c,[f(y,x),f(x,'yellow'),f('purple',y),f(x,'red'),'it does not change']),[net(r,o)[0],f'{I_(o)}: {x}. It is used',f'{I_(r)}: {y}. It is formed']
@gen
def qVd():
    r,o=two();return f'A strip of {r} is in a solution of {I_(o)}. What is the deposit on the strip?',f'{o} (solid)',[f'{r} (solid)',f'{I_(r)}',f'{I_(o)}'],[net(r,o)[0],f'{I_(o)} becomes {o}: a solid on the strip']
@gen
def qVn():
    a,b=rn.sample(ML,2);y=E0[b]>E0[a];q=f'We put a strip of {a} in a solution of {I_(b)}. What do we observe?';x,z=CLR.get(b,NOC),CLR.get(a,NOC)
    d=f'a deposit of {b} on the strip';n='nothing: no reaction';return q,d if y else n,[n if y else d,f'a deposit of {a} on the strip','a gas'],['Gamma rule: '+(f'{I_(b)} is above {a}, so they react' if y else f'{I_(b)} is below {a}, so no reaction')]+([net(a,b)[0]] if y else [])
@gen
def qVi():
    a,b=rn.sample(ML,2);t=[m for m in ML if m not in(a,b) and (E0[a]>E0[m])!=(E0[b]>E0[m])];n=[m for m in ML if m not in(a,b,*t)]+[z for z in(a,b) if (E0[a]>E0[z])==(E0[b]>E0[z])];assert t and len(n)>=3;c=pk(t);return f'Two beakers: one has {I_(a)}, the other has {I_(b)}. Which strip tells us which is which?',c,rn.sample(n,3),['We need a metal that reacts with only one of the two ions',f'{c} is between {CPL(a)} and {CPL(b)}',f'So it reacts only with {I_(a if E0[a]>E0[b] else b)}']
# --- 5-5 acid
MA=['Mg','Al','Zn','Fe','Ni','Sn']
@gen
def qHa():
    m=pk(ML);y=E0[m]<0;ac=pk(['HCl','H2SO4']);return f'We put {m} in a dilute acid ({ac}). Is there a reaction?'+AX(m,'H'),'yes: H2 gas is formed' if y else 'no reaction',['no reaction' if y else 'yes: H2 gas is formed',f'yes: {"O2" if y else "Cl2"} gas is formed',f'yes: a deposit of {m} is formed'],[f'H^+ is {"above" if y else "below"} {m}',net(m,'H')[0] if y else 'Cu and Ag do not react with H^+']
@gen
def qHe():
    m=pk(MA);e=net(m,'H')[0];n=MT[m][0];ac=pk(['','HCl','H2SO4'])
    if ac:
        S=salt((m,n),('Cl',1) if ac=='HCl' else ('SO4',2))[0];c={('HCl',2):f'{m} + 2HCl -> {S} + H2',('HCl',3):f'2{m} + 6HCl -> 2{S} + 3H2',('H2SO4',2):f'{m} + H2SO4 -> {S} + H2',('H2SO4',3):f'2{m} + 3H2SO4 -> {S} + 3H2'}[ac,n];ck(c)
        w=[f'{m} + {ac} -> {S} + H2',f'{m} + 2{ac} -> {S} + H2',f'{m} + 3{ac} -> {S} + H2',f'2{m} + {ac} -> 2{S} + H2',f'{m} + {ac} -> {m}H2 + {"Cl" if ac=="HCl" else "SO4"}'];return f'Which equation is right for {m} with the acid {ac}?',c,D3(c,[z for z in w if side(z.split(" -> ")[0])!=side(z.split(" -> ")[1])]),[oxh(m),'2H^+ + 2e^- -> H2',f'{m} gives the salt {S}','Then balance: count each atom on the two sides']
    w=[f'{m} + H^+ -> {I_(m)} + H2',f'{m} + 2H^+ -> {I_(m)} + H2' if n==3 else f'{m} + H2 -> {I_(m)} + 2H^+',f'{I_(m)} + H2 -> {m} + 2H^+',f'{m} + {n}H^+ -> {I_(m)} + {n}H2',f'2{m} + H^+ -> 2{I_(m)} + H2'];return f'Which equation is right for {m} in an acid?',e,D3(e,w),[oxh(m),'2H^+ + 2e^- -> H2','The same number of electrons, then add']
@gen
def qHv():
    m=pk(MA);e,x,y,x2,h,k=net(m,'H');n=pk([.01,.02,.05,.1,.2,.25]);M=MT[m][1];vm=pk([24,22.4]);v=n*h/x*vm;return QC(f'{cn(n*M,4)} g of {m} (M = {cn(M,4)} g/mol) react completely with an acid. Find the volume of H2 (Vm = {vm} L/mol).',v,'L',[n*vm if h!=x else n*2*vm,n*M/vm,n*M*vm],[e,f'n({m}) = {cn(n*M,4)} ÷ {cn(M,4)} = {cn(n)} mol',f'n(H2) = {f"{h} × {cn(n)} ÷ {x} = " if h!=x else ""}{cn(n*h/x)} mol',f'V = {cn(n*h/x)} × {vm} = {cn(v)} L'])
@gen
def qHn():
    m=pk(MA);e,x,y,x2,h,k=net(m,'H');n=pk([.01,.02,.03,.05,.1,.2]);C=pk([.5,1,2]);v=n*y/x/C*1000;return QC(f'Which volume of HCl ({cn(C)} mol/L) reacts with {cn(n)} mol of {m}?',v,'mL',[v/1000,n/C*1000 if y!=x else 0,n*C*1000],[e,f'n(H^+) = {y} × {cn(n)}'+(f' ÷ {x}' if x>1 else '')+f' = {cn(n*y/x)} mol',f'V = n ÷ C = {cn(n*y/x)} ÷ {cn(C)} = {cn(v/1000)} L = {cn(v)} mL'])
@gen
def qHm():
    m=pk(MA);e,x,y,x2,h,k=net(m,'H');n=pk([.01,.02,.05,.1,.2]);M=MT[m][1];vm=24;return QC(f'{m} in an acid gives {cn(n*vm)} L of H2 (Vm = 24 L/mol). Find the mass of {m} that reacted (M = {cn(M,4)} g/mol).',n*x/h*M,'g',[n*M if x!=h else n*2*M,n*vm*M,M/n],[e,f'n(H2) = {cn(n*vm)} ÷ 24 = {cn(n)} mol',f'n({m}) = {cn(n*x/h)} mol',f'm = {cn(n*x/h)} × {cn(M,4)} = {cn(n*x/h*M)} g'])
# --- 5-6 composition
AN2=lambda o:'NO3^-' if o in('Ag','Pb') else 'SO4^2-'
SL2=lambda o:{'Ag':'AgNO3','Pb':'Pb(NO3)2'}.get(o,o+'SO4')
def cmp_():
    r=pk(['Mg','Zn','Fe','Al']);o=pk(['Cu','Ag','Ni','Sn','Pb']);assert E0[o]>E0[r];return (r,o)+net(r,o)
@gen
def qSf():
    r,o,e,x,y,a,b,k=cmp_();v=pk([50,100,200,250,500]);C=pk([.05,.1,.2,.3,.5]);n=C*v/1000;c=C*x/y;return QC(f'We put an excess of {r} in {v} mL of {SL2(o)} with C = {cn(C)} mol/L. Find [{I_(r)}] at the end.',c,'mol/L',[C if x!=y else 2*C,n,C*y/x if x!=y else C/2],[e,f'{I_(o)} is limiting: n = {cn(C)} × {cn(v/1000)} = {cn(n)} mol',f'n({I_(r)}) = '+(f'{x} × ' if x>1 else '')+cn(n)+(f' ÷ {y}' if y>1 else '')+(f' = {cn(n*x/y)}' if (x,y)!=(1,1) else '')+' mol',f'[{I_(r)}] = {cn(n*x/y)} ÷ {cn(v/1000)} = {cn(c)} mol/L'])
@gen
def qSr():
    r,o,e,x,y,a,b,k=cmp_();v=pk([100,200,250,500]);C=pk([.1,.2,.3,.5]);n=C*v/1000;f=pk([.2,.4,.5,.6,.8]);d=n*f;M=MT[o][1];return QC(f'{r} is in {v} mL of {I_(o)}, C = {cn(C)} mol/L. At the time t, the deposit of {o} is {cn(d*M,4)} g (M = {cn(M,4)} g/mol). Find [{I_(o)}] at t.',(n-d)/(v/1000),'mol/L',[d/(v/1000) if f!=.5 else C,n-d,C],[f'n0({I_(o)}) = {cn(C)} × {cn(v/1000)} = {cn(n)} mol',f'n({o}) = {cn(d*M,4)} ÷ {cn(M,4)} = {cn(d)} mol, so {cn(d)} mol of {I_(o)} reacted',f'Left: {cn(n)} − {cn(d)} = {cn(n-d)} mol',f'÷ {cn(v/1000)} L = {cn((n-d)/(v/1000))} mol/L'])
@gen
def qSs():
    r,o,e,x,y,a,b,k=cmp_();C=pk([.05,.1,.15,.2,.3,.4,.5]);A,z=(('NO3^-',MT[o][0]) if AN2(o)[0]=='N' else ('SO4^2-',1));return QC(f'{r} reacts in a solution of {SL2(o)} with C = {cn(C)} mol/L. The volume does not change. Find [{A}] at the end.',C*z,'mol/L',[0,C*2 if z==1 else C,C/2,C*3],[f'{A} is a spectator ion: it does not react',f'1 {SL2(o)} gives {z} {A}',f'[{A}] = {cn(C*z)} mol/L, the same at the start and at the end'])
@gen
def qSm():
    r,o,e,x,y,a,b,k=cmp_();v=pk([50,100,200,250,500]);C=pk([.05,.1,.2,.4,.5]);n=C*v/1000;M=MT[o][1];return QC(f'An excess of {r} is in {v} mL of {SL2(o)}, C = {cn(C)} mol/L. Find the mass of the deposit at the end (M({o}) = {cn(M,4)} g/mol).',n*M,'g',[C*M,n*MT[r][1],n*M*1000],[f'All the {I_(o)} reacts: n = {cn(C)} × {cn(v/1000)} = {cn(n)} mol',f'1 {I_(o)} gives 1 {o}: {cn(n)} mol',f'm = {cn(n)} × {cn(M,4)} = {cn(n*M)} g'])
@gen
def qSq():
    r,o=rn.sample(['Cu','Zn','Fe','Mg','Ni'],2);A,z=pk([('SO4^2-',2),('Cl^-',1),('NO3^-',1)]);p,q=pk([.02,.04,.05,.06,.1]),pk([.01,.03,.04,.08,.15]);t=(2*p+2*q)/z;return QC(f'A solution contains {I_(r)}, {I_(o)} and {A}. [{I_(r)}] = {cn(p)} mol/L and [{A}] = {cn(t)} mol/L. Find [{I_(o)}].',q,'mol/L',[t-p,t,2*q,(t*z-p)/2],['The + and the − are equal: sum of [cation] × charge = sum of [anion] × charge',f'2 × {cn(p)} + 2 × [{I_(o)}] = {z} × {cn(t)}',f'[{I_(o)}] = {cn(q)} mol/L'])
# --- 5-7 alloys
ALY=[('Cu','Sn','bronze'),('Cu','Zn','brass'),('Cu','Fe','a mix of Cu and Fe'),('Ag','Zn','a mix of Ag and Zn'),('Cu','Mg','a mix of Cu and Mg'),('Ag','Fe','a mix of Ag and Fe')]
@gen
def qAp():
    a,b,nm=pk(ALY);p=pk([10,20,23,25,30,40,50,60]);m=pk([2,5,5.5,8,10,15,20,40]);return QC(f'We have {cn(m)} g of {nm}, with {p}% of {b}. Find the mass of {a}.' if rn.random()<.4 else f'We have {cn(m)} g of {nm}, with {p}% of {b}. Find the mass of {b}.',0,'g',[1],['']) if 0 else (lambda k:QC(f'We have {cn(m)} g of {nm}, with {p}% of {b}. Find the mass of {(b,a)[k]}.',(m*p/100,m-m*p/100)[k],'g',[(m-m*p/100,m*p/100)[k] if p!=50 else m,m*p,m/p],[f'{b}: {p} × {cn(m)} ÷ 100 = {cn(m*p/100)} g']+([f'{a}: {cn(m)} − {cn(m*p/100)} = {cn(m-m*p/100)} g'] if k else [])))(pk([0,1]))
@gen
def qAh():
    a,b,nm=pk(ALY);M=MT[b][1];n=pk([.01,.02,.05,.1,.2]);p=pk([.2,.25,.4,.5,.8]);m=n*M/p;vm=pk([24,22.4]);return QC(f'{cn(m,4)} g of {nm} are in an excess of acid. We have {cn(n*vm)} L of H2 (Vm = {vm} L/mol). Find the mass of {b} (M = {cn(M,4)} g/mol).',n*M,'g',[m-n*M if p!=.5 else m,n*MT[a][1],n*vm*M],[f'{a} does not react with H^+. Only {b} reacts',f'n(H2) = {cn(n*vm)} ÷ {vm} = {cn(n)} mol = n({b})',f'm = {cn(n)} × {cn(M,4)} = {cn(n*M)} g'])
@gen
def qAc():
    a,b,nm=pk(ALY);M=MT[b][1];n=pk([.01,.02,.05,.1,.2]);p=pk([20,25,40,50,80]);m=n*M/p*100;return QC(f'{cn(m,4)} g of {nm} react with an excess of acid and give {cn(n*24)} L of H2 (Vm = 24 L/mol, M({b}) = {cn(M,4)} g/mol). Find the percentage of {b}.',p,'%',[100-p if p!=50 else 25,n*M,n*24/m*100],[f'Only {b} reacts: n = {cn(n*24)} ÷ 24 = {cn(n)} mol',f'm({b}) = {cn(n)} × {cn(M,4)} = {cn(n*M,4)} g',f'{cn(n*M,4)} ÷ {cn(m,4)} × 100 = {p}%'])
@gen
def qAv():
    a,b,nm=pk(ALY);M=MT[b][1];n=pk([.01,.02,.05,.1]);p=pk([20,25,40,50]);m=n*M/p*100;return QC(f'{cn(m,4)} g of {nm} have {p}% of {b} (M = {cn(M,4)} g/mol). Find the volume of H2 with an excess of acid (Vm = 24 L/mol).',n*24,'L',[m/M*24,n*M,24*n*M/100],[f'm({b}) = {p} × {cn(m,4)} ÷ 100 = {cn(n*M,4)} g',f'n({b}) = {cn(n*M,4)} ÷ {cn(M,4)} = {cn(n)} mol = n(H2)',f'V = {cn(n)} × 24 = {cn(n*24)} L'])
CUN.append({'k':5,'n':'Oxidation and reduction','l':['Oxidation, reduction, couples','The net equation','The gamma rule','What do we observe?','Metals and acids','What is in the solution?','Alloys and full problems']})
les('5-1','''
What is an oxidation? | a loss of electrons | a gain of electrons ; a loss of protons ; a change of color | Metal -> ion + e^-
What is a reduction? | a gain of electrons | a loss of electrons ; a loss of mass ; a dissolution | Ion + e^- -> metal
What does the reducing agent do? | it gives electrons | it takes electrons ; it dissolves ; it does nothing | It is oxidized, and it reduces the other one
What does the oxidizing agent do? | it takes electrons | it gives electrons ; it becomes a cation ; it does nothing | It is reduced, and it oxidizes the other one
How do we write a redox couple? | Ox/Red, like Cu^2+/Cu | Red/Ox, like Cu/Cu^2+ ; Cu^2+/Zn ; Cu/Zn | The oxidized form is first
''','qOh:6 qOw:5 qOe:5','''
In a redox reaction, what is true about the electrons? | lost = gained | more are lost ; more are gained ; there are no electrons | No free electron stays in the water
What happens to the oxidizing agent in the reaction? | it is reduced | it is oxidized ; it does not change ; it becomes a metal and an ion | It gains electrons
''','qOa:8 qOc:5 qOw:5','''
Cu + 2Ag^+ -> Cu^2+ + 2Ag. Which sentence is right? | Cu reduces Ag^+ | Cu oxidizes Ag^+ ; Ag^+ reduces Cu ; Cu is reduced | Cu gives 2 e^-: it is the reducing agent ; It reduces Ag^+
How many redox couples are in a redox reaction? | 2 | 1 ; 3 ; 4 | One is oxidized, one is reduced
''','qOa:8 qOc:6 qOe:5','qOe qOe qOe qNk qNk',[
g_('Match.','loses electrons ; gains electrons ; the ion in Cu^2+/Cu ; the metal in Cu^2+/Cu','oxidation ; reduction ; Ox ; Red','OIL RIG: Oxidation Is Loss, Reduction Is Gain'),
c_('Cu + 2Ag^+ -> Cu^2+ + 2Ag. Tap ALL that is true.','Cu is the reducing agent ; Cu is oxidized ; Ag^+ is reduced ; Ag^+ is the oxidizing agent','Cu is reduced ; Ag is the oxidizing agent','The agent does the opposite: the reducing agent is oxidized'),
s_('A copper wire is in a silver nitrate solution. Write the two half-reactions and say what each one is.','Cu -> Cu^2+ + 2e^-: oxidation ; Ag^+ + e^- -> Ag: reduction'),
s_('Zn is in a CuSO4 solution. Why is Cu^2+ the oxidizing agent? Give 3 reasons.','It gains electrons (Cu^2+ + 2e^- -> Cu) ; It is reduced ; It oxidizes Zn to Zn^2+')],
['# Electrons move','A metal can **give** electrons to an ion. This is a redox reaction.','@ crdx','| oxidation || a **loss** of electrons: Cu -> Cu^2+ + 2e^-','| reduction || a **gain** of electrons: Ag^+ + e^- -> Ag','! OIL RIG: **O**xidation **I**s **L**oss, **R**eduction **I**s **G**ain.','# The agents','| reducing agent || **gives** electrons. It is oxidized. Here: Cu','| oxidizing agent || **takes** electrons. It is reduced. Here: Ag^+','! The agent does the opposite of its name: the reducing agent is **oxidized**.','# The couple Ox/Red','We write the ion first, then the metal.','= Cu^2+/Cu\\qquad Ag^+/Ag\\qquad Zn^2+/Zn','- For each couple || Ox+n\\,e^- ⇌ \\mathrm{Red}','A redox reaction always has **two** couples.','# How to know','| e^- on the right || oxidation','| e^- on the left || reduction'])
les('5-2','''
What do we do before we add the two half-reactions? | make the electrons equal | make the masses equal ; make the volumes equal ; nothing | Lost = gained
Do we write e^- in the net equation? | no, they cancel | yes, on the left ; yes, on the right ; yes, on the two sides | The same number on each side
Ag^+ takes 1 e^- and Cu gives 2 e^-. How many Ag^+ do we need for 1 Cu? | 2 | 1 ; 3 ; 4 | 2 e^- for 2 Ag^+
''','qNe:7 qNk:6 qNq:5','''
In CuSO4 + Zn, what does SO4^2- do? | nothing: it is a spectator ion | it is reduced ; it is oxidized ; it becomes a gas | It is not in the net equation
''','qNe:8 qNk:5 qNq:7','''
Au^3+ and Cu react. Which net equation is right? | 3Cu + 2Au^3+ -> 3Cu^2+ + 2Au | Cu + Au^3+ -> Cu^2+ + Au ; 2Cu + 3Au^3+ -> 2Cu^2+ + 3Au ; 3Cu + Au^3+ -> 3Cu^2+ + Au | Cu gives 2, Au^3+ takes 3: 6 electrons
Cr^3+ reacts with K. Which net equation is right? | Cr^3+ + 3K -> Cr + 3K^+ | Cr^3+ + K -> Cr + K^+ ; 3Cr^3+ + K -> 3Cr + K^+ ; Cr^3+ + 2K -> Cr + 2K^+ | K gives 1, Cr^3+ takes 3
''','qNe:9 qNq:9','qNk qNk qNq qNq qNq',[
o_('Write the net equation of Al and Ag^+.','Al -> Al^3+ + 3e^- ; Ag^+ + e^- -> Ag ; Multiply the second one by 3 ; Add, and cancel the 3e^- ; Al + 3Ag^+ -> Al^3+ + 3Ag','Two halves, multiply, add'),
g_('Match the metal and the ion with the net equation.','Zn and Cu^2+ ; Zn and Ag^+ ; Al and Cu^2+ ; Al and Ag^+','Zn + Cu^2+ -> … ; Zn + 2Ag^+ -> … ; 2Al + 3Cu^2+ -> … ; Al + 3Ag^+ -> …','Lost = gained'),
s_('Write the net equation of Al with Cu^2+.','Al -> Al^3+ + 3e^- (× 2) ; Cu^2+ + 2e^- -> Cu (× 3) ; 2Al + 3Cu^2+ -> 2Al^3+ + 3Cu ; Charge: 6+ and 6+'),
s_('Co^2+ reacts with Cr. The ion of Cr is Cr^3+. Write the net equation.','Cr -> Cr^3+ + 3e^- (× 2) ; Co^2+ + 2e^- -> Co (× 3) ; 3Co^2+ + 2Cr -> 3Co + 2Cr^3+')],
['# Three steps','Cu in a solution of Ag^+.','- 1. The two half-reactions || Cu -> Cu^2++2e^-\\\\ Ag^++e^- -> Ag','- 2. The same number of electrons: × 2 || 2Ag^++2e^- -> 2Ag','- 3. Add. The electrons cancel || Cu+2Ag^+ -> Cu^2++2Ag','This is the **net equation** (or overall equation).','# When we have 2 and 3','Al gives 3. Cu^2+ takes 2. The smallest common number is 6.','- × 2 || 2Al -> 2Al^3++6e^-','- × 3 || 3Cu^2++6e^- -> 3Cu','- Add || 2Al+3Cu^2+ -> 2Al^3++3Cu','# Always check','| atoms || the same on the two sides','| charge || the same on the two sides: 6+ and 6+','! No e^- in the net equation.','# The spectator ion','In CuSO4 the ion SO4^2- does not react. We do not write it.'])
les('5-3','''
On the axis, where is the strongest oxidizing agent? | at the top left | at the bottom left ; at the top right ; at the bottom right | Oxidizing power goes up
On the axis, where is the strongest reducing agent? | at the bottom right | at the top right ; at the top left ; at the bottom left | Reducing power goes down
What does the gamma rule say? | the oxidizing agent above reacts with the reducing agent below | the two strongest metals react ; the metal above reacts with the ion below ; everything reacts | We draw a γ from top left to bottom right
''','qGy:7 qGs:7 qGe:4','''
There is no reaction between Cu and Zn^2+. Why? | Zn^2+ is below Cu | Zn^2+ is above Cu ; Cu is not a metal ; Zn^2+ has no color | Anti-gamma
''','qGy:6 qGt:6 qGo:7','''
A strip of Pt is in a Cu^2+ solution. Nothing happens. What do we know? | Pt is a weaker reducing agent than Cu | Pt is a stronger reducing agent than Cu ; Pt^2+ is below Cu^2+ ; Pt reacts with Zn^2+ | No reaction: Pt^2+/Pt is above Cu^2+/Cu
Cr reacts with Co^2+, and K reacts with Cr^3+. Which order is right, from top to bottom? | Co, Cr, K | K, Cr, Co ; Cr, K, Co ; Co, K, Cr | Co^2+ is above Cr ; Cr^3+ is above K
''','qGo:7 qGt:6 qGe:6','qNq qNq qNk qOe',[
o_('Order these couples from the top (strongest oxidizing agent) to the bottom.','Ag^+/Ag ; Cu^2+/Cu ; Pb^2+/Pb ; Fe^2+/Fe ; Zn^2+/Zn','Ag, Cu, Pb, Fe, Zn'),
c_('Tap ALL the metals that react with Cu^2+.','Zn ; Fe ; Al ; Mg','Ag ; Cu','They must be below Cu'),
o_('Ni reacts with Sn^2+. Sn reacts with Pb^2+. Fe reacts with Ni^2+. Order from top to bottom.','Pb^2+/Pb ; Sn^2+/Sn ; Ni^2+/Ni ; Fe^2+/Fe','The ion that reacts is above the metal'),
c_('Tap ALL the pairs that react.','Fe and Ag^+ ; Zn and Fe^2+ ; Cu and Ag^+','Cu and Fe^2+ ; Ag and Zn^2+ ; Fe and Zn^2+','Ion above, metal below'),
s_('Fe reacts with Ni^2+. Pb does not react with Ni^2+. Order the three couples.','Fe and Ni^2+ react: Ni^2+ is above Fe ; Pb and Ni^2+ do not react: Ni^2+ is below Pb ; From the top: Pb^2+/Pb, Ni^2+/Ni, Fe^2+/Fe'),
s_('Write the sentence of the gamma rule for your exam.','A redox reaction takes place between the strongest oxidizing agent available (above) and the strongest reducing agent available (below)')],
['# The classification','[[S %gam:Ag,Cu,H,Pb,Fe,Zn,Al 0]]','| left side || oxidizing agents (the ions). Stronger when we go **up**','| right side || reducing agents (the metals). Stronger when we go **down**','# The gamma rule (γ)','The oxidizing agent **above** reacts with the reducing agent **below**.','[[S %gy:Cu,Zn 0]]','- Cu^2+ is above Zn: they react || Cu^2++Zn -> Zn^2++Cu','! Zn^2+ and Cu: Zn^2+ is **below**. This is anti-gamma: no reaction.','Try it. Choose the metal and the ion:','@ cgam','# From the lab to the order','| metal A reacts with the ion of B || B is **above** A','| no reaction || B is **below** A','# The sentence for the exam','"A redox reaction takes place between the **strongest oxidizing agent** available (above) and the **strongest reducing agent** available (below)."'])
les('5-4','''
A copper wire is in AgNO3. The solution becomes blue. Why? | Cu^2+ ions are formed | Ag^+ ions are formed ; Cu disappears in the air ; NO3^- is blue | Cu -> Cu^2+ + 2e^-
Zn is in CuSO4. The blue color goes away. Why? | there is less Cu^2+ | there is less Zn^2+ ; there is more SO4^2- ; the water goes away | Cu^2+ becomes Cu
What is a deposit? | a solid on the strip | a gas ; a color in the water ; an ion | The ion becomes a metal
''','qVd:7 qVo:5 qVn:6','''
Interpretation: "a deposit is formed on the zinc strip" in CuSO4. What do we say? | Cu solid is formed | Zn solid is formed ; Cu^2+ is formed ; SO4^2- is formed | Cu^2+ + 2e^- -> Cu
''','qVo:8 qVn:6 qVd:5','''
We use a Cu strip to know which beaker has Pb^2+ and which has Zn^2+. Does it work? | no, Cu reacts with none of them | yes, Cu reacts with Pb^2+ ; yes, Cu reacts with Zn^2+ ; yes, Cu reacts with the two | The two ions are below Cu
Fe is in AlCl3. What do we observe? | nothing | a deposit of Al ; a pale green color ; a gas | Al^3+ is below Fe
''','qVi:9 qVo:5 qVn:4','qNq qNq qNk',[
g_('Match the experiment and the change of color.','Cu in Ag^+ ; Zn in Cu^2+ ; Fe in Cu^2+ ; Fe in Ag^+','no color → blue ; blue → no color ; blue → pale green ; no color → pale green','Which ion goes, which ion comes?'),
c_('Fe is in a CuSO4 solution. Tap ALL that we observe.','the blue color goes away ; a pale green color appears ; a red-brown deposit on Fe','a gas ; a deposit of Fe ; the solution becomes yellow','Fe + Cu^2+ -> Fe^2+ + Cu'),
c_('A strip of Zn. Tap ALL the solutions that react with it.','AgNO3 ; CuSO4 ; FeSO4','ZnSO4 ; MgSO4 ; AlCl3','The ion must be above Zn'),
s_('Zn is in CuSO4. Write 2 observations, 2 interpretations, and the net equation.','Observation: the blue color fades. A deposit is formed on Zn ; Interpretation: [Cu^2+] goes down. Cu solid is formed ; Zn + Cu^2+ -> Zn^2+ + Cu'),
s_('Two beakers without labels: Pb(NO3)2 and Zn(NO3)2. How do we find them with an iron strip?','Fe reacts with Pb^2+ (above Fe), not with Zn^2+ (below Fe) ; Beaker with a deposit and a pale green color: Pb(NO3)2 ; Beaker with no change: Zn(NO3)2')],
['# Two things to look at','| the **color** of the solution || the ions','| the **strip** || a deposit = a new solid metal','# The colors','| Cu^2+ || blue','| Fe^2+ || pale green','| Ni^2+ || green','| Ag^+, Zn^2+, Al^3+, Mg^2+, Pb^2+ || no color','# Observation and interpretation','These are two different words in the exam.','| observation || what we **see**: "the blue color fades"','| interpretation || **why**: "[Cu^2+] goes down"','# Zn in CuSO4','= Zn+Cu^2+ -> Zn^2++Cu','| we see || the blue color fades, little by little','| why || Cu^2+ is used','| we see || a red-brown deposit on the strip','| why || Cu solid is formed','# Fe in AgNO3','= Fe+2Ag^+ -> Fe^2++2Ag','| we see || no color → pale green, and a deposit on Fe','| why || Fe^2+ is formed. Ag solid is formed','! No reaction (anti-gamma)? Then write: "nothing is observed".','# Which solution is in the beaker?','Use a metal that reacts with **only one** of the two ions. It is **between** the two couples on the axis.'])
les('5-5','''
Which gas is formed when a metal reacts with an acid? | H2 | O2 ; Cl2 ; CO2 | 2H^+ + 2e^- -> H2
In HCl, which ion takes the electrons? | H^+ | Cl^- ; H2 ; HO^- | H^+ is the oxidizing agent
H^+ becomes H2. Which redox couple is it? | H^+/H2 | H2/H^+ ; Cl2/Cl^- ; H^+/Cl^- | Ox/Red
Which metals react with H^+? | the metals below H2 on the axis | the metals above H2 on the axis ; all the metals ; only gold | Gamma rule
''','qHa:8 qHe:5 qHv:4','''
Copper in dilute HCl: what do we observe? | nothing | H2 gas ; a blue color ; a deposit of Cu | Cu is above H^+: anti-gamma
''','qHv:7 qHn:7 qHe:4 qHa:2','''
2 g of Mg (24.3 g/mol) are in 150 mL of HCl, 0.5 mol/L. What is n(H2) at the end? | 0.0375 mol | 0.082 mol ; 0.075 mol ; 0.15 mol | n(H^+) = 0.075 mol, and H^+ is limiting ; n(H2) = 0.075 ÷ 2
''','qHm:7 qHv:6 qHn:7','qHv qHv qHv qHn qHn qHm qHm',[
c_('Tap ALL the metals that react with HCl.','Zn ; Fe ; Mg ; Sn','Cu ; Ag','They are below H^+/H2'),
o_('Find the volume of H2.','Write the net equation: M + 2H^+ -> M^2+ + H2 ; Find n0 of the metal and n0 of H^+ ; Find the limiting reactant ; Find n(H2) with the ratio ; V = n × Vm','Equation, n0, limiting, ratio, volume'),
s_('Sn is in 100 mL of HCl, 1 mol/L. All the acid reacts. Find the mass of Sn (118.7 g/mol) and V(H2) (Vm = 24).','Sn + 2H^+ -> Sn^2+ + H2 ; n(H^+) = 1 × 0.1 = 0.1 mol ; n(Sn) = 0.05 mol: m = 0.05 × 118.7 = 5.935 g ; n(H2) = 0.05 mol: V = 0.05 × 24 = 1.2 L'),
s_('Mg: 2 g (24.3 g/mol). HCl: 150 mL, 0.5 mol/L. Find V(H2) at the end (Vm = 24).','n(Mg) = 0.082, R = 0.082. n(H^+) = 0.075, R = 0.0375: H^+ is limiting ; n(H2) = 0.0375 mol ; V = 0.0375 × 24 = 0.9 L')],
['# The couple H^+/H2','An acid gives H^+. H^+ can take electrons.','= 2H^++2e^- -> H2','H2 is a gas: we see bubbles.','[[S %gam:Ag,Cu,H,Sn,Fe,Zn 0]]','| below H2: Fe, Zn, Mg, Al, Sn || they react with H^+','| above H2: Cu, Ag || no reaction','# The equations','- Zinc || Zn+2H^+ -> Zn^2++H2','- Iron || Fe+2H^+ -> Fe^2++H2','- Aluminum || 2Al+6H^+ -> 2Al^3++3H2','! With HCl or H2SO4, the equation is the same: only H^+ reacts.','# Example','Mg: 2 g, M = 24.3. HCl: 150 mL, 0.5 mol/L. Vm = 24 L/mol.','- Mg || n=\\f{2}{24.3}=0.082,\\quad R=0.082','- H^+ || n=0.5×0.15=0.075,\\quad R=\\f{0.075}{2}=0.0375','- H^+ is limiting || n(H2)=\\f{0.075}{2}=0.0375\\ \\text{mol}','- The volume || V=0.0375×24=0.9\\ \\text{L}','! H2SO4 gives **2** H^+: n(H^+) = 2 × n(H2SO4).'])
les('5-6','''
"The composition of the solution": what do we find? | the concentration of each ion | the mass of the strip ; the color ; the volume of the gas | In mol/L, for each ion in the water
Which ion does not react? | the spectator ion, like SO4^2- | the oxidizing agent ; the ion that is formed ; H^+ | Its concentration stays the same
Is the metal strip in the composition of the solution? | no, it is a solid | yes, always ; yes, if it is Cu ; yes, at the end | Only the ions in the water
''','qSs:5 qSf:6 qSm:7','''
CuSO4 with an excess of Zn. Which ions are in the final solution? | Zn^2+ and SO4^2- | Cu^2+ and SO4^2- ; Zn^2+ and Cu^2+ ; only Zn^2+ | Cu^2+ is finished ; Zn^2+ is formed. SO4^2- is a spectator
''','qSf:6 qSr:6 qSm:4 qSq:4','''
0.1 g of Zn (65.4 g/mol) is in 20 mL of CuSO4, 0.1 mol/L. Which ions are in the final solution? | Cu^2+, Zn^2+ and SO4^2- | Zn^2+ and SO4^2- ; Cu^2+ and SO4^2- ; only SO4^2- | n(Zn) = 1.53 × 10^-3 and n(Cu^2+) = 2 × 10^-3 ; Zn is limiting: some Cu^2+ is left
''','qSr:8 qSq:6 qSf:6','qSf qSf qSr qSr qSs qSm qSq',[
o_('Find the composition of the final solution.','Write the net equation ; Find n0 of the metal and of the ion ; Find the limiting reactant ; Find n of each ion at the end ; Divide each n by V (in L) ; Check: total + = total −','Equation, n0, limiting, n, C, check'),
s_('Fe is in 250 mL of CuSO4, 0.1 mol/L. At the time t, 0.635 g of Cu (63.5 g/mol) is formed. Find the 3 concentrations.','n(Cu) = 0.01 mol, so n(Fe^2+) = 0.01: [Fe^2+] = 0.01 ÷ 0.25 = 0.04 mol/L ; n0(Cu^2+) = 0.025. Left: 0.025 − 0.01 = 0.015: [Cu^2+] = 0.06 mol/L ; [SO4^2-] = 0.1 mol/L ; Check: 2 × 0.04 + 2 × 0.06 = 0.2 and 2 × 0.1 = 0.2'),
s_('0.1 g of Zn (65.4 g/mol) is in 20 mL of CuSO4, 0.1 mol/L. Find the final composition.','n0(Zn) = 1.53 × 10^-3. n0(Cu^2+) = 2 × 10^-3: Zn is limiting ; [Zn^2+] = 1.53 × 10^-3 ÷ 0.02 = 0.0765 mol/L ; [Cu^2+] = 0.47 × 10^-3 ÷ 0.02 = 0.0235 mol/L ; [SO4^2-] = 0.1 mol/L'),
s_('Fe: 2.5 g (56 g/mol). CuCl2: 100 mL, 0.75 mol/L. Find the final composition and the mass of Cu.','n0(Fe) = 0.045. n0(Cu^2+) = 0.075: Fe is limiting ; [Fe^2+] = 0.45 mol/L ; [Cu^2+] = (0.075 − 0.045) ÷ 0.1 = 0.3 mol/L ; [Cl^-] = 2 × 0.75 = 1.5 mol/L ; m(Cu) = 0.045 × 63.5 = 2.9 g')],
['# Which ions are in the water?','| the ion that is **formed** || like Fe^2+','| the ion that is **left** || like Cu^2+, if it is not finished','| the **spectator** ion || like SO4^2-. It does not change','! The metals (Fe, Cu) are solids. They are not in the solution.','# Example at a time t','Fe in 250 mL of CuSO4, C = 0.1 mol/L. At t, 0.635 g of Cu is formed.','= Fe+Cu^2+ -> Fe^2++Cu','- Start || n_0(Cu^2+)=0.1×0.25=0.025\\ \\text{mol}','- Cu formed || n(Cu)=\\f{0.635}{63.5}=0.01\\ \\text{mol}','- So Fe^2+ formed || n(Fe^2+)=0.01\\ \\text{mol}','- And Cu^2+ left || n(Cu^2+)=0.025−0.01=0.015\\ \\text{mol}','Divide by V = 0.25 L:','- Iron ion || [Fe^2+]=\\f{0.01}{0.25}=0.04\\ \\text{mol/L}','- Copper ion || [Cu^2+]=\\f{0.015}{0.25}=0.06\\ \\text{mol/L}','- Sulfate, a spectator || [SO4^2-]=0.1\\ \\text{mol/L}','# Check with the charge','The + and the − are equal:','= Σ[\\text{cation}]×\\text{charge}=Σ[\\text{anion}]×\\text{charge}','- Here || 0.04×2+0.06×2=0.2\\quad\\text{and}\\quad 0.1×2=0.2','# At the end','First find the **limiting** reactant.','| the metal is in excess || no ion of the start is left','| the metal is limiting || some of the ion is left: n0 − nr'])
les('5-7','''
What is an alloy? | a mix of metals | a pure metal ; an ion in water ; a gas | Bronze = Cu + Sn
Bronze (Cu and Sn) is in HCl. Which metal reacts? | Sn only | Cu only ; the two ; none | Sn is below H^+. Cu is above
An alloy has 23% of Sn. What does it mean? | 23 g of Sn in 100 g of alloy | 23 mol of Sn ; 23 g of Sn in 100 g of Cu ; 23 g of alloy | % by mass
''','qAp:10 qAh:7','''
A mix of Cu and Fe is in an excess of acid. What is the solid at the end? | Cu | Fe ; the two ; nothing | Fe is finished. Cu does not react
''','qAh:7 qAv:6 qAc:6','''
15 g of Cu and Fe in acid give 4.48 L of H2 (Vm = 22.4, M(Fe) = 56). What is m(Cu)? | 3.8 g | 11.2 g ; 12.7 g ; 7.5 g | n(H2) = 0.2 mol = n(Fe) ; m(Fe) = 11.2 g ; 15 − 11.2 = 3.8 g
''','qAc:8 qAv:6 qAh:5','qAp qAp qAh qAh qAc qAv qAv',[
o_('Find the % of zinc in brass (Cu and Zn) with an acid.','Only Zn reacts: Zn + 2H^+ -> Zn^2+ + H2 ; n(H2) = V ÷ Vm ; n(Zn) = n(H2) ; m(Zn) = n × M ; % = m(Zn) ÷ m(brass) × 100','Which metal, n(H2), n, m, %'),
s_('Bronze: 5.5 g, 23% of Sn (118.7 g/mol), in 200 mL of acid (excess). Find V(H2) (Vm = 24) and [Sn^2+].','m(Sn) = 23 × 5.5 ÷ 100 = 1.27 g ; n(Sn) = 1.27 ÷ 118.7 = 0.0107 mol = n(H2) ; V = 0.0107 × 24 = 0.26 L ; [Sn^2+] = 0.0107 ÷ 0.2 = 0.053 mol/L'),
s_('Al: 1.2 g (27 g/mol). CuSO4: 100 mL, 0.75 mol/L. Find the final n of all, with a table.','2Al + 3Cu^2+ -> 2Al^3+ + 3Cu ; n0: 0.044 and 0.075 ; Al: 0.044 − 2x = 0: x = 0.022. Cu^2+: x = 0.025. The smallest: 0.022 ; Cu^2+: 0.075 − 0.066 = 0.009 mol. Al^3+: 0.044 mol. Cu: 0.066 mol')],
['# A mix of metals in an acid','| Cu, Ag || do **not** react with H^+','| Zn, Fe, Sn, Mg, Al || react and give H2','So H2 tells us how much of the second metal we have.','# From H2 to the alloy','15 g of Cu and Fe in acid. V(H2) = 4.48 L, Vm = 22.4 L/mol.','- The moles of H2 || n(H2)=\\f{4.48}{22.4}=0.2\\ \\text{mol}','- 1 Fe gives 1 H2 || n(Fe)=0.2\\ \\text{mol}','- The mass of iron || m(Fe)=0.2×56=11.2\\ \\text{g}','- The rest is copper || m(Cu)=15−11.2=3.8\\ \\text{g}','# From % to H2','Bronze: 5.5 g, with 23% of Sn.','- The mass of Sn || m=\\f{23×5.5}{100}=1.27\\ \\text{g}','- The moles || n=\\f{1.27}{118.7}=0.0107\\ \\text{mol}','- H2 || V=0.0107×24=0.26\\ \\text{L}','! With Al, 1 Al gives **1.5** H2: 2Al + 6H^+ -> 2Al^3+ + 3H2.','# The plan of a full problem','| 1 || Which species react? Gamma rule','| 2 || The net equation','| 3 || n0 of each reactant: m ÷ M or C × V','| 4 || The limiting reactant','| 5 || The ratio: find what they ask','| 6 || Go back to m, V or C'])
# --- 6 cells
def cel():
    a,b=two(H=False);return a,b                                            # a = anode (lower), b = cathode
CE=lambda a,b:f'[[S %cell:{a},{b} 0]]'
pt=lambda m:'Pt' if m=='H' else m
def sym(a,b):return ('Pt | H2 | H^+' if a=='H' else f'{a} | {I_(a)}')+' || '+('H^+ | H2 | Pt' if b=='H' else f'{I_(b)} | {b}')
vv=lambda x:cn(round(x,2))+' V'
@gen
def qZa():
    a,b=two(H=True);assert 'H' not in(a,b) or rn.random()<.6;k=pk([0,1]);c=pt((a,b)[k]);nm=('anode','cathode')[k];return f'A cell is made with the couples {CPL(b)} and {CPL(a)}. What is the {nm}?'+AX(a,b),f'{c}',D3(c,[pt((b,a)[k]),I_(a),I_(b)]),['Anode: oxidation, the strongest reducing agent (below)' if not k else 'Cathode: reduction, the couple above']+(['H2 is a gas, so we use a strip of platinum (Pt)'] if c=='Pt' else [f'So {c}'])
@gen
def qZs():
    a,b=cel();c=f'(−) {sym(a,b)} (+)';return f'The cell uses {CPL(b)} and {CPL(a)}. {a} is the anode. What is its symbol?',c,[f'(−) {sym(b,a)} (+)',f'(−) {I_(a)} | {a} || {b} | {I_(b)} (+)',f'(+) {sym(a,b)} (−)'],['The anode is on the left, with −',f'Anode: {a} | {I_(a)}. Cathode: {I_(b)} | {b}','|| is the salt bridge']
@gen
def qZe():
    a,b=cel();k=pk([0,1]);c=f'from {a} to {b}' if k==0 else f'from {b} to {a}';return f'The cell {sym(a,b)} works. In the wire, how {"do the electrons move" if k==0 else "does the current I flow"}?'+CE(a,b),c,[f'from {b} to {a}' if k==0 else f'from {a} to {b}','in the salt bridge','they do not move' if k==0 else 'it does not flow'],['Electrons leave the anode (−) and go to the cathode (+)']+([] if k==0 else ['The current I goes the opposite way: from + to −'])
@gen
def qZm():
    a,b=cel();k=ri(0,3);q=[f'the mass of the {a} strip',f'the mass of the {b} strip',f'[{I_(a)}]',f'[{I_(b)}]'][k];c=['it goes down','it goes up','it goes up','it goes down'][k];return f'The cell {sym(a,b)} works. What happens to {q}?'+CE(a,b),c,['it goes up' if 'down' in c else 'it goes down','it does not change','it becomes 0 at once'],[[oxh(a),f'{a} is used'],[rdh(b),f'{b} is formed on the strip'],[oxh(a),f'{I_(a)} is formed'],[rdh(b),f'{I_(b)} is used']][k]
@gen
def qZh():
    a,b=two(H=True);k=pk([0,1]);c=(oxh(a),rdh(b))[k];p=oxh(b) if b!='H' else 'H2 -> 2H^+ + 2e^-';return f'The couples of a cell are {CPL(b)} and {CPL(a)}. Which half-reaction happens at the {("anode","cathode")[k]}?'+AX(a,b),c,D3(c,[(rdh(b),oxh(a))[k],p,rdh(a)]),['Anode = oxidation' if not k else 'Cathode = reduction',f'{a} is below: it is oxidized' if not k else f'{I_(b)} is above: it is reduced']
@gen
def qEd():
    a,b=two(H=True);d=round(E0[b]-E0[a],2);q=QC(f'E°({CPL(b)}) = {m_(f"{E0[b]:.2f}")} V and E°({CPL(a)}) = {m_(f"{E0[a]:.2f}")} V. Find ΔE of the cell.',d,'V',[-d,E0[b]+E0[a],abs(E0[a])],['ΔE = E°(cathode) − E°(anode), the big one minus the small one',f'{m_(f"{E0[b]:.2f}")} − ({m_(f"{E0[a]:.2f}")}) = {cn(d)} V']);return q
@gen
def qEf():
    m=pk([z for z in OR_ if z!='H']+['Cd','Co','Mn','Cr','Au','Pt','Hg','Pd']);v=dict(E0,Cd=-.40,Co=-.28,Mn=-1.18,Cr=-.74,Au=1.5,Pt=1.2,Hg=.85,Pd=.95)[m];i=I_(m) if m in MT else m+('^3+' if m in('Cr','Au') else '^2+');d=abs(v);r=f'{i}/{m}';w='anode' if v<0 else 'cathode';
    if rn.random()<.5:
        g,ng,vg=pk([('Cu','Cu^2+/Cu',.34),('Zn','Zn^2+/Zn',-.76),('Ag','Ag^+/Ag',.8),('Fe','Fe^2+/Fe',-.44)]);assert g!=m and abs(v-vg)>.05;D=round(abs(v-vg),2);w='anode' if v<vg else 'cathode'
        return QC(f'A cell has {ng} (E° = {cn(vg)} V) and {r}. {m} is the {w}, and ΔE = {cn(D)} V. Find E°({r}).',v,'V',[-v,vg-D if v>vg else vg+D,D],['ΔE = E°(cathode) − E°(anode)',(f'{cn(D)} = {cn(vg)} − E°, so E° = {cn(vg)} − {cn(D)} = {cn(v)} V' if v<vg else f'{cn(D)} = E° − '+(f'({cn(vg)})' if vg<0 else cn(vg))+f', so E° = {cn(D)} + '+(f'({cn(vg)})' if vg<0 else cn(vg))+f' = {cn(v)} V')])
    return QC(f'A cell is made with {r} and the hydrogen electrode (E° = 0). ΔE = {cn(d)} V, and {m} is the {w}. Find E°({r}).',v,'V',[-v,2*v,1+v],['ΔE = E°(cathode) − E°(anode)',(f'{cn(d)} = 0 − E°, so E° = {cn(v)} V' if v<0 else f'{cn(d)} = E° − 0, so E° = {cn(v)} V')])
@gen
def qEg():
    a,b=two();d=round(E0[b]-E0[a],2);k=pk([0,1]);t,g=((b,a),(a,b))[k];return QC(f'The cell {sym(a,b)} has ΔE = {cn(d)} V. E°({CPL(g)}) = {m_(f"{E0[g]:.2f}")} V. Find E°({CPL(t)}).',E0[t],'V',[-E0[t],E0[g]+(d if k else -d) if k else E0[g]-d,d],[f'{b} is the cathode, {a} is the anode','ΔE = E°(cathode) − E°(anode)',(f'E°(cathode) = {cn(d)} + ({m_(f"{E0[g]:.2f}")})' if not k else f'E°(anode) = {m_(f"{E0[g]:.2f}")} − {cn(d)}')+f' = {cn(E0[t])} V'])
@gen
def qEs():
    a,b=rn.sample(OR_,2);d=round(E0[b]-E0[a],2);assert abs(d)>.005;c='spontaneous and complete' if d>=.3 else 'spontaneous, but not complete' if d>0 else 'not spontaneous';assert d>0 or a!='H'
    if a=='H':assert d>0
    e=(net(a,b)[0] if a!='H' else ck({'Cu':'H2 + Cu^2+ -> 2H^+ + Cu','Ag':'H2 + 2Ag^+ -> 2H^+ + 2Ag'}.get(b,'H2 -> H2')));return f'{e}. For this reaction ΔE = {cn(d)} V. The reaction is:',c,[z for z in('spontaneous and complete','spontaneous, but not complete','not spontaneous') if z!=c]+['a dissolution'],['ΔE > 0: spontaneous. ΔE ≥ 0.3 V: complete',f'{cn(d)} V: {c}']
@gen
def qEa():
    a,b=two();k=pk([0,1]);return f'E°({CPL(a)}) = {m_(f"{E0[a]:.2f}")} V and E°({CPL(b)}) = {m_(f"{E0[b]:.2f}")} V. Which strip is the {("anode","cathode")[k]}?',(a,b)[k],[(b,a)[k],I_(a),I_(b)],['The anode has the lowest E°' if not k else 'The cathode has the highest E°',f'{m_(f"{E0[a]:.2f}")} < {m_(f"{E0[b]:.2f}")}: {a} is the anode, {b} is the cathode']
@gen
def qFq():
    i=pk([20,50,100,200,500]);h=pk([.5,1,2,3,5]);q=i/1000*h*3600;return QC(f'A cell gives I = {i} mA for {cn(h)} h. Find the charge Q.',q,'C',[i*h,i/1000*h,i*h*3600/60],[f'I = {cn(i/1000)} A and t = {cn(h)} × 3600 = {cn(h*3600,5)} s',f'Q = I × t = {cn(i/1000)} × {cn(h*3600,5)} = {cn(q,4)} C'],k=4)
@gen
def qFn():
    n=pk([.001,.002,.003,.004,.005,.006,.008,.01,.015,.02,.025,.03,.04,.05,.06,.08,.1,.2,.25,.3,.4,.5]);q=n*96500;return QC(f'The charge is Q = {cn(q,5)} C. 1 mol of electrons is 96 500 C. Find n(e^-).',n,'mol',[q*96500,n*2,1/n],['$n(e^-)=\\f{Q}{F}$',f'{cn(q,5)} ÷ 96 500 = {cn(n)} mol'])
@gen
def qFm():
    m=pk(['Cu','Ag','Pb','Ni','Zn','Sn','Fe']);z,M,_=MT[m];n=pk([.002,.004,.01,.02,.05,.1]);k=pk([0,1]);assert not(m=='Ag' and k==0);return QC(f'{("At the anode","At the cathode")[k]} we have {(oxh(m),rdh(m))[k]}. {cn(n)} mol of electrons move. Find the mass of {m} {("that is used","that is formed")[k]} (M = {cn(M,4)} g/mol).',n/z*M,'g',[n*M if z>1 else 2*n*M,n*z*M if z>1 else n*M/2,n/z],[f'n({m}) = '+(f'n(e^-) ÷ {z} = ' if z>1 else 'n(e^-) = ')+f'{cn(n/z)} mol',f'm = {cn(n/z)} × {cn(M,4)} = {cn(n/z*M)} g'])
@gen
def qFt():
    n=pk([.001,.002,.005,.01]);i=pk([.05,.1,.2,.5,1]);t=n*96500/i;return QC(f'A cell gives I = {cn(i)} A. After which time do {cn(n)} mol of electrons move? (F = 96 500 C)',t,'s',[t/60,n*96500*i,n*96500],[f'Q = n × F = {cn(n)} × 96 500 = {cn(n*96500,5)} C',f't = Q ÷ I = {cn(n*96500,5)} ÷ {cn(i)} = {cn(t,5)} s'],k=5)
@gen
def qFc():
    a,b=cel();assert MT[a][0]==2 and MT[b][0]==2;v=pk([50,100,200,250]);n=pk([.002,.004,.01,.02]);k=pk([0,1]);x=n/2/(v/1000);i=I_((a,b)[k]);assert x<1;return QC(f'The cell {sym(a,b)} has {v} mL in each beaker, 1 mol/L at the start. {cn(n)} mol of electrons move. Find [{i}] now.',1+x if not k else 1-x,'mol/L',[1-x if not k else 1+x,x,1+2*x if not k else 1-2*x],[f'n = {cn(n)} ÷ 2 = {cn(n/2)} mol of {i} {("formed","used")[k]}',f'{cn(n/2)} ÷ {cn(v/1000)} = {cn(x)} mol/L',f'[{i}] = 1 {("+","−")[k]} {cn(x)} = {cn(1+x if not k else 1-x,4)} mol/L'],k=4)
CUN.append({'k':6,'n':'Redox potential','l':['The galvanic cell','E° and ΔE','Charge, mass, concentration']})
les('6-1','''
What does a galvanic cell do? | it makes electricity from a redox reaction | it heats the water ; it weighs the metals ; it makes gold | The electrons go through a wire
What happens at the anode? | an oxidation | a reduction ; a dilution ; nothing | Anode: Oxidation (the two start with a vowel)
What happens at the cathode? | a reduction | an oxidation ; a combustion ; nothing | Cathode: Reduction (the two start with a consonant)
Which sign has the anode in a galvanic cell? | − | + ; 0 ; ± | It gives the electrons
What does the salt bridge do? | its ions keep the charge at 0 in the two beakers | it carries the electrons ; it holds the beakers ; it makes the color | Ions move in the bridge. Electrons move in the wire
''','qZa:7 qZh:4 qZe:4 qZm:2','''
Where do the negative ions (NO3^-) of the salt bridge go? | to the anode beaker | to the cathode beaker ; in the wire ; they do not move | At the anode, + ions are formed: they need −
Where do the positive ions (K^+) of the salt bridge go? | to the cathode beaker | to the anode beaker ; in the wire ; in the air | At the cathode, + ions are used
''','qZm:7 qZs:6 qZe:5','''
Why do we use a platinum strip for H^+/H2? | H2 is a gas, it cannot be a strip | Pt is oxidized ; Pt is cheap ; Pt gives H^+ | Pt only carries the electrons
A cell has Zn and H^+/H2. What is its symbol? | (−) Zn | Zn^2+ || H^+ | H2 | Pt (+) | (−) Pt | H2 | H^+ || Zn^2+ | Zn (+) ; (−) Zn^2+ | Zn || H2 | H^+ | Pt (+) ; (+) Zn | Zn^2+ || H^+ | H2 | Pt (−) | Zn is below H2: it is the anode
''','qZs:7 qZh:6 qZm:6','qNk qNk qEd qEd',[
g_('Match for the cell Zn | Zn^2+ || Cu^2+ | Cu.','Zn ; Cu ; the wire ; the salt bridge','anode (−), oxidation ; cathode (+), reduction ; the electrons move here ; the ions move here','Anode, oxidation, −'),
c_('The cell Zn | Zn^2+ || Cu^2+ | Cu works. Tap ALL that is true.','the Zn strip loses mass ; the Cu strip gains mass ; [Zn^2+] goes up ; the electrons go from Zn to Cu','[Cu^2+] goes up ; the electrons go in the salt bridge','Zn -> Zn^2+ + 2e^- and Cu^2+ + 2e^- -> Cu'),
o_('Write the symbol of a cell.','Find the couple below: the anode ; Write (−) metal | its ion ; Write || for the salt bridge ; Write ion | metal (+) of the cathode','Anode, bridge, cathode'),
s_('Draw and explain a cell with Fe^2+/Fe and Pb^2+/Pb.','Fe is below Pb: Fe is the anode, Pb is the cathode ; Anode: Fe -> Fe^2+ + 2e^-. Cathode: Pb^2+ + 2e^- -> Pb ; Overall: Fe + Pb^2+ -> Fe^2+ + Pb ; (−) Fe | Fe^2+ || Pb^2+ | Pb (+)'),
s_('In a cell with Zn and Fe, the Fe strip becomes heavier. Explain.','Zn is the anode, Fe is the cathode ; On Fe: Fe^2+ + 2e^- -> Fe ; New iron is formed on the strip: its mass goes up')],
['# Electrons in a wire','In a beaker, the electrons go directly from Zn to Cu^2+. In a cell, the two are apart. The electrons must take the **wire**: this is a current.','@ ccell','# Anode and cathode','| **anode** || oxidation. Sign −. The couple **below**','| **cathode** || reduction. Sign +. The couple **above**','! Anode and Oxidation start with a vowel. Cathode and Reduction start with a consonant.','# What moves?','| the electrons e^- || in the wire, from the anode to the cathode','| the current I || in the wire, the opposite way: from + to −','| the ions || in the salt bridge (KNO3)','| NO3^- || to the anode','| K^+ || to the cathode','# What changes?','| the anode strip || loses mass','| [Zn^2+] at the anode || goes up','| the cathode strip || gains mass','| [Cu^2+] at the cathode || goes down','# The symbol','(−) Zn | Zn^2+ || Cu^2+ | Cu (+)','The anode is on the **left**. || is the salt bridge.','# With H^+/H2','H2 is a gas. We use a strip of platinum: Pt. It does not react.','(−) Zn | Zn^2+ || H^+ | H2 | Pt (+)'])
les('6-2','''
What is E° of H^+/H2? | 0 V | 1 V ; 0.76 V ; −1 V | It is the reference (SHE)
A couple has a high E°. What does it mean? | its ion is a strong oxidizing agent | its metal is a strong reducing agent ; it is always the anode ; it has no reaction | High E° = high on the axis
Which couple is the anode? | the one with the lowest E° | the one with the highest E° ; the heaviest metal ; the one with the blue ion | Anode = below
How do we calculate ΔE? | E°(cathode) − E°(anode) | E°(anode) − E°(cathode) ; E°(cathode) + E°(anode) ; E° × 2 | The biggest minus the smallest
''','qEd:7 qEa:7 qEf:3','''
ΔE > 0. What do we say? | the reaction is spontaneous | the reaction is impossible ; the reaction is always complete ; the cell is empty | It happens alone
From which ΔE do we say that the reaction is complete? | 0.3 V | 0 V ; 1 V ; 3 V | ΔE ≥ 0.3 V
''','qEf:6 qEs:6 qEd:6','''
What does SHE mean? | standard hydrogen electrode | strong hot element ; standard helium electrode ; salt and hydrogen | H^+ 1 mol/L, H2 1 bar, Pt
E°(Fe^2+/Fe) = −0.44 V. Which E° gives a complete reaction with Fe as the anode? | −0.13 V | −0.76 V ; −0.44 V ; −0.23 V | −0.13 + 0.44 = 0.31 V, more than 0.3 ; −0.23 + 0.44 = 0.21 V: not complete
''','qEg:8 qEs:6 qEf:5','qEd qEd qEd qEf qEf qEg qEg',[
g_('Match ΔE and the conclusion.','ΔE = 1.1 V ; ΔE = 0.1 V ; ΔE = −0.5 V','spontaneous and complete ; spontaneous, not complete ; not spontaneous','0 and 0.3 V are the two limits'),
o_('Study a cell from two E°.','Compare the two E° ; Lowest E°: anode. Highest E°: cathode ; Write the two half-reactions, then the overall reaction ; ΔE = E°(cathode) − E°(anode) ; Compare ΔE with 0 and with 0.3 V','Compare, electrodes, equations, ΔE, conclusion'),
s_('Fe: E° = −0.44 V. Pb: E° = −0.13 V. Find the anode, the cathode and ΔE. Is the reaction complete?','−0.44 < −0.13: Fe is the anode, Pb is the cathode ; ΔE = −0.13 − (−0.44) = 0.31 V ; ΔE > 0: spontaneous ; ΔE ≥ 0.3 V: complete'),
s_('A cell: Cd | Cd^2+ || H^+ | H2 | Pt, ΔE = 0.40 V. Find E°(Cd^2+/Cd).','ΔE = E°(H^+/H2) − E°(Cd^2+/Cd) ; 0.40 = 0 − E° ; E° = −0.40 V')],
['# A number for each couple','E° (in volts) says how high the couple is on the axis. The reference is H^+/H2: **E° = 0**.','| Ag^+/Ag || +0.80 V','| Cu^2+/Cu || +0.34 V','| H^+/H2 || 0 V','| Pb^2+/Pb || −0.13 V','| Fe^2+/Fe || −0.44 V','| Zn^2+/Zn || −0.76 V','You do not learn these numbers. The question gives them.','| highest E° || strongest oxidizing agent. **Cathode**','| lowest E° || strongest reducing agent. **Anode**','# The voltage of the cell','= ΔE=E°_{cathode}−E°_{anode}','- Zn and Cu || ΔE=0.34−(−0.76)=1.1\\ \\text{V}','! Minus a negative number gives +. And ΔE of a cell that works is always positive.','# What does ΔE say?','| ΔE < 0 || not spontaneous','| ΔE > 0 || spontaneous','| ΔE ≥ 0.3 V || spontaneous and **complete**','# Find an unknown E°','Zn with the hydrogen electrode: ΔE = 0.76 V, and Zn is the anode.','- Write || 0.76=0−E°(Zn^2+/Zn)','- So || E°(Zn^2+/Zn)=−0.76\\ \\text{V}'])
les('6-3','''
Which formula gives the charge Q? | Q = I × t | Q = I ÷ t ; Q = U × I ; Q = m × t | I in A, t in s, Q in C
What is 1 Faraday? | the charge of 1 mol of electrons, 96 500 C | the charge of 1 electron ; 1 A for 1 s ; the mass of 1 mol of electrons | F = 96 500 C
Cu^2+ + 2e^- -> Cu. 0.1 mol of e^- gives how much Cu? | 0.05 mol | 0.1 mol ; 0.2 mol ; 0.01 mol | 2 e^- for 1 Cu
Which unit do we use for t in Q = I × t? | seconds | hours ; minutes ; days | A × s = C
''','qFq:7 qFn:6 qFm:4','''
Ag^+ + e^- -> Ag. 0.1 mol of e^- gives how much Ag? | 0.1 mol | 0.05 mol ; 0.2 mol ; 1 mol | 1 e^- for 1 Ag
''','qFm:8 qFn:5 qFt:6','''
A cell works for a very long time and stops. Why? | the limiting reactant is finished | the wire is cold ; the electrons are too heavy ; the salt bridge is blue | The strip of the anode or the ion of the cathode is finished
Zn^2+ is formed at the anode and Cu^2+ is used at the cathode. The volumes are the same. How do the two concentrations change? | one goes up and the other goes down by the same number | the two go up ; the two go down ; only one changes | The same n of electrons, the same 2 e^-
''','qFc:9 qFm:5 qFt:5','qFq qFq qFn qFn qFm qFm qFc',[
o_('Find the mass of Cu formed in a cell.','Q = I × t ; n(e^-) = Q ÷ 96 500 ; n(Cu) = n(e^-) ÷ 2 ; m(Cu) = n × M ; Add the mass of the start','Q, n(e^-), n, m'),
s_('Pb | Pb^2+ || Cu^2+ | Cu gives 20 mA for 2 h. Each strip has 5 g at the start. Find the new masses (Pb 207, Cu 63.5).','Q = 0.02 × 7200 = 144 C ; n(e^-) = 144 ÷ 96 500 = 1.5 × 10^-3 mol ; n(Cu) = n(Pb) = 7.5 × 10^-4 mol ; Cu: 5 + 0.048 = 5.048 g. Pb: 5 − 0.155 = 4.845 g'),
s_('The cell Pb | Pb^2+ || Cu^2+ | Cu gives 20 mA for 2 h: 7.5 × 10^-4 mol of Pb react. Each beaker has 100 mL, 1 mol/L at the start. Find [Cu^2+] and [Pb^2+] after the 2 h.','7.5 × 10^-4 ÷ 0.1 = 7.5 × 10^-3 mol/L ; [Cu^2+] = 1 − 0.0075 = 0.9925 mol/L ; [Pb^2+] = 1 + 0.0075 = 1.0075 mol/L'),
s_('The cell Pb | Pb^2+ || Cu^2+ | Cu works until the end. At the start: 5 g of Pb (207 g/mol), and 100 mL of Cu^2+, 1 mol/L. Is Pb or Cu^2+ finished first? Find the final [Cu^2+].','n0(Pb) = 5 ÷ 207 = 0.0242 mol. n0(Cu^2+) = 1 × 0.1 = 0.1 mol ; Pb is limiting ; [Cu^2+] = (0.1 − 0.0242) ÷ 0.1 = 0.758 mol/L'),
s_('Fe | Fe^2+ || Pb^2+ | Pb: each strip has 10 g. Now Fe has 9.44 g (56 g/mol). Find the mass of Pb (207 g/mol).','Fe used: 0.56 g, n = 0.01 mol ; n(Pb) formed = 0.01 mol, m = 2.07 g ; Pb: 10 + 2.07 = 12.07 g')],
['# From the current to the moles','- The charge || Q=I×t','- The moles of electrons || n(e^-)=\\f{Q}{F}','| Q || in coulombs (C)','| I || in **A**','| t || in **seconds**','| F || 1 Faraday = 96 500 C, the charge of 1 mol of e^-','# From the electrons to the metal','Read the half-reaction.','= Cu^2++2e^- -> Cu','- 2 e^- for 1 Cu || \\f{n(e^-)}{2}=\\f{n(Cu)}{1}','! Do not forget to divide by the number of e^-.','# Example','Pb | Pb^2+ || Cu^2+ | Cu. I = 0.02 A for 2 h.','- Seconds || t=2×3600=7200\\ \\text{s}','- Charge || Q=0.02×7200=144\\ \\text{C}','- Electrons || n(e^-)=\\f{144}{96500}=1.5×10^{−3}\\ \\text{mol}','- Copper formed || n(Cu)=\\f{1.5×10^{−3}}{2}=7.5×10^{−4}\\ \\text{mol}','- Its mass || m=7.5×10^{−4}×63.5=0.048\\ \\text{g}','# The new masses and concentrations','| cathode strip || m = m0 + m formed','| anode strip || m = m0 − m used','| [ion] at the anode || start **+** n ÷ V','| [ion] at the cathode || start **−** n ÷ V'])
# --- 7 oxidation numbers and balancing
ROM={-4:'−IV',-3:'−III',-2:'−II',-1:'−I',0:'0',1:'+I',2:'+II',3:'+III',4:'+IV',5:'+V',6:'+VI',7:'+VII'}
FIX=dict(O=-2,H=1,Na=1,K=1,Li=1,Mg=2,Ca=2,Al=3)
XN=[('H2SO4','S'),('SO2','S'),('SO3','S'),('SO3^2-','S'),('SO4^2-','S'),('H2S','S'),('KHSO4','S'),('CO2','C'),('CO','C'),('CO3^2-','C'),('PO4^3-','P'),('NO','N'),('NO2','N'),('NO2^-','N'),('NO3^-','N'),('NH3','N'),('NH4^+','N'),('HNO3','N'),('ClO^-','Cl'),('ClO2^-','Cl'),('ClO3^-','Cl'),('ClO4^-','Cl'),('MnO4^-','Mn'),('MnO2','Mn'),('KMnO4','Mn'),('Cr2O7^2-','Cr'),('CrO4^2-','Cr'),('Fe2O3','Fe'),('C2O4^2-','C'),('IO3^-','I'),('Na2S2O3','S'),('K2Cr2O7','Cr'),('HClO','Cl'),('NaClO3','Cl'),('KClO4','Cl'),('Cl2O','Cl'),('N2O','N'),('N2O5','N'),('KNO3','N'),('NaNO2','N'),('H3PO4','P'),('P2O5','P'),('Na2SO3','S'),('HSO4^-','S'),('H2CO3','C'),('CH4','C'),('CaCO3','C'),('MnO4^2-','Mn'),('Cr2O3','Cr'),('Al2O3','Al'),('CuO','Cu'),('Cu2O','Cu'),('PbO2','Pb'),('H2C2O4','C')]
def onv(f,e):
    a=atoms(f);q=a.pop('q',0);k=a.pop(e);r=q-sum(FIX[x]*n for x,n in a.items());assert r%k==0;return r//k,k,q,a
for z in XN:onv(*z)
def onstep(f,e):
    v,k,q,a=onv(f,e);T=' + '.join([(f'{k}x' if k>1 else 'x')]+[(f'{n}' if n>1 else '')+(f'({m_(FIX[x])})') for x,n in a.items()]);s=sum(FIX[x]*n for x,n in a.items());kx=f'{k}x' if k>1 else 'x';return [f'{T} = {m_(q) if q<=0 else "+"+str(q)}',f'{kx} {"−" if s<0 else "+"} {abs(s)} = {m_(q)}, so {kx} = {m_(q-s)}']+([f'x = {ROM[v]}'])
@gen
def qXn():
    f,e=pk(XN);v=onv(f,e)[0];c=ROM[v];return f'Find the oxidation number of {e} in {f}.',c,D3(c,[ROM[z] for z in(-v,v-1,v+1,v+2,v-2) if z in ROM]),['O is −II, H is +I. The sum is the charge']+onstep(f,e),['n',v,m_(v) if v<0 else str(v),'']
@gen
def qXs():
    L=[('Fe',0,'a metal alone'),('Cl2',0,'an element alone'),('O2',0,'an element alone'),('S',0,'an element alone'),('Mg',0,'a metal alone'),('N2',0,'an element alone'),('Al^3+',3,'an ion of one atom'),('Fe^2+',2,'an ion of one atom'),('Fe^3+',3,'an ion of one atom'),('Cl^-',-1,'an ion of one atom'),('S^2-',-2,'an ion of one atom'),('Ag^+',1,'an ion of one atom'),('Cu^2+',2,'an ion of one atom'),('O3',0,'an element alone'),('Br2',0,'an element alone'),('Cu',0,'a metal alone'),('I^-',-1,'an ion of one atom'),('Cr^3+',3,'an ion of one atom')];f,v,w=pk(L);e=re.match('[A-Z][a-z]?',f)[0];return f'What is the oxidation number of {e} in {f}?',ROM[v],D3(ROM[v],[ROM[z] for z in(-v,v+1,v-1,2,1,-2) if z in ROM]),[f'{f} is {w}','Element alone: 0' if v==0 else 'Ion of one atom: its charge']
@gen
def qXc():
    f,e=pk(XN);v=onv(f,e)[0];o=[(g,h) for g,h in XN if h==e and onv(g,h)[0]!=v];assert o;g=pk(o)[0];w=onv(g,e)[0];d=abs(v-w);return f'{e} goes from {f} to {g}. How does its oxidation number change?',(f'it goes up by {d}' if w>v else f'it goes down by {d}'),D3(f'it goes up by {d}' if w>v else f'it goes down by {d}',[f'it goes down by {d}' if w>v else f'it goes up by {d}','it does not change',f'it goes up by {d+1}',f'it goes down by {d+1}']),[f'In {f}: {ROM[v]}. In {g}: {ROM[w]}',('Up: this is an oxidation' if w>v else 'Down: this is a reduction')]
# reactions: equation, (element, from species, on, to species, on) for the oxidation and for the reduction. None = not redox
RX=[('2Mg + O2 -> 2MgO',('Mg','Mg',0,'MgO',2),('O','O2',0,'MgO',-2)),('2Na + Cl2 -> 2NaCl',('Na','Na',0,'NaCl',1),('Cl','Cl2',0,'NaCl',-1)),('C + O2 -> CO2',('C','C',0,'CO2',4),('O','O2',0,'CO2',-2)),('2SO2 + O2 -> 2SO3',('S','SO2',4,'SO3',6),('O','O2',0,'SO3',-2)),('N2 + 3H2 -> 2NH3',('H','H2',0,'NH3',1),('N','N2',0,'NH3',-3)),('2Mg + CO2 -> 2MgO + C',('Mg','Mg',0,'MgO',2),('C','CO2',4,'C',0)),('4HCl + O2 -> 2Cl2 + 2H2O',('Cl','HCl',-1,'Cl2',0),('O','O2',0,'H2O',-2)),('2H2S + 3O2 -> 2H2O + 2SO2',('S','H2S',-2,'SO2',4),('O','O2',0,'SO2',-2)),('SiO2 + 2Mg -> 2MgO + Si',('Mg','Mg',0,'MgO',2),('Si','SiO2',4,'Si',0)),('2ZnS + 3O2 -> 2ZnO + 2SO2',('S','ZnS',-2,'SO2',4),('O','O2',0,'SO2',-2)),('2Al + Fe2O3 -> Al2O3 + 2Fe',('Al','Al',0,'Al2O3',3),('Fe','Fe2O3',3,'Fe',0)),('Fe2O3 + 3CO -> 2Fe + 3CO2',('C','CO',2,'CO2',4),('Fe','Fe2O3',3,'Fe',0)),('Zn + 2HCl -> ZnCl2 + H2',('Zn','Zn',0,'ZnCl2',2),('H','HCl',1,'H2',0)),('Cl2 + 2Br^- -> 2Cl^- + Br2',('Br','Br^-',-1,'Br2',0),('Cl','Cl2',0,'Cl^-',-1)),('CuO + H2 -> Cu + H2O',('H','H2',0,'H2O',1),('Cu','CuO',2,'Cu',0)),
('Ag^+ + Cl^- -> AgCl',),('SO3 + H2O -> H2SO4',),('H^+ + HO^- -> H2O',),('CaCO3 -> CaO + CO2',),('HCl + NaOH -> NaCl + H2O',),('CaO + H2O -> Ca(OH)2',),('CO2 + H2O -> H2CO3',),('CuO + 2HCl -> CuCl2 + H2O',)]
for z in RX:ck(z[0])
RR=[z for z in RX if len(z)>1];NR=[z for z in RX if len(z)==1]
@gen
def qYr():
    z=pk(RR+NR*2);y=len(z)>1;c='yes' if y else 'no';a=z[1] if y else None;e=pk(re.findall(r'[A-Z][a-z]?',z[0]))
    c=f'yes, the oxidation number of {a[0]} changes' if y else 'no, no oxidation number changes';o=[f'no, no oxidation number changes' if y else f'yes, the oxidation number of {e} changes','yes, because there is oxygen' if 'O' in z[0] else 'yes, because there are two reactants','no, because there are no ions' if '^' not in z[0] else 'no, because there is no metal'];return f'Is this a redox reaction? {z[0]}',c,o,([f'{a[0]}: from {ROM[a[2]]} to {ROM[a[4]]}',f'{z[2][0]}: from {ROM[z[2][2]]} to {ROM[z[2][4]]}'] if y else ['Find all the oxidation numbers','They are the same on the two sides'])
@gen
def qYa():
    z=pk(RR);k=pk([0,1]);t=z[1+k];o=z[2-k];c=t[1];pr=[re.sub(r'^\d+','',x) for x in z[0].split(' -> ')[1].split(' + ')];return f'{z[0]}. Which one is the {("reducing","oxidizing")[k]} agent?',c,D3(c,[o[1]]+pr+['H2O','CO2']),[f'The oxidation number of {t[0]} goes {("up","down")[k]}: {ROM[t[2]]} → {ROM[t[4]]}',f'{c} makes the {("oxidation: it is the reducing agent","reduction: it is the oxidizing agent")[k]}']
@gen
def qYd():
    z=pk(RR);t=pk(z[1:]);d=abs(t[4]-t[2]);return f'{z[0]}. By how much does the oxidation number of {t[0]} change, from {t[1]} to {t[3]}?',str(d),D3(str(d),[str(x) for x in(d+1,abs(d-1) or 6,d+2,2*d,abs(t[4]) or 5)]),[f'In {t[1]}: {ROM[t[2]]}. In {t[3]}: {ROM[t[4]]}',f'The change: {d}'],['n',d,str(d),'']
@gen
def qYc():
    z=pk(RR);k=pk([0,1]);t=z[1+k];o=z[2-k];hi,lo=(t[3],t[1]) if k==0 else (t[1],t[3]);c=f'{hi}/{lo}';return f'{z[0]}. Write the redox couple with the element {t[0]}.',c,D3(c,[f'{lo}/{hi}',f'{hi}/{o[1]}',f'{o[1]}/{lo}',f'{o[1]}/{hi}',f'{o[3]}/{lo}']),[f'{t[0]}: {ROM[t[2]]} in {t[1]}, {ROM[t[4]]} in {t[3]}','Ox/Red: the biggest oxidation number first']
# half-reactions, computed: Ox + h H+ + n e- -> Red + w H2O
def half(ox,red):
    A,B=atoms(ox),atoms(red);X=[e for e in A if e not in('O','H','q')];a=b=1
    if X:
        e=X[0];k=lcm(A[e],B[e]);a,b=k//A[e],k//B[e]
        for y in X[1:]:assert a*A[y]==b*B[y]
    w=a*A.get('O',0)-b*B.get('O',0);h=b*B.get('H',0)+2*w-a*A.get('H',0);n=(a*A.get('q',0)+h)-b*B.get('q',0);assert n>0,(ox,red);return a,b,w,h,n
def hs(ox,red,rev=False,k=1):
    a,b,w,h,n=half(ox,red);L=[(a*k,ox)]+([(h*k,'H^+')] if h>0 else [])+([(-w*k,'H2O')] if w<0 else [])+[(n*k,'e^-')];R=[(b*k,red)]+([(w*k,'H2O')] if w>0 else [])+([(-h*k,'H^+')] if h<0 else [])
    return eqs(R,L) if rev else eqs(L,R)
def comb(o,r,basic=False):                                                 # o = (ox,red) reduced, r = (ox,red) oxidized
    a=half(*o);b=half(*r);k=lcm(a[4],b[4]);x,y=k//a[4],k//b[4];N={}
    def ad(f,n):N[f]=N.get(f,0)+n
    ad(o[0],x*a[0]);ad(o[1],-x*a[1]);ad(r[1],y*b[1]);ad(r[0],-y*b[0]);ad('H2O',-x*a[2]+y*b[2]);ad('H^+',x*a[3]-y*b[3])
    H=N['H^+']
    if basic and H:N['H^+']=0;N['H2O']+=H;ad('HO^-',-H)
    g=reduce(gcd,[abs(v) for v in N.values() if v]);N={f:v//g for f,v in N.items() if v}
    L=[(v,f) for f,v in N.items() if v>0];R=[(-v,f) for f,v in N.items() if v<0];return eqs(L,R),N,x,y,k,H//g if H%g==0 else H,g
RDX=[('MnO4^-','Mn^2+'),('Cr2O7^2-','Cr^3+'),('NO3^-','NO'),('NO3^-','NH3'),('H2O2','H2O'),('MnO2','Mn^2+'),('ClO^-','Cl^-'),('IO3^-','I2'),('NO3^-','NO2'),('SO4^2-','SO2')]
OXD=[('Fe^3+','Fe^2+'),('Cl2','Cl^-'),('I2','I^-'),('CO2','C2O4^2-'),('SO4^2-','SO2'),('NO3^-','NO2^-'),('Al^3+','Al'),('C3H6O2','C3H8O'),('S','H2S'),('Sn^4+','Sn^2+'),('Cu^2+','Cu'),('SO4^2-','SO3^2-')]
HV=[z for z in RDX+OXD if z[0] not in('Sn^4+',)]
@gen
def qIw():
    o,r=pk(RDX+OXD[3:8]);a,b,w,h,n=half(o,r);k=ri(0,2);v=(abs(w),abs(h),n)[k];assert v>0;nm=('H2O','H^+','electrons')[k];return f'In acid: we balance {o} -> {r}. How many {nm} do we need in this half-reaction?',str(v),D3(str(v),[str(z) for z in(abs(w),abs(h),n,v+1,v+2,v-1) if z>0]),[f'First balance the main atom, then O with H2O, H with H^+, the charge with e^-',hs(o,r)],['n',v,str(v),'']
@gen
def qIe():
    o,r=pk(RDX+OXD[3:8]+[('SO4^2-','SO3^2-'),('NO2^-','NO'),('ClO3^-','Cl^-'),('ClO3^-','ClO^-'),('CrO4^2-','Cr^3+'),('PbO2','Pb^2+'),('O2','H2O2'),('NO2','NO')]);c=hs(o,r);a,b,w,h,n=half(o,r);W=[]
    for i in range(40):
        h2,n2,w2=h+pk([0,-1,1,2]),n+pk([0,1,-1,2]),w+pk([0,1,-1]);L=[(a,o)]+([(h2,'H^+')] if h2>0 else [])+[(n2,'e^-')];R=[(b,r)]+([(w2,'H2O')] if w2>0 else [])
        if n2>0 and h>0:
            t=' + '.join((sq(q))+f for q,f in L)+' -> '+' + '.join(sq(q)+f for q,f in R);p,q=t.split(' -> ')
            if side(p)!=side(q):W.append(t)
    return f'In acid, which half-reaction is right for {o}/{r}?',c,D3(c,W),(['Atoms: '+f'{sq(a)}{o} -> {sq(b)}{r}'] if (a,b)!=(1,1) else ['The main atom is already balanced'])+[f'O: add {abs(w)} H2O. H: add {abs(h)} H^+' if w else f'H: add {abs(h)} H^+' if h else 'No O and no H to add',f'Charge: add {n} e^-']
def pair(bas=False):
    if bas:o,r=pk(BO),pk(BR)
    else:o,r=pk(RDX[:7]),pk(OXD[:11])
    assert atoms(o[0]).keys()!=atoms(r[1]).keys() and not (set(atoms(o[0]))&set(atoms(r[1]))-{'O','H','q'});return o,r
BO=[('MnO4^-','MnO2'),('ClO^-','Cl^-'),('H2O2','H2O'),('CrO4^2-','Cr(OH)3'),('NO3^-','NH3'),('ClO3^-','Cl^-'),('NO3^-','NO2^-')]
BR=[('CO3^2-','C2O4^2-'),('IO3^-','I^-'),('SO4^2-','SO3^2-'),('CrO4^2-','Cr(OH)4^-'),('NO3^-','NO2^-'),('Al(OH)4^-','Al'),('Zn(OH)4^2-','Zn'),('S','S^2-')]
@gen
def qIy():
    o,r=pair();e,N,x,y,k,H,g=comb(o,r);f=pk([z for z in N if z not in('H2O',)]);v=abs(N[f]);return f'Balance in acid: {o[0]} + {r[1]} -> {o[1]} + {r[0]}. Which number do we put in front of {f}?',str(v),D3(str(v),[str(z) for z in(v+1,v+2,v*2,abs(v-1) or 7,x,y) if z>0]),[hs(*o)+(f' (× {x})' if x>1 else ''),hs(r[0],r[1],True)+(f' (× {y})' if y>1 else ''),e],['n',v,str(v),'']
@gen
def qIz():
    o,r=pair();a,b=half(*o)[4],half(*r)[4];k=lcm(a,b);c=f'the first × {k//a}, the second × {k//b}';w=[f'the first × {p}, the second × {q}' for p,q in((k//b,k//a),(1,1),(a,b),(2,3),(1,2),(2,1)) if (p*a!=q*b)];return f'(1) {hs(*o)}<br>(2) {hs(r[0],r[1],True)}<br>We want the same number of electrons. By what do we multiply?',c,D3(c,w),[f'(1) has {a} e^-, (2) has {b} e^-',f'The smallest common number: {k}',c]
@gen
def qIv():
    o,r=pair();e,N,x,y,k,H,g=comb(o,r);W=[]
    for i in range(40):
        M={f:(v+pk([0,0,1,-1,2])*(1 if v>0 else -1)) for f,v in N.items()};M={f:(v if v*N[f]>0 else N[f]) for f,v in M.items()};t=' + '.join(sq(v)+f for f,v in M.items() if v>0)+' -> '+' + '.join(sq(-v)+f for f,v in M.items() if v<0);p,q=t.split(' -> ')
        if side(p)!=side(q):W.append(t)
    return f'{o[0]} and {r[1]} react in acid. Which net equation is balanced?',e,D3(e,W),[hs(*o)+(f' (× {x})' if x>1 else ''),hs(r[0],r[1],True)+(f' (× {y})' if y>1 else ''),'Add, then cancel the H^+ and the H2O that are on the two sides']
def bst(o,r):
    e,N,x,y,k,H,g=comb(o,r);b=comb(o,r,True);return e,b,N.get('H^+',0),x,y
@gen
def qJh():
    o,r=pair(True);e,b,h,x,y=bst(o,r);assert h;v=abs(h);return f'The equation in acid is {e}. Now the medium is basic. How many HO^- do we add on each side?',str(v),D3(str(v),[str(z) for z in(v+1,v*2,abs(v-1) or 5,v+2)]),[f'There are {v} H^+: add {v} HO^- on the two sides',f'H^+ + HO^- -> H2O',b[0]],['n',v,str(v),'']
@gen
def qJn():
    o,r=pair(True);e,b,h,x,y=bst(o,r);assert h;N=b[1];W=[e]
    for i in range(40):
        M={f:max(1,abs(v)+pk([0,0,1,-1,2])) for f,v in N.items()};t=' + '.join(sq(M[f])+f for f,v in N.items() if v>0)+' -> '+' + '.join(sq(M[f])+f for f,v in N.items() if v<0);p,q=t.split(' -> ')
        if side(p)!=side(q):W.append(t)
    return f'{o[0]} and {r[1]} react in a <b>basic</b> medium. Which net equation is right?',b[0],[W[0]]+D3(b[0],W[1:])[:2],[f'In acid: {e}',f'Add {abs(h)} HO^- on the two sides. H^+ + HO^- give H2O','Cancel the water that is on the two sides']
@gen
def qJk():
    o,r=pair(True);e,b,h,x,y=bst(o,r);assert h;N=b[1];f=pk(list(N));v=abs(N[f]);return f'Balance in a basic medium: {o[0]} + {r[1]} -> {o[1]} + {r[0]}. Which number do we put in front of {f}?',str(v),D3(str(v),[str(z) for z in(v+1,v+2,2*v,abs(v-1) or 7)]),[f'In acid: {e}',f'Add {abs(h)} HO^- on the two sides, then cancel the water',b[0]],['n',v,str(v),'']
@gen
def qJs():
    o,r=pair(True);e,b,h,x,y=bst(o,r);assert h;s=pk([0,1]);f=('HO^-','H2O')[s];assert f in b[1];L=b[1][f]>0;c='on the left' if L else 'on the right';return f'{o[0]} and {r[1]} react in a basic medium. On which side is {f} at the end?',c,['on the right' if L else 'on the left','on the two sides','it is not in the equation'],[f'In acid: {e}',f'Add {abs(h)} HO^- on the two sides',b[0]]
# oxidation number method
KN=lambda f:next(e for e in atoms(f) if e not in('O','H','q'))
def onx(f):
    e=KN(f);a=atoms(f);return a.get('q',0)//a[e] if len([z for z in a if z not in('q',)])==1 else onv(f,e)[0]
PQ=[(o,r) for o in RDX[:7] for r in OXD[:7]+[('Cu^2+','Cu'),('Sn^4+','Sn^2+')] if KN(o[0])!=KN(r[0]) and o[0]!='H2O2']if 0 else [(o,r) for o in [z for z in RDX[:7] if z[0]!='H2O2'] for r in [z for z in OXD[:7]]+[('Cu^2+','Cu'),('Sn^4+','Sn^2+')] if not(set(atoms(o[0]))&set(atoms(r[1]))-{'O','H','q'})]
@gen
def qQd():
    p,q=pk(PQ2);k=pk([0,1]);x,y=onx(p),onx(q);d=abs(x-y);fr,to=(p,q) if k==0 else (q,p);return f'{fr} becomes {to}. Find the change of the oxidation number of {KN(p)} (for one atom).',str(d),D3(str(d),[str(z) for z in(d+1,abs(d-1) or 7,d+2,abs(x) or 6)]),[f'In {fr}: {ROM[onx(fr)]}. In {to}: {ROM[onx(to)]}',f'The change: {d}'],['n',d,str(d),'']
@gen
def qQt():
    p,q=pk(PQ2);k=pk([0,1]);f,g=((p,q),(q,p))[k];d=abs(onx(p)-onx(q));n=atoms(f)[KN(f)];t=d*n;assert n>1 or rn.random()<.4;return f'{f} becomes {g}. Find the <b>total</b> change for one {f}.',str(t),D3(str(t),[str(z) for z in(d,n,t+1,t+2,t*2)]),[f'One atom of {KN(f)}: change {d}',f'One {f} has {n} {KN(f)}: {n} × {d} = {t}'],['n',t,str(t),'']
@gen
def qQk():
    o,r=pk(PQ);x=abs(onx(o[0])-onx(o[1]))*atoms(o[0])[KN(o[0])];y=abs(onx(r[0])-onx(r[1]))*atoms(r[1])[KN(r[1])];g=gcd(x,y);a,b=y//g,x//g;assert (a,b)!=(1,1);c=f'{a} {o[0]} and {b} {r[1]}';w=[f'{p} {o[0]} and {q} {r[1]}' for p,q in((b,a),(1,1),(a+1,b),(a,b+1),(x,y)) if p*x!=q*y];return f'{o[0]}: total change {x} (down). {r[1]}: total change {y} (up). How many of each one react?',c,D3(c,w),['Total down = total up',f'a × {x} = b × {y}: a = {a}, b = {b}']
@gen
def qQb():
    o,r=pk(PQ);e,N,*_=comb(o,r);f=pk([z for z in(o[0],r[1],'H^+','H2O') if z in N]);v=abs(N[f]);return f'Use the oxidation numbers, in acid: {o[0]} + {r[1]} -> {o[1]} + {r[0]}. Which number do we put in front of {f}?',str(v),D3(str(v),[str(z) for z in(v+1,v+2,2*v,abs(v-1) or 7)]),['Down = up gives the first two numbers','O: add H2O. Then H and the charge: add H^+',e],['n',v,str(v),'']
# disproportionation
PQ2=[z for z in RDX+OXD if z[0] not in('H2O2','C3H6O2')]+[('ClO3^-','Cl^-'),('ClO4^-','ClO3^-'),('CrO4^2-','Cr^3+'),('PbO2','Pb^2+'),('N2O5','NO2'),('SO3','SO2'),('MnO4^-','MnO2'),('Cr2O3','Cr'),('Fe2O3','Fe')]
DP_=[('3ClO^- -> ClO3^- + 2Cl^-','ClO^-','Cl'),('2H2O2 -> 2H2O + O2','H2O2','O'),('Cl2 + 2HO^- -> Cl^- + ClO^- + H2O','Cl2','Cl'),('3NO2 + H2O -> 2HNO3 + NO','NO2','N'),('2Cu^+ -> Cu^2+ + Cu','Cu^+','Cu'),('3Br2 + 6HO^- -> 5Br^- + BrO3^- + 3H2O','Br2','Br'),('4KClO3 -> 3KClO4 + KCl','KClO3','Cl')]
SP_=[('IO3^- + 5I^- + 6H^+ -> 3I2 + 3H2O','I2','I'),('2H2S + SO2 -> 3S + 2H2O','S','S'),('ClO^- + Cl^- + 2H^+ -> Cl2 + H2O','Cl2','Cl'),('2Fe^3+ + Fe -> 3Fe^2+','Fe^2+','Fe'),('NH4^+ + NO2^- -> N2 + 2H2O','N2','N')]
for z in DP_+SP_:ck(z[0])
@gen
def qWy():
    k=ri(0,2);z=pk([DP_,SP_,[(x[0],x[1][1],x[1][0]) for x in RR if 'O2 ->' not in x[0]]][k]);c=['one reactant is oxidized and reduced','two reactants give the same product','two different elements change'][k];return f'{z[0]}. What is special in this redox reaction?',c,[x for x in('one reactant is oxidized and reduced','two reactants give the same product','two different elements change') if x!=c]+['no oxidation number changes'],[[f'{z[2]} in {z[1]} goes up and goes down',f'{z[1]} is Ox in one couple and Red in the other'],[f'{z[2]} goes up in one reactant and down in the other',f'The two become {z[1]}'],['One element goes up, another element goes down']][k]
@gen
def qWa():
    m,ox,x,y,o,M=pk([('Al','Fe2O3',2,1,'Fe',2),('CO','Fe2O3',3,1,'Fe',2),('H2','CuO',1,1,'Cu',1),('Mg','SiO2',2,1,'Si',1)]);e={'Al':'2Al + Fe2O3 -> Al2O3 + 2Fe','CO':'Fe2O3 + 3CO -> 2Fe + 3CO2','H2':'CuO + H2 -> Cu + H2O','Mg':'SiO2 + 2Mg -> 2MgO + Si'}[m];AM['Si']=28;n=pk([.1,.2,.5,1,2,10,100]);mo=MM(ox);W=AM[o];u=n*mo>1000;q=f'{cn(n*mo/1000,4)} kg' if u else f'{cn(n*mo,4)} g';return QC(f'{e}. {q} of {ox} (M = {cn(mo,4)} g/mol) react. Find the mass of {o} (M = {cn(W,4)} g/mol) in g.',n*M*W,'g',[n*W if M>1 else 2*n*W,n*mo,n*M*W/1000 if u else n*M*mo],([f'{q} = {cn(n*mo,5)} g'] if u else [])+[f'n({ox}) = {cn(n*mo,5)} ÷ {cn(mo,4)} = {cn(n)} mol',f'n({o}) = {M} × {cn(n)} = {cn(n*M)} mol' if M>1 else f'n({o}) = {cn(n)} mol',f'm = {cn(n*M)} × {cn(W,4)} = {cn(n*M*W,5)} g'],k=5)
@gen
def qWk():
    o,r=pk([(('MnO4^-','Mn^2+'),('Fe^3+','Fe^2+')),(('Cr2O7^2-','Cr^3+'),('Fe^3+','Fe^2+')),(('MnO4^-','Mn^2+'),('CO2','C2O4^2-')),(('MnO4^-','Mn^2+'),('Cl2','Cl^-')),(('MnO4^-','Mn^2+'),('S','H2S'))]);e,N,*_=comb(o,r);a,b=N[o[0]],N[r[1]];C=pk([.01,.02,.05,.1]);v=pk([10,20,50,100]);n=C*v/1000;return QC(f'{e}. {v} mL of {o[0]} ({cn(C)} mol/L) react. How many moles of {r[1]} react?',n*b/a,'mol',[n,n*a/b,n*b],[f'n({o[0]}) = {cn(C)} × {cn(v/1000)} = {cn(n)} mol',f'n({r[1]}) = {cn(n)} × {b}'+(f' ÷ {a}' if a>1 else '')+f' = {cn(n*b/a)} mol'])
CUN.append({'k':7,'n':'Balance redox reactions','l':['Oxidation number','Redox or not?','Balance in acid','Balance in base','The oxidation number method','Disproportionation, full problems']})
les('7-1','''
What is the oxidation number of an element alone (Fe, O2, Cl2)? | 0 | +I ; −II ; its charge | No loss and no gain
What is the oxidation number of an ion like Al^3+? | +III | 0 ; −III ; +I | The charge of the ion
What is the oxidation number of O in most compounds? | −II | +II ; 0 ; −I | Only in peroxides (H2O2) it is −I
What is the oxidation number of H in most compounds? | +I | −I ; 0 ; +II | With a metal (NaH) it is −I
In a compound like H2SO4, what is the sum of all the oxidation numbers? | 0 | +VI ; the number of atoms ; 7 | The compound has no charge
''','qXs:8 qXn:9','''
In SO4^2-, what is the sum of all the oxidation numbers? | −2 | 0 ; +6 ; −8 | The charge of the ion
In H2O2, what is the oxidation number of O? | −I | −II ; 0 ; +I | A peroxide: 2(+1) + 2x = 0
''','qXn:14 qXc:5','''
In NaH, what is the oxidation number of H? | −I | +I ; 0 ; −II | A hydride: Na is +I
In NH4NO3, what are the oxidation numbers of the two N? | −III and +V | +V and +V ; −III and −III ; +I and +V | NH4^+: x + 4 = +1, x = −3 ; NO3^-: x − 6 = −1, x = +5
''','qXc:10 qXn:9','qXn qXn qXn qXn qXn qXn qXn',[
o_('Order Cl from the smallest oxidation number to the biggest.','Cl^- ; Cl2 ; ClO^- ; ClO2^- ; ClO3^- ; ClO4^-','−I, 0, +I, +III, +V, +VII'),
c_('Tap ALL where S is +VI.','H2SO4 ; SO3 ; SO4^2- ; KHSO4','SO2 ; H2S ; S','O is −II, H and K are +I'),
s_('Find the oxidation number of P in PO4^3-.','x + 4(−2) = −3 ; x − 8 = −3 ; x = +5, so +V'),
s_('Find the oxidation number of Cr in Cr2O7^2-.','2x + 7(−2) = −2 ; 2x − 14 = −2 ; 2x = 12: x = +6, so +VI')],
['# What is it?','The oxidation number (o.n.) says how many electrons an atom "lost" (+) or "gained" (−). We write it with I, II, III, IV, V, VI, VII.','# The rules','| an element alone: Fe, O2, Cl2, S || **0**','| an ion of one atom: Fe^2+, Cl^- || its **charge**','| O in a compound || **−II** (in a peroxide H2O2: −I)','| H in a compound || **+I** (with a metal, NaH: −I)','| Na, K, Li || +I','| Mg, Ca || +II','| Al || +III','# The sum','| a compound || the sum is **0**','| an ion || the sum is the **charge**','# Find x','H2SO4: we look for S.','- H is +1 (2 times), O is −2 (4 times) || 2(1)+x+4(−2)=0','- So || x−6=0\\ ⟹\\ x=+6','- We write || S:\\ +\\text{VI}','PO4^3- : we look for P.','- The sum is −3 || x+4(−2)=−3','- So || x=−3+8=+5','! In Cr2O7^2- there are **two** Cr: write 2x. 2x − 14 = −2, so x = +6.'])
les('7-2','''
How do we know that a reaction is redox? | an oxidation number changes | there is a gas ; there is a color ; there is water | Look at each element
The oxidation number goes up. What is it? | an oxidation | a reduction ; a dilution ; nothing | It loses electrons
The oxidation number goes down. What is it? | a reduction | an oxidation ; a combustion ; nothing | It gains electrons
Mg + O2 gives MgO. Which one is the reducing agent? | Mg | O2 ; MgO ; there is none | Mg goes from 0 to +II: it is oxidized
''','qYr:8 qYd:5 qYa:4','''
In 2SO2 + O2 -> 2SO3, which one is oxidized? | SO2 | O2 ; SO3 ; none | S goes from +IV to +VI
''','qYa:8 qYc:6 qYr:5','''
In C + O2 -> CO2, there is no ion. Is it a redox reaction? | yes, the electrons are moved a little (partial transfer) | no, because there is no ion ; no, because CO2 is a gas ; yes, because carbon is black | C: 0 → +IV ; O: 0 → −II
In ZnS + O2 -> ZnO + SO2, which element does not change? | Zn | S ; O ; all change | Zn is +II on the two sides
''','qYc:9 qYa:5 qYd:5','qYd qYd qYd qYd qYd qXn qXn',[
c_('Tap ALL the redox reactions.','2Na + Cl2 -> 2NaCl ; N2 + 3H2 -> 2NH3 ; 2Mg + CO2 -> 2MgO + C','Ag^+ + Cl^- -> AgCl ; H^+ + HO^- -> H2O ; SO3 + H2O -> H2SO4','Does an oxidation number change?'),
o_('Study a reaction.','Write the oxidation number over each element ; Find the two that change ; Up = oxidation: this reactant is the reducing agent ; Down = reduction: this reactant is the oxidizing agent ; Write the two couples Ox/Red','Numbers, change, agents, couples'),
s_('2H2S + 3O2 -> 2H2O + 2SO2. Find the agents and the couples.','S: −II → +IV, up: oxidation. H2S is the reducing agent ; O: 0 → −II, down: reduction. O2 is the oxidizing agent ; Couples: SO2/H2S and O2/H2O'),
s_('Is Ag^+ + Cl^- -> AgCl a redox reaction?','Ag: +I and +I. Cl: −I and −I ; No change: it is not a redox reaction')],
['# Look at the numbers','Write the oxidation number over each element, on the two sides.','| a number changes || **redox**','| nothing changes || not redox','# Example','= 2Mg+O2 -> 2MgO','| Mg || 0 → +II. It goes **up**: oxidation','| O || 0 → −II. It goes **down**: reduction','So Mg is the reducing agent. O2 is the oxidizing agent.','# Remember','| o.n. up ↗ || oxidation. This reactant is the **reducing** agent','| o.n. down ↘ || reduction. This reactant is the **oxidizing** agent','# The couples','Ox/Red: the **biggest** oxidation number first.','- Mg || MgO/Mg','- O || O2/MgO','# Not redox','- Precipitation || Ag^++Cl^- -> AgCl','- Acid and base || H^++HO^- -> H2O','! A formula with O2 alone, or a metal alone, that becomes a compound: always redox.'])
les('7-3','''
What do we balance first in a half-reaction? | the main atom (not O, not H) | O ; H ; the charge | Cr2O7^2- -> 2Cr^3+
How do we balance O? | add H2O | add O2 ; add HO^- ; add e^- | On the side that needs O
How do we balance H? | add H^+ | add H2 ; add H2O ; add e^- | In acid there is H^+
How do we balance the charge? | add e^- | add H^+ ; add H2O ; change the small numbers | It is the last step
''','qIw:12 qIe:5','''
MnO4^- -> Mn^2+. After O and H: MnO4^- + 8H^+ -> Mn^2+ + 4H2O. How many e^- do we add? | 5 on the left | 5 on the right ; 7 on the left ; 2 on the left | Left: 7+. Right: 2+ ; 7 − 5 = 2
''','qIe:8 qIz:5 qIw:6','''
Cr2O7^2- + 14H^+ + 6e^- -> 2Cr^3+ + 7H2O reacts with Fe^2+. How many Fe^2+ react with 1 Cr2O7^2-? | 6 | 1 ; 3 ; 14 | Each Fe^2+ gives 1 e^-
''','qIv:7 qIy:7 qIz:5','qIw qIw qIw qIw qIy qIy qIy',[
o_('Balance a half-reaction in acid.','Balance the main atom ; Balance O with H2O ; Balance H with H^+ ; Balance the charge with e^-','Atom, O, H, charge'),
s_('Balance in acid: MnO4^- + Cl^- -> Mn^2+ + Cl2.','MnO4^- + 8H^+ + 5e^- -> Mn^2+ + 4H2O (× 2) ; 2Cl^- -> Cl2 + 2e^- (× 5) ; 2MnO4^- + 10Cl^- + 16H^+ -> 2Mn^2+ + 5Cl2 + 8H2O'),
s_('Balance in acid: NO3^- + Al -> NH3 + Al^3+.','NO3^- + 9H^+ + 8e^- -> NH3 + 3H2O (× 3) ; Al -> Al^3+ + 3e^- (× 8) ; 3NO3^- + 8Al + 27H^+ -> 3NH3 + 8Al^3+ + 9H2O'),
s_('Balance in acid: C3H8O + MnO4^- -> C3H6O2 + Mn^2+.','C3H8O + H2O -> C3H6O2 + 4H^+ + 4e^- (× 5) ; MnO4^- + 8H^+ + 5e^- -> Mn^2+ + 4H2O (× 4) ; 5C3H8O + 4MnO4^- + 12H^+ -> 5C3H6O2 + 4Mn^2+ + 11H2O'),
s_('Balance in acid: NO2^- + Cr2O7^2- -> NO3^- + Cr^3+.','NO2^- + H2O -> NO3^- + 2H^+ + 2e^- (× 3) ; Cr2O7^2- + 14H^+ + 6e^- -> 2Cr^3+ + 7H2O ; 3NO2^- + Cr2O7^2- + 8H^+ -> 3NO3^- + 2Cr^3+ + 4H2O')],
['# One half: 4 steps','Cr2O7^2- -> Cr^3+','- 1. The main atom: 2 Cr || Cr2O7^2- -> 2Cr^3+','- 2. O: add H2O || Cr2O7^2- -> 2Cr^3++7H2O','- 3. H: add H^+ || Cr2O7^2-+14H^+ -> 2Cr^3++7H2O','- 4. The charge: add e^- || Cr2O7^2-+14H^++6e^- -> 2Cr^3++7H2O','Charge: left −2 + 14 = 12+. Right 6+. So 6 e^- on the left.','! Always this order: atom, O, H, charge.','# The other half','- Iron || Fe^2+ -> Fe^3++e^-','# Add the two','6 e^- on one side, 1 e^- on the other: multiply the second by 6.','= Cr2O7^2-+6Fe^2++14H^+\\\\ → 2Cr^3++6Fe^3++7H2O','# Check','| left || −2 + 12 + 14 = 24+','| right || 6 + 18 = 24+','# When H^+ is on the two sides','Cancel. For example 16H^+ on the left and 4H^+ on the right: write 12H^+ on the left. Do the same for H2O.'])
les('7-4','''
Which ion is in a basic medium? | HO^- | H^+ ; Cl^- ; Na^- | Base = HO^-
We balance in a basic medium. How do we start? | balance like in acid | add O2 ; put HO^- everywhere ; remove the water | Then we remove the H^+
How do we remove 4H^+ from the equation? | add 4HO^- on the two sides | add 4HO^- on one side ; delete them ; add 4e^- | The same thing on the two sides
H^+ and HO^- are on the same side. What do they give? | H2O | H2O2 ; O2 ; H2 | H^+ + HO^- -> H2O
''','qJh:9 qJs:8','''
There are 2H2O on the left and 4H2O on the right. What do we write? | 2H2O on the right | 6H2O on the right ; 2H2O on the left ; 4H2O on the right | Cancel 2 on each side
''','qJk:7 qJh:6 qJs:6','''
At the end, there is H^+ in the equation in a basic medium. What do we think? | there is a mistake | it is normal ; we need more e^- ; the reaction is not redox | In a base there is no H^+: we need HO^-
''','qJn:10 qJk:9','qJh qJh qJk qJk qJk qJk qIw',[
o_('Balance in a basic medium.','Balance the two halves like in acid ; Add them: the electrons cancel ; Add HO^- on the two sides, as many as the H^+ ; H^+ + HO^- become H2O ; Cancel the water that is on the two sides','Acid first, then HO^-'),
s_('Balance in base: MnO4^- + C2O4^2- -> MnO2 + CO3^2-.','MnO4^- + 4H^+ + 3e^- -> MnO2 + 2H2O (× 2) ; C2O4^2- + 2H2O -> 2CO3^2- + 4H^+ + 2e^- (× 3) ; Acid: 2MnO4^- + 3C2O4^2- + 2H2O -> 2MnO2 + 6CO3^2- + 4H^+ ; Add 4HO^-: 2MnO4^- + 3C2O4^2- + 4HO^- -> 2MnO2 + 6CO3^2- + 2H2O'),
s_('Balance in base: MnO4^- + I^- -> MnO2 + IO3^-.','MnO4^- + 4H^+ + 3e^- -> MnO2 + 2H2O (× 2) ; I^- + 3H2O -> IO3^- + 6H^+ + 6e^- ; Acid: 2MnO4^- + I^- + 2H^+ -> 2MnO2 + IO3^- + H2O ; Add 2HO^-: 2MnO4^- + I^- + H2O -> 2MnO2 + IO3^- + 2HO^-'),
s_('Balance in base: ClO^- + Cr(OH)4^- -> Cl^- + CrO4^2-.','ClO^- + 2H^+ + 2e^- -> Cl^- + H2O (× 3) ; Cr(OH)4^- -> CrO4^2- + 4H^+ + 3e^- (× 2) ; Acid: 3ClO^- + 2Cr(OH)4^- -> 3Cl^- + 2CrO4^2- + 2H^+ + 3H2O ; Add 2HO^-: 3ClO^- + 2Cr(OH)4^- + 2HO^- -> 3Cl^- + 2CrO4^2- + 5H2O')],
['# First, like in acid','Do all the steps with H^+ and H2O. Then remove the H^+.','# Remove the H^+','| 1 || Count the H^+. For example 14','| 2 || Add **14 HO^- on the two sides**','| 3 || H^+ + HO^- → H2O: 14 H2O','| 4 || Cancel the water that is on the two sides','# Example','- In acid || Cr2O7^2-+6Fe^2++14H^+\\\\ → 2Cr^3++6Fe^3++7H2O','- Add 14 HO^- on the two sides. On the left, 14 H2O || Cr2O7^2-+6Fe^2++14H2O\\\\ → 2Cr^3++6Fe^3++7H2O+14HO^-','- Cancel 7 H2O || Cr2O7^2-+6Fe^2++7H2O\\\\ → 2Cr^3++6Fe^3++14HO^-','# Check','| the charge || left −2 + 12 = 10+. Right 6 + 18 − 14 = 10+','! In a basic medium, the final equation has HO^- and **no** H^+.'])
les('7-5','''
In this method, what must be equal? | the total change up and the total change down | the masses ; the volumes ; the number of H2O | Electrons lost = electrons gained
Cr2O7^2- has 2 Cr. Each one goes from +VI to +III. What is the total change? | 6 | 3 ; 2 ; 12 | 2 × 3 = 6
Fe^2+ becomes Fe^3+. What is the change? | 1 | 2 ; 3 ; 5 | +II → +III
''','qQd:9 qQt:9','''
After the two first numbers, what do we balance? | O with H2O, then H and the charge with H^+ | the masses ; the electrons with e^- ; nothing | No e^- in this method
''','qQk:8 qQt:6 qQd:5','''
a × 5 = b × 2. What are a and b? | a = 2, b = 5 | a = 5, b = 2 ; a = 1, b = 1 ; a = 10, b = 4 | 2 × 5 = 5 × 2
''','qQb:11 qQk:8','qQd qQd qQt qQt qQb qQb qQb',[
o_('Balance with the oxidation numbers (acid).','Find the two elements that change ; Balance these atoms, then find each total change ; Write: a × change down = b × change up ; Put a and b ; O with H2O, then H and the charge with H^+','Change, total, a and b, H2O, H^+'),
s_('Balance Cr2O7^2- + Fe^2+ -> Cr^3+ + Fe^3+ in acid with the oxidation numbers.','Cr: +VI → +III, 2 atoms: 6. Fe: +II → +III: 1 ; a × 6 = b × 1: a = 1, b = 6 ; Cr2O7^2- + 6Fe^2+ -> 2Cr^3+ + 6Fe^3+ ; O: + 7H2O on the right. H: + 14H^+ on the left'),
s_('Balance MnO4^- + Fe^2+ -> Mn^2+ + Fe^3+ in acid with the oxidation numbers.','Mn: +VII → +II: 5. Fe: 1 ; a = 1, b = 5 ; MnO4^- + 5Fe^2+ + 8H^+ -> Mn^2+ + 5Fe^3+ + 4H2O')],
['# No half-reactions','Another way to have the same equation. We use only the oxidation numbers.','# Example','Cr2O7^2- + Fe^2+ -> Cr^3+ + Fe^3+','- 1. Cr: from +VI to +III, for 2 atoms || 2×3=6\\ \\text{(down)}','- 2. Fe: from +II to +III || 1\\ \\text{(up)}','- 3. Down = up || a×6=b×1\\ ⟹\\ a=1,\\ b=6','- 4. Put the numbers || Cr2O7^2-+6Fe^2+ -> 2Cr^3++6Fe^3+','- 5. O: add H2O || … -> 2Cr^3++6Fe^3++7H2O','- 6. H and the charge: add H^+ || Cr2O7^2-+6Fe^2++14H^+\\\\ → 2Cr^3++6Fe^3++7H2O','! Do not forget the number of atoms: Cr2O7^2- has 2 Cr, so the change is 2 × 3.','# Which method?','| the question says "half-reactions" || the method with e^-','| the question says "oxidation number" || this one','| the question says nothing || the one that you like'])
les('7-6','''
What is a disproportionation? | one species is oxidized and reduced | two metals react ; nothing changes ; a gas is formed | The same species goes up and down
3ClO^- -> ClO3^- + 2Cl^-. What happens to Cl? | it goes up in ClO3^- and down in Cl^- | it only goes up ; it only goes down ; it does not change | +I → +V and +I → −I
In a disproportionation, the species is in how many couples? | 2: Ox in one, Red in the other | 1 ; 3 ; 0 | ClO3^-/ClO^- and ClO^-/Cl^-
''','qWy:8 qXn:6 qYd:4','''
IO3^- + I^- -> I2 (acid). What is special? | the two reactants give the same product | one reactant is oxidized and reduced ; nothing changes ; it is a dissolution | IO3^-/I2 and I2/I^-
''','qWa:7 qWk:7 qWy:6','''
2Al + Fe2O3 -> Al2O3 + 2Fe. Which one is the oxidizing agent? | Fe2O3 | Al ; Al2O3 ; Fe | Fe goes from +III to 0
16 kg of Fe2O3 (160 g/mol) react with Al. How many moles of Al react? | 200 mol | 100 mol ; 20 mol ; 0.2 mol | n(Fe2O3) = 16 000 ÷ 160 = 100 mol ; n(Al) = 2 × 100
''','qWk:9 qWa:9','qWa qWa qWa qWk qWk qWk',[
c_('Tap ALL the reactions where one species is oxidized and reduced.','2H2O2 -> 2H2O + O2 ; 3ClO^- -> ClO3^- + 2Cl^- ; 2Cu^+ -> Cu^2+ + Cu','Zn + Cu^2+ -> Zn^2+ + Cu ; 2Mg + O2 -> 2MgO ; Ag^+ + Cl^- -> AgCl','One reactant, two different oxidation numbers after'),
s_('Show that 3ClO^- -> ClO3^- + 2Cl^- is a disproportionation.','Cl in ClO^-: +I. In ClO3^-: +V (up). In Cl^-: −I (down) ; ClO^- is Red in ClO3^-/ClO^-, and Ox in ClO^-/Cl^- ; The same species is oxidized and reduced'),
s_('Aluminum and rust: 2Al + Fe2O3 -> Al2O3 + 2Fe. 16 kg of Fe2O3 react. Find the mass of Fe (Fe 56, O 16).','M(Fe2O3) = 2 × 56 + 3 × 16 = 160 g/mol ; n = 16 000 ÷ 160 = 100 mol ; n(Fe) = 2 × 100 = 200 mol ; m = 200 × 56 = 11 200 g = 11.2 kg'),
s_('Balance IO3^- + I^- -> I2 in acid.','2IO3^- + 12H^+ + 10e^- -> I2 + 6H2O ; 2I^- -> I2 + 2e^- (× 5) ; 2IO3^- + 10I^- + 12H^+ -> 6I2 + 6H2O ; Divide by 2: IO3^- + 5I^- + 6H^+ -> 3I2 + 3H2O')],
['# Disproportionation','**One** species is oxidized **and** reduced.','= 3ClO^- -> ClO3^-+2Cl^-','| Cl in ClO^- || +I','| Cl in ClO3^- || +V: up, oxidation','| Cl in Cl^- || −I: down, reduction','ClO^- is in two couples:','| ClO3^-/ClO^- || here it is Red','| ClO^-/Cl^- || here it is Ox','# The opposite','Two species with the same element give **one** product.','= IO3^-+5I^-+6H^+ -> 3I2+3H2O','I2 is Red in IO3^-/I2 and Ox in I2/I^-.','! Many books call this one **comproportionation**. Some teachers say disproportionation for the two. In the exam, use the word of your teacher.','# A full problem','2Al + Fe2O3 -> Al2O3 + 2Fe. 16 kg of Fe2O3 react.','| Al || 0 → +III: oxidized. It is the reducing agent','| Fe || +III → 0: reduced. Fe2O3 is the oxidizing agent','- To grams || m=16×1000=16\\,000\\ \\text{g}','- The molar mass || M=2×56+3×16=160\\ \\text{g/mol}','- The moles || n(Fe2O3)=\\f{16\\,000}{160}=100\\ \\text{mol}','- The ratio || n(Fe)=2×100=200\\ \\text{mol}','- The mass || m(Fe)=200×56=11\\,200\\ \\text{g}'])
