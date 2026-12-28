# Physics, unit 23: Rotation (5 lessons)
PUN.append({'k':23,'n':'Rotation','l':['Moment of a force','Equilibrium','Moment of inertia','Newton’s law for rotation','Pulleys and masses']})
TW='The + side is anticlockwise. '
# --- moment
@gen
def ymA():
    F,d_=ri(2,40),ri(1,20)*5;x=F*d_/100;return QN(f'F = {F} N is at {d_} cm from the axis (⊥ distance). The size of its moment:',x,'N·m',[F*d_,F/d_*100 if F*100/d_!=x else F,x/10],['M = F × d, with d in m',f'{F} × {FN(d_/100)} = {FN(x)}'])
@gen
def ymS():
    F,d_=ri(2,40),ri(1,12)*10;x=F*d_/200;return QN(f'F = {F} N acts at A, OA = {d_} cm. F makes 30° with (OA). The size of its moment about O:',x,'N·m',[F*d_/100,F*d_/100*.866,F*d_/2],['d = OA × sin 30°',f'd = {FN(d_/100)} × 0.5 = {FN(d_/200)} m',f'{F} × {FN(d_/200)} = {FN(x)}'])
@gen
def ymD():
    F,d_=ri(2,30),pk([5,10,15,20,25,30,40,50,60]);x=F*d_/100;return QN(f'A force of {F} N has a moment of {FN(x)} N·m. Its distance to the axis:',d_/100,'m',[x*F,F/x,d_/10],['d = M ÷ F',f'{FN(x)} ÷ {F} = {FN(d_/100)}'])
def bar():
    o=ri(2,8);x=pk([z for z in range(0,11) if abs(z-o)>1]);u=pk('ud');return o,x,u,1 if (x>o)==(u=='u') else -1
@gen
def ymG():
    o,x,u,s=bar();c=['anticlockwise: +','clockwise: −'][s<0];return TW+f'The bar can turn around O. F turns it:[[S ~le:{o};{x},{u},F 0]]',c,[['clockwise: −','anticlockwise: +'][s<0],'it does not turn: 0','we cannot know'],[f'F is on the {"right" if x>o else "left"} and pushes {"up" if u=="u" else "down"}',c]
@gen
def ymV():
    o,x,u,s=bar();F=ri(2,20);v=s*F*abs(x-o)/10;return QN(TW+f'F = {F} N, OA = {abs(x-o)*10} cm. Its moment about O:[[S ~le:{o};{x},{u},F 0]]',v,'N·m',[-v,v*10,F],[f'The size: {F} × {FN(abs(x-o)/10)} = {FN(abs(v))}',f'It turns {"anticlockwise: +" if s>0 else "clockwise: −"}'])
@gen
def ymT():
    o=ri(3,7);a,b=ri(0,o-2),ri(o+2,10);u,w=pk('ud'),pk('ud');F,H=ri(1,12),ri(1,12);v=((1 if u=='d' else -1)*F*(o-a)+(1 if w=='u' else -1)*H*(b-o))/10;assert v;return QN(TW+f'F₁ = {F} N at {(o-a)*10} cm from O, F₂ = {H} N at {(b-o)*10} cm. The sum of the moments:[[S ~le:{o};{a},{u},F₁;{b},{w},F₂ 0]]',v,'N·m',[-v,(F*(o-a)+H*(b-o))/10 if u!='d' or w!='u' else v+.5,(F*(o-a)-H*(b-o))/10 or 1],[f'F₁: {"+" if u=="d" else "−"}{FN(F*(o-a)/10)}. F₂: {"+" if w=="u" else "−"}{FN(H*(b-o)/10)}',f'The sum: {FN(v)}'])
TT('Pma','F × d','ymA ymD ymS');TT('Pmg','The sign','ymG ymV ymT');TT('Pmz','Moment 0','ymG')
# --- equilibrium
@gen
def yeA():
    a,b,F=ri(1,8),ri(1,8),ri(1,20);x=F*a/b;assert a!=b and ok3(x*100);k=max(a,b);return QN(f'The bar is in balance. F₁ = {F} N at {a*10} cm from O, F₂ at {b*10} cm on the other side. F₂ = ?[[S ~le:5;{5-5*a/k:g},d,F₁;{5+5*b/k:g},d,F₂ 0]]',x,'N',[F*b/a,F,F*a*b/10],['The moments are equal: F₁d₁ = F₂d₂',f'{F} × {a*10} = F₂ × {b*10}',f'F₂ = {FN(x)}'])
@gen
def yeD():
    F,H,a=ri(1,12),ri(1,12),ri(2,12)*5;x=F*a/H;assert F!=H and ok3(x*10) and x<=150;return QN(f'A bar turns around O. F₁ = {F} N, down, is {a} cm on the left. Where do we put F₂ = {H} N, down, for the balance?',x,'cm',[a,a*H/F,a*F],['F₁d₁ = F₂d₂',f'{F} × {a} = {H} × d',f'd = {FN(x)}, on the right'])
@gen
def yeO():
    a,b=ri(2,40),ri(2,40);P_=ri(1,20);return QN(f'The bar (weight {P_} N) is in balance on a support at O. F₁ = {a} N and F₂ = {b} N are down. The support pushes up with:',a+b+P_,'N',[a+b,abs(a-b)+P_,P_],['ΣF = 0: up = down',f'{P_} + {a} + {b} = {a+b+P_}'])
@gen
def yeB():
    M,L_,d_=ri(1,20)*2,ri(3,12)*10,ri(1,5)*5;e=L_/2-d_;assert e>0;x=M*e/d_;assert e!=d_ and ok3(x*10) and x<400;return QN(f'A homogeneous bar AB, {M*10} g and {L_} cm, turns around O, AO = {d_} cm. Which mass at A keeps it in balance?',x*10,'g',[M*10,M*10*d_/e,M*5],[f'The weight of the bar is at its middle, {L_//2} − {d_} = {FN(e)} cm from O',f'm × {d_} = {M*10} × {FN(e)}',f'm = {FN(x*10)}'])
@gen
def yeC():
    m=ri(1,30);k=pk([0,1]);return QN(f'A homogeneous bar AB of {m} kg is horizontal. It turns around A. A string at B holds it, {["vertical","at 30° with the bar"][k]}{g10}. The tension:',[5*m,10*m][k],'N',[[10*m,5*m][k],20*m,5*m*.866],['Moments about A: the weight is at L ÷ 2',[f'T × L = {10*m} × L ÷ 2',f'T × L × sin 30° = {10*m} × L ÷ 2'][k],f'T = {[5*m,10*m][k]}'])
@gen
def yeT():
    C_,q=ri(1,20)/10,ri(1,12)/10;return QN(f'A wire has the constant C = {FN(C_)} N·m/rad. It turns by θ = {FN(q)} rad. Its moment (size):',C_*q,'N·m',[C_/q,C_+q,C_*q*q/2],['M = C × θ',f'{FN(C_)} × {FN(q)} = {FN(C_*q)}'])
TT('Pea','F₁d₁ = F₂d₂','yeA yeD');TT('Peo','ΣF = 0','yeO');TT('Peb','The weight of the bar','yeB yeC');TT('Pet','Twisted wire','yeT')
# --- inertia
@gen
def yjP():
    m,d_=pk([.1,.2,.3,.5,1,2,3,4,5,8]),pk([.1,.2,.3,.5,1,2,3]);x=m*d_*d_;assert ok3(x) and d_!=1;return QN(f'A small ball of {FN(m)} kg is at {FN(d_)} m from the axis. I = ?',x,'kg·m²',[m*d_,x/2,m*m*d_],['I = md²',f'{FN(m)} × {FN(d_)}² = {FN(x)}'])
SHP=[('disk','½mR²',.5),('hoop','mR²',1),('sphere','⅖mR²',.4)]
@gen
def yjD():
    k=pk([0,1,2]);m,R=pk([.5,1,2,3,4,5,6,8,10]),pk([.1,.2,.3,.4,.5,1]);nm,f_,c=SHP[k];x=c*m*R*R;assert ok3(x);return QN(f'A homogeneous {nm}: m = {FN(m)} kg, R = {FN(R)} m. I about its axis:',x,'kg·m²',[z[2]*m*R*R for z in SHP if z[0]!=nm]+[c*m*R],[f'{nm}: I = {f_}',f'{FN(c)} × {FN(m)} × {FN(round(R*R,3))} = {FN(x)}'])
@gen
def yjR():
    m,L_=pk([.6,1.2,2.4,3,6,12,.3,1.5,4.8]),pk([.2,.4,.5,1,2,3]);x=m*L_*L_/12;assert ok3(x);return QN(f'A homogeneous rod: m = {FN(m)} kg, L = {FN(L_)} m. I about its center:',x,'kg·m²',[m*L_*L_/2,m*L_*L_,m*L_*L_/3],['I = mL² ÷ 12',f'{FN(m)} × {FN(round(L_*L_,3))} ÷ 12 = {FN(x)}'])
@gen
def yjS():
    a,b=ri(1,9),ri(1,9);p,q=pk([1,2,3,4,5]),pk([1,2,3,4,5]);x=(a*p*p+b*q*q)/100;assert p!=q;return QN(f'{a} kg at {p*10} cm from the axis and {b} kg at {q*10} cm. I of the system:',x,'kg·m²',[(a+b)*(p+q)**2/100,(a*p+b*q)/10,(a+b)*p*q/100],['I = m₁d₁² + m₂d₂²',f'{a} × {FN(p*p/100)} + {b} × {FN(q*q/100)} = {FN(x)}'])
@gen
def yjT():
    M,L_,m=pk([1.2,2.4,3,6,12]),pk([.4,1,2]),pk([.1,.2,.5,1,2,3]);r=M*L_*L_/12;x=r+2*m*(L_/2)**2;assert ok3(x,r);return QN(f'A rod ({FN(M)} kg, {FN(L_)} m) has a ball of {FN(m)} kg at each end. I about the center:',x,'kg·m²',[r,r+2*m*L_*L_,(M+2*m)*L_*L_/12],[f'The rod: ML² ÷ 12 = {FN(r)}',f'The balls: 2 × {FN(m)} × {FN(L_/2)}² = {FN(2*m*(L_/2)**2)}',f'I = {FN(x)}'])
TT('Pja','md²','yjP yjS');TT('Pjd','Disk, hoop, sphere','yjD');TT('Pjr','Rod','yjR yjT')
# --- law
@gen
def yrA():
    I,q=pk([.1,.2,.25,.4,.5,.8,1.2,2,3,4,5]),pk([.5,1,2,3,4,5,8,10,20]);M=I*q;k=pk([0,1]);return QN([f'I = {FN(I)} kg·m² and ΣM = {FN(M)} N·m. θ″ = ?',f'I = {FN(I)} kg·m² and θ″ = {FN(q)} rad/s². ΣM = ?'][k],[q,M][k],['rad/s²','N·m'][k],[[M*I,I/M],[q/I,q+I]][k],['ΣM = Iθ″',[f'{FN(M)} ÷ {FN(I)} = {FN(q)}',f'{FN(I)} × {FN(q)} = {FN(M)}'][k]])
@gen
def yrF():
    m,R,F=pk([1,2,4,5,8,10]),pk([.1,.2,.25,.4,.5]),ri(1,20);x=2*F/(m*R);assert ok3(x*10);return QN(f'A disk ({m} kg, R = {FN(R)} m) is pulled by a tangent force F = {F} N. θ″ = ?',x,'rad/s²',[F/(m*R),F*R,2*F/(m*R*R)],['FR = ½mR² × θ″',f'{FN(F*R)} = {FN(m*R*R/2)} × θ″',f'θ″ = {FN(x)}'])
@gen
def yrV():
    q,t,w=ri(1,12),ri(2,9),pk([0,0,2,5,10]);return QN(f'θ″ = {q} rad/s², θ′₀ = {w} rad/s. θ′ after {t} s:',q*t+w,'rad/s',[q*t*t/2+w*t,q*t if w else q*t/2,q+w],['θ′ = θ″t + θ′₀',f'{q} × {t} + {w} = {q*t+w}'])
@gen
def yrN():
    q,t=ri(1,12),ri(2,9);x=q*t*t/2;return QN(f'From rest, θ″ = {q} rad/s². The angle after {t} s:',x,'rad',[q*t,q*t*t,q*t/2],['θ = ½θ″t²',f'0.5 × {q} × {t*t} = {FN(x)}'])
@gen
def yrB():
    I,w,t=pk([.1,.2,.5,1,2,4]),ri(2,20)*2,pk([2,4,5,8,10]);q=w/t;x=I*q;assert ok3(x);return QN(f'A wheel (I = {FN(I)} kg·m²) turns at {w} rad/s. The friction stops it in {t} s. The moment of the friction:',-x,'N·m',[x,-I*w*t,-q if I!=1 else -w],[f'θ″ = −{w} ÷ {t} = −{FN(q)}',f'M = {FN(I)} × (−{FN(q)}) = −{FN(x)}'])
@gen
def yrQ():
    q,a=ri(1,10),ri(1,40);w2=2*q*a;w=math.isqrt(w2);assert w*w==w2;return QN(f'From rest, θ″ = {q} rad/s². θ′ after an angle of {a} rad:',w,'rad/s',[w2,q*a,w/2],['θ′² = 2θ″θ',f'2 × {q} × {a} = {w2}',f'θ′ = √{w2} = {w}'])
TT('Pra','ΣM = Iθ″','yrA yrF');TT('Prt','Time and angle','yrV yrN yrQ');TT('Prb','Braking','yrB')
# --- pulleys
@gen
def ypO():
    m,i=ri(1,12),ri(1,12);x=10*m/(m+i);assert ok3(x*10);return QN(f'A mass m = {m} kg hangs from a pulley with I ÷ r² = {i} kg{g10}. a = ?[[S ~pu:m, 0]]',x,'m/s²',[10,10*m/i if m!=i else 3,10*i/(m+i) if m!=i else 4],['mg − T = ma and T = (I ÷ r²)a','a = mg ÷ (m + I ÷ r²)',f'{10*m} ÷ {m+i} = {FN(x)}'])
@gen
def ypD():
    a,b,i=ri(2,12),ri(1,11),pk([0,1,2,3,4,5]);assert a>b;x=10*(a-b)/(a+b+i);assert ok3(x*10);return QN(f'M = {a} kg, m = {b} kg, {"the pulley has no mass" if not i else f"I ÷ r² = {i} kg"}{g10}. a = ?[[S ~pu:m,M 0]]',x,'m/s²',[10*(a-b)/(a+b) if i else 10*a/(a+b),10*(a+b)/(a+b+i) if i else 5*(a-b)/(a+b),10*a/(a+b+i) if i else 10*(a-b)/a],['a = (M − m)g ÷ (M + m + I ÷ r²)',f'{10*(a-b)} ÷ {a+b+i} = {FN(x)}'])
@gen
def ypH():
    a,b,i=ri(1,12),ri(1,12),pk([0,1,2,3,4]);x=10*b/(a+b+i);assert ok3(x*10);return QN(f'M = {a} kg on the table (no friction), m = {b} kg hangs, {"the pulley has no mass" if not i else f"I ÷ r² = {i} kg"}{g10}. a = ?[[S ~ph:M,m 0]]',x,'m/s²',[10*b/a if a!=b else 10,10,10*a/(a+b+i) if a!=b else 2],['Only mg pulls: mg = (M + m + I ÷ r²)a',f'{10*b} ÷ {a+b+i} = {FN(x)}'])
@gen
def ypT():
    m,a=ri(1,12),pk([.5,1,2,2.5,3,4,5,6,8]);k=pk([0,1]);x=m*(10-a if k==0 else 10+a);return QN(f'A mass of {m} kg goes {["down","up"][k]} with the acceleration {FN(a)} m/s²{g10}. The tension of its string:',x,'N',[10*m,m*(10+a if k==0 else 10-a),m*a],[['mg − T = ma','T − mg = ma'][k],f'T = {m} × (10 {"−+"[k]} {FN(a)}) = {FN(x)}'])
@gen
def ypA():
    r,q=pk([2,4,5,10,20,25,40]),ri(1,20)*2;x=r*q/100;k=pk([0,1]);return QN([f'r = {r} cm and θ″ = {q} rad/s². The string does not slide. a of the mass:',f'r = {r} cm. The string does not slide and a = {FN(x)} m/s². θ″ of the pulley:'][k],[x,q][k],['m/s²','rad/s²'][k],[[q/r*100,r*q],[x*r/100,x/r]][k],['a = rθ″',[f'{FN(r/100)} × {q} = {FN(x)}',f'{FN(x)} ÷ {FN(r/100)} = {q}'][k]])
@gen
def ypI():
    M,r=pk([1,2,3,4,5,6,8,10,12,20]),pk([5,10,20]);return QN(f'The pulley is a disk of {M} kg, r = {r} cm. I ÷ r² = ?',M/2,'kg',[M,M*r/200,2*M],['I = ½Mr²',f'I ÷ r² = {M} ÷ 2 = {FN(M/2)}'])
TT('Ppa','a = rθ″','ypA ypI');TT('Ppt','The tension','ypT');TT('Ppd','The acceleration','ypD ypO ypH')
QS={**QS,'physics-23-1':[(r"""
Pma | The moment of a force is: | F × d | F ÷ d ; F + d ; m × d | d is the ⊥ distance to the axis
Pma | The unit of the moment: | N·m | N ; N/m ; kg·m² | Newton × metre
Pmz | The line of F passes through O. Its moment is: | 0 | F ; F × d ; the biggest | d = 0
Pmg | We push a door far from the hinges. It is: | easier | harder ; the same ; impossible | d is bigger, so the moment is bigger
""",[('ymA',6),('ymD',4),('ymG',6)]),(r"""
Pmz | F is parallel to the axis. Its moment is: | 0 | F × d ; F ; −F × d | It cannot turn the body
Pma | F makes the angle α with (OA). d = ? | OA sin α | OA cos α ; OA ; OA tan α | The ⊥ distance from O to the line of F
Pmg | A big moment with a small force needs: | a big distance | a small distance ; a big mass ; a thin axis | M = F × d
""",[('ymS',6),('ymV',7),('ymA',5)]),(r"""
Pma | F = 15 N at C, OC = 35 cm, angle 30°, clockwise. Its moment (+ anticlockwise): | −2.625 N·m | 2.625 N·m ; −5.25 N·m ; −4.55 N·m | d = 0.35 × 0.5 = 0.175 ; 15 × 0.175 = 2.625, clockwise: −
Pmg | A disk, R = 15 cm. F = 6 N is tangent to it. The size of the moment: | 0.9 N·m | 90 N·m ; 0.45 N·m ; 0 | Tangent: d = R ; 6 × 0.15 = 0.9
Pmg | Two opposite forces of 10 N, 20 cm apart (a couple). The size of the total moment: | 2 N·m | 0 ; 4 N·m ; 200 N·m | F × the distance between them ; 10 × 0.2 = 2
""",[('ymT',12),('ymS',6)])],
'physics-23-2':[(r"""
Pea | A body does not turn. Then: | the sum of the moments is 0 | every force is 0 ; every moment is 0 ; I = 0 | The + and the − are equal
Peo | A body is in equilibrium. We need: | ΣF = 0 and ΣM = 0 | only ΣF = 0 ; only ΣM = 0 ; m = 0 | It does not move and it does not turn
Peb | The weight of a homogeneous bar acts: | at its middle | at the support ; at one end ; everywhere, so nowhere | At G
Pea | The child is heavier. On the seesaw he must sit: | closer to O | farther from O ; at the end ; anywhere | Big force, small distance
""",[('yeA',8),('yeO',6),('yeD',4)]),(r"""
Peb | The bar turns around its middle. The moment of its weight is: | 0 | mg × L ; mg × L ÷ 2 ; mg | The line of the weight passes through O
Peo | We take the moments about A. The force at A gives: | 0 | F × L ; F ÷ 2 ; the biggest moment | d = 0: this is why we choose A
Pea | O is 10 cm from A. 40 g at A. Where do we put 20 g for the balance (light bar)? | 20 cm from O | 10 cm from O ; 5 cm from O ; 40 cm from O | 40 × 10 = 20 × d
""",[('yeC',6),('yeB',7),('yeD',5)]),(r"""
Peb | A bar of 40 g, 30 cm. AO = 10 cm. The mass at A for the balance: | 20 g | 40 g ; 10 g ; 80 g | The middle is 5 cm from O ; m × 10 = 40 × 5
Pet | A twisted wire turns a bar back with: | a moment −Cθ | a force Cθ ; no moment ; the moment mg | The opposite side of the turn
Pet | Two forces F, at ℓ on each side, turn the bar. The wire stops it at θ. Then: | 2Fℓ = Cθ | Fℓ = 2Cθ ; F = Cθ ; 2F = Cℓ | Each force gives Fℓ
""",[('yeB',6),('yeT',6),('yeC',6)])],
'physics-23-3':[(r"""
Pja | I of a small ball at the distance d: | md² | md ; ½md² ; m²d | The distance is squared
Pjd | I of a homogeneous disk about its axis: | ½mR² | mR² ; ⅖mR² ; mL² ÷ 12 | The mass is spread from the center to R
Pjd | I of a hoop (all the mass at R): | mR² | ½mR² ; ⅖mR² ; 2mR² | Every piece is at the distance R
Pjr | I of a homogeneous rod about its center: | $\f{1}{12}mL^2$ | mL² ; ½mL² ; ⅖mL² | L is the full length
Pja | The unit of I: | kg·m² | kg·m ; N·m ; kg | mass × distance²
""",[('yjP',7),('yjD',9)]),(r"""
Pja | The ball goes 2 times farther from the axis. I is: | 4 times bigger | 2 times bigger ; the same ; 8 times bigger | d² gives 4
Pjd | The same mass and the same R. Which one is harder to turn? | the hoop | the disk ; the sphere ; all the same | mR² is the biggest
Pja | A big I means: | hard to turn and hard to stop | easy to turn ; heavy only ; fast | I is like the mass, for rotation
""",[('yjS',7),('yjR',7),('yjD',4)]),(r"""
Pjr | A door (M, width a) turns around its side: I = ⅓Ma². For 24 kg and 1 m: | 8 kg·m² | 24 kg·m² ; 2 kg·m² ; 12 kg·m² | 24 × 1 ÷ 3
Pja | Two disks are fixed on the same axis: I₁ = 0.02 and I₂ = 0.05. I = ? | 0.07 | 0.03 ; 0.001 ; 0.035 | The same axis: we add
Pja | A skater pulls his arms in. His I: | gets smaller | gets bigger ; is the same ; is 0 | The mass comes closer to the axis
""",[('yjT',7),('yjS',6),('yjR',5)])],
'physics-23-4':[(r"""
Pra | Newton's law for rotation: | $\sum M=Iθ″$ | $\sum M=Iθ′$ ; $\sum F=Iθ″$ ; $\sum M=mθ″$ | Like ΣF = ma
Pra | In rotation, I plays the role of: | the mass | the force ; the speed ; the acceleration | ΣF = ma and ΣM = Iθ″
Pra | ΣM = 0. The rotation is: | uniform (or at rest) | accelerated ; decelerated ; impossible | θ″ = 0
Prt | θ″ is constant, from rest. θ = ? | ½θ″t² | θ″t ; θ″t² ; ½θ′ | Like x = ½at²
""",[('yrA',8),('yrV',5),('yrN',4)]),(r"""
Prb | The graph of θ′ goes down as a line to 0. The motion is: | uniformly decelerated | uniform ; accelerated ; at rest | θ″ is constant and −
Prt | We do not know the time. We use: | θ′² − θ′₀² = 2θ″(θ − θ₀) | θ′ = θ″t + θ′₀ ; θ = ½θ″t² ; ΣF = ma | There is no t
Pra | A disk with a tangent force F. The moment is: | FR | F ; ½FR ; FR² | d = R
""",[('yrF',7),('yrB',7),('yrQ',4)]),(r"""
Prb | A car wheel, R = 0.3 m, goes at 60 km/h. θ′ = ? | 55.6 rad/s | 200 rad/s ; 5 rad/s ; 18 rad/s | 60 ÷ 3.6 = 16.67 m/s ; 16.67 ÷ 0.3 = 55.6
Prt | From rest, a sphere makes 500 turns in 5 s. θ″ = ? | 251 rad/s² | 40 rad/s² ; 100 rad/s² ; 20 rad/s² | θ = 500 × 2π = 3142 rad ; 2 × 3142 ÷ 25 = 251
Pra | A door: I = 4.7 kg·m². We push 40 N at 0.75 m, ⊥. θ″ = ? | 6.4 rad/s² | 8.5 rad/s² ; 141 rad/s² ; 0.16 rad/s² | 40 × 0.75 = 30 ; 30 ÷ 4.7 = 6.4
""",[('yrQ',5),('yrB',6),('yrF',7)])],
'physics-23-5':[(r"""
Ppa | The string does not slide on the pulley. Then: | a = rθ″ | a = θ″ ; a = θ″ ÷ r ; a = r + θ″ | The edge moves like the string
Ppt | The string has no mass. The tension is: | the same all along one side | bigger at the top ; 0 ; mg everywhere | Nothing to accelerate in the string
Ppt | The mass goes down, faster. T is: | less than mg | mg ; more than mg ; 0 | mg − T = ma
Ppd | With a heavier pulley, a is: | smaller | bigger ; the same ; g | More to move
""",[('ypA',6),('ypT',6),('ypI',5)]),(r"""
Ppt | The pulley has a mass. The two tensions: | are different | are the same ; are 0 ; are mg | Their difference turns the pulley: (T₁ − T₂)r = Iθ″
Ppd | M = m. The system from rest: | stays at rest | goes to M ; goes to m ; turns faster and faster | (M − m)g = 0
Ppd | Two masses on one string (no sliding) have: | the same a (size) | different a ; a = g ; a = 0 | The length of the string does not change
""",[('ypO',6),('ypD',6),('ypT',6)]),(r"""
Ppd | $a=\f{(M−m)g}{M+m+\f{I}{r^2}}$. For M on a slope α (no friction), the top becomes: | (M sin α − m)g | (M − m sin α)g ; (M cos α − m)g ; (M − m)g sin α | Only Mg sin α pulls along the slope
Ppd | M = 100 g, m = 20 g, I ÷ r² = 5 g, g = 10. a = ? | 6.4 m/s² | 6.67 m/s² ; 8 m/s² ; 10 m/s² | 0.08 × 10 ÷ 0.125 = 6.4
Ppt | We cut the string of the hanging mass. It: | falls with g | stops ; keeps its a ; goes up | Only the weight is left
Ppa | From rest, a = 2 m/s², r = 0.1 m. The turns of the pulley after 2 s: | 6.4 | 40 ; 4 ; 20 | d = 4 m, θ = 4 ÷ 0.1 = 40 rad ; 40 ÷ 6.28 = 6.37
""",[('ypH',7),('ypD',6),('ypO',4)])]}
WX['physics-23-1']=[WG('ymA',1),WG('ymS',2),WG('ymV',3),WG('ymT',4),WG('ymD',5),
g_('Match the force and its moment.','its line passes through O ; ⊥ to OA ; 30° with OA ; parallel to the axis','0, because d = 0 ; F × OA ; F × OA ÷ 2 ; 0, it cannot turn','d = OA sin α'),
c_('Tap ALL the ways to make the moment bigger.','push harder ; push farther from the axis ; push ⊥ to the door','push closer to the hinges ; push toward the hinges ; pull along the axis','M = F × OA × sin α'),
o_('Find the moment of a force about O.','Draw the line of the force ; Draw the ⊥ from O to this line ; Find d with sin ; Multiply F × d ; Put the sign','Line, distance, product, sign'),
P2('F₁ = 5 N, down, 10 cm on the left of O. F₂ = 5 N, up, 13 cm on the right of O. Find the moments (+ anticlockwise).',[('M₁ =',.5),('M₂ =',.65)],'5 × 0.1 = 0.5, left and down: + ; 5 × 0.13 = 0.65, right and up: +'),
s_('A disk, R = 15 cm. F = 12 N acts at A on the edge and makes 30° with (OA). Find the size of the moment.','d = 0.15 × sin 30° = 0.075 m ; M = 12 × 0.075 = 0.9 N·m'),
s_('Show that a couple (two opposite forces F, a distance D apart) has the same moment about any point O between them.','d₁ + d₂ = D ; They turn the same way: Fd₁ + Fd₂ = F(d₁ + d₂) ; = FD: O is not in it'),
s_('A nut needs 30 N·m. A person can push with 100 N. How long must the wrench be?','d = 30 ÷ 100 = 0.3 m ; At least 30 cm, with a ⊥ push')]
WX['physics-23-2']=[WG('yeA',1),WG('yeB',2),WG('yeC',3),WG('yeD',4),WG('yeO',5),
g_('Match the force and where it acts.','the weight of the bar ; the push of the support ; the tension','at the middle ; at O ; at the point of the string','Three points on the bar'),
c_('A bar is in balance. Tap ALL that is true.','ΣF = 0 ; ΣM about O = 0 ; ΣM about A = 0','all the moments are 0 ; there is no force ; O is always the middle','The sum of the moments is 0 about every point'),
o_('Solve an equilibrium.','Draw all the forces ; Choose the axis where an unknown force acts ; ΣM = 0 gives one force ; ΣF = 0 gives the other one','Draw, axis, moments, forces'),
P2('A bar of 80 g turns at O, OA = 10 cm, and G is 15 cm from O on the other side. Find the mass at A (g) and the push at O (N), g = 10.',[('m =',120),('R =',2)],'m × 10 = 80 × 15: m = 120 g ; 0.2 × 10 = 2 N'),
s_('A homogeneous bar AB (2 kg) turns around A. A string at B, at 30° with the bar, holds it horizontal (g = 10). Find T and the force at A.','Moments about A: T × L × 0.5 = 20 × L ÷ 2, so T = 20 N ; x: T cos 30° = 17.3 N ; y: 20 − 20 × 0.5 = 10 N ; R = √(17.3² + 10²) = 20 N, at 30° over the bar'),
s_('Cavendish: two balls m on a bar 2ℓ, two big balls M at the distance d. The wire (constant C) stops at θ. Find G.','Each force: F = GMm ÷ d² ; The two moments: 2Fℓ ; Equilibrium: 2GMmℓ ÷ d² = Cθ ; G = Cθd² ÷ (2Mmℓ)'),
s_('A disk of 300 g hangs from two vertical strings at the two ends of its diameter (g = 10). Find the tensions.','Moments about one end: T × 2R = 3 × R ; T = 1.5 N ; The other one: 3 − 1.5 = 1.5 N')]
WX['physics-23-3']=[WG('yjP',1),WG('yjD',2),WG('yjR',3),WG('yjS',4),WG('yjT',5),
g_('Match the body and I.','ball at d ; disk ; hoop ; sphere ; rod','md² ; ½mR² ; mR² ; ⅖mR² ; mL² ÷ 12','About the axis of the body'),
c_('Tap ALL the ways to make I bigger.','add mass at the edge ; move the mass far from the axis ; use a hoop, not a disk (same m, R)','move the mass to the axis ; turn faster ; push harder','I needs only the mass and the distances'),
o_('Find I of a rod with two balls.','I of the rod about O ; $m d^2$ for the first ball ; $m d^2$ for the second ball ; Add the three','The same axis for all'),
P2('A rod (0.1 kg, 0.6 m) has 50 g at one end, about its center. Find I of the rod and I total (kg·m²).',[('rod =',.003),('I =',.0075)],'0.1 × 0.36 ÷ 12 = 0.003 ; 0.05 × 0.3² = 0.0045 ; 0.003 + 0.0045 = 0.0075'),
s_('A pulley has two disks: 20 g, R = 5 cm and 50 g, R = 10 cm. Find I.','½ × 0.02 × 0.05² = 2.5 × 10⁻⁵ ; ½ × 0.05 × 0.1² = 2.5 × 10⁻⁴ ; I = 2.75 × 10⁻⁴ kg·m²'),
s_('A hoop (20 g, diameter 20 cm) has 10 g fixed on it. Find I about its axis.','R = 0.1 m ; Hoop: 0.02 × 0.01 = 2 × 10⁻⁴ ; Ball: 0.01 × 0.01 = 10⁻⁴ ; I = 3 × 10⁻⁴ kg·m²'),
s_('Why do we put the mass of a flywheel on its edge?','I = md²: far from the axis, I is big ; It is hard to slow down: it turns smoothly')]
WX['physics-23-4']=[WG('yrA',1),WG('yrF',2),WG('yrB',3),WG('yrQ',4),WG('yrN',5),
g_('Match the line and the rotation.','x ; v ; a ; m ; ΣF','θ ; θ′ ; θ″ ; I ; ΣM','The same equations'),
c_('A wheel turns with ΣM = 0. Tap ALL that is true.','θ″ = 0 ; θ′ is constant ; the motion is uniform','θ′ = 0 always ; it slows down ; I = 0','Like ΣF = 0'),
o_('Study the rotation of a disk with a tangent force.','I = ½mR² ; ΣM = FR ; θ″ = ΣM ÷ I ; θ′ = θ″t ; θ = ½θ″t²','I, moment, θ″, then time'),
P2('A sphere: 250 g, r = 10 cm, tangent force 4 N. Find I (g·m²) and θ″.',[('I =',1),('θ″ =',400)],'0.4 × 250 × 0.01 = 1 g·m² ; FR = 0.4 N·m ; 0.4 ÷ 0.001 = 400 rad/s²'),
s_('A wheel (I = 0.75 kg·m², R = 0.3 m) is at 60 km/h. It stops in 5.2 s. Find θ″ and the moment of the brakes.','θ′₀ = 16.67 ÷ 0.3 = 55.6 rad/s ; θ″ = −55.6 ÷ 5.2 = −10.7 rad/s² ; M = 0.75 × (−10.7) = −8.0 N·m'),
s_('A disk (2 kg, R = 15 cm) starts at 40 rad/s and stops in 8 s. Find the moment of friction and the number of turns.','θ″ = −5 rad/s² ; I = ½ × 2 × 0.0225 = 0.0225 ; M = −0.1125 N·m ; θ = 40 × 8 ÷ 2 = 160 rad: 25.5 turns'),
s_('A door (25 kg, 75 cm, I = ⅓Ma²) is pushed at its edge with 40 N, always ⊥. How long to open 120°?','I = 25 × 0.5625 ÷ 3 = 4.69 ; θ″ = 30 ÷ 4.69 = 6.4 rad/s² ; θ = 2π ÷ 3 = 2.09 rad ; t = √(2 × 2.09 ÷ 6.4) = 0.81 s ; θ′ = 6.4 × 0.81 = 5.2 rad/s')]
WX['physics-23-5']=[WG('ypO',1),WG('ypD',2),WG('ypH',3),WG('ypT',4),WG('ypA',5),
g_('Match the body and its equation.','M goes down ; m goes up ; the pulley ; no sliding','Mg − T₁ = Ma ; T₂ − mg = ma ; (T₁ − T₂)r = Iθ″ ; a = rθ″','One equation for each body'),
c_('A light string on a heavy pulley, M goes down. Tap ALL that is true.','T₁ (side of M) is bigger than T₂ ; M and m have the same a ; a is less than g','T₁ = Mg ; T₁ = T₂ ; the pulley turns uniformly','(T₁ − T₂)r = Iθ″ > 0'),
o_('Find a for two masses and a pulley.','Forces on M: Mg − T₁ = Ma ; Forces on m: T₂ − mg = ma ; The pulley: (T₁ − T₂)r = Iθ″ ; Put θ″ = a ÷ r ; Add the equations','Three bodies, one link'),
P2('M = 0.1 kg, m = 0.02 kg, I ÷ r² = 0.005 kg, g = 10. Find a, T₁ and T₂.',[('a =',6.4),('T₁ =',.36),('T₂ =',.328)],'0.8 ÷ 0.125 = 6.4 ; 0.1 × 3.6 = 0.36 ; 0.02 × 16.4 = 0.328'),
s_('Show that $a=\\f{mg}{m+\\f{I}{r^2}}$ for one hanging mass.','m: mg − T = ma ; Pulley: Tr = Iθ″ ; a = rθ″, so T = (I ÷ r²)a ; mg = ma + (I ÷ r²)a'),
s_('A crank: F = 50 N at 0.6 m turns a cylinder (2 kg, r = 0.1 m). It lifts M = 25 kg (g = 10). Find a.','Moment of F: 30 N·m ; (30 ÷ 0.1 − 250) = (25 + 1)a ; a = 50 ÷ 26 = 1.92 m/s²'),
s_('In the last question, how long to lift 6 m from rest?','6 = ½ × 1.92 × t² ; t² = 6.25 ; t = 2.5 s')]
MD['physics-23-1']=['# What turns a door?','A force turns a body around an axis. This effect is the **moment**.','= M=±F×d','d is the ⊥ distance from the axis to the **line** of the force. M is in N·m.','| + || it turns to the + side','| − || it turns to the other side','[[S ~le:4;9,u,F 0]]','F is on the right and goes up: anticlockwise.','# When F is not ⊥','@ kmo','- F makes α with (OA) || d=OA\\sin α','- F = 15 N, OA = 0.35 m, 30° || d=0.35×0.5=0.175\\ \\text{m}','- The moment || M=15×0.175=2.625\\ \\text{N\\,m}','# Moment 0','| the line of F passes through O || d = 0','| F is parallel to the axis || it cannot turn','! d in metres, not in cm.','# Many forces','Find each moment with its sign, then add.']
MD['physics-23-2']=['# Two conditions','= \\sum\\vec F=\\vec 0\\qquad\\sum M=0','It does not move, and it does not turn.','# The balance','@ kle','- Left = right || F_1d_1=F_2d_2','# The bar has a weight','It acts at the **middle** of the bar.','- A bar of 40 g, 30 cm, AO = 10 cm || \\text{G is }15−10=5\\ \\text{cm from O}','- The mass at A || m×10=40×5\\ ⟹\\ m=20\\ \\text{g}','- The push at O || R=0.06×10=0.6\\ \\text{N}','! Take the moments about the point where an unknown force acts. This force gives 0.','# A bar and a string','The bar turns around A. The string at B makes 30°.','- Moments about A || T×L×\\sin 30°=mg×\\f{L}{2}','- So || T=mg','# A twisted wire','It turns back with the moment Cθ (θ in rad).']
MD['physics-23-3']=['# Hard to turn','I says how hard it is to turn a body. The mass counts, and its **distance** to the axis counts more.','- A small ball || I=md^2','- Many balls || I=m_1d_1^2+m_2d_2^2+…','@ kmi','# Bodies to know','| disk || ½mR²','| hoop (circle) || mR²','| sphere || ⅖mR²','| rod, about its center || mL² ÷ 12','! A hoop is not a disk. For the hoop there is no ½.','# Many bodies on one axis','Add their I.','- Rod 3 kg, 2 m || \\f{3×4}{12}=1','- 0.5 kg at each end || 2×0.5×1^2=1','- The total || I=2\\ \\text{kg\\,m}^2']
MD['physics-23-4']=['# The law','= \\sum M=Iθ″','It is ΣF = ma for rotation.','| F || M','| m || I','| a || θ″, in rad/s²','# Constant θ″','- The speed || θ′=θ″t+θ′_0','- The angle || θ=\\f{1}{2}θ″t^2+θ′_0t+θ_0','- Without t || (θ′)^2−(θ′_0)^2=2θ″(θ−θ_0)','# Example: pull a disk','m = 2 kg, R = 0.2 m, a tangent force of 4 N.','- I || \\f{1}{2}×2×0.04=0.04','- The moment || M=4×0.2=0.8\\ \\text{N\\,m}','- θ″ || \\f{0.8}{0.04}=20\\ \\text{rad/s}^2','@ krt','# Example: brakes','I = 0.5, from 40 rad/s to 0 in 8 s.','- θ″ || \\f{0−40}{8}=−5\\ \\text{rad/s}^2','- The moment || M=0.5×(−5)=−2.5\\ \\text{N\\,m}','! Turns → rad: × 2π. Do it first.']
MD['physics-23-5']=['# One equation for each body','[[S ~pu:m,M 0]]','- M goes down || Mg−T_1=Ma','- m goes up || T_2−mg=ma','- The pulley turns || (T_1−T_2)\\,r=Iθ″','- The string does not slide || a=rθ″','# Add them','= a=\\f{(M−m)g}{M+m+\\f{I}{r^2}}','I ÷ r² is like one more mass to move. For a disk pulley it is half of its mass.','@ kpu','# Other cases','| one mass || a = mg ÷ (m + I ÷ r²)','| M on a table || a = mg ÷ (M + m + I ÷ r²)','| M on a slope || put Mg sin α, not Mg','[[S ~ph:M,m 0]]','# Then the tension','- Goes down || T=m(g−a)','- Goes up || T=m(g+a)','! With a heavy pulley, the two tensions are **not** equal.']
