# Physics, unit 24: Work and energy (3 lessons)
PUN.append({'k':24,'n':'Work and energy','l':['Work of a force','Kinetic energy','Mechanical energy']})
@gen
def yqF():
    F,d_=ri(1,30)*2,ri(1,20);a,c=pk([(0,1),(60,.5),(90,0),(120,-.5),(180,-1)]);x=F*d_*c;return QN(f'F = {F} N, d = {d_} m, the angle between them is {a}°. W = ?[[S ~wo:{a} 0]]',x,'J',[F*d_ if c!=1 else F*d_/2,-x if x else F*d_/2,F+d_],['W = F × d × cos α',f'cos {a}° = {FN(c)}',f'{F} × {d_} × ({FN(c)}) = {FN(x)}' if c<0 else f'{F} × {d_} × {FN(c)} = {FN(x)}'])
@gen
def yqW():
    m,h=pk([.1,.2,.5,1,2,3,4,5,8,10]),ri(1,20);k=pk([1,-1]);return QN(f'{FN(m)} kg goes {"down" if k>0 else "up"} by {h} m{g10}. The work of the weight:',k*m*10*h,'J',[-k*m*10*h,k*m*h,k*m*10],['W = ±mgh, + when it goes down',f'{FN(m)} × 10 × {h} = {FN(m*10*h)}, {"down: +" if k>0 else "up: −"}'])
@gen
def yqR():
    f,d_=ri(1,30),ri(1,20);return QN(f'A friction of {f} N, on a path of {d_} m. Its work:',-f*d_,'J',[f*d_,-f/d_,0],['The friction is against the motion: cos 180° = −1',f'−{f} × {d_} = −{f*d_}'])
@gen
def yqI():
    m,L_=pk([.2,.5,1,2,3,4,5]),ri(1,12);a,s=pk([('30°',.5),('α (sin α = 0.6)',.6),('α (sin α = 0.2)',.2)]);k=pk([1,-1]);x=k*m*10*s*L_;return QN(f'{FN(m)} kg goes {"down" if k>0 else "up"} a slope of {a}, along {L_} m{g10}. The work of the weight:',x,'J',[-x,k*m*10*L_,x/10],['h = L × sin α',f'h = {L_} × {s} = {FN(L_*s)} m',f'{FN(m*10)} × {FN(L_*s)} = {FN(abs(x))}, {"down: +" if k>0 else "up: −"}'])
@gen
def yqM():
    M,q=ri(1,30)/2,ri(2,40);return QN(f'A constant moment of {FN(M)} N·m turns a wheel by {q} rad. Its work:',M*q,'J',[M/q,M+q,M*q*q/2],['W = M × θ (θ in rad)',f'{FN(M)} × {q} = {FN(M*q)}'])
@gen
def yqP():
    W_,t=ri(2,60)*10,pk([2,4,5,10,20]);return QN(f'A motor gives {W_} J in {t} s. Its power:',W_/t,'W',[W_*t,W_,t/W_*1000],['P = W ÷ t',f'{W_} ÷ {t} = {FN(W_/t)}'])
TT('Pqf','F × d × cos α','yqF');TT('Pqw','The weight','yqW yqI');TT('Pqr','Friction','yqR');TT('Pqm','Rotation and power','yqM yqP')
@gen
def yvE():
    m,v=pk([.1,.2,.5,1,2,3,4,5,10]),ri(2,20);x=m*v*v/2;return QN(f'm = {FN(m)} kg, v = {v} m/s. The kinetic energy:',x,'J',[m*v*v,m*v/2,m*v],['E<sub>k</sub> = ½mv²',f'0.5 × {FN(m)} × {v*v} = {FN(x)}'])
@gen
def yvT():
    m,v=pk([.5,1,2,4,5,8,10]),ri(2,16);d_=pk([1,2,4,5,8,10,20]);F=m*v*v/2/d_;assert ok3(F*10);k=pk([0,1]);return QN([f'From rest, F = {FN(F)} N pushes {FN(m)} kg on {d_} m (no friction). v = ?',f'{FN(m)} kg goes from rest to {v} m/s in {d_} m. The force:'][k],[v,F][k],['m/s','N'][k],[[v*v,F*d_/m],[2*F,m*v]][k],[['½mv² − 0 = F × d',f'{FN(m/2)}v² = {FN(F*d_)}',f'v² = {v*v}: v = {v}'],['½mv² − 0 = F × d',f'{FN(m*v*v/2)} = F × {d_}',f'F = {FN(F)}']][k])
@gen
def yvB():
    m,v,f=pk([.5,1,2,4,5,10,50]),ri(2,20),ri(1,40);x=m*v*v/2/f;assert ok3(x*10);return QN(f'{FN(m)} kg slides at {v} m/s. The friction is {f} N. The distance before it stops:',x,'m',[2*x,m*v/f,v/f],['0 − ½mv² = −f × d',f'{FN(m*v*v/2)} = {f} × d',f'd = {FN(x)}'])
@gen
def yvN():
    m,a,b=pk([1,2,4,5,10]),ri(0,12),ri(1,15);assert a!=b;x=m*(b*b-a*a)/2;return QN(f'{m} kg goes from {a} m/s to {b} m/s. The total work of the forces:',x,'J',[-x,m*(b-a)**2/2,m*(b*b+a*a)/2 if a else m*b*b],['ΣW = E<sub>k</sub>(end) − E<sub>k</sub>(start)',f'0.5 × {m} × ({b*b} − {a*a}) = {FN(x)}'])
@gen
def yvR():
    I,w=pk([.02,.04,.1,.2,.5,1,2]),ri(2,20);x=I*w*w/2;return QN(f'A wheel: I = {FN(I)} kg·m², θ′ = {w} rad/s. Its kinetic energy:',x,'J',[I*w*w,I*w/2,I*w],['E<sub>k</sub> = ½Iθ′²',f'0.5 × {FN(I)} × {w*w} = {FN(x)}'])
TT('Pva','½mv²','yvE');TT('Pvt','ΔE = ΣW','yvN yvT yvB');TT('Pvr','Rotation','yvR')
@gen
def yhP():
    m,z=pk([.1,.2,.5,1,2,3,5,10,50]),ri(-6,25);assert z;return QN(f'm = {FN(m)} kg at z = {FN(z)} m (z = 0 on the ground){g10}. The potential energy:',m*10*z,'J',[-m*10*z,m*z,m*5*z],['E<sub>p</sub> = mgz',f'{FN(m)} × 10 × ({FN(z)}) = {FN(m*10*z)}'])
@gen
def yhV():
    v=ri(2,20);h=v*v/20;return QN(f'A ball leaves from rest at h = {FN(h)} m, no friction{g10}. Its speed at the bottom:',v,'m/s',[v*v,10*h,v/2],['mgh = ½mv²: v² = 2gh',f'v² = 20 × {FN(h)} = {v*v}',f'v = {v}'])
@gen
def yhH():
    v=ri(2,30);k=pk([0,1]);return QN(f'A cart at {v} m/s goes up a slope, no friction{g10}. '+['The height where it stops:','The height where it has half of its speed:'][k],[v*v/20,.75*v*v/20][k],'m',[[v*v/10,v/10],[v*v/20,v*v/40]][k],[['½mv² = mgh',f'h = {v*v} ÷ 20 = {FN(v*v/20)}'],['½v² = gh + ½(v ÷ 2)²',f'h = 0.75 × {v*v} ÷ 20 = {FN(.75*v*v/20)}']][k])
@gen
def yhM():
    m,v,z=pk([.1,.2,.5,1,2,4,5]),ri(1,12),ri(1,12);x=m*v*v/2+m*10*z;return QN(f'm = {FN(m)} kg, v = {v} m/s, at the height {z} m{g10}. The mechanical energy:',x,'J',[m*v*v/2,m*10*z,abs(m*10*z-m*v*v/2) or 1],['E = ½mv² + mgz',f'{FN(m*v*v/2)} + {FN(m*10*z)} = {FN(x)}'])
@gen
def yhF():
    m,h,d_=pk([.5,1,2,4,5]),ri(1,10),ri(2,20);v=ri(1,12);l=m*10*h-m*v*v/2;assert l>0 and ok3(l/d_*10);x=l/d_;return QN(f'{FN(m)} kg from rest at {h} m comes down a path of {d_} m and has {v} m/s at the bottom{g10}. The friction force:',x,'N',[l,m*10*h/d_,m*v*v/2/d_],[f'Before: {FN(m*10*h)} J. After: {FN(m*v*v/2)} J',f'Lost: {FN(l)} J = f × {d_}',f'f = {FN(x)}'])
@gen
def yhC():
    L_=pk([.4,.5,.8,1,1.6,2,2.5,4,5,10]);c,t=pk([(.5,'60°'),(0,'90°'),(.8,'α (cos α = 0.8)'),(.6,'α (cos α = 0.6)')]);h=L_*(1-c);return QN(f'A pendulum of {FN(L_)} m makes {t} with the vertical. How high is it over the lowest point?',h,'m',[L_*c if c and c!=.5 else 2*L_,L_,h/2],['h = L(1 − cos α)',f'{FN(L_)} × (1 − {FN(c)}) = {FN(h)}'])
TT('Pha','mgz','yhP');TT('Phb','E is constant','yhV yhH');TT('Phc','E = Ek + Ep','yhM');TT('Phd','Friction','yhF');TT('Phe','Pendulum','yhC')
QS={**QS,'physics-24-1':[(r"""
Pqf | The unit of work: | J | N ; W ; N/m | 1 J = 1 N × 1 m
Pqf | F is ⊥ to the motion. W = ? | 0 | F × d ; −F × d ; F | cos 90° = 0
Pqw | The work of the weight depends on: | the height only | the path ; the speed ; the time | W = ±mgh
Pqr | The work of the friction is: | negative | positive ; 0 ; mgh | It is against the motion
""",[('yqF',7),('yqW',6),('yqR',4)]),(r"""
Pqr | The push N of the ground does the work: | 0 | mgh ; −mgh ; N × d | N ⊥ to the motion
Pqw | A bag goes up, then down to the same place. The total work of the weight: | 0 | 2mgh ; −2mgh ; mgh | −mgh + mgh
Pqf | W > 0 when the angle of F and d is: | less than 90° | more than 90° ; 90° ; 180° | cos α > 0
""",[('yqI',7),('yqM',5),('yqP',6)]),(r"""
Pqf | F = 10 N, 20° with the motion, d = 1.4 m. W = ? (cos 20° = 0.94) | 13.2 J | 14 J ; 4.8 J ; −13.2 J | 10 × 1.4 × 0.94 = 13.2
Pqw | 2 kg goes down a slope of 20° on 1.4 m (sin 20° = 0.342, g = 10). W of the weight: | 9.6 J | 28 J ; −9.6 J ; 26.3 J | 20 × 0.342 × 1.4 = 9.6
Pqm | P = F × v. A car: 500 N at 20 m/s. P = ? | 10 kW | 25 W ; 10 W ; 520 W | 500 × 20 = 10000 W
""",[('yqI',7),('yqF',6),('yqM',5)])],
'physics-24-2':[(r"""
Pva | The kinetic energy of a body that moves: | ½mv² | mv² ; mv ; mgh | It needs v
Pva | v is 2 times bigger. The kinetic energy is: | 4 times bigger | 2 times bigger ; the same ; 8 times bigger | v² gives 4
Pvt | The kinetic energy theorem: | ΔE<sub>k</sub> = ΣW | ΔE<sub>k</sub> = ΣF ; ΔE<sub>k</sub> = 0 ; ΔE<sub>k</sub> = mgh | The work of all the forces
Pvt | ΣW < 0. The body: | slows down | goes faster ; keeps its speed ; goes up | ΔE<sub>k</sub> < 0
""",[('yvE',9),('yvN',8)]),(r"""
Pvr | The kinetic energy of a wheel that turns on its axis: | ½Iθ′² | ½mv² ; Iθ′ ; ½Iθ″ | Like ½mv², with I and θ′
Pvt | The speed is 2 times bigger. The braking distance is: | 4 times bigger | 2 times bigger ; the same ; 8 times bigger | ½mv² = f × d
Pvt | The speed is constant. ΣW = ? | 0 | ½mv² ; mgh ; F × d | ΔE<sub>k</sub> = 0
""",[('yvT',7),('yvB',7),('yvR',4)]),(r"""
Pvr | A wheel rolls. Its kinetic energy: | ½mv² + ½Iθ′² | ½mv² only ; ½Iθ′² only ; mv² | It moves and it turns
Pvt | 2 kg, F = 12 N, f = 2 N, d = 10 m, from rest. v = ? | 10 m/s | 11 m/s ; 7.1 m/s ; 100 m/s | (12 − 2) × 10 = 100 J ; v² = 100
Pvr | A disk rolls (½mR²), v = Rθ′. Its total kinetic energy: | ¾mv² | ½mv² ; mv² ; ¼mv² | ½mv² + ½ × ½mv²
""",[('yvT',6),('yvB',5),('yvN',4),('yvR',3)])],
'physics-24-3':[(r"""
Pha | The potential energy of the weight: | mgz | ½mv² ; mg ; mz | z is the height over the level 0
Phc | The mechanical energy: | E<sub>k</sub> + E<sub>p</sub> | E<sub>k</sub> − E<sub>p</sub> ; E<sub>k</sub> × E<sub>p</sub> ; only E<sub>k</sub> | ½mv² + mgz
Phb | No friction. The mechanical energy: | is constant | grows ; goes down ; is 0 | It is conserved
Phd | With friction, the mechanical energy: | goes down | is constant ; grows ; is 0 at once | It becomes heat
""",[('yhP',6),('yhV',6),('yhM',5)]),(r"""
Phb | Two balls fall from the same height, no friction: one straight, one on a slope. At the bottom: | the same speed | the straight one is faster ; the slope one is faster ; the heavier is faster | v² = 2gh: no path, no mass
Phb | A pendulum. The biggest speed is: | at the lowest point | at the highest point ; in the middle of the way ; everywhere the same | E<sub>p</sub> is the smallest there
Pha | z < 0 gives: | E<sub>p</sub> < 0 | E<sub>p</sub> = 0 ; E<sub>k</sub> < 0 ; an error | It is under the level 0
""",[('yhH',8),('yhM',4),('yhC',6)]),(r"""
Phd | The lost energy is: | f × d | mgh ; ½mv² ; f ÷ d | ΔE = W of the friction
Phe | A pendulum, L = 0.5 m, let go at 90°. v at the lowest point (g = 10): | 3.16 m/s | 10 m/s ; 5 m/s ; 2.24 m/s | h = 0.5 ; v² = 2 × 10 × 0.5 = 10
Phd | A cart (0.1 kg) at 5 m/s stops after 4 m of wind. f = ? | 0.31 N | 1.25 N ; 0.62 N ; 5 N | ½ × 0.1 × 25 = 1.25 J ; 1.25 ÷ 4 = 0.31
Phb | v₀ = 5 m/s on a circle track, R = 2 m, no friction (g = 10). The highest height: | 1.25 m | 2 m ; 2.5 m ; 0.5 m | 25 ÷ 20
""",[('yhF',7),('yhC',5),('yhH',5)])]}
WX['physics-24-1']=[WG('yqF',1),WG('yqW',2),WG('yqI',3),WG('yqR',4),WG('yqM',5),
g_('Match the force and its work.','the weight, going up ; the push N ; the friction ; a force along the motion','−mgh ; 0 ; −f × d ; +F × d','Look at the angle'),
c_('A box is pulled on flat ground. Tap ALL the forces with W = 0.','the weight ; the push N of the ground','the pull F ; the friction','⊥ to the motion'),
o_('Find the total work on a slope.','Draw all the forces ; N: W = 0 ; The weight: ±mgh with h = L sin α ; The friction: −f × L ; Add','One force at a time'),
P2('A box: F = 10 N at 60° with the ground, f = 3 N, d = 4 m. Find W of F and W of f.',[('W(F) =',20),('W(f) =',-12)],'10 × 4 × 0.5 = 20 ; −3 × 4 = −12'),
s_('200 g goes down by 12 cm on a slope, no friction (g = 10). Find the work of each force.','N: ⊥ to the motion, 0 ; The weight: 0.2 × 10 × 0.12 = 0.24 J'),
s_('100 g goes up 1.4 m on a slope of 30°, f = 2 N, F = 8 N at 30° with the slope (g = 10). Find each work.','N: 0 ; Friction: −2 × 1.4 = −2.8 J ; Weight: −0.1 × 10 × 0.5 × 1.4 = −0.7 J ; F: 8 × 1.4 × 0.866 = 9.7 J'),
s_('Show that the work of the weight does not depend on the path.','Cut the path in small pieces ; Each piece: mg × (the change of height) ; The sum: mg × (the total change of height) ; Only the start and the end count')]
WX['physics-24-2']=[WG('yvE',1),WG('yvN',2),WG('yvT',3),WG('yvB',4),WG('yvR',5),
g_('Match.','E of a body that moves ; E of a wheel that turns ; the theorem ; braking','½mv² ; ½Iθ′² ; ΔE = ΣW ; ½mv² = f × d','Kinetic energy'),
c_('A car goes 2 times faster. Tap ALL that is true.','its kinetic energy is 4 times bigger ; its braking distance is 4 times bigger','its kinetic energy is 2 times bigger ; its mass changes ; its braking distance is the same','v²'),
o_('Find the speed at the end with the theorem.','Draw the forces ; Find the work of each one ; Add: ΣW ; ½mv² = ½mv₀² + ΣW ; Find v','Forces, works, sum, speed'),
P2('A box of 4 kg, from rest, F = 30 N, f = 10 N, d = 5 m. Find ΣW and v (2 decimals).',[('W =',100),('v =',7.07)],'(30 − 10) × 5 = 100 J ; v² = 200 ÷ 4 = 50 ; v = 7.07'),
s_('A box goes down a slope (30°, 5 m) from rest, no friction (g = 10). Find v with the theorem.','W of the weight: m × 10 × 5 × 0.5 = 25m ; N: 0 ; ½mv² = 25m ; v = √50 = 7.07 m/s'),
s_('A wheel (I = 0.5) at 20 rad/s stops after 50 rad. Find the moment of friction.','0 − ½ × 0.5 × 400 = M × 50 ; −100 = 50M ; M = −2 N·m'),
s_('Show that the braking distance is $d=\\f{mv^2}{2f}$.','Only the friction works: −f × d ; 0 − ½mv² = −fd ; d = mv² ÷ 2f')]
WX['physics-24-3']=[WG('yhP',1),WG('yhV',2),WG('yhH',3),WG('yhF',4),WG('yhC',5),
g_('Match the place of a ball and its energy (no friction).','at the top, at rest ; on the way down ; at the bottom (z = 0)','only potential ; the two ; only kinetic','The sum is the same'),
c_('No friction. Tap ALL that is true.','the mechanical energy is constant ; when it goes down, v grows ; the mass is not in v² = 2gh','the kinetic energy is constant ; the potential energy is constant ; a heavier ball is faster','E = ½mv² + mgz'),
o_('Find a speed with the energy.','Choose the level z = 0 ; E at the start ; E at the end ; No friction: they are equal ; Find v','Level, start, end, equal'),
P2('200 g from rest at A, z = 0.4 m, no friction to B (z = 0), g = 10. Find E at A and v at B (2 decimals).',[('E =',.8),('v =',2.83)],'0.2 × 10 × 0.4 = 0.8 J ; v² = 1.6 ÷ 0.2 = 8 ; v = 2.83'),
s_('Then it goes up a slope of 30° with friction f = 0.5 N. How far does it go?','0 = 0.8 − 0.5 × L − 0.2 × 10 × L × 0.5 ; 0.8 = 1.5L ; L = 0.53 m'),
s_('A cart (100 g) at 5 m/s goes up a circle track, R = 2 m, no friction (g = 10). Find its speed at θ = 20° (cos 20° = 0.94) and the biggest angle.','h = 2 × (1 − 0.94) = 0.12 m ; v² = 25 − 20 × 0.12 = 22.6 ; v = 4.75 m/s ; At the top: h = 25 ÷ 20 = 1.25 m ; cos θ = 1 − 1.25 ÷ 2 = 0.375: θ = 68°'),
s_('A pendulum of length L is let go at α. Show that $v=\\r{2gL(1−\\cos α)}$ at the lowest point.','The tension is ⊥ to the motion: W = 0 ; E is constant: mgh = ½mv² ; h = L − L cos α ; v² = 2gL(1 − cos α)')]
MD['physics-24-1']=['# When does a force work?','A force works when its point moves.','= W=F×d×\\cos α','α is the angle between F and the motion. W is in J.','@ kwo','| α < 90° || W > 0: it helps','| α = 90° || W = 0','| α > 90° || W < 0: it brakes','# The usual forces','| push N of the ground || 0 (⊥)','| friction f || −f × d','| weight, going down || +mgh','| weight, going up || −mgh','! Only the **height** counts for the weight, not the path.','# On a slope','- The height || h=L\\sin α','- 2 kg, 30°, 3 m down || W=2×10×3×0.5=30\\ \\text{J}','# Rotation','= W=M×θ\\quad(θ\\text{ in rad})','# Power','= P=\\f{W}{t}\\quad(\\text{in W})']
MD['physics-24-2']=['# Energy of motion','= E_k=\\f{1}{2}mv^2','In J, with m in kg and v in m/s.','| a wheel on its axis || ½Iθ′²','| a wheel that rolls || the two together','! v² : a car 2 times faster has 4 times more energy.','@ kke','# The theorem','= \\f{1}{2}mv_B^2−\\f{1}{2}mv_A^2=\\sum W','The change of the energy is the work of **all** the forces.','# Example: push','2 kg from rest, F = 12 N, f = 3 N, d = 4 m.','- The works || 12×4−3×4=36\\ \\text{J}','- The theorem || \\f{1}{2}×2×v^2=36','- So || v=6\\ \\text{m/s}','# Example: brake','1000 kg at 20 m/s, f = 5000 N.','- The energy || \\f{1}{2}×1000×400=200000\\ \\text{J}','- The distance || d=\\f{200000}{5000}=40\\ \\text{m}']
MD['physics-24-3']=['# Energy of height','= E_p=mgz','z is the height over the level 0. You choose the level.','# The sum','= E=\\f{1}{2}mv^2+mgz','No friction: E is **constant**.','@ ken','# Example: a slope with no friction','From rest at 5 m (g = 10).','- Start = end || mg×5=\\f{1}{2}mv^2','- So || v=\\r{2×10×5}=10\\ \\text{m/s}','The mass goes away. The shape of the path does not count.','# With friction','E goes down. The lost energy becomes heat.','= E_B−E_A=−f×d','- 2 kg from 5 m, v = 6 m/s at the bottom || 100−36=64\\ \\text{J lost}','- The path is 16 m || f=\\f{64}{16}=4\\ \\text{N}','# A pendulum','- The height || h=L(1−\\cos α)','- At the lowest point || v=\\r{2gh}','! Use h, not L.']
