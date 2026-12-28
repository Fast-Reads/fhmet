# Physics: Satellites (lesson 21-5) and unit 22, Center of inertia (3 lessons)
PUN[1]['n']='Projectiles and satellites';PUN[1]['l'].append('Satellites')
PUN.append({'k':22,'n':'Center of inertia','l':['Find the point G','The motion of G','Wagons and strings']})
def TT(t,lab,gens):                                                        # tag, rule name, question makers
    g=gens.split();RN[t]=lab;TG[t]=g[0]
    for x in g:RN.setdefault('@'+x,lab)
def WG(g,seed):                                                            # one written question from a maker (the other questions do not change)
    st=rn.getstate();rn.seed(seed)
    while 1:
        try:
            r=G[g]()
            if len(r)>4:break
        except AssertionError:pass
    rn.setstate(st);z=r[4];return dict(t='n',q=r[0],a=[[z[3],z[1],z[2]]],s=r[3],g_=g)
ok3=lambda *v:all(abs(x-round(x,3))<1e-9 for x in v)
SUP=str.maketrans('0123456789-','⁰¹²³⁴⁵⁶⁷⁸⁹⁻');E10=lambda k:'10'+str(k).translate(SUP)
# --- satellites
@gen
def ysG():
    g=ri(2,20);n_=pk([2,3,4,5]);v=g/n_**2;assert ok3(v);return QN(f'g₀ = {g} m/s² on the ground of a planet of radius R. At the height h = {n_-1 if n_>2 else ""}R, g = ?',v,'m/s²',[g/n_,g/(n_-1)**2 if n_>2 else g/3,g*n_],[f'r = R + h = {n_}R',f'g = g₀ ÷ {n_}² = {g} ÷ {n_*n_} = {FN(v)}'])
@gen
def ysV():
    v,r=ri(2,9),pk([4000,5000,7000,8000,9000,10000,12000,16000,20000,24000,25000,36000,40000]);a=1000*v*v/r;assert ok3(a);return QN(f'A satellite of a planet: v = {v} km/s, r = {r} km. Its acceleration:',a,'m/s²',[a/1000 if a>=1 else a*10,1000*v/r,a*4],[f'v = {v*1000} m/s, r = {r*1000} m',f'a = v² ÷ r = {v*v}{"×10⁶"} ÷ ({r//1000}×10⁶) = {FN(a)}'])
@gen
def ysH():
    r=ri(66,420)*100;h=r-6400;return QN(f'r = {r} km from the center of the Earth (R = 6400 km). The height h of the satellite:',h,'km',[r+6400,r,r/2],['r = R + h',f'h = {r} − 6400 = {h}'])
@gen
def ysT():
    v=ri(2,9);k=pk([1,2,3,4,5,6]);r=v*k*1000;assert r>6500;t=round(2*math.pi*r/v);return QN(f'A satellite of a planet: r = {r} km, v = {v} km/s. The period T:',t,'s',[k*1000,round(math.pi*k*1000),2*t],['T = 2πr ÷ v',f'2π × {r} ÷ {v} = 2π × {k*1000} ≈ {t}'],False)
@gen
def ysK():
    k,T=pk([2,3,4,5]),ri(1,9)*pk([1,2]);return QN(f'A has the period {T} h. B has an orbit {k*k} times bigger around the same planet. T of B:',T*k**3,'h',[T*k*k,T*k,T*k**4],['T² ÷ r³ is the same (Kepler)',f'r × {k*k}: r³ × {k**6}, so T × {k**3}',f'{T} × {k**3} = {T*k**3}'])
@gen
def ysW():
    k,w=pk([2,3,4]),ri(1,12);v=w*k;return QN(f'A turns at {v} km/s. B has an orbit {k*k} times bigger around the same planet. v of B:',w,'km/s',[v*k,v/k/k,v],['v² = (a number) ÷ r',f'r × {k*k}: v ÷ {k}',f'{v} ÷ {k} = {w}'])
TT('Pya','The acceleration','ysG ysV');TT('Pyb','Speed and period','ysT ysW');TT('Pyh','R and h','ysH')
# --- G
@gen
def ycA():
    a,b,d_=ri(1,9)*10,ri(1,9)*10,ri(4,40);x=b*d_/(a+b);assert a!=b and ok3(x*10);return QN(f'{a} g at A and {b} g at B, AB = {d_} cm. AG = ?[[S ~ma:0,A,{a};{d_},B,{b} 0]]',x,'cm',[a*d_/(a+b),d_/2,b*d_/100],['AG = m<sub>B</sub> × AB ÷ (the total mass)',f'{b} × {d_} ÷ {a+b} = {FN(x)}'])
@gen
def ycB():
    a,o,b,p,q=ri(1,6)*10,ri(1,6)*10,ri(1,6)*10,ri(5,20),ri(5,20);x=(b*q-a*p)/(a+o+b);assert x and ok3(x*10);return QN(f'{a} g at A, {o} g at O, {b} g at B. OA = {p} cm (left), OB = {q} cm (right). OG = ?[[S ~ma:{-p},A,{a};0,O,{o};{q},B,{b} 0]]',x,'cm',[(b*q+a*p)/(a+o+b),-x,(b*q-a*p)/(a+b)],['Left is −. O gives 0',f'({b} × {q} − {a} × {p}) ÷ {a+o+b} = {FN(x)}',f'G is on the {"right" if x>0 else "left"} of O'])
@gen
def ycR():
    M,m,L_=ri(1,9)*20,ri(1,9)*10,ri(2,20)*2;x=(M*L_/2+m*L_)/(M+m);assert ok3(x*10);return QN(f'A rod OB of {M} g, {L_} cm long, has {m} g at B. OG = ?',x,'cm',[m*L_/(M+m),L_/2,(M*L_+m*L_/2)/(M+m)],[f'The rod is like {M} g at its middle, {L_//2} cm from O',f'({M} × {L_//2} + {m} × {L_}) ÷ {M+m} = {FN(x)}'])
@gen
def ycM():
    d_,x=ri(6,40),ri(2,30);a=ri(1,9)*10;assert x<d_;b=a*x/(d_-x);assert b==int(b) and b<400;return QN(f'{a} g at A, m at B, AB = {d_} cm and AG = {x} cm. m = ?',int(b),'g',[a*(d_-x)/x,a*x/d_,a*d_/x],['m<sub>A</sub> × AG = m<sub>B</sub> × GB',f'{a} × {x} = m × {d_-x}',f'm = {int(b)}'])
@gen
def ycN():
    a,b=pk([1,2,3,4]),pk([1,2,3,4,6]);x,y=ri(-9,9),ri(-9,9);g=(a*x+b*y)/(a+b);assert x!=y and a!=b and ok3(g*10);return QN(f'm₁ = {a} kg at x₁ = {FN(x)} m, m₂ = {b} kg at x₂ = {FN(y)} m. x of G:',g,'m',[(x+y)/2,a*x+b*y,(b*x+a*y)/(a+b)],['x = (m₁x₁ + m₂x₂) ÷ (m₁ + m₂)',f'({a} × ({FN(x)}) + {b} × ({FN(y)})) ÷ {a+b} = {FN(g)}'])
TT('Pga','Two bodies','ycA ycM');TT('Pgb','Many bodies','ycB ycN');TT('Pgr','A rod','ycR')
# --- motion of G
@gen
def yiA():
    a,b,F=ri(1,9),ri(1,9),ri(2,60);x=F/(a+b);assert ok3(x*10);return QN(f'Two bodies, {a} kg and {b} kg. The sum of the external forces is {F} N. a of G:',x,'m/s²',[F/a if a!=1 else F+1,F*(a+b),F/b],['ΣF = (the total mass) × a',f'{F} ÷ {a+b} = {FN(x)}'])
@gen
def yiV():
    a,b=ri(1,8),ri(1,8);u,w=ri(-8,9),ri(-8,9);x=(a*u+b*w)/(a+b);assert u!=w and u and w and ok3(x*10);return QN(f'{a} kg goes at {FN(u)} m/s and {b} kg at {FN(w)} m/s, on one line. v of G:',x,'m/s',[(u+w)/2,u+w,a*u+b*w],['v = (m₁v₁ + m₂v₂) ÷ (m₁ + m₂)',f'({a} × ({FN(u)}) + {b} × ({FN(w)})) ÷ {a+b} = {FN(x)}'])
@gen
def yiR():
    a,b,u=ri(1,9),ri(1,9),ri(1,12);x=a*u/b;assert a!=b and ok3(x*10);return QN(f'{a} kg and {b} kg are at rest, with a spring between them. It opens: the {a} kg goes at {u} m/s. The speed of the {b} kg:',x,'m/s',[u,b*u/a,a*u],['No external push: G stays at rest','m₁v₁ = m₂v₂',f'{a} × {u} ÷ {b} = {FN(x)}'])
@gen
def yiE():
    m,a=ri(4,10)*10,pk([.5,1,1.5,2,3]);k=pk([0,1]);x=m*(10+a if k==0 else 10-a);return QN(f'A man of {m} kg is in an elevator{g10}. Its acceleration is {FN(a)} m/s², {["up","down"][k]}. The floor pushes with R = ?',x,'N',[m*10,m*(10-a if k==0 else 10+a),m*a],[['R − mg = ma','mg − R = ma'][k],f'R = {m} × (10 {"+−"[k]} {FN(a)}) = {FN(x)}'])
@gen
def yiF():
    m,F,t=pk([2,4,5,10,20,25,40,50]),ri(1,12)*5,pk([.2,.4,.5,.8,1,2]);x=F*t/m;assert ok3(x*10);return QN(f'A force of {F} N pushes {m} kg from rest for {FN(t)} s (no friction). v = ?',x,'m/s',[F/m,F*t,m*F/100],[f'a = {F} ÷ {m} = {FN(F/m)}',f'v = at = {FN(F/m)} × {FN(t)} = {FN(x)}'])
TT('Pia','ΣF = Ma','yiA yiF');TT('Pii','Isolated system','yiR yiV');TT('Pie','Elevator','yiE')
# --- wagons
@gen
def ywA():
    a,b,c=[ri(1,9) for _ in'abc'];x=pk([.5,1,1.5,2,2.5,3,4]);F=(a+b+c)*x;return QN(f'Three wagons, {a} kg, {b} kg and {c} kg, are pulled with F = {FN(F)} N (no friction). a = ?',x,'m/s²',[F/a,F/(a+b) ,F/c],['All together: F = (m₁ + m₂ + m₃)a',f'{FN(F)} ÷ {a+b+c} = {FN(x)}'])
@gen
def ywT():
    a,b=ri(1,12),ri(1,12);x=pk([1,1.5,2,2.5,3,4]);return QN(f'The front car, {a} kg, pulls the back car, {b} kg. a = {FN(x)} m/s², no friction. The tension of the string:',b*x,'N',[(a+b)*x,a*x,b*10],['Look at the back car only: T = m₂a',f'{b} × {FN(x)} = {FN(b*x)}'])
@gen
def ywF():
    a,b=ri(2,12)*10,ri(2,16)*10;f=pk([50,100,120,150]);k=pk([0,1]);return QN(f'A locomotive of {a} tons pulls a wagon of {b} tons, constant speed. The friction is {f} N for each ton. '+['The force of the motor:','The tension of the cable:'][k],[f*(a+b),f*b][k]/1000,'kN',[[f*b,f*(a+b)][k]/1000,f*a/1000,f*(a+b)/100],['Constant speed: ΣF = 0',[f'F = {f} × ({a} + {b}) = {FN(f*(a+b))} N',f'Only the wagon: T = {f} × {b} = {FN(f*b)} N'][k]])
@gen
def ywC():
    M=ri(2,20);F=ri(3,30)*5;x=F*.8/M;assert ok3(x*10);return QN(f'We pull a system of {M} kg with F = {F} N, at an angle β with the ground (cos β = 0.8). No friction. a = ?',x,'m/s²',[F/M,F*.6/M,F*.8],['Only F cos β pulls forward',f'{F} × 0.8 = {FN(F*.8)}',f'{FN(F*.8)} ÷ {M} = {FN(x)}'])
@gen
def ywI():
    M=ri(1,12);s=pk([.1,.2,.3,.5,.6]);a=pk([.5,1,2,3]);F=M*(10*s+a);return QN(f'A system of {M} kg goes up a slope (sin α = {s}), pulled with F = {FN(F)} N{g10}, no friction. a = ?',a,'m/s²',[F/M,10*s,F/M+10*s],['F − Mg sin α = Ma',f'{FN(F)} − {FN(M*10*s)} = {M} × a',f'a = {FN(a)}'])
@gen
def ywD():
    M,f=ri(2,60),pk([.5,1,1.5,2]);v=ri(2,30);return QN(f'The cable of a wagon is cut at {v} m/s. The friction gives a = −{FN(f)} m/s². The wagon stops after:',v/f,'s',[v*f if f!=1 else v*2,v*v/2/f,v/f/2],[f'−{FN(f)}t + {v} = 0',f't = {FN(v/f)}'])
TT('Pwa','All together','ywA ywC ywI');TT('Pwt','The string','ywT');TT('Pwf','With friction','ywF ywD')
QS={**QS,'physics-21-5':[(r"""
Pya | The force on a satellite is: | its weight, to the center of the Earth | nothing ; a force along v ; a force away from the Earth | It falls around the Earth
Pya | The motion of a satellite on a circle is: | uniform | accelerated ; decelerated ; at rest | The force is ⊥ to v: $a_t$ = 0
Pyb | A satellite goes farther from the Earth. Its speed is: | smaller | bigger ; the same ; 0 | v² = (a number) ÷ r
Pyh | r in the formulas is: | R + h | h ; R ; R − h | From the center of the Earth
Pyb | A geostationary satellite has the period: | 24 h | 1 h ; 12 h ; 365 days | It turns with the Earth
""",[('ysH',5),('ysV',6),('ysG',5)]),(r"""
Pya | $\f{v^2}{r}=g_h$ gives v = ? | $\r{g_h\,r}$ | $g_h\,r$ ; $\r{\f{g_h}{r}}$ ; $\f{g_h}{r}$ | v² = gr
Pyb | The mass of the satellite is 2 times bigger, the same orbit. v is: | the same | 2 times bigger ; 2 times smaller ; 4 times bigger | m goes away: mg = mv² ÷ r
Pyb | A geostationary satellite turns over: | the equator | the poles ; any city ; the sea only | It must turn in the plane of the equator, west to east
""",[('ysG',4),('ysT',5),('ysW',5),('ysV',4)]),(r"""
Pya | $g_h$ = ? (g₀ on the ground) | $g_0(\f{R}{R+h})^2$ | $g_0\f{R}{R+h}$ ; $g_0(\f{R+h}{R})^2$ ; $g_0(\f{R}{h})^2$ | g is 1 over the square of the distance
Pya | v = ? | $R\r{\f{g_0}{R+h}}$ | $\r{\f{g_0}{R+h}}$ ; $R\f{g_0}{R+h}$ ; $(R+h)\r{\f{g_0}{R}}$ | $\f{v^2}{R+h}=g_0(\f{R}{R+h})^2$
Pyb | Kepler: which number is the same for all the satellites of one planet? | $\f{T^2}{r^3}$ | $\f{T}{r}$ ; $\f{T^3}{r^2}$ ; $\f{T^2}{r}$ | $T=\f{2πr}{v}$ and v² = GM ÷ r
Pyb | $\f{T^2}{r^3}=\f{4π^2}{GM}$. With T and r of a moon we find: | the mass of the planet | the mass of the moon ; the radius of the planet ; the speed of light | M = 4π²r³ ÷ GT²
""",[('ysK',9),('ysW',4),('ysT',4)])],
'physics-22-1':[(r"""
Pga | Two equal masses. G is: | at the middle | at the first one ; at the second one ; outside | The same mass on the two sides
Pga | 1 kg at A and 5 kg at B. G is closer to: | B | A ; the middle ; we cannot know | G goes to the bigger mass
Pgr | G of a homogeneous rod is: | at its middle | at one end ; at 1/3 ; there is none | Homogeneous: the same everywhere
Pgb | $\vec{OG}$ = ? | $\f{\sum m_i\vec{OA_i}}{M}$ | $\sum m_i\vec{OA_i}$ ; $\f{\sum\vec{OA_i}}{M}$ ; $M\sum m_i\vec{OA_i}$ | M is the total mass
""",[('ycA',8),('ycR',4),('ycN',5)]),(r"""
Pgb | OG = −3 cm on an axis to the right. G is: | 3 cm on the left of O | 3 cm on the right of O ; at O ; impossible | − means the other side
Pgr | A system has a rod and a small ball. For the rod we use: | all its mass at its middle | its two ends ; half of its mass ; nothing | One body = its mass at its own G
Pga | For G on [AB]: | $m_A×AG=m_B×GB$ | $m_A×GB=m_B×AG$ ; AG = GB ; $m_A+AG=m_B+GB$ | The big mass has the small distance
""",[('ycB',7),('ycR',5),('ycM',6)]),(r"""
Pga | Two disks touch: radii 4 cm and 6 cm, masses 20 g and 30 g. The distance from the first center to G: | 6 cm | 5 cm ; 4 cm ; 10 cm | The centers are 4 + 6 = 10 cm apart ; 30 × 10 ÷ 50 = 6
Pgb | m₁ = 1 kg at (0, 3) and m₂ = 2 kg at (3, 0). G is at: | (2, 1) | (1, 2) ; (1.5, 1.5) ; (3, 3) | x = 2 × 3 ÷ 3 = 2 ; y = 1 × 3 ÷ 3 = 1
Pgb | We add a mass at G. Then G: | does not move | goes left ; goes right ; disappears | This mass gives 0 from G
Pgb | m₁ = 1 kg has x₁ = t², m₂ = 1 kg has x₂ = 2t. x of G: | $\f{t^2+2t}{2}$ | t² + 2t ; t² ; 2t² | (m₁x₁ + m₂x₂) ÷ 2
""",[('ycB',7),('ycN',5),('ycM',5)])],
'physics-22-2':[(r"""
Pia | The law for G: | $\sum\vec F_{ext}=M\vec a_G$ | $\sum\vec F_{int}=M\vec a_G$ ; $\sum\vec F_{ext}=M\vec v_G$ ; $\vec a_G=\vec g$, always | Only the forces from outside
Pii | Isolated system at rest. G: | stays at rest | moves faster ; turns ; falls | ΣF = 0: v of G does not change
Pii | A pushes B with 10 N. B pushes A with: | 10 N, the other way | 10 N, the same way ; 0 ; 5 N, the other way | Action and reaction
Pie | In an elevator with constant speed, R = ? | mg | 0 ; more than mg ; less than mg | a = 0
""",[('yiA',6),('yiR',6),('yiF',5)]),(r"""
Pie | The elevator starts to go up. We feel: | heavier | lighter ; the same ; no weight | R = m(g + a) > mg
Pii | A child walks on a plank on ice. The plank goes: | the other way | the same way ; up ; nowhere | G does not move
Pia | The internal forces: | do not change the motion of G | move G ; stop G ; are always 0 | Their sum is 0
""",[('yiE',8),('yiV',6),('yiR',4)]),(r"""
Pii | A child (50 kg) is at the end A of a plank (100 kg, 6 m). AG of the system: | 2 m | 3 m ; 1 m ; 4 m | The plank is at 3 m: 100 × 3 ÷ 150 = 2
Pii | The child (50 kg) walks at 2 m/s (ground). The plank (100 kg) goes back at: | 1 m/s | 2 m/s ; 4 m/s ; 0.5 m/s | 50 × 2 = 100 × v
Pie | A car brakes at 4 m/s² (m = 70 kg). The force that stops the driver: | 280 N, backward | 280 N, forward ; 700 N, backward ; 0 | ma = 70 × 4 ; a is backward
Pia | F₁ = 0.02 N on 20 g and F₂ = −0.06 N on 30 g. a of G: | −0.8 m/s² | 0.8 m/s² ; −1.6 m/s² ; −1 m/s² | ΣF = −0.04 N ; −0.04 ÷ 0.05 = −0.8
""",[('yiE',6),('yiV',7),('yiA',4)])],
'physics-22-3':[(r"""
Pwa | For the acceleration of all the wagons, we use: | F and the total mass | the tensions ; one wagon only ; the weights | The strings are inside the system
Pwt | For the tension of a string, we look at: | one wagon alone | all the system ; the ground ; the motor only | Then the string is outside
Pwt | The front car pulls. The biggest tension is in the string: | nearest to the pull | at the back ; all the same ; in the middle | It pulls more wagons
Pwf | Constant speed on a line. ΣF = ? | 0 | Ma ; Mg ; F | a = 0
""",[('ywA',7),('ywT',7),('ywD',4)]),(r"""
Pwa | F makes an angle β with the ground. The force that moves the wagon: | F cos β | F sin β ; F ; F tan β | The part on the ground
Pwa | On a slope, the weight pulls back with: | Mg sin α | Mg cos α ; Mg ; Mg tan α | The part along the slope
Pwf | The cable is cut. The wagon: | slows down, then stops | stops at once ; goes faster ; keeps its speed (with friction) | Only the friction is left
""",[('ywF',6),('ywC',6),('ywI',6)]),(r"""
Pwt | 20 kg – 10 kg – 15 kg, pulled by the 15 kg, a = 0.8 m/s². The tension between 20 and 10: | 16 N | 24 N ; 36 N ; 8 N | Behind this string: 20 kg ; 20 × 0.8
Pwt | 20 kg – 10 kg – 15 kg, pulled by the 15 kg, a = 0.8 m/s². The tension between 10 and 15: | 24 N | 16 N ; 36 N ; 12 N | Behind this string: 30 kg ; 30 × 0.8
Pwa | From rest, 4 m in 2 s. a = ? | 2 m/s² | 1 m/s² ; 4 m/s² ; 8 m/s² | 4 = ½ × a × 4
Pwt | A car goes up a slope and pulls a cart (100 kg, sin α = 0.1, g = 10), a = 1 m/s², no friction. The tension along the slope: | 200 N | 100 N ; 1000 N ; 0 | T − 100 = 100 × 1
""",[('ywI',6),('ywF',5),('ywC',6)])]}
WX['physics-21-5']=[WG('ysV',1),WG('ysG',2),WG('ysK',3),WG('ysW',4),WG('ysH',6),
g_('Match.','the force ; $a_t$ ; $a_n$ ; the period','the weight, to the center ; 0 ; $\\f{v^2}{r}$ ; $\\f{2πr}{v}$','A uniform motion on a circle'),
c_('A satellite goes to a bigger circle. Tap ALL that is true.','its speed is smaller ; its period is longer ; g is smaller there','its speed is bigger ; its weight is 0 ; T² ÷ r³ changes','v² = GM ÷ r'),
o_('Find the speed of a satellite at the height h.','The only force is the weight ; $\\f{v^2}{r}=g_h$ with r = R + h ; $g_h=g_0(\\f{R}{r})^2$ ; $v=R\\r{\\f{g_0}{R+h}}$','Force, a, g, v'),
P2('R = 6400 km, g₀ = 10 m/s². A satellite is at the height h = R. Find g there and v (in km/s, 2 decimals).',[('g =',2.5),('v =',5.66)],'g = 10 ÷ 4 = 2.5 ; v² = g × r = 2.5 × 12800000 = 32000000 ; v = 5657 m/s'),
s_('Show that the motion of a satellite on a circle is uniform.','The only force is the weight, to the center ; v is on the tangent, so the force is ⊥ to v ; $a_t$ = 0: the speed is constant'),
s_('Show that $\\f{T^2}{r^3}$ is constant.','$\\f{v^2}{r}=\\f{GM}{r^2}$, so $v^2=\\f{GM}{r}$ ; $T=\\f{2πr}{v}$, so $T^2=\\f{4π^2r^2}{v^2}=\\f{4π^2r^3}{GM}$ ; $\\f{T^2}{r^3}=\\f{4π^2}{GM}$: no r'),
s_('Find the height of a geostationary satellite. g = $\\f{4×10^{14}}{r^2}$ (SI), R = 6380 km.','T = 24 h = 86400 s ; T² = 4π²r³ ÷ (4 × 10¹⁴) ; r³ = 7.56 × 10²² ; r = 4.23 × 10⁷ m = 42300 km ; h = 42300 − 6380 = 35920 km, about 36000 km')]
WX['physics-22-1']=[WG('ycA',1),WG('ycB',2),WG('ycR',3),WG('ycM',4),WG('ycN',5),
g_('Match the system and G.','2 equal balls ; a homogeneous disk ; a rod ; 1 kg at A and 3 kg at B','the middle of the two ; its center ; its middle ; on [AB], 3 times closer to B','Think of the masses'),
c_('30 g at A and 60 g at B, AB = 12 cm. Tap ALL that is true.','AG = 8 cm ; BG = 4 cm ; G is closer to B','AG = 4 cm ; AG = 6 cm ; G is outside [AB]','60 × 12 ÷ 90 = 8'),
o_('Find G of a rod and a ball.','Put the mass of the rod at its middle ; Choose an origin O and an axis ; Multiply each mass by its position ; Add, then divide by the total mass','Rod, axis, products, division'),
P2('m₁ = 2 kg at (1, 4) and m₂ = 3 kg at (6, −1). Find x and y of G.',[('x =',4),('y =',1)],'(2 × 1 + 3 × 6) ÷ 5 = 4 ; (2 × 4 − 3 × 1) ÷ 5 = 1'),
s_('Show that $m_A\\vec{GA}+m_B\\vec{GB}=\\vec 0$.','Take O = G in $M\\vec{OG}=m_A\\vec{OA}+m_B\\vec{OB}$ ; The left side is $M\\vec{GG}=\\vec 0$'),
s_('A square plate of side 10 cm has 200 g. We put 50 g at one corner. How far is G from the center?','Center to corner: 10√2 ÷ 2 = 7.07 cm ; 50 × 7.07 ÷ 250 = 1.41 cm, to the corner'),
s_('$\\vec{OM_1}=t^2\\vec i+2t\\vec j$ (10 g) and $\\vec{OM_2}=−0.5t^2\\vec i+4\\vec j$ (20 g). Find the path of G.','x = (10t² − 10t²) ÷ 30 = 0 ; y = (20t + 80) ÷ 30 ; x = 0: G is on the axis Oy, uniform')]
WX['physics-22-2']=[WG('yiA',1),WG('yiR',2),WG('yiE',3),WG('yiV',4),WG('yiF',5),
g_('Match the elevator and R.','up, faster ; constant speed ; down, faster ; the cable is cut','more than mg ; mg ; less than mg ; 0','R = m(g + a), a is + up'),
c_('Two skaters at rest push each other (40 kg and 80 kg, no friction). Tap ALL that is true.','G stays at rest ; the forces are equal and opposite ; the 40 kg goes 2 times faster','the 80 kg pushes harder ; the two speeds are equal ; G follows the 80 kg','m₁v₁ = m₂v₂'),
o_('Find the recoil speed of a body.','The system is isolated: ΣF = 0 ; v of G does not change: 0 ; $m_1\\vec v_1+m_2\\vec v_2=\\vec 0$ ; v₂ = m₁v₁ ÷ m₂, the other way','Isolated, G, sum, speed'),
P2('A child (40 kg) pushes a box (20 kg) with 50 N for 0.8 s. No friction. Find the speeds of the box and of the child.',[('box =',2),('child =',1)],'50 ÷ 20 = 2.5 and 2.5 × 0.8 = 2 ; 50 ÷ 40 = 1.25 and 1.25 × 0.8 = 1'),
s_('In the last question, what is the speed of G after the push? Why?','v = (20 × 2 − 40 × 1) ÷ 60 = 0 ; The system is isolated and starts at rest: G stays at rest'),
s_('A child (50 kg) walks from one end of a plank (100 kg, 6 m) to the other, on still water. How far does the plank move?','G does not move ; The child moves 6 m on the plank ; 50(6 − x) = 100x ; x = 2 m, the other way'),
s_('Why does a car need seatbelts when it brakes at a = −4 m/s²? (m = 70 kg)','To slow down, the person needs a backward force: ma = 280 N ; The seat pushes up and forward only, so it cannot give this ; The belt gives the 280 N')]
WX['physics-22-3']=[WG('ywA',1),WG('ywT',2),WG('ywF',3),WG('ywC',4),WG('ywI',5),
g_('Match the question and the system.','the acceleration ; the tension between B and C ; the force of the motor','all the wagons ; the last wagon C alone ; all the wagons, with the friction','A string appears only when we cut there'),
c_('Two cars with a string, pulled with F, no friction. Tap ALL that is true.','they have the same a ; the tension is less than F ; the string pulls the two cars','the tension is F ; the back car has a smaller a ; the string pushes the front car','T = m₂a and F = (m₁ + m₂)a'),
o_('Find the tension between B and C.','Take all the system ; F = Ma gives a ; Take C alone ; T = m of C × a','a first, then the cut'),
P2('6 kg and 4 kg with a string, F = 30 N on the 6 kg, no friction. Find a and T.',[('a =',3),('T =',12)],'30 ÷ 10 = 3 ; 4 × 3 = 12'),
s_('A locomotive (50 t) pulls a wagon (150 t) at 20 m/s. Friction: 100 N for each ton. The cable is cut. Study the wagon.','Friction: 100 × 150 = 15000 N ; a = −15000 ÷ 150000 = −0.1 m/s²: decelerated ; It stops after 20 ÷ 0.1 = 200 s ; The distance: 400 ÷ 0.2 = 2000 m'),
s_('Wagons C (20 kg), B (10 kg), A (15 kg). A is pulled with F at β = 25°. From rest, 4.2 m in 3.21 s. Find F and the tensions.','a = 2 × 4.2 ÷ 3.21² = 0.815 m/s² ; F cos β = 45 × 0.815 = 36.7, so F = 40.5 N ; Between C and B: 20 × 0.815 = 16.3 N ; Between B and A: 30 × 0.815 = 24.5 N'),
s_('A truck pulls a cart of 1000 kg up a slope (sin α = 0.1, g = 10) at constant speed. Friction: 200 N. Find the tension along the slope.','a = 0 ; T = mg sin α + f ; T = 1000 + 200 = 1200 N')]
MD['physics-21-5']=['# Why does it not fall?','The only force is the weight, to the center of the Earth. It turns $\\vec v$ all the time.','- The force is ⊥ to v || a_t=0:\\ \\text{uniform}','- So a is normal || a=\\f{v^2}{r}=g_h','| r || r = R + h, from the **center** of the Earth','! Do not put h alone in the formula.','# g at the height h','= g_h=g_0(\\f{R}{R+h})^2','# The speed','- Put the two together || \\f{v^2}{R+h}=g_0\\f{R^2}{(R+h)^2}','- So || v=R\\r{\\f{g_0}{R+h}}','# The period','= T=\\f{2π(R+h)}{v}','@ ksa','# Kepler','For all the satellites of one planet:','= \\f{T^2}{r^3}=\\f{4π^2}{GM}','r × 4 gives T × 8.','# Geostationary','It stays over one city. T = 24 h, over the equator, from west to east.']
MD['physics-22-1']=['# What is G?','G is the center of all the mass. We can hold the system in balance at G.','= \\vec{OG}=\\f{m_1\\vec{OA_1}+m_2\\vec{OA_2}+…}{M}','M is the total mass.','# Two bodies','@ kma','- From A || AG=\\f{m_B×AB}{m_A+m_B}','! G is closer to the **bigger** mass.','# Three bodies: use signs','[[S ~ma:-15,A,50;0,O,40;10,B,30 0]]','Right is +, left is −.','- The sum || 50×(−15)+40×0+30×10=−450','- Divide || OG=\\f{−450}{120}=−3.75\\ \\text{cm}','− means G is on the left of O.','# A rod or a disk','Put all its mass at its own center.','- Rod 100 g, 15 cm, with 50 g at the end || OG=\\f{100×7.5+50×15}{150}=10\\ \\text{cm}']
MD['physics-22-2']=['# One law for G','= \\sum\\vec F_{ext}=M\\vec a_G','Only the forces from **outside** count. The internal forces (springs, strings, pushes between the parts) give 0.','# Isolated system','ΣF = 0, so the speed of G never changes.','- At rest before || m_1\\vec v_1+m_2\\vec v_2=\\vec 0','- So || m_1v_1=m_2v_2','The small mass goes faster, the other way.','@ kmg','# Example: a spring','200 g and 400 g at rest. The 400 g goes at 0.3 m/s.','- The 200 g || v=\\f{400×0.3}{200}=0.6\\ \\text{m/s}','# Action and reaction','A pushes B, and B pushes A: the same force, the other way.','# In an elevator','The floor pushes with R (this is what the scale shows).','| a is up || R = m(g + a): heavier','| a = 0 || R = mg','| a is down || R = m(g − a): lighter','! Look at a, not at v. Going up and slowing down: a is **down**.']
MD['physics-22-3']=['# Step 1: all together','The strings are inside, so they do not count.','= F=(m_1+m_2+m_3)\\,a','# Step 2: cut the string','Take only the part **behind** the string.','= T=m_{\\text{behind}}×a','# Example','C (20 kg) – B (10 kg) – A (15 kg). A is pulled with 90 N.','- a || a=\\f{90}{45}=2\\ \\text{m/s}^2','- Between C and B || T=20×2=40\\ \\text{N}','- Between B and A || T=30×2=60\\ \\text{N}','! The tension is not F. It is smaller.','@ kwg','# F with an angle β','Only F cos β pulls forward.','= F\\cos β=Ma','# With friction, on a slope','= F−f−Mg\\sin α=Ma','| constant speed || a = 0','# The cable is cut','The wagon has only the friction: it slows down and stops.']
