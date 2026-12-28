# Physics, unit 30 Magnetic field (2 lessons), unit 31 Laplace's force (2 lessons)
PUN+=[{'k':30,'n':'Magnetic field','l':['Magnets and the Earth','The field of a current']},{'k':31,'n':'Laplace’s force','l':['Direction and size','Rods on rails']}]
DW={'r':'to the right','l':'to the left','u':'up','d':'down','o':'out of the page','i':'into the page'}
VC={'r':(1,0,0),'l':(-1,0,0),'u':(0,1,0),'d':(0,-1,0),'o':(0,0,1),'i':(0,0,-1)}
def lap(a,b):
    c=cr(VC[a],VC[b]);return next((k for k in VC if VC[k]==c),None)
CI={'u':'N','d':'S'}
# --- magnets
@gen
def mbH():
    B,(c,s,t)=ri(13,32)*2,pk([(.6,.8,'cos I = 0.6, sin I = 0.8'),(.8,.6,'cos I = 0.8, sin I = 0.6'),(.5,.866,'I = 60°')]);k=pk([0,1]) if c!=.5 else 0;return QN(f'The field of the Earth is {B} μT, inclination: {t}. The {["horizontal","vertical"][k]} part:',B*[c,s][k],'μT',[B*[s,c][k],B/[c,s][k],B],[f'B{"ₕᵥ"[k]} = B × {["cos","sin"][k]} I',f'{B} × {FN([c,s][k])} = {FN(B*[c,s][k])}'])
@gen
def mbR():
    p,q,r=pk(TRI);p,q=pk([(p,q),(q,p)]);k=pk([0,1,2]);u=pk(['mT','μT']);x=[r,p+q,abs(p-q)][k];return QN(f'At A, B₁ = {p} {u} and B₂ = {q} {u} are {["perpendicular","in the same direction","opposite"][k]}. B = ?',x,u,[[p+q,abs(p-q)],[r,abs(p-q)],[r,p+q]][k],[[f'Pythagoras: √({p*p} + {q*q}) = {r}'],[f'{p} + {q} = {p+q}'],[f'{max(p,q)} − {min(p,q)} = {abs(p-q)}']][k])
@gen
def mbT():
    t,n_=pk([(1,'45°'),(1.732,'60°'),(.577,'30°')]);h=ri(15,50);k=pk([0,1]);x=round(h*t,3);return QN([f'Bₕ = {h} μT. A field B ⊥ to it turns the needle by {n_} (tan {n_} = {FN(t)}). B = ?[[S ~bh:{n_[:2]} 0]]',f'A field B = {FN(x)} μT, ⊥ to Bₕ, turns the needle by {n_} (tan {n_} = {FN(t)}). Bₕ = ?[[S ~bh:{n_[:2]} 0]]'][k],[x,h][k],'μT',[[h/t if t!=1 else 2*h,h/2],[x*t if t!=1 else 2*h,h*2]][k],['tan α = B ÷ Bₕ',[f'B = {h} × {FN(t)} = {FN(x)}',f'Bₕ = {FN(x)} ÷ {FN(t)} = {h}'][k]])
@gen
def mbA():
    h=ri(15,50)/10;t,n_=pk([(1,45),(.5,27),(2,63),(3,72),(.2,11),(4,76)]);return QN(f'Bₕ = {FN(h*10)} μT and B = {FN(h*10*t)} μT, ⊥. The needle turns by about:[[S ~bh:{n_} 0]]',n_,'°',[90-n_ if n_!=45 else 30,n_/2,90],['tan α = B ÷ Bₕ',f'{FN(h*10*t)} ÷ {FN(h*10)} = {FN(t)}',f'α = {n_}°'],False)
TT('Mbe','The Earth','mbH');TT('Mbr','Add two fields','mbR');TT('Mbt','tan α = B ÷ Bₕ','mbT mbA')
# --- currents
@gen
def mcW():
    I,d_=ri(1,30),pk([1,2,4,5,8,10,20,25,50]);x=20*I/d_;k=pk([0,1]);return QN([f'A long wire: I = {I} A. B at {d_} cm:',f'A long wire makes {FN(x)} μT at {d_} cm. I = ?'][k],[x,I][k],['μT','A'][k],[[20*I*d_,2*I/d_],[x*d_,x/20]][k],['B = 2 × 10⁻⁷ × I ÷ d',[f'2 × 10⁻⁷ × {I} ÷ {FN(d_/100)} = {FN(x)} × 10⁻⁶ T',f'I = {FN(x)} × 10⁻⁶ × {FN(d_/100)} ÷ (2 × 10⁻⁷) = {I}'][k]])
@gen
def mcS():
    n_,L_,I=ri(1,20)*50,pk([.2,.25,.4,.5,.8,1]),pk([.5,1,2,3,4,5]);x=.4*n_*I/L_;c=pi_(round(x,3))+' μT';return f'A solenoid: {n_} turns, L = {FN(L_)} m, I = {FN(I)} A. B inside:',c,D3(c,[pi_(round(x/2,3))+' μT',pi_(round(x*L_*L_,3) if L_!=1 else round(3*x,3))+' μT',FN(x)+' μT',pi_(round(2*x,3))+' μT']),['B = 4π × 10⁻⁷ × NI ÷ L',f'4 × 10⁻⁷ × {n_} × {FN(I)} ÷ {FN(L_)} = {FN(x)} × 10⁻⁶',f'B = {c}']
@gen
def mcF():
    n_,R,I=ri(1,20)*10,pk([.05,.1,.2,.25,.4,.5]),pk([.5,1,2,3,5]);x=.2*n_*I/R;c=pi_(round(x,3))+' μT';return f'A flat coil: {n_} turns, R = {FN(R*100)} cm, I = {FN(I)} A. B at the center:',c,D3(c,[pi_(round(2*x,3))+' μT',FN(x)+' μT',pi_(round(x/2,3))+' μT',pi_(round(x/n_,3))+' μT']),['B = 2π × 10⁻⁷ × NI ÷ R',f'2 × 10⁻⁷ × {n_} × {FN(I)} ÷ {FN(R)} = {FN(x)} × 10⁻⁶',f'B = {c}']
@gen
def mcX():
    B=ri(1,40)*2;w,f_,t=pk([('I is 2 times bigger',2,'B is like I'),('I is 3 times bigger',3,'B is like I'),('we go 2 times farther from a long wire',.5,'B is like 1 ÷ d'),('a solenoid has 2 times more turns on the same length',2,'B is like N ÷ L'),('a solenoid is pulled to 2 times its length (the same turns)',.5,'B is like 1 ÷ L'),('a flat coil has a radius 2 times smaller',2,'B is like 1 ÷ R')]);return QN(f'B = {B} μT. Now {w}. B = ?',B*f_,'μT',[B/f_,B,B*f_*f_],[t,f'{B} × {FN(f_)} = {FN(B*f_)}'])
@gen
def mcZ():
    a,b=ri(1,9),ri(1,9);d_=ri(1,12)*(a+b);assert a!=b;return QN(f'Two long wires, {d_} cm apart, the same direction: I₁ = {a} A and I₂ = {b} A. B = 0 between them, at a distance from wire 1 of:',d_*a/(a+b),'cm',[d_*b/(a+b),d_/2,d_/a if a!=1 else d_],['B₁ = B₂: I₁ ÷ x = I₂ ÷ (d − x)',f'x = {d_} × {a} ÷ {a+b} = {FN(d_*a/(a+b))}'])
@gen
def mcN():
    n_,L_=ri(1,40)*50,pk([.1,.2,.25,.4,.5,.8,2]);return QN(f'A solenoid has {n_} turns on {FN(L_)} m. n = N ÷ L = ?',n_/L_,'turns/m',[n_*L_,n_,L_/n_*1000],[f'{n_} ÷ {FN(L_)} = {FN(n_/L_)}'])
@gen
def mcR():
    a=pk('oi');s=pk(['right','left','over','under']);I=ri(1,9);d_=ri(2,20);e={('o','right'):'u',('o','left'):'d',('o','over'):'l',('o','under'):'r'};r=e[('o',s)];r=r if a=='o' else {'u':'d','d':'u','l':'r','r':'l'}[r];return f'A wire is ⊥ to the page. I = {I} A comes {"out of" if a=="o" else "into"} the page. M is {d_} cm {s} {"of " if s in("right","left") else ""}the wire. B at M goes:'.replace('M is','M is').replace(' right of',' to the right of').replace(' left of',' to the left of'),DW[r],[DW[z] for z in 'udlr' if z!=r],['Right hand: the thumb along I, the fingers turn like B',f'I {"out: anticlockwise" if a=="o" else "in: clockwise"}',f'At M: {DW[r]}']
TT('Mcw','Long wire','mcW mcR');TT('Mcs','Solenoid','mcS mcN');TT('Mcf','Flat coil','mcF');TT('Mcx','What changes B?','mcX mcZ')
# --- laplace
@gen
def mlD():
    a,b=pk('rludoi'),pk('rludoi');f=lap(a,b);assert f;I=ri(1,20);return f'I = {I} A. The force on the wire goes:[[S ~la:{a},{b} 0]]',DW[f],[DW[z] for z in rn.sample([z for z in 'rludoi' if z!=f],3)],[f'I: {DW[a]}. B: {DW[b]}','Right hand: thumb = I, first finger = B, middle finger = F',f'F: {DW[f]}']
@gen
def mlF():
    B,I,l=pk([.05,.1,.2,.4,.5,.6,1,2]),ri(1,20),pk([2,4,5,8,10,15,20,25,40,50]);x=B*I*l/100;assert ok3(x);k=pk([0,0,1,2]);return QN([f'B = {FN(B)} T, I = {I} A, ℓ = {l} cm, B ⊥ to the wire. F = ?','',f'A wire of {l} cm, I = {I} A, ⊥ to B, feels {FN(x)} N. B = ?',f'A wire of {l} cm, ⊥ to B = {FN(B)} T, feels {FN(x)} N. I = ?'][k if k==0 else k+1],[x,B,I][k],['N','T','A'][k],[[x*100,B*I],[x*I,x/I],[x*B,x/B]][k],['F = BIℓ',[f'{FN(B)} × {I} × {FN(l/100)} = {FN(x)}',f'B = {FN(x)} ÷ ({I} × {FN(l/100)}) = {FN(B)}',f'I = {FN(x)} ÷ ({FN(B)} × {FN(l/100)}) = {I}'][k]])
@gen
def mlA():
    B,I,l=pk([.1,.2,.4,.5,1,2]),ri(1,20),pk([10,20,40,50]);a,s=pk([(30,.5),(0,0),(90,1),(180,0)]);x=B*I*l/100*s;assert ok3(x);return QN(f'B = {FN(B)} T, I = {I} A, ℓ = {l} cm, the angle between the wire and B is {a}°. F = ?',x,'N',[B*I*l/100 if s!=1 else B*I*l/200,B*I*l/100*.866 if s!=1 else 0,B*I],['F = BIℓ sin α',f'sin {a}° = {FN(s)}',f'{FN(B)} × {I} × {FN(l/100)} × {FN(s)} = {FN(x)}'])
@gen
def mlC():
    n_,B,I,l=ri(1,10)*10,pk([.1,.2,.5]),pk([.5,1,2,3]),pk([2,4,5,10]);x=n_*B*I*l/100;assert ok3(x);return QN(f'A coil of {n_} turns. One side of {l} cm is ⊥ to B = {FN(B)} T, I = {FN(I)} A. The force on this side:',x,'N',[x/n_,x*10,B*I*n_],['Each turn feels BIℓ',f'{n_} × {FN(B)} × {FN(I)} × {FN(l/100)} = {FN(x)}'])
@gen
def mlW():
    a,b,d_=ri(1,30),ri(1,30),pk([1,2,4,5,10,20]);x=20*a*b/d_;return QN(f'Two long wires, {d_} cm apart: {a} A and {b} A. The force on each metre:',x,'μN',[20*a*b*d_ if d_!=1 else x*2,20*(a+b)/d_,x/10],['F = 2 × 10⁻⁷ × I₁I₂ ÷ d',f'2 × 10⁻⁷ × {a} × {b} ÷ {FN(d_/100)} = {FN(x)} × 10⁻⁶ N'])
TT('Mld','Right hand','mlD');TT('Mlf','F = BIℓ sin α','mlF mlA mlC');TT('Mlw','Two wires','mlW')
# --- rails
@gen
def mrA():
    B,I,l,m=pk([.1,.2,.4,.5]),ri(1,10),pk([10,15,20,25]),pk([10,20,25,50]);F=B*I*l/100;x=F/m*1000;assert ok3(x*10,F);return QN(f'A rod of {m} g on flat rails, no friction. B = {FN(B)} T (vertical), I = {I} A, ℓ = {l} cm. a = ?',x,'m/s²',[x/10,F*m/10,10*F],[f'F = BIℓ = {FN(F)} N',f'a = F ÷ m = {FN(F)} ÷ {FN(m/1000)} = {FN(x)}'])
@gen
def mrK():
    B,I,l,x=pk([.1,.2,.5,.6,1]),ri(1,10),pk([10,15,20]),pk([1,2,3,4,5]);F=B*I*l/100;k=F/x*100;assert ok3(k,F);return QN(f'A rod on rails is held by a spring. F = BIℓ = {FN(F)} N pulls it by {x} cm. The constant of the spring:',k,'N/m',[F*x,F/x,F*x/100],['At the end: F = kx',f'k = {FN(F)} ÷ {FN(x/100)} = {FN(k)}'])
@gen
def mrP():
    m,B,l=pk([5,10,20,30,40,50]),pk([.1,.2,.25,.5,1]),pk([5,10,20,25,40]);x=m/100/(B*l/100);assert ok3(x*10);return QN(f'A horizontal wire of {m} g and {l} cm floats in B = {FN(B)} T (horizontal, ⊥ to it){g10}. I = ?',x,'A',[x/10,x*100,m*B/10],['BIℓ = mg',f'I = {FN(m/100)} ÷ ({FN(B)} × {FN(l/100)}) = {FN(x)}'])
@gen
def mrI():
    m,B,l=pk([10,20,30,40,50]),pk([.1,.2,.25,.5]),pk([10,20,25]);k=pk([0,1,2]);s,w=[(.5,'B is ⊥ to the rails, slope 30°'),(.6,'B is ⊥ to the rails, sin α = 0.6'),(.75,'B is vertical, tan α = 0.75')][k];x=m/100*s/(B*l/100);assert ok3(x*10);return QN(f'A rod of {m} g is at rest on sloping rails, ℓ = {l} cm, B = {FN(B)} T. {w}{g10}. I = ?',x,'A',[m/100/(B*l/100),x/s*.8 if k else x/s*.866,x*10],[['BIℓ = mg sin α','BIℓ = mg sin α','BIℓ cos α = mg sin α, so BIℓ = mg tan α'][k],f'I = {FN(m/100)} × {FN(s)} ÷ ({FN(B)} × {FN(l/100)}) = {FN(x)}'])
@gen
def mrB():
    n_,I,l=pk([10,20,25,50]),pk([.5,1,1.5,2,4]),pk([2,4,5,10]);B=pk([.1,.2,.25,.4,.5]);F=n_*I*l/100*B;t=ri(2,20)/10;assert ok3(F);return QN(f'A coil ({n_} turns, side {l} cm in B, I = {FN(I)} A) hangs on a dynamometer. It shows {FN(t)} N, then {FN(t+F)} N with the magnet. B = ?',B,'T',[B*n_,(t+F)/(n_*I*l/100),B*10],[f'F = {FN(t+F)} − {FN(t)} = {FN(F)} N = NBIℓ',f'B = {FN(F)} ÷ ({n_} × {FN(I)} × {FN(l/100)}) = {FN(B)}'])
TT('Mra','F = ma','mrA');TT('Mre','Balance','mrP mrI mrK');TT('Mrb','Measure B','mrB')
QS={**QS,'physics-30-1':[(r"""
Mbr | Two north poles: | repel | attract ; do nothing ; turn | The same poles repel
Mbr | Outside a magnet, the lines go from: | N to S | S to N ; N to N ; left to right | Inside: from S to N
Mbe | A compass shows: | the horizontal part of the field of the Earth | the center of the Earth ; the Sun ; the vertical part | It turns only in the horizontal plane
Mbe | The unit of B: | T (tesla) | A ; V ; N | 1 μT = 10⁻⁶ T
Mbr | A needle in a field B. Its north pole goes: | along B | opposite to B ; ⊥ to B ; down | The needle shows $\vec B$
""",[('mbH',8),('mbR',8)]),(r"""
Mbt | Bₕ and B are ⊥. The angle from the north: tan α = ? | B ÷ Bₕ | Bₕ ÷ B ; B × Bₕ ; B + Bₕ | The needle follows the sum
Mbe | The magnetic meridian is: | the vertical plane with $\vec B$ of the Earth | the equator ; a horizontal plane ; the axis of the Earth | A compass is in this plane
Mbe | The inclination I is the angle between: | $\vec B$ and the horizontal | $\vec B$ and the vertical ; the north and the east ; two magnets | Bₕ = B cos I
""",[('mbT',10),('mbA',8)]),(r"""
Mbe | B = 45 μT, I = 64° (cos 0.438, sin 0.899). The vertical part: | 40.4 μT | 19.7 μT ; 45 μT ; 50 μT | 45 × 0.899 = 40.45
Mbt | B is much bigger than Bₕ. The needle is: | almost along B | almost to the north ; at 45° ; at rest | tan α is very big
Mbe | At the magnetic pole, I = ? | 90° | 0° ; 45° ; 60° | B is vertical
Mbt | B = 34.6 μT, ⊥, turns the needle by 60°. Bₕ = ? | 20 μT | 60 μT ; 34.6 μT ; 17.3 μT | 34.6 ÷ 1.73 = 20
""",[('mbH',6),('mbR',6),('mbT',5)])],
'physics-30-2':[(r"""
Mcw | The lines of B around a long wire are: | circles | lines along the wire ; squares ; one point | Centered on the wire
Mcs | Inside a long solenoid, B is: | uniform | 0 ; circular ; stronger at the ends | The same everywhere, along the axis
Mcx | We turn back the current. B: | turns back too | stays ; is 0 ; is 2 times bigger | The right hand turns
Mcw | The right hand on a wire: the thumb is: | I | B ; F ; d | The fingers turn like B
""",[('mcW',9),('mcX',8)]),(r"""
Mcs | A solenoid: B = ? | $4π×10^{−7}\f{NI}{L}$ | $4π×10^{−7}\f{NL}{I}$ ; $2×10^{−7}\f{I}{L}$ ; $2π×10^{−7}\f{NI}{L}$ | The number of turns per metre counts
Mcf | A flat coil: B = ? | $2π×10^{−7}\f{NI}{R}$ | $2π×10^{−7}\f{NR}{I}$ ; $4π×10^{−7}\f{NI}{R}$ ; $2×10^{−7}\f{I}{R}$ | At the center
Mcs | A coil: 1000 turns, 1 cm long, diameter 20 cm. It is: | a flat coil | a solenoid ; a wire ; a magnet | The length is small, the diameter is big
""",[('mcS',7),('mcF',7),('mcN',4)]),(r"""
Mcx | Two long wires, the same direction of I. Between them, the two fields are: | opposite | in the same direction ; ⊥ ; 0 always | So B = 0 at one place
Mcs | Turns that touch, wire of diameter 0.1 mm. n = ? | 10 000 turns/m | 100 turns/m ; 1000 turns/m ; 1 turn/m | 1 ÷ 0.0001
Mcs | N = 200, L = 0.5 m, I = 3 A. The solenoid is ⊥ to the meridian (Bₕ = 20 μT). The needle is: | almost along the axis of the coil | still to the north ; at 45° ; vertical | B = 1508 μT, much bigger than Bₕ
""",[('mcZ',9),('mcR',9)])],
'physics-31-1':[(r"""
Mlf | A wire with I, ⊥ to B. F = ? | BIℓ | BI ÷ ℓ ; B ÷ Iℓ ; B + I + ℓ | ℓ in metres, in the field
Mlf | The wire is parallel to B. F = ? | 0 | BIℓ ; −BIℓ ; the biggest | sin 0° = 0
Mld | F is always: | ⊥ to the wire and ⊥ to B | along the wire ; along B ; vertical | Three fingers of the right hand
Mld | We turn back I <b>and</b> B. F: | does not change | turns back ; is 0 ; is 2 times bigger | Two changes cancel
""",[('mlD',9),('mlF',8)]),(r"""
Mlf | F acts at: | the middle of the wire in the field | one end ; the battery ; outside the field | The point of application
Mlf | A closed loop is all in a uniform field. The sum of the forces: | 0 | 4BIℓ ; BIℓ ; the biggest | Two and two: opposite
Mld | ⊗ means: | into the page | out of the page ; to the left ; no field | Like the back of an arrow
""",[('mlA',7),('mlC',6),('mlD',5)]),(r"""
Mlw | Two wires with I in the same direction: | attract | repel ; do nothing ; turn | Each one is in the field of the other
Mlw | Two wires with I in opposite directions: | repel | attract ; do nothing ; turn | One arrow turns back: F turns back
Mlf | A wire of 40 cm, 10 A, B = 2 T, angle 30°. F = ? | 4 N | 8 N ; 6.9 N ; 80 N | 2 × 10 × 0.4 × 0.5 = 4
Mlf | A speaker works with: | the force of Laplace | the weight ; the force of Coulomb ; friction | The coil moves with the current
""",[('mlW',7),('mlD',5),('mlC',5)])],
'physics-31-2':[(r"""
Mra | A rod on flat rails, no friction, constant F. The motion: | uniformly accelerated | uniform ; at rest ; circular | a = BIℓ ÷ m
Mra | We turn back I. The rod goes: | the other way | the same way ; up ; nowhere | F turns back
Mre | A wire floats in B. Then: | BIℓ = mg | BIℓ = 0 ; I = m ; B = g | F goes up
Mre | A rod with a spring stops when: | kx = BIℓ | kx = mg ; I = 0 ; x = 0 | The two forces are equal
""",[('mrA',9),('mrP',8)]),(r"""
Mre | Sloping rails, B ⊥ to the rails. For the balance: | BIℓ = mg sin α | BIℓ = mg ; BIℓ = mg cos α ; BIℓ = mg tan α | F is along the slope
Mre | Sloping rails, B <b>vertical</b>. For the balance: | BIℓ = mg tan α | BIℓ = mg sin α ; BIℓ = mg cos α ; BIℓ = mg | F is horizontal: F cos α = mg sin α
Mrb | The coil on a dynamometer: we turn back I. It shows: | T₀ − F | T₀ + F ; T₀ ; 0 always | F goes up now
""",[('mrI',9),('mrK',6),('mrP',3)]),(r"""
Mrb | T₀ = 0.8 N and T = 1.4 N with the magnet. With I turned back it shows: | 0.2 N | 0.6 N ; 1.4 N ; 2 N | F = 1.4 − 0.8 = 0.6 ; 0.8 − 0.6 = 0.2
Mrb | Cotton's balance: I with m. The slope of the line is: | g ÷ Bℓ | Bℓ ÷ g ; B ÷ g ; gℓ ÷ B | BIℓ = mg: I = mg ÷ Bℓ
Mra | An alternating current in the rod (with a spring). The rod: | goes and comes back | stays ; goes away ; turns | F changes its direction, with the current
Mrb | Cotton: ℓ = 2 cm, 0.2 g for each 1 A (g = 9.8). B = ? | 0.098 T | 0.98 T ; 0.0098 T ; 9.8 T | 0.0002 × 9.8 = 0.00196 ; 0.00196 ÷ 0.02 = 0.098
""",[('mrB',9),('mrI',5),('mrA',3)])]}
WX['physics-30-1']=[WG('mbH',1),WG('mbR',2),WG('mbT',3),WG('mbR',4),WG('mbH',5),
g_('Match.','N and S ; N and N ; the lines outside ; the needle','attract ; repel ; from N to S ; along $\\vec B$','A magnet has two poles'),
c_('Tap ALL that is true for the field of the Earth.','it is about 50 μT ; it has a horizontal and a vertical part ; at the pole it is vertical','it is the same everywhere ; it comes from the Sun ; a compass shows its vertical part','Bₕ = B cos I'),
o_('Find the direction of a needle in two fields.','Draw Bₕ to the north ; Draw B of the magnet or the coil ; Add the two vectors ; The needle is along the sum','Draw, add'),
P2('B = 50 μT, cos I = 0.6, sin I = 0.8. Find Bₕ and Bᵥ.',[('Bₕ =',30),('Bᵥ =',40)],'50 × 0.6 = 30 ; 50 × 0.8 = 40'),
s_('B = 45 μT and I = 64°. Find the two parts.','Bₕ = 45 × cos 64° = 19.7 μT ; Bᵥ = 45 × sin 64° = 40.4 μT'),
s_('A field of 34.6 μT, ⊥ to the meridian, turns a needle by 60°. The inclination is 62°. Find Bₕ and B of the Earth.','Bₕ = 34.6 ÷ tan 60° = 20 μT ; B = Bₕ ÷ cos 62° = 20 ÷ 0.469 = 42.6 μT'),
s_('A needle (10 cm) stays horizontal when we put 5 mg on one end (g = 9.8). Which end, in the north of the Earth? Find the moment of the magnetic forces.','The N pole goes down, so the mass is on the S pole ; M = 5 × 10⁻⁶ × 9.8 × 0.05 = 2.45 × 10⁻⁶ N·m')]
WX['physics-30-2']=[WG('mcW',1),WG('mcN',2),WG('mcZ',3),WG('mcX',4),WG('mcW',5),
g_('Match the circuit and the lines of B.','a long wire ; inside a solenoid ; the center of a flat coil','circles ; parallel lines ; ⊥ to the plane of the coil','The right hand'),
c_('Tap ALL the ways to make B of a solenoid bigger.','more current ; more turns on the same length ; a shorter coil (the same turns)','a bigger diameter ; less current ; turn back I','B = 4π × 10⁻⁷ × NI ÷ L'),
o_('Find the direction of B of a coil.','Curl the fingers of the right hand along I ; The thumb shows B ; The thumb is the N face of the coil','Fingers, thumb, N'),
P2('A solenoid: 500 turns, L = 1 m, I = 5 A. Find n (turns/m) and B (mT, 2 decimals).',[('n =',500),('B =',3.14)],'500 ÷ 1 = 500 ; 4π × 10⁻⁷ × 500 × 5 = 0.00314 T'),
s_('A flat coil: 200 turns, R = 20 cm, I = 5 A. Find B.','B = 2π × 10⁻⁷ × 200 × 5 ÷ 0.2 = 0.00314 T = 3.14 mT'),
s_('A flat coil (30 turns, diameter 75 cm) is in the meridian. I = 0.3 A, Bₕ = 20 μT. How much does the needle turn?','B = 2π × 10⁻⁷ × 30 × 0.3 ÷ 0.375 = 1.51 × 10⁻⁵ T = 15.1 μT, ⊥ to Bₕ ; tan α = 15.1 ÷ 20 = 0.755 ; α = 37°'),
s_('We make a flat coil with 2π m of wire, diameter 10 cm. I = 2 A. Find N and B.','One turn: 2π × 0.05 = 0.1π m ; N = 2 ÷ 0.1 = 20 turns ; B = 2π × 10⁻⁷ × 20 × 2 ÷ 0.05 = 5 × 10⁻⁴ T')]
WX['physics-31-1']=[WG('mlF',1),WG('mlA',2),WG('mlC',3),WG('mlW',4),WG('mlF',6),
g_('Match the finger of the right hand.','thumb ; first finger ; middle finger','I ; B ; F','Three ⊥ fingers'),
g_('Match the picture and F.','[[S ~la:r,i 0]] ; [[S ~la:r,o 0]] ; [[S ~la:u,i 0]] ; [[S ~la:u,o 0]]','up ; down ; to the left ; to the right','Right hand'),
c_('Tap ALL the ways to turn F back.','turn back I ; turn back B','turn back I and B ; take a longer wire ; more current','One change, not two'),
o_('Describe the force on a wire.','Where: the middle of the wire ; The line: ⊥ to the wire and to B ; The direction: right hand ; The size: BIℓ sin α','Point, line, direction, size'),
s_('A loop MNPQ (5 cm × 8 cm), I = 0.6 A, is in B = 1.6 T, in the plane of the loop, ⊥ to the sides of 8 cm. Find the forces.','Sides of 5 cm: parallel to B, F = 0 ; Sides of 8 cm: 1.6 × 0.6 × 0.08 = 0.0768 N each, opposite ; The sum is 0, but they turn the loop'),
s_('In the last question, find the moment about the middle axis. And for 20 turns?','M = 0.0768 × 0.05 = 0.00384 N·m ; 20 turns: 0.0768 N·m'),
s_('Show that two parallel wires attract when I₁ and I₂ have the same direction.','Wire 1 makes B₁ at wire 2 (⊥ to the plane) ; F = B₁I₂ℓ on wire 2 ; The right hand: F goes to wire 1 ; The same for wire 1')]
WX['physics-31-2']=[WG('mrA',1),WG('mrP',2),WG('mrI',3),WG('mrK',4),WG('mrB',5),
g_('Match the case and the equation.','flat rails ; a floating wire ; slope, B ⊥ ; slope, B vertical','BIℓ = ma ; BIℓ = mg ; BIℓ = mg sin α ; BIℓ = mg tan α','Draw the forces'),
c_('A rod at rest on a slope, no friction. Tap ALL the forces.','the weight ; the push of the rails ; the force of Laplace','a friction ; a force along the rod ; the force of the battery on the rod','Three forces, the sum is 0'),
o_('Find I for the balance on a slope.','Draw mg, R and F ; Take the axis along the slope: R gives 0 ; The part of F = mg sin α ; Put F = BIℓ ; Find I','Forces, axis, equation'),
P2('A rod of 10 g on flat rails, ℓ = 15 cm, I = 0.4 A, B = 0.2 T. Find F (mN) and a.',[('F =',12),('a =',1.2)],'0.2 × 0.4 × 0.15 = 0.012 N ; 0.012 ÷ 0.01 = 1.2'),
s_('A rod of 10 g on rails with a slope of 30°, ℓ = 10 cm, B = 0.2 T (g = 10). Find I when B is vertical, then when B is ⊥ to the rails.','Vertical: BIℓ = mg tan 30° = 0.1 × 0.577 = 0.0577 N ; I = 0.0577 ÷ 0.02 = 2.89 A ; ⊥: BIℓ = 0.1 × 0.5 = 0.05 N ; I = 0.05 ÷ 0.02 = 2.5 A'),
s_('A coil (20 turns, 1.5 A, side 4 cm in B) goes from 0.8 N to 1.4 N on a dynamometer. Find B.','F = 1.4 − 0.8 = 0.6 N ; NBIℓ = 0.6 ; B = 0.6 ÷ (20 × 1.5 × 0.04) = 0.5 T'),
s_('A rod with a spring: B = 0.6 T, I = 4 A, ℓ = 15 cm, it stops at 4 cm. Find k.','F = 0.6 × 4 × 0.15 = 0.36 N ; k = 0.36 ÷ 0.04 = 9 N/m')]
MD['physics-30-1']=['# Magnets','[[S ~bm: 0]]','| N and S || attract','| N and N, S and S || repel','Outside, the lines go from **N to S**.','The field $\\vec B$ is on the tangent to the line. Its unit is the tesla, T.','# A needle','A small needle turns until it is along $\\vec B$. Its N pole shows the direction.','# The Earth is a magnet','$\\vec B$ goes into the ground, with the angle I (the inclination).','- Horizontal || B_h=B\\cos I','- Vertical || B_v=B\\sin I','A compass turns only in the horizontal plane. It shows $B_h$.','| the meridian || the vertical plane with $\\vec B$','# Two fields','Add the two **vectors**. The needle follows the sum.','If B is ⊥ to $B_h$:','= \\tan α=\\f{B}{B_h}','@ kbh','! Do not add the numbers when the fields are ⊥. Use Pythagoras.','# Example','$B_h$ = 20 μT, B = 20 μT, ⊥.','- The angle || \\tan α=1:\\ α=45°','- The sum || \\r{20^2+20^2}=28.3\\ \\text{μT}']
MD['physics-30-2']=['# A current makes a field','# A long wire','The lines are circles around the wire.','= B=2×10^{−7}\\f{I}{d}','Right hand: the **thumb** along I, the fingers turn like B.','@ kfc','- I = 5 A, d = 5 cm || \\f{2×10^{−7}×5}{0.05}=2×10^{−5}\\ \\text{T}=20\\ \\text{μT}','# A flat coil','At the center:','= B=2π×10^{−7}\\f{NI}{R}','# A solenoid (long coil)','Inside, the field is **uniform**, along the axis.','= B=4π×10^{−7}\\f{NI}{L}','Right hand: the **fingers** along I, the thumb shows B.','! R is the radius. If you have the diameter, divide by 2.','# What changes B?','| I × 2 || B × 2','| turn back I || B turns back','| d or R × 2 || B ÷ 2','| the diameter of a solenoid || nothing','# Zero between two wires','The same direction of I: between the wires the fields are opposite.','- B = 0 where || \\f{I_1}{x}=\\f{I_2}{d−x}']
MD['physics-31-1']=['# A wire in a field','A wire with a current, in a field B, feels a force.','= F=B\\,I\\,ℓ\\,\\sin α','α is the angle between the wire and B.','| ⊥ || F = BIℓ, the biggest','| parallel || F = 0','! ℓ is only the part of the wire **in the field**, in metres.','# The direction: right hand','| thumb || I','| first finger || B','| middle finger || F','F is ⊥ to the wire and ⊥ to B.','@ kla','| turn back I or B || F turns back','| turn back the two || F stays','# Example','B = 1 T, I = 2 A, ℓ = 5 cm, ⊥.','- F || 1×2×0.05=0.1\\ \\text{N}','# A coil','N turns: N times the force of one turn.','# Two wires','= F=2×10^{−7}\\f{I_1I_2}{d}ℓ','| the same direction || attract','| opposite || repel']
MD['physics-31-2']=['# Flat rails','B is vertical. F is along the rails.','- Newton || BIℓ=ma','- So || a=\\f{BIℓ}{m}','The rod goes faster and faster.','# A spring','The rod stops when the two forces are equal.','= kx=BIℓ','# A wire that floats','= BIℓ=mg','# A slope','Look at B first.','| B ⊥ to the rails || F is along the slope','| B vertical || F is horizontal','- B ⊥ to the rails || BIℓ=mg\\sin α','- B vertical || BIℓ\\cos α=mg\\sin α','- So || BIℓ=mg\\tan α','@ krl','! Draw F before you write. It is always ⊥ to B.','# Example','10 g, 30°, ℓ = 10 cm, B = 0.2 T ⊥ to the rails, g = 10.','- mg sin α || 0.1×0.5=0.05\\ \\text{N}','- I || \\f{0.05}{0.2×0.1}=2.5\\ \\text{A}','# Measure B','- Dynamometer || F=T−T_0=N\\,B\\,I\\,ℓ','- Cotton’s balance || BIℓ=mg']
