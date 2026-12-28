# Physics, unit 28 Electric field (3 lessons), unit 29 Capacitors (3 lessons)
PUN+=[{'k':28,'n':'Electric field','l':['Force and field','Voltage and energy','A charge between two plates']},{'k':29,'n':'Capacitors','l':['Charge and energy','Series and parallel','The RC circuit']}]
F6=lambda x:m_(f'{x:.9f}'.rstrip('0').rstrip('.'))
sgn=lambda x:'+' if x>0 else '−'
@gen
def xaF():
    a,b,d_=ri(1,9),ri(1,9),pk([1,2,3,5,6,10,15,30]);x=90*a*b/d_**2;assert ok3(x*10);return QN(f'q₁ = {a} μC and q₂ = {b} μC, d = {d_} cm. The force (k = 9 × 10⁹):',x,'N',[90*a*b/d_ if d_!=1 else x*3,90*(a+b)/d_**2,x*100],['F = kq₁q₂ ÷ d²',f'9 × 10⁹ × {a} × 10⁻⁶ × {b} × 10⁻⁶ ÷ {FN(d_/100)}² = {FN(x)}'])
@gen
def xaE():
    q,d_=ri(1,20),pk([1,2,3,5,6,10,15,30]);x=90*q/d_**2;assert ok3(x*10);return QN(f'Q = {q} nC. The field at {d_} cm (k = 9 × 10⁹):',x,'kV/m',[90*q/d_ if d_!=1 else x*3,x*10,x/9],['E = kQ ÷ d²',f'9 × 10⁹ × {q} × 10⁻⁹ ÷ {FN(d_/100)}² = {FN(x*1000)} V/m'])
@gen
def xaQ():
    q,E_=ri(1,20)/2,ri(1,30);k=pk([0,1]);return QN([f'q = {FN(q)} μC in a field of {E_} kV/m. The force:',f'A charge of {FN(q)} μC feels {FN(q*E_)} mN. The field:'][k],[q*E_,E_][k],['mN','kV/m'][k],[[E_/q,q+E_],[q*q*E_,q*E_]][k],['F = qE (μC × kV/m = mN)',[f'{FN(q)} × {E_} = {FN(q*E_)}',f'{FN(q*E_)} ÷ {FN(q)} = {E_}'][k]])
@gen
def xaA():
    a,b=pk('+-'),pk('+-');x,y=ri(1,9),ri(1,9);c='they attract' if a!=b else 'they repel';m=lambda s,v:('−' if s=='-' else '+')+f'{v} μC';return f'q₁ = {m(a,x)} and q₂ = {m(b,y)}:[[S ~qq:{a},{b} 0]]',c,['they repel' if a!=b else 'they attract','no force','only one of them moves'],['Different signs' if a!=b else 'The same sign',c]
@gen
def xaD():
    s,q=pk([1,-1]),ri(1,9);k=pk([0,1]);a=['away from Q','to Q'][s<0];b=['away from Q','to Q'][s>0]
    if k==0:return f'Q = {sgn(s)}{q} nC. The field at M goes:[[S ~ef:{"+-"[s<0]} 0]]',a,[b,'⊥ to (QM)','nowhere: E = 0'],[f'Q {"> 0: away" if s>0 else "< 0: to the charge"}']
    t=pk([1,-1]);c='the same way as E' if t>0 else 'opposite to E';return f'A charge q = {sgn(t)}{q} μC is in a field E. The force on it is:',c,['opposite to E' if t>0 else 'the same way as E','⊥ to E','0'],['F = qE (vectors)',f'q {">" if t>0 else "<"} 0: {c}']
@gen
def xaR():
    p,q,r=pk(TRI);p,q=pk([(p,q),(q,p)]);k=pk([0,1,2]);x=[r,p+q,abs(p-q)][k];return QN(f'At M, E₁ = {p} kV/m and E₂ = {q} kV/m are {["perpendicular","in the same direction","opposite"][k]}. E = ?',x,'kV/m',[[p+q,abs(p-q)],[r,abs(p-q)],[r,p+q]][k],[[f'Pythagoras: √({p*p} + {q*q}) = {r}'],[f'{p} + {q} = {p+q}'],[f'{max(p,q)} − {min(p,q)} = {abs(p-q)}']][k])
@gen
def xaN():
    n_=ri(1,30);s=pk([1,-1]);return QN(f'A ball has {n_} × 10¹² electrons {"too many" if s<0 else "missing"} (e = 1.6 × 10⁻¹⁹ C). Its charge:',s*n_*.16,'μC',[-s*n_*.16,s*n_*1.6,s*n_/1.6],['q = ±n × e',f'{n_} × 10¹² × 1.6 × 10⁻¹⁹ = {FN(n_*.16)} × 10⁻⁶','Too many electrons: −' if s<0 else 'Electrons missing: +'])
TT('Xaf','The force','xaA xaF xaQ');TT('Xae','The field','xaD xaE');TT('Xar','Many charges','xaR');TT('Xan','q = ne','xaN')
# --- voltage
@gen
def xbU():
    d_,E_=pk([1,2,4,5,8,10,20,25]),ri(1,30);U=E_*10*d_;k=pk([0,1,2]);return QN([f'Two plates: U = {U} V, d = {d_} cm. E = ?',f'Two plates: E = {E_} kV/m, d = {d_} cm. U = ?',f'Two plates: U = {U} V, E = {E_} kV/m. d = ?'][k],[E_,U,d_][k],['kV/m','V','cm'][k],[[U*d_/1000,E_*10],[U/10,E_/d_*100],[d_*10,d_/2]][k],[['E = U ÷ d',f'{U} ÷ {FN(d_/100)} = {E_*1000} V/m'],['U = E × d',f'{E_*1000} × {FN(d_/100)} = {U}'],['d = U ÷ E',f'{U} ÷ {E_*1000} = {FN(d_/100)} m']][k])
@gen
def xbW():
    q,U=ri(1,20)*pk([1,-1]),ri(1,30)*10*pk([1,-1]);return QN(f'q = {FN(q)} μC goes from A to B. U<sub>AB</sub> = {FN(U)} V. The work of the electric force:',q*U/1000,'mJ',[-q*U/1000,q*U,U/q],['W = q × U<sub>AB</sub>',f'({FN(q)}) × ({FN(U)}) = {FN(q*U)} μJ = {FN(q*U/1000)} mJ'])
@gen
def xbA():
    a,b=ri(-20,30)*5,ri(-20,30)*5;assert a!=b and a and b;return QN(f'V<sub>A</sub> = {FN(a)} V and V<sub>B</sub> = {FN(b)} V. U<sub>AB</sub> = ?',a-b,'V',[b-a,a+b,b],['U<sub>AB</sub> = V<sub>A</sub> − V<sub>B</sub>',f'{FN(a)} − ({FN(b)}) = {FN(a-b)}'])
@gen
def xbP():
    E_,x=ri(1,30),ri(1,12);return QN(f'E = {E_} kV/m, uniform. M and N are {x} cm apart, along E (from M to N). U<sub>MN</sub> = ?',E_*10*x,'V',[-E_*10*x,E_*x,E_*1000],['U = E × MN, + in the direction of E',f'{E_*1000} × {FN(x/100)} = {E_*10*x}'])
@gen
def xbE():
    n_,U=pk([1,2]),ri(1,40)*25;s=pk([1,-1]);nm={(1,1):'A proton (+e)',(1,-1):'An electron (−e)',(2,1):'A helium nucleus (+2e)',(2,-1):'An SO₄²⁻ ion (−2e)'}[(n_,s)];return QN(f'{nm} goes from A to B, U<sub>AB</sub> = {U} V. The work of the electric force:',s*n_*U,'eV',[-s*n_*U,s*n_*U*1.6,s*U if n_==2 else 2*s*U],['W = qU, with q in e: eV',f'{sgn(s)}{n_} × {U} = {FN(s*n_*U)}'])
TT('Xbu','E = U ÷ d','xbU xbP');TT('Xbw','W = qU','xbW xbE');TT('Xbv','Potential','xbA')
# --- between plates
@gen
def xcM():
    m,E_=ri(1,30),pk([1,2,4,5,10,20,25,50,100]);q=m*10/E_;assert ok3(q*10);return QN(f'A small ball of {m} g floats between two flat plates, E = {E_} kV/m{g10}. The size of its charge:',q,'μC',[m/E_,m*E_*10,E_/m],['qE = mg',f'mg = {F6(m*10/1000)} N',f'q = {F6(m*10/1000)} ÷ {E_*1000} = {FN(q)} × 10⁻⁶ C'])
@gen
def xcV():
    v=ri(2,30);m,q=pk([1,2,4,5,10]),pk([1,2,4,5,10]);U=m*v*v/2/q*1000;assert U<=60000 and U==int(U);U=int(U);return QN(f'm = {m} g, q = {q} μC, from rest, only the electric force, U = {U} V. The speed at the end:',v,'m/s',[v*v,v/2,U/1000 if U/1000!=v else v*3],['½mv² = qU',f'qU = {F6(q*U/1e6)} J',f'v² = 2 × {F6(q*U/1e6)} ÷ {F6(m/1000)} = {v*v}: v = {v}'])
@gen
def xcA():
    m,q,E_=pk([1,2,4,5,10]),ri(1,12),ri(1,30);a=q*E_/m;return QN(f'm = {m} g, q = {q} μC, E = {E_} kV/m, no weight. a = ?',a,'m/s²',[a/10,q*E_,m*E_/q],['qE = ma',f'qE = {F6(q*E_/1000)} N',f'a = {F6(q*E_/1000)} ÷ {F6(m/1000)} = {FN(a)}'])
@gen
def xcN():
    n_=ri(1,20);return QN(f'A drop has the charge {FN(n_*1.6)} × 10⁻¹⁹ C (e = 1.6 × 10⁻¹⁹ C). How many e?',n_,'',[n_*1.6,n_/1.6,n_*2.56],['n = q ÷ e',f'{FN(n_*1.6)} ÷ 1.6 = {n_}'])
@gen
def xcT():
    m,q=pk([1,2,4,5,8,10]),pk([1,2,4,5]);t,nm=pk([(1,'45°'),(.75,'α (tan α = 0.75)'),(.5,'α (tan α = 0.5)'),(.2,'α (tan α = 0.2)')]);E_=m*10*t/q;assert ok3(E_*10);return QN(f'A ball ({m} g, {q} μC) hangs on a string in a horizontal field. The string makes {nm} with the vertical{g10}. E = ?',E_,'kV/m',[E_/10,m*10/q/t if t!=1 else 2*E_,m*10*q*t],['tan α = qE ÷ mg',f'qE = {FN(m/100)} × {FN(t)} = {F6(m*t/100)} N',f'E = {F6(m*t/100)} ÷ ({q} × 10⁻⁶) = {FN(E_*1000)} V/m'])
TT('Xcm','qE = mg','xcM xcN');TT('Xcv','½mv² = qU','xcV');TT('Xca','qE = ma','xcA');TT('Xct','A hanging ball','xcT')
# --- capacitor
@gen
def xdQ():
    C_,U=pk([1,2,4,5,10,20,50,100,200]),ri(1,30);k=pk([0,1,2]);Q=C_*U;return QN([f'C = {C_} μF, U = {U} V. Q = ?',f'C = {C_} μF, Q = {Q} μC. U = ?',f'Q = {Q} μC, U = {U} V. C = ?'][k],[Q,U,C_][k],['μC','V','μF'][k],[[C_/U,Q/10],[Q*C_,C_/Q if Q!=C_ else 3],[Q*U,U/Q]][k],[['Q = CU',f'{C_} × {U} = {Q}'],['U = Q ÷ C',f'{Q} ÷ {C_} = {U}'],['C = Q ÷ U',f'{Q} ÷ {U} = {C_}']][k])
@gen
def xdW():
    C_,U=pk([2,4,10,20,50,100,200]),ri(1,12)*5;x=C_*U*U/2000;assert ok3(x*10);return QN(f'C = {C_} μF, U = {U} V. The stored energy:',x,'mJ',[2*x,C_*U/1000,x*10],['W = ½CU²',f'0.5 × {C_} × {U*U} = {FN(x*1000)} μJ = {FN(x)} mJ'])
@gen
def xdI():
    I,t,C_=ri(1,20)/10,ri(2,30),pk([10,20,50,100,200,500]);return QN(f'A constant current of {FN(I)} mA charges a capacitor for {t} s. Q = ?',I*t,'mC',[I/t,t/I,I*t*10],['Q = I × t',f'{FN(I)} × {t} = {FN(I*t)}'])
@gen
def xdP():
    C_=ri(2,60)*2;w,f_,t=pk([('the distance d is 2 times bigger',.5,'C is like 1 ÷ d'),('the distance d is 2 times smaller',2,'C is like 1 ÷ d'),('the area S is 2 times bigger',2,'C is like S'),('the area S is 5 times bigger',5,'C is like S'),('we put glass, ε<sub>r</sub> = 7, not air',7,'C is like ε<sub>r</sub>'),('we put a plate of plastic, ε<sub>r</sub> = 3, not air',3,'C is like ε<sub>r</sub>')]);return QN(f'A flat capacitor has C = {C_} pF. Now {w}. C = ?',C_*f_,'pF',[C_/f_,C_,C_*f_*f_],[t,f'{C_} × {FN(f_)} = {FN(C_*f_)}'])
@gen
def xdS():
    d_,E_=pk([.1,.2,.5,1,2]),pk([3,5,10,20]);return QN(f'The field in the insulator must stay under {E_} kV/mm. d = {FN(d_)} mm. The biggest voltage:',E_*d_,'kV',[E_/d_,E_+d_,E_*d_*10],['U = E × d',f'{E_} × {FN(d_)} = {FN(E_*d_)}'])
TT('Xdq','Q = CU','xdQ xdI');TT('Xdw','½CU²','xdW');TT('Xdp','εS ÷ d','xdP xdS')
# --- groups
@gen
def xeP():
    a,b=ri(1,40),ri(1,40);c=pk([0,ri(1,20)]);L_=[a,b]+([c] if c else []);assert a!=b;return QN(f'In parallel: C = ?[[S ~pa:{",".join(f"{z}μF" for z in L_)} 0]]',sum(L_),'μF',[1/sum(1/z for z in L_),a*b,sum(L_)/len(L_)],['In parallel: we add','+'.join(map(str,L_)).replace('+',' + ')+f' = {sum(L_)}'])
@gen
def xeS():
    a,b=pk([(3,6),(6,12),(4,12),(10,15),(20,30),(10,40),(5,20),(2,2),(10,10),(20,20),(12,24),(30,60),(8,24),(6,3),(12,6),(30,20),(40,10),(15,30),(60,20),(12,36),(4,4),(6,6),(8,8),(30,30),(9,18),(14,35),(21,28)]);x=a*b/(a+b);return QN(f'In series: C = ?[[S ~se:{a}μF,{b}μF 0]]',x,'μF',[a+b,(a+b)/2,a*b],['1 ÷ C = 1 ÷ C₁ + 1 ÷ C₂',f'{a} × {b} ÷ ({a} + {b}) = {FN(x)}'])
@gen
def xeU():
    a,b=pk([(2,3),(1,2),(1,3),(1,4),(3,2),(2,1),(3,1),(4,1),(1,1),(3,5)]);f_=pk([1,2,5,10]);U=(a+b)*ri(1,8);x=U*b/(a+b);return QN(f'C₁ = {a*f_} μF and C₂ = {b*f_} μF in series under {U} V. The voltage of C₁:',x,'V',[U*a/(a+b) if a!=b else U,U/2 if a!=b else U/4,U],['The same Q: C₁U₁ = C₂U₂',f'C = {FN(a*b*f_/(a+b))} μF, Q = {FN(a*b*f_/(a+b)*U)} μC',f'U₁ = Q ÷ {a*f_} = {FN(x)}'])
@gen
def xeG():
    a,b,U=ri(1,12),ri(1,12),ri(2,30);x=a*U/(a+b);assert ok3(x*10);return QN(f'C₁ = {a} μF is charged under {U} V, then connected to C₂ = {b} μF (empty). The final voltage:',x,'V',[U/2 if a!=b else U,b*U/(a+b) if a!=b else U/4,U],['The charge stays: Q = C₁U, then in parallel',f'Q = {a*U} μC, C = {a+b} μF',f'U = {a*U} ÷ {a+b} = {FN(x)}'])
@gen
def xeM():
    a,b=pk([(3,6,),(6,12),(10,15),(20,30),(10,10),(20,20),(4,12)]);c=ri(1,20);s=a*b/(a+b);return QN(f'{a} μF and {b} μF are in series. This group is in parallel with {c} μF. C = ?',s+c,'μF',[a+b+c,s*c/(s+c),a+b-c if a+b!=c else 1],[f'Series: {a} × {b} ÷ {a+b} = {FN(s)}',f'Parallel: {FN(s)} + {c} = {FN(s+c)}'])
TT('Xep','Parallel','xeP');TT('Xes','Series','xeS xeU');TT('Xeg','Groups','xeM xeG')
# --- RC
@gen
def xfT():
    R,C_=pk([1,2,4,5,10,20,50,100]),pk([10,20,50,100,200,500,1000]);x=R*C_/1000;k=pk([0,1,2]);return QN([f'R = {R} kΩ, C = {C_} μF. τ = ?',f'τ = {FN(x)} s, R = {R} kΩ. C = ?',f'τ = {FN(x)} s, C = {C_} μF. R = ?'][k],[x,C_,R][k],['s','μF','kΩ'][k],[[x*1000,R/C_*100],[C_*10,x*R],[R*10,x*C_]][k],[['τ = RC',f'{R*1000} × {C_} × 10⁻⁶ = {FN(x)}'],['C = τ ÷ R',f'{FN(x)} ÷ {R*1000} = {FN(C_)} × 10⁻⁶'],['R = τ ÷ C',f'{FN(x)} ÷ ({C_} × 10⁻⁶) = {R*1000}']][k])
@gen
def xfG():
    E_,t,k=pk([6,8,10,12,20]),pk([1,2,3,4,5]),pk('cd');j=pk([0,1]);return QN([f'τ of this circuit:[[S ~rc:{E_},{t},{k} 0]]',f'The voltage of the {"battery" if k=="c" else "capacitor at the start"}:[[S ~rc:{E_},{t},{k} 0]]'][j],[t,E_][j],['s','V'][j],[[5*t,E_,t/2],[E_*.63,E_/2,t]][j],[[('63' if k=='c' else '37')+f'% of {E_} V = {FN(round(E_*(.63 if k=="c" else .37),2))} V',f'We read t = {t} s'],['The final voltage' if k=='c' else 'The voltage at t = 0',f'{E_} V']][j])
@gen
def xfP():
    E_=ri(1,30)*2;k=pk('cd');p=.63 if k=='c' else .37;return QN(f'E = {E_} V, {"charging" if k=="c" else "discharging from E"}. The voltage of the capacitor at t = τ:',E_*p,'V',[E_*(1-p),E_/2,E_],[f'At τ: {"63" if k=="c" else "37"}%',f'{FN(p)} × {E_} = {FN(E_*p)}'])
@gen
def xfI():
    E_,R=ri(1,30)*2,pk([1,2,4,5,10,20]);u=pk([0,0,round(E_*.5,1),E_]);x=(E_-u)/R;return QN(f'Charging: E = {E_} V, R = {R} kΩ. When u<sub>C</sub> = {FN(u)} V, i = ?',x,'mA',[E_/R if u else 0,(E_+u)/R if u else E_*R,u/R if u else E_],['E = Ri + u<sub>C</sub>',f'i = ({E_} − {FN(u)}) ÷ {R} = {FN(x)}'])
@gen
def xfF():
    t=pk([.1,.2,.4,.5,1,2,3,4,5,6,8,10,12,20,25,30]);k=pk([0,1]);return QN([f'τ = {FN(t)} s. The capacitor is charged after about:',f'The capacitor is charged after about {FN(5*t)} s. τ = ?'][k],[5*t,t][k],'s',[[t,2*t],[25*t,t/2]][k],['Finished at about 5τ',[f'5 × {FN(t)} = {FN(5*t)}',f'{FN(5*t)} ÷ 5 = {FN(t)}'][k]])
@gen
def xfL():
    C_=pk([1,2,4,5,10]);a=ri(3,12);b=ri(0,a-1);x=C_*(a*a-b*b)/2;return QN(f'C = {C_} F goes from {a} V to {b} V. The energy it gives:',x,'J',[C_*(a-b)**2/2 if b else C_*a*a,C_*(a-b),C_*a*a/2 if b else C_*a],['W = ½C(U₁² − U₂²)',f'0.5 × {C_} × ({a*a} − {b*b}) = {FN(x)}'])
TT('Xft','τ = RC','xfT xfF');TT('Xfg','Read the graph','xfG xfP');TT('Xfi','The current','xfI');TT('Xfl','Energy','xfL')
QS={**QS,'physics-28-1':[(r"""
Xaf | Two charges of the same sign: | repel | attract ; do nothing ; disappear | + + or − −
Xaf | The distance is 2 times bigger. F is: | 4 times smaller | 2 times smaller ; the same ; 4 times bigger | d²
Xae | The unit of E: | V/m | V ; N ; C/m | Also N/C
Xae | The field of a positive charge goes: | away from it | to it ; around it ; nowhere | A + test charge is pushed away
""",[('xaA',5),('xaQ',6),('xaD',6)]),(r"""
Xaf | $\vec F=q\vec E$ with q < 0. F is: | opposite to E | along E ; ⊥ to E ; 0 | The sign − turns the vector
Xaf | Coulomb: F = ? | $k\f{|q_1q_2|}{d^2}$ | $k\f{|q_1q_2|}{d}$ ; $k|q_1q_2|d^2$ ; $k\f{|q_1+q_2|}{d^2}$ | k = 9 × 10⁹
Xar | Two equal + charges. E at the middle: | 0 | 2E₁ ; E₁ ; the biggest | Two equal and opposite vectors
""",[('xaE',7),('xaF',7),('xaN',4)]),(r"""
Xar | + at A and − at B. At the middle, the two fields are: | in the same direction | opposite ; ⊥ ; 0 | Away from +, to −: both go from A to B
Xaf | q₁ and q₂ are 2 times bigger, each. F is: | 4 times bigger | 2 times bigger ; the same ; 8 times bigger | 2 × 2
Xaf | A big and a small charge. The bigger force is on: | none: the two are equal | the big one ; the small one ; the + one | Action and reaction
""",[('xaR',10),('xaF',4),('xaE',4)])],
'physics-28-2':[(r"""
Xbu | Between two flat plates, E is: | uniform | stronger in the middle ; 0 ; circular | The same everywhere
Xbu | E between the plates goes from: | + to − | − to + ; left to right always ; nowhere | To the smaller potential
Xbv | U<sub>AB</sub> = ? | V<sub>A</sub> − V<sub>B</sub> | V<sub>B</sub> − V<sub>A</sub> ; V<sub>A</sub> + V<sub>B</sub> ; V<sub>A</sub> × V<sub>B</sub> | First minus second
Xbv | A plate is earthed. Its potential: | 0 V | 220 V ; the biggest ; we cannot know | The earth is the level 0
""",[('xbU',9),('xbA',8)]),(r"""
Xbw | The work of the electric force from A to B: | qU<sub>AB</sub> | qE ; q ÷ U<sub>AB</sub> ; qV<sub>A</sub> | It needs only the two ends
Xbw | 1 eV = ? | 1.6 × 10⁻¹⁹ J | 1 J ; 1.6 × 10¹⁹ J ; 9 × 10⁹ J | The energy of one e under 1 V
Xbv | The potential energy of q at A: | qV<sub>A</sub> | qE ; mgV<sub>A</sub> ; V<sub>A</sub> ÷ q | ΔE<sub>p</sub> = −W
""",[('xbW',8),('xbP',5),('xbE',5)]),(r"""
Xbw | W > 0 for the electric force. The potential energy: | goes down | grows ; is constant ; is 0 | ΔE<sub>p</sub> = −W
Xbu | M and N are on a line ⊥ to E. U<sub>MN</sub> = ? | 0 | E × MN ; −E × MN ; E | The same potential
Xbw | Na⁺ from A to B, U<sub>AB</sub> = 100 V. ΔE<sub>p</sub> = ? | −100 eV | 100 eV ; −200 eV ; 0 | W = +100 eV
Xbw | A free electron goes to: | the + plate | the − plate ; the earth ; nowhere | F is opposite to E
""",[('xbE',7),('xbW',6),('xbP',4)])],
'physics-28-3':[(r"""
Xcm | A ball floats between two plates. Then: | qE = mg | qE = 0 ; q = m ; E = g | Two equal and opposite forces
Xcm | E goes up and the ball floats. The sign of q: | + | − ; 0 ; we cannot know | The force must go up, along E
Xcm | E goes down and the ball floats. The sign of q: | − | + ; 0 ; we cannot know | The force must go up, opposite to E
Xcv | From rest, a charge gets the kinetic energy: | qU | qE ; mgh ; U ÷ q | The theorem: ½mv² = W
""",[('xcM',9),('xcN',8)]),(r"""
Xcv | v = ? (from rest, voltage U) | $\r{\f{2qU}{m}}$ | $\f{2qU}{m}$ ; $\r{\f{qU}{m}}$ ; $\r{\f{2m}{qU}}$ | ½mv² = qU
Xca | In a uniform field (no weight), from rest, the motion is: | a line, uniformly accelerated | uniform ; a circle ; decelerated | F is constant
Xct | The angle of the string: tan α = ? | $\f{qE}{mg}$ | $\f{mg}{qE}$ ; $qE×mg$ ; $\f{E}{g}$ | The horizontal force over the vertical one
""",[('xcV',9),('xcA',9)]),(r"""
Xcm | Millikan found that q is always: | n × e, n a whole number | any number ; e ÷ n ; positive | The charge comes in pieces
Xcv | U is 4 times bigger. The final speed is: | 2 times bigger | 4 times bigger ; the same ; 16 times bigger | v² is like U
Xcv | From rest, at the middle of the plates, v is: | v(end) ÷ √2 | v(end) ÷ 2 ; v(end) ÷ 4 ; v(end) | Half of U: v² is half
Xcm | The weight of an electron is usually: | much smaller than qE | equal to qE ; much bigger ; exactly 0 | We forget it
""",[('xcT',8),('xcV',5),('xcA',4)])],
'physics-29-1':[(r"""
Xdq | The charge of a capacitor: | Q = CU | Q = C ÷ U ; Q = U ÷ C ; Q = ½CU | C in farads
Xdq | The plate A has +Q. The plate B has: | −Q | +Q ; 0 ; −2Q | The total is 0
Xdw | The stored energy: | ½CU² | CU ; CU² ; ½CU | In J
Xdq | 1 μF = ? | 10⁻⁶ F | 10⁻³ F ; 10⁻⁹ F ; 10⁶ F | nF: 10⁻⁹, pF: 10⁻¹²
""",[('xdQ',10),('xdI',7)]),(r"""
Xdw | U is 2 times bigger. The energy is: | 4 times bigger | 2 times bigger ; the same ; 8 times bigger | U²
Xdw | With Q and C, the energy is: | $\f{Q^2}{2C}$ | $\f{Q}{2C}$ ; $2CQ^2$ ; $\f{C}{2Q^2}$ | Put U = Q ÷ C in ½CU²
Xdp | A flat capacitor: C = ? | $ε_0ε_r\f{S}{d}$ | $ε_0ε_r\f{d}{S}$ ; $ε_0Sd$ ; $\f{S}{ε_0d}$ | Big area, small distance
""",[('xdW',9),('xdP',9)]),(r"""
Xdp | <b>Isolated</b> capacitor, d is 2 times bigger. What stays the same? | Q | U ; C ; the energy | The charge cannot leave
Xdp | Isolated, d is 2 times bigger. The energy is: | 2 times bigger | 2 times smaller ; the same ; 4 times bigger | Q² ÷ 2C with C ÷ 2: our hand gives the energy
Xdp | <b>On the battery</b>, d is 2 times bigger. Q is: | 2 times smaller | 2 times bigger ; the same ; 0 | U is constant, C ÷ 2
Xdq | 0.3 mA for 20 s charges C = 10 μF. U = ? | 600 V | 60 V ; 6 V ; 6000 V | Q = 0.3 × 20 = 6 mC ; 0.006 ÷ 0.00001 = 600
""",[('xdS',6),('xdP',5),('xdW',6)])],
'physics-29-2':[(r"""
Xep | In parallel, the same for all: | U | Q ; C ; W | They have the same two ends
Xes | In series, the same for all: | Q | U ; C ; W | The charge goes from one to the next
Xep | In parallel: C = ? | C₁ + C₂ | $\f{C_1C_2}{C_1+C_2}$ ; C₁ × C₂ ; C₁ − C₂ | We add
Xes | In series, C is: | smaller than each one | bigger than each one ; the sum ; the middle | 1 ÷ C = 1 ÷ C₁ + 1 ÷ C₂
""",[('xeP',9),('xeS',8)]),(r"""
Xes | Two equal C in series give: | C ÷ 2 | 2C ; C ; C² | C × C ÷ 2C
Xes | In series, the biggest voltage is on: | the smallest C | the biggest C ; the first one ; all the same | U = Q ÷ C
Xep | We add C in parallel. For resistors we add: | in series | in parallel too ; never ; in the two cases | R: we add in series. C: we add in parallel
""",[('xeU',9),('xeM',9)]),(r"""
Xeg | We connect a charged C₁ to an empty C₂. What is kept? | the total charge | the energy ; the voltage of C₁ ; nothing | Some energy becomes heat
Xeg | C charged at U, then with the same empty C. The energy is now: | half | the same ; a quarter ; double | U ÷ 2 on 2C: ½ × 2C × U² ÷ 4
Xeg | Two charged capacitors, + with −. The total charge: | |Q₁ − Q₂| | Q₁ + Q₂ ; Q₁ × Q₂ ; always 0 | The opposite charges cancel
Xes | A metal sheet (very thin) in the middle of a flat capacitor. C is: | the same | 2 times bigger ; 2 times smaller ; 0 | Two of 2C in series: C
""",[('xeG',10),('xeU',4),('xeM',3)])],
'physics-29-3':[(r"""
Xft | τ = ? | RC | R ÷ C ; C ÷ R ; R + C | In seconds
Xfg | Charging. At t = τ, u<sub>C</sub> is: | 63% of E | 37% of E ; 50% of E ; 100% of E | 0.63E
Xfg | Discharging. At t = τ, u<sub>C</sub> is: | 37% of the start | 63% of the start ; 50% of the start ; 0 | 0.37U₀
Xft | The charge is finished at about: | 5τ | τ ; 2τ ; 100τ | More than 99%
""",[('xfT',8),('xfF',4),('xfG',5)]),(r"""
Xfi | At the end of the charge, i = ? | 0 | E ÷ R ; the biggest ; E × R | u<sub>C</sub> = E, so Ri = 0
Xfi | At the start of the charge, i = ? | E ÷ R | 0 ; E × R ; C ÷ R | u<sub>C</sub> = 0
Xft | For a faster charge: | take a smaller R | take a bigger R ; take a bigger C ; wait | τ = RC
""",[('xfI',9),('xfP',9)]),(r"""
Xft | R is 2 times bigger. The final voltage: | is the same | 2 times bigger ; 2 times smaller ; 0 | Only τ changes: slower
Xft | The same R, three curves. The slowest curve has: | the biggest C | the smallest C ; the biggest E ; no C | τ = RC
Xfl | A flash gives 90 J in 0.001 s. The power: | 90 kW | 90 W ; 0.09 W ; 9 kW | 90 ÷ 0.001 = 90000
Xfl | In the discharge in R, the energy becomes: | heat | light only ; motion ; nothing | Joule effect
""",[('xfL',9),('xfT',4),('xfG',4)])]}
WX['physics-28-1']=[WG('xaF',1),WG('xaE',2),WG('xaQ',3),WG('xaR',4),WG('xaN',5),
g_('Match.','two + charges ; a + and a − ; E of a − charge ; F on q < 0','repel ; attract ; goes to the charge ; opposite to E','Signs first'),
c_('Tap ALL the ways to make F between two charges bigger.','put them closer ; take a bigger q₁ ; take a bigger q₂','put them farther ; change the two signs ; put them in water','F = k|q₁q₂| ÷ d²'),
o_('Find E at M with two charges.','Find E₁ (size) ; Draw E₁: away from +, to − ; The same for E₂ ; Add the two vectors','Size, arrow, then the sum'),
P2('Q₁ = +2 nC at A, Q₂ = −2 nC at B, AB = 6 cm. M is the middle. Find E₁ and E (kV/m).',[('E₁ =',20),('E =',40)],'9 × 10⁹ × 2 × 10⁻⁹ ÷ 0.03² = 20000 V/m ; The same direction: 20 + 20 = 40'),
s_('A has 10¹² electrons too many and B has 5 × 10¹² missing. d = 10 cm. Find the charges and the force.','q(A) = −0.16 μC, q(B) = +0.8 μC ; F = 9 × 10⁹ × 0.16 × 10⁻⁶ × 0.8 × 10⁻⁶ ÷ 0.01 = 0.115 N ; They attract'),
s_('In the last question A (20 g) hangs on a string. Find the angle (g = 9.8).','tan α = F ÷ mg = 0.115 ÷ 0.196 = 0.587 ; α = 30.4°'),
s_('A square ABCD: the same + charge at A and at C. What is E at the center?','The center is at the same distance from A and C ; The two fields are equal and opposite ; E = 0')]
WX['physics-28-2']=[WG('xbU',1),WG('xbW',2),WG('xbA',3),WG('xbP',4),WG('xbE',5),
g_('Match the letter and the unit.','E ; U ; W ; q','V/m ; V ; J ; C','W = qU and E = U ÷ d'),
c_('A proton leaves the + plate from rest. Tap ALL that is true.','it goes to the − plate ; W > 0 ; its kinetic energy grows','its potential energy grows ; it stays there ; W = 0','F is along E'),
o_('Find the work on a charge between two points.','Find $V_A$ and $V_B$ ; $U_{AB}=V_A−V_B$ ; $W=qU_{AB}$, with the sign of q','Potentials, voltage, work'),
P2('E = 12 kV/m from A to B, d = 10 cm. B is earthed. M is 2 cm from A. Find $U_{AB}$ and $V_M$.',[('$U_{AB}=$',1200),('$V_M=$',960)],'12000 × 0.1 = 1200 V ; M is 8 cm from B: 12000 × 0.08 = 960 V'),
s_('Na⁺ goes from A to B with $U_{AB}$ = 100 V. Find W in eV and in J, and the change of the potential energy.','W = +1 × 100 = 100 eV ; 100 × 1.6 × 10⁻¹⁹ = 1.6 × 10⁻¹⁷ J ; ΔE = −100 eV'),
s_('The same question for SO₄²⁻.','q = −2e: W = −200 eV = −3.2 × 10⁻¹⁷ J ; ΔE = +200 eV'),
s_('Show that E = U ÷ d between two plates.','W = F × d = qE × d ; W = qU ; qEd = qU, so E = U ÷ d')]
WX['physics-28-3']=[WG('xcM',1),WG('xcV',2),WG('xcA',3),WG('xcT',4),WG('xcN',5),
g_('Match the case and the equation.','it floats ; from rest, voltage U ; the acceleration ; a hanging ball','qE = mg ; ½mv² = qU ; qE = ma ; tan α = qE ÷ mg','Forces or energy'),
c_('The + plate is on top. A drop floats. Tap ALL that is true.','E goes down ; the electric force goes up ; q < 0','q > 0 ; there is no weight ; E goes up','F = qE, opposite to E'),
o_('Find the charge of a floating drop.','E = U ÷ d ; The forces: mg down, qE up ; qE = mg ; q = mgd ÷ U ; Put the sign','Field, forces, equal, q, sign'),
P2('A ball of 0.01 g floats, U = 10 kV, d = 4 cm (g = 10). Find E (kV/m) and |q| (nC).',[('E =',250),('q =',.4)],'10 ÷ 0.04 = 250 kV/m ; 10⁻⁴ ÷ 250000 = 4 × 10⁻¹⁰ C = 0.4 nC'),
s_('A helium nucleus (6.64 × 10⁻²⁷ kg, 3.2 × 10⁻¹⁹ C) is stopped by 1330 V. Find its first speed.','0 − ½mv² = −qU ; v² = 2 × 3.2 × 10⁻¹⁹ × 1330 ÷ (6.64 × 10⁻²⁷) = 1.28 × 10¹¹ ; v = 3.58 × 10⁵ m/s'),
s_('In the last question, find its speed at the middle.','Half of the voltage: 665 V ; v² = 1.28 × 10¹¹ ÷ 2 = 6.4 × 10¹⁰ ; v = 2.53 × 10⁵ m/s'),
s_('A drop: m = 2.4 × 10⁻¹⁴ kg, U = 147 V, d = 0.5 cm (g = 9.8). Find q and n = q ÷ e.','q = mgd ÷ U = 2.4 × 10⁻¹⁴ × 9.8 × 0.005 ÷ 147 = 8 × 10⁻¹⁸ C ; n = 8 × 10⁻¹⁸ ÷ (1.6 × 10⁻¹⁹) = 50')]
WX['physics-29-1']=[WG('xdQ',1),WG('xdW',2),WG('xdI',3),WG('xdP',4),WG('xdS',5),
g_('Match.','Q ; W ; C of a flat capacitor ; a constant current','CU ; ½CU² ; $ε_0ε_r\\f{S}{d}$ ; Q = It','Four formulas'),
c_('Tap ALL the ways to make C bigger.','bigger plates ; plates closer ; glass between the plates','a bigger voltage ; a bigger charge ; plates farther','C does not depend on U'),
o_('d becomes 2 times bigger, isolated capacitor. Find the new energy.','Isolated: Q does not change ; C becomes C ÷ 2 ; W = Q² ÷ 2C ; So W is 2 times bigger','Q first'),
P2('C = 0.2 mF under 12 V. Find Q (mC) and W (mJ).',[('Q =',2.4),('W =',14.4)],'0.2 × 12 = 2.4 mC ; 0.5 × 0.2 × 144 = 14.4 mJ'),
s_('Then it is isolated and d is 2 times bigger. Find C, Q, U and W.','C = 0.1 mF ; Q = 2.4 mC (it cannot leave) ; U = 2.4 ÷ 0.1 = 24 V ; W = 0.5 × 0.1 × 576 = 28.8 mJ'),
s_('Where does the extra energy come from?','The two plates attract each other ; To pull them apart we work ; This work is stored: 28.8 − 14.4 = 14.4 mJ'),
s_('A flat capacitor: square of side 2 cm, d = 0.2 mm, air. Find C ($ε_0$ = 8.84 × 10⁻¹²).','S = 4 × 10⁻⁴ m² ; C = 8.84 × 10⁻¹² × 4 × 10⁻⁴ ÷ (2 × 10⁻⁴) = 1.77 × 10⁻¹¹ F = 17.7 pF')]
WX['physics-29-2']=[WG('xeP',1),WG('xeS',2),WG('xeM',3),WG('xeU',4),WG('xeG',5),
g_('Match.','parallel: the same ; series: the same ; parallel: C ; series: 1 ÷ C','U ; Q ; the sum of the C ; the sum of the 1 ÷ C','Two groups, two rules'),
c_('2 μF and 3 μF in series under 50 V. Tap ALL that is true.','C = 1.2 μF ; each one has 60 μC ; the 2 μF has 30 V','C = 5 μF ; each one has 25 V ; the 3 μF has more charge','Q = 1.2 × 50 = 60'),
o_('Find the charges in a big group.','Find C of the small groups ; Find C of all ; Q = CU ; Go back: the same Q in series, the same U in parallel','Go in, then come back'),
P2('20 μF in series with 30 μF, under 36 V. Find C (μF) and Q (μC).',[('C =',12),('Q =',432)],'20 × 30 ÷ 50 = 12 ; 12 × 36 = 432'),
s_('C = 12 μF at 10 V is connected to an empty 60 μF. Find the final voltage and the lost energy.','Q = 120 μC ; U = 120 ÷ 72 = 1.67 V ; Before: 0.5 × 12 × 100 = 600 μJ ; After: 120² ÷ (2 × 72) = 100 μJ ; Lost: 500 μJ'),
s_('C₁ = 6 μF (1.5 mC) and C₂ = 2 μF (2 mC). We join + with +. Find U.','Q = 3.5 mC, C = 8 μF ; U = 3500 ÷ 8 = 437.5 V'),
s_('The same capacitors, + with −. Find U.','Q = 2 − 1.5 = 0.5 mC ; U = 500 ÷ 8 = 62.5 V')]
WX['physics-29-3']=[WG('xfT',1),WG('xfI',2),WG('xfP',3),WG('xfG',4),WG('xfL',5),
g_('Charging. Match the time and the values.','t = 0 ; t = τ ; t > 5τ','$u_C$ = 0, i = E ÷ R ; $u_C$ = 0.63E ; $u_C$ = E, i = 0','The start, the middle, the end'),
c_('We take a bigger R. Tap ALL that is true.','τ is bigger ; the first current is smaller ; the charge is slower','the final voltage is bigger ; the final energy is bigger ; C changes','E and C fix the end'),
o_('Find C with the graph.','Read E: the final voltage ; Find 0.63 × E ; Read the time: it is τ ; C = τ ÷ R','E, 63%, τ, C'),
P2('E = 6 V, R = 2 kΩ. $u_C$ is 3.78 V at t = 6 s. Find τ (s) and C (mF).',[('τ =',6),('C =',3)],'3.78 ÷ 6 = 0.63: τ = 6 s ; 6 ÷ 2000 = 0.003 F = 3 mF'),
s_('E = 12 V, R = 50 kΩ, C = 500 mF. Find τ and the first current. Is it fast?','τ = 50000 × 0.5 = 25000 s: about 7 hours, very slow ; i = 12 ÷ 50 = 0.24 mA ; For a faster charge: a smaller R'),
s_('A capacitor of 1 F goes from 9 V to 4.6 V in a motor. It lifts 25 g by 1.6 m (g = 10). Find the two energies.','W = 0.5 × 1 × (81 − 21.16) = 29.9 J ; mgh = 0.025 × 10 × 1.6 = 0.4 J ; Most of the energy becomes heat'),
s_('A flash: C = 1.3 F, E = 12 V. The discharge takes 0.001 s. Find W and the power.','W = 0.5 × 1.3 × 144 = 93.6 J ; P = 93.6 ÷ 0.001 = 93600 W: the battery alone cannot give this')]
MD['physics-28-1']=['# Charges','The smallest charge is e = 1.6 × 10⁻¹⁹ C.','| electrons too many || q = −n × e','| electrons missing || q = +n × e','# The force of Coulomb','= F=k\\f{|q_1q_2|}{d^2}\\qquad k=9×10^9','@ kqq','! d is squared, and in metres.','# The field','A charge Q changes the space around it. This is the field E, in V/m.','= E=k\\f{|Q|}{d^2}','| Q > 0 || E goes **away** from Q','| Q < 0 || E goes **to** Q','[[S ~ef:+ 0]]','# The force in a field','= \\vec F=q\\vec E','| q > 0 || F along E','| q < 0 || F opposite to E','# Two charges','Draw the two arrows at M, then add.','- Same direction || E=E_1+E_2','- Opposite || E=|E_1−E_2|','- Perpendicular || E=\\r{E_1^2+E_2^2}','# Example','Q = 2 nC, d = 3 cm.','- E || \\f{9×10^9×2×10^{−9}}{0.03^2}=20000\\ \\text{V/m}']
MD['physics-28-2']=['# Two plates','[[S ~pt:+ 0]]','Between the plates the field is **uniform**. It goes from + to −.','= E=\\f{U}{d}','! d in metres: 4 cm = 0.04 m.','# Potential','Each point has a potential V, in volts.','= U_{AB}=V_A−V_B','| the earth || V = 0','| along E || V goes down','@ kvp','# The work','From A to B, the electric force gives:','= W=q\\,U_{AB}','With the sign of q. The path does not count.','- The potential energy || E_p=qV,\\quad ΔE_p=−W','# A small unit: eV','For one proton and 1 V: 1 eV = 1.6 × 10⁻¹⁹ J.','- Na⁺, 100 V || W=100\\ \\text{eV}','- SO₄²⁻, 100 V || W=−200\\ \\text{eV}','# Between two points','M and N along E, 6 cm apart, E = 12 kV/m.','- U || 12000×0.06=720\\ \\text{V}','⊥ to E: U = 0.']
MD['physics-28-3']=['# It floats','@ kfl','Here E goes up and q > 0. Two forces: mg goes down, qE goes up.','= |q|E=mg','| E goes up || q > 0','| E goes down || q < 0','! First find E = U ÷ d. Then q.','# Millikan','He measured many drops. q was always **n × e**, with n a whole number.','# From rest: energy','= \\f{1}{2}mv^2=qU','- So || v=\\r{\\f{2qU}{m}}','- 2 g, 4 μC, 9000 V || qU=0.036\\ \\text{J}','- v || \\r{\\f{2×0.036}{0.002}}=6\\ \\text{m/s}','# The acceleration','= a=\\f{qE}{m}','The force is constant: a line, uniformly accelerated.','# A ball on a string','The field is horizontal.','= \\tan α=\\f{qE}{mg}']
MD['physics-29-1']=['# Two plates that keep charges','One plate has +Q, the other has −Q.','= Q=C×U','| C || the capacitance, in F','| μF, nF, pF || 10⁻⁶, 10⁻⁹, 10⁻¹² F','- With a constant current || Q=I×t','# The energy','= W=\\f{1}{2}CU^2=\\f{Q^2}{2C}','# Example','C = 50 μF, U = 20 V.','- Q || 50×20=1000\\ \\text{μC}=10^{−3}\\ \\text{C}','- W || \\f{1}{2}×50×10^{−6}×400=0.01\\ \\text{J}','# A flat capacitor','= C=ε_0ε_r\\f{S}{d}','| big plates || bigger C','| plates closer || bigger C','| glass, plastic || bigger C (× $ε_r$)','# d changes: what stays the same?','| isolated || **Q** stays','| on the battery || **U** stays','@ kcp','! Ask this question first. The two cases give different answers.','# Too much voltage','If E = U ÷ d is too big, a spark goes through and the capacitor breaks.']
MD['physics-29-2']=['# In parallel','[[S ~pa:C₁,C₂ 0]]','The same **U**.','= C=C_1+C_2','# In series','[[S ~se:C₁,C₂ 0]]','The same **Q**.','= \\f{1}{C}=\\f{1}{C_1}+\\f{1}{C_2}','- For two || C=\\f{C_1C_2}{C_1+C_2}','! For resistors it is the opposite.','@ ksp','# Example: series','2 μF and 3 μF under 50 V.','- C || \\f{2×3}{5}=1.2\\ \\text{μF}','- Q || 1.2×50=60\\ \\text{μC, for each one}','- U₁ || \\f{60}{2}=30\\ \\text{V}','- U₂ || \\f{60}{3}=20\\ \\text{V}','The small C takes the big voltage.','# Connect a full one to an empty one','The total charge stays.','- 12 μF at 10 V || Q=120\\ \\text{μC}','- With 60 μF || U=\\f{120}{72}=1.67\\ \\text{V}','Some energy is lost: heat in the wires.']
MD['physics-29-3']=['# Charging is not sudden','A resistor R slows the charge.','= τ=R×C','τ is a time, in s (R in Ω, C in F).','@ krc','# Charging','| t = 0 || $u_C=0$, i = E ÷ R','| t = τ || $u_C$ = 63% of E','| t = 5τ || $u_C=E$, i = 0: finished','# Discharging','| t = 0 || $u_C=U_0$','| t = τ || 37% of $U_0$','| t = 5τ || 0','# The current','= E=R\\,i+u_C','- So || i=\\f{E−u_C}{R}','# Find C from a graph','[[S ~rc:12,2,c 0]]','R = 10 kΩ.','- 63% of 12 V || 7.6\\ \\text{V}','- We read || τ=2\\ \\text{s}','- C || \\f{2}{10000}=2×10^{−4}\\ \\text{F}=200\\ \\text{μF}','! R changes the time. It does not change the final voltage.']
