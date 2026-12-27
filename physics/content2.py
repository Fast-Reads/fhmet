# Physics, unit 21: Projectiles (4 lessons). g = 10 m/s² in all the questions
PUN.append({'k':21,'n':'Projectiles','l':['Throw a ball up','Horizontal launch','Launch with an angle','Height, range and target']})
g10=' (g = 10)'
CS=[(.6,.8,'cos α = 0.6, sin α = 0.8'),(.8,.6,'cos α = 0.8, sin α = 0.6')]
# --- 1
@gen
def zuT():
    v=ri(2,40);return QN(f'A ball is thrown up at {v} m/s{g10}. The time to the top:',v/10,'s',[v/5,v*10,10/v],['v = −10t + v₀ = 0',f't = {v} ÷ 10 = {FN(v/10)}'])
@gen
def zuH():
    v=ri(1,20)*2;return QN(f'A ball is thrown up at {v} m/s{g10}. The maximum height:',v*v/20,'m',[v*v/10,v/10,v*v/40,v*5],['At the top v = 0: 0 − v₀² = −2gH',f'H = {v*v} ÷ 20 = {FN(v*v/20)}'])
@gen
def zuV():
    v,t=ri(1,12)*5,ri(1,9);w=v-10*t;assert w and w>=-v;return QN(f'A ball is thrown up at {v} m/s{g10}. v<sub>z</sub> after {t} s:',w,'m/s',[v+10*t,-w,v-5*t*t],['v = −10t + v₀',f'−{10*t} + {v} = {FN(w)}',"Minus: it comes down" if w<0 else 'Plus: it still goes up'])
@gen
def zuZ():
    v,t=ri(3,9)*5,ri(1,5);z=v*t-5*t*t;assert z>0;return QN(f'A ball is thrown up at {v} m/s from the ground{g10}. Its height after {t} s:',z,'m',[v*t+5*t*t,v*t-10*t*t,v*t],['z = −5t² + v₀t',f'−{5*t*t} + {v*t} = {FN(z)}'])
@gen
def zuG():
    t=pk([.2,.4,.5,.6,.8,1,1.2,1.4,1.5,2,2.5,3,4]);h=5*t*t
    if rn.random()<.5:return QN(f'A stone falls from {FN(h)} m, from rest{g10}. The time of the fall:',t,'s',[h/10,t*t if t!=1 else 2,2*h/10],['h = 5t²',f't = √({FN(h)} ÷ 5) = {FN(t)}'])
    return QN(f'A stone falls from {FN(h)} m, from rest{g10}. Its speed at the ground:',10*t,'m/s',[10*h,5*t,100*t*t],['v² = 2gh',f'v = √{FN(20*h)} = {FN(10*t)}'])
@gen
def zuJ():
    a,b=ri(1,3),ri(2,6);assert b>a;v,h=5*(b-a),5*a*b
    if rn.random()<.5:return QN(f'A ball is thrown up at {v} m/s from a height of {h} m{g10}. It reaches the ground at:',b,'s',[v/10,a,v/5],[f'−5t² + {v}t + {h} = 0',f't² − {b-a if b-a>1 else ""}t − {a*b} = 0',f't = {b} (−{a} is not possible)'])
    return QN(f'A ball is thrown up at {v} m/s from a height of {h} m{g10}. Its speed at the ground:',5*(a+b),'m/s',[v,v+10,math.sqrt(20*h) if math.sqrt(20*h)%1==0 else h],['v² = v₀² + 2gh',f'= {v*v} + {20*h} = {v*v+20*h}',f'v = {5*(a+b)}'])
@gen
def zuD():
    v,t=ri(1,8),ri(1,4);d=v*t+5*t*t;return QN(f'A stone is thrown <b>down</b> at {v} m/s{g10}. The distance after {t} s:',d,'m',[abs(5*t*t-v*t) or 1,v*t,5*t*t],['Axis down: y = ½gt² + v₀t',f'{5*t*t} + {v*t} = {d}'])
@gen
def zuR():
    t=ri(2,40)/5;v=5*t;return QN(f'A ball is thrown up from the ground and comes back after {FN(t)} s{g10}. v₀ = ?',v,'m/s',[10*t,t/2,20*t],[f'Up: half of the time, {FN(t/2)} s',f'v₀ = 10 × {FN(t/2)} = {FN(v)}'])
# --- 2
@gen
def zhT():
    t=pk([.2,.4,.6,.8,1,1.2,1.4,2,3,4,5,.5,1.5]);v=ri(2,30);h=5*t*t;return QN(f'A ball leaves a table horizontally at {v} m/s, h = {FN(h)} m{g10}. The time of the fall:',t,'s',[h/v,t*t if t!=1 else 2,h/10],['The fall does not depend on v₀',f'{FN(h)} = 5t²: t = {FN(t)}'])
@gen
def zhX():
    t=pk([.2,.4,.6,.8,1,1.2,2,3,4,.5]);v=ri(2,25);h=5*t*t;return QN(f'Horizontal launch at {v} m/s from h = {FN(h)} m{g10}. How far from the foot does it land?',v*t,'m',[v*h if h!=t else v+1,v*t*t if t!=1 else v*5,h],[f'Fall: {FN(h)} = 5t², t = {FN(t)}',f'x = {v} × {FN(t)} = {FN(v*t)}'])
@gen
def zhV():
    t=pk([.2,.4,.6,.8,1,1.2,2,3,.5]);v=ri(2,25);h=5*t*t;return QN(f'A ball leaves horizontally from h = {FN(h)} m and lands {FN(v*t)} m away{g10}. v₀ = ?',v,'m/s',[v*t*t if t!=1 else v*2,v*t/h,10*t],[f't = √({FN(h)} ÷ 5) = {FN(t)}',f'v₀ = {FN(v*t)} ÷ {FN(t)} = {v}'])
@gen
def zhS():
    p,q,r=pk([z for z in TRI]);p,q=pk([(p,q),(q,p)]);t=q/10;return QN(f'Horizontal launch at {p} m/s{g10}. The speed after {FN(t)} s:',r,'m/s',[p+q,q,p,r*r],[f'v<sub>x</sub> = {p}, v<sub>y</sub> = 10 × {FN(t)} = {q}',f'√({p*p} + {q*q}) = {r}'])
@gen
def zhY():
    t=pk([.1,.2,.3,.4,.5,.6,.8,1,1.2,2,3]);v=ri(2,20)
    if rn.random()<.5:return QN(f'Horizontal launch at {v} m/s{g10}. After {FN(t)} s it has fallen by:',5*t*t,'m',[10*t*t,10*t,v*t],['½gt² = 5t²',f'5 × {FN(t*t)} = {FN(5*t*t)}'])
    return QN(f'Horizontal launch at {v} m/s{g10}. v<sub>y</sub> after {FN(t)} s (axis down):',10*t,'m/s',[v+10*t,5*t*t,v],['It starts with v<sub>y</sub> = 0',f'v<sub>y</sub> = gt = {FN(10*t)}'])
@gen
def zhE():
    v=pk([.5,1,2,2.5,4,5,10,20,25,50]);c=5/v**2;f=lambda k:'y = '+('' if k==1 else f'{round(k,4):g}')+'x²';C_=f(c)
    if rn.random()<.5:return QN(f'Horizontal launch, y down{g10}. The path is {C_}. v₀ = ?',v,'m/s',[v*v if v!=1 else 5,2*v,c],['y = g x² ÷ 2v₀² = 5x² ÷ v₀²',f'v₀² = 5 ÷ {C_[4:-2]} = {FN(v*v)}'])
    return f'Horizontal launch at {FN(v)} m/s{g10}, axis y down. The trajectory:',C_,D3(C_,[f(2*c),f(5/v),f(5*v),f(c/2)]),[f't = x ÷ {FN(v)}',f'y = 5t² = 5x² ÷ {FN(v*v)}']
@gen
def zhC():
    v,w=rn.sample(range(2,20),2);v,w=max(v,w),min(v,w);k=pk([0,1]);return f'Two balls leave the same table: A at {v} m/s, B at {w} m/s. '+['Which one touches the ground first?','Which one lands farther?'][k],['both together','A'][k],[['A','B','the heavier one'],['B','both at the same place','the heavier one']][k],[['The vertical motion is the same: h = ½gt²','v₀ is not in it'],['The same time t',f'x = v₀t: {v} > {w}']][k]
# --- 3
def an():
    c,s,x=pk(CS);v=pk([5,10,15,20,25,30,40,50]);return v,round(v*c,2),round(v*s,2),x,c,s
@gen
def zbC():
    v,a,b,x,c,s=an();k=pk([0,1]);return QN(f'v₀ = {v} m/s, {x}. v<sub>0{"xy"[k]}</sub> = ?',[a,b][k],'m/s',[[b,a][k],v,v/2],[f'v<sub>0{"xy"[k]}</sub> = v₀ {["cos","sin"][k]} α',f'{v} × {FN([c,s][k])} = {FN([a,b][k])}'])
@gen
def zbV():
    v,a,b,x,c,s=an();t=pk([.5,1,1.5,2,3,4,5]);w=b-10*t;assert w and w>=-b;return QN(f'v₀ = {v} m/s, {x}{g10}. v<sub>y</sub> after {FN(t)} s:',w,'m/s',[b+10*t,a-10*t,-w],['v<sub>y</sub> = −gt + v₀ sin α',f'−{FN(10*t)} + {FN(b)} = {FN(w)}'])
@gen
def zbP():
    v,a,b,x,c,s=an();t=pk([.5,1,1.5,2]);y=b*t-5*t*t;assert y>0;k=pk([0,1]);return QN(f'v₀ = {v} m/s, {x}{g10}. {"xy"[k]} after {FN(t)} s:',[a*t,y][k],'m',[[y,a*t][k],v*t,b*t+5*t*t],[['x = v₀ cos α × t',f'{FN(a)} × {FN(t)} = {FN(a*t)}'],['y = −5t² + v₀ sin α × t',f'−{FN(5*t*t)} + {FN(b*t)} = {FN(y)}']][k])
@gen
def zbT():
    v,a,b,x,c,s=an();return QN(f'v₀ = {v} m/s, {x}. The speed at the top:',a,'m/s',[0,b,v],['At the top v<sub>y</sub> = 0','Only v<sub>x</sub> stays: v₀ cos α',f'{v} × {FN(c)} = {FN(a)}'])
@gen
def zbS():
    p,q,r=pk(TRI);p,q=pk([(p,q),(q,p)]);s=pk([1,-1]);t=pk([.5,1,1.5,2]);b=s*q+10*t;assert b>0;return QN(f'v₀ₓ = {p} m/s and v₀ᵧ = {FN(b)} m/s{g10}. The speed after {FN(t)} s:',r,'m/s',[p+q,q,p,r*r],[f'v<sub>x</sub> = {p}, v<sub>y</sub> = {FN(b)} − {FN(10*t)} = {FN(s*q)}',f'√({p*p} + {q*q}) = {r}'])
@gen
def zbE():
    a,b=pk([1,2,5,10]),ri(1,20);f=lambda u,w:'y = '+PO(-u,w,0,'x');u,w=round(5/a**2,4),round(b/a,3);C_=f(u,w);return f'v₀ₓ = {a} m/s and v₀ᵧ = {b} m/s{g10}. The trajectory:',C_,D3(C_,['y = '+PO(u,w,0,'x'),f(2*u,w),f(u,b) if a!=1 else f(u,b+1),f(5,b) if a!=1 else f(10,b+1),f(u,w+1)]),[f't = x'+('' if a==1 else f' ÷ {a}'),f'y = −5t² + {b}t','Put t in y']
@gen
def zbN():
    v,a,b,x,c,s=an();t=pk([.3,.4,.6,.8,.9,1,1.2,1.6,1.8,2,2.4,3,4]);w=round(b-10*t,2);assert w>=-b;k=0 if w>0 else 1 if w<0 else 2;return f'v₀ = {v} m/s, {x}{g10}. At t = {FN(t)} s, the ball:',['goes up','comes down','is at the top'][k],[z for i,z in enumerate(['goes up','comes down','is at the top']) if i!=k]+['is at rest'],[f'v<sub>y</sub> = {FN(b)} − {FN(10*t)} = {FN(w)}',['Plus: up','Minus: down','0: the top'][k]]
# --- 4
@gen
def zlT():
    b=ri(1,30);a=ri(2,20);k=pk([0,1]);return QN(f'v₀ₓ = {a} m/s, v₀ᵧ = {b} m/s, from the ground{g10}. The time to {["the top","come back to the ground"][k]}:',[b/10,b/5][k],'s',[[b/5,b/10][k],a/10 if a!=b else a,b],['v<sub>y</sub> = 0: t = v₀ᵧ ÷ g' if k==0 else 'y = 0: two times the time to the top',f'{b} ÷ {[10,5][k]} = {FN([b/10,b/5][k])}'])
@gen
def zlH():
    b=ri(1,20)*2;a=ri(2,20);return QN(f'v₀ₓ = {a} m/s, v₀ᵧ = {b} m/s{g10}. The maximum height:',b*b/20,'m',[b*b/10,(a*a+b*b)/20,b/10,a*b/10],['H = v₀ᵧ² ÷ 2g',f'{b*b} ÷ 20 = {FN(b*b/20)}'])
@gen
def zlD():
    b,a=ri(2,30),ri(2,30);return QN(f'v₀ₓ = {a} m/s, v₀ᵧ = {b} m/s, on flat ground{g10}. The range:',a*b/5,'m',[a*b/10,a*b,b*b/20],[f'The flight: t = {b} ÷ 5 = {FN(b/5)} s',f'x = {a} × {FN(b/5)} = {FN(a*b/5)}'])
@gen
def zlR():
    v=pk([5,10,20,30,40,50,60,15,25,35]);k=pk([(45,1),(15,.5),(75,.5)]);return QN(f'v₀ = {v} m/s, α = {k[0]}°, on flat ground{g10}. The range:',v*v*k[1]/10,'m',[v*v*k[1]/20,v*v*k[1]/5,v*v],['$D=\\f{v_0^2\\sin 2α}{g}$',f'sin {2*k[0]}° = {FN(k[1])}',f'{v*v} × {FN(k[1])} ÷ 10 = {FN(v*v*k[1]/10)}'])
@gen
def zlA():
    a=pk([z for z in range(5,90) if z!=45]);C_=f'{90-a}°';return f'On flat ground, α = {a}° gives a range D. The same v₀ gives the same D with:',C_,D3(C_,[f'{180-a}°',f'{2*a}°',f'{a/2:g}°','45°',f'{a+10}°']),['sin 2α is the same for α and 90° − α',f'90° − {a}° = {90-a}°']
@gen
def zlW():
    a,b,t=ri(4,15),ri(8,25),pk([.5,1,1.5,2]);y=b*t-5*t*t;assert y>1;h=ri(1,int(y)+4);assert h!=y;D_=FN(a*t);ok=y>h;C_=('yes' if ok else 'no')+f', y = {FN(y)} m';return f'v₀ₓ = {a} m/s, v₀ᵧ = {b} m/s{g10}. A wall of {h} m is at x = {D_} m. Does the ball pass over it?',C_,D3(C_,[('no' if ok else 'yes')+f', y = {FN(y)} m',('yes' if ok else 'no')+f', y = {FN(b*t+5*t*t)} m','no, it stops before']),[f't = {D_} ÷ {a} = {FN(t)} s',f'y = −{FN(5*t*t)} + {FN(b*t)} = {FN(y)} m',f'{FN(y)} {">" if ok else "<"} {h}']
@gen
def zlG():
    p,q=ri(1,3),ri(2,6);assert q>p;b,h=5*(q-p),5*p*q;a=ri(3,20)
    if rn.random()<.5:return QN(f'From a height of {h} m: v₀ₓ = {a} m/s, v₀ᵧ = {b} m/s up{g10}. The time to reach the ground:',q,'s',[b/5,p,b/10],[f'−5t² + {b}t + {h} = 0',f't = {q} (−{p} is not possible)'])
    return QN(f'From a height of {h} m: v₀ₓ = {a} m/s, v₀ᵧ = {b} m/s up{g10}. It lands at x = ?',a*q,'m',[a*b/5,a*p,a*b/10],[f'−5t² + {b}t + {h} = 0: t = {q} s',f'x = {a} × {q} = {a*q}'])
RN.update({'Pua':'The forces','Puv':'Going up','Puh':'Height','@zuT':'Going up','@zuH':'Height','@zuV':'Going up','@zuZ':'Height','@zuG':'Falling','Puf':'Falling',
'Phx':'x and y','Pht':'Time of the fall','@zhT':'Time of the fall','@zhX':'Where it lands','@zhY':'x and y','@zhC':'Time of the fall','Phl':'Where it lands',
'Pbc':'cos and sin','Pbm':'x and y','Pbt':'The top','@zbC':'cos and sin','@zbT':'The top','@zbV':'x and y','@zbN':'The top','@zbP':'x and y',
'Plh':'The height H','Pld':'The range D','Pla':'The angle','@zlT':'The time','@zlH':'The height H','@zlD':'The range D','@zlA':'The angle'})
TG.update({'Puv':'zuT','Puh':'zuH','Puf':'zuG','Phx':'zhY','Pht':'zhT','Phl':'zhX','Pbc':'zbC','Pbm':'zbP','Pbt':'zbT','Plh':'zlH','Pld':'zlD','Pla':'zlA'})
QS={**QS,'physics-21-1':[(r"""
Pua | A ball goes up, after the hand. The force on it (no air): | only its weight | its weight and v₀ ; the push of the hand ; nothing | v₀ is a speed, not a force
Pua | A ball goes up. Its acceleration is:[[S ~vu:u 0]] | g, down | g, up ; 0 ; v₀, up | ΣF = mg = ma, so a = g ; Down, always
Pua | At the top, the acceleration is:[[S ~vu:s 0]] | 10 m/s², down | 0 ; 10 m/s², up ; v₀ | v = 0, but the weight is still there
Puv | At the top, v = ? | 0 | g ; v₀ ; −v₀ | It stops, then comes down
Puf | A big stone and a small stone fall, with no air. They have: | the same acceleration | a bigger one for the big stone ; a bigger one for the small stone ; a = 0 | mg = ma: m goes away
Puv | The axis goes up. $a_z$ = ? | −g | g ; 0 ; −mg | $\vec g$ goes down: −
""",[('zuT',5),('zuH',4),('zuV',4),('zuG',3)]),(r"""
Puv | The ball comes back to the hand with the speed: | v₀ | 0 ; 2v₀ ; less than v₀ | v² − v₀² = 0 at the same height ; No air
Puv | Which graph is $v_z$ of a ball thrown up at 20 m/s? | [[S ~vt:0,20;4,-20 0]] | [[S ~vt:0,20;2,0;4,20 0]] ; [[S ~vt:0,20;4,20 0]] ; [[S ~vt:0,-20;4,20 0]] | v = −10t + 20: one line, down ; It cuts the axis at 2 s
""",[('zuZ',5),('zuG',5),('zuD',4),('zuR',4)]),(r"""
Puh | v₀ becomes 2 times bigger. The maximum height is: | 4 times bigger | 2 times bigger ; the same ; 8 times bigger | H = v₀² ÷ 2g
Puh | A ball is thrown up at 20 m/s (g = 10). It passes at 15 m at: | t = 1 s and t = 3 s | t = 1 s only ; t = 3 s only ; t = 2 s | −5t² + 20t = 15 ; t² − 4t + 3 = 0 ; Going up, then going down
Puh | A is thrown up at 20 m/s. At the same time B falls from 40 m, just over A. They meet at: | t = 2 s | t = 1 s ; t = 4 s ; never | A: 20t − 5t². B: 40 − 5t² ; 20t = 40
Puf | A stone falls into a well. We hear it after 2 s (the sound is very fast, g = 10). The depth: | 20 m | 10 m ; 40 m ; 5 m | 5 × 4 = 20
Puv | With air, the ball comes back: | slower than v₀ | faster than v₀ ; with v₀ ; with v = 0 | The air takes speed up and down
""",[('zuJ',8),('zuD',4),('zuR',3),('zuZ',2)])],
'physics-21-2':[(r"""
Phx | After the table, the motion on x is: | uniform | accelerated ; decelerated ; at rest | No force on x: a<sub>x</sub> = 0
Phx | After the table, the motion on y is: | accelerated, with g | uniform ; decelerated ; at rest | The weight is on y
Phx | The trajectory is: | a parabola | a line ; a circle ; an ellipse | y = (a number) × x²
Pht | We launch faster from the same table. The time of the fall is: | the same | bigger ; smaller ; 0 | h = ½gt²: no v₀
Phl | We launch faster from the same table. The ball lands: | farther | nearer ; at the same place ; it never lands | x = v₀t, the same t
Phx | At the start of a horizontal launch, $v_{0y}$ = ? | 0 | v₀ ; g ; −v₀ | The velocity is only on x
""",[('zhT',5),('zhX',4),('zhY',4),('zhC',3)]),(r"""
Phx | $\vec v$ at the point M:[[S ~pr:10;0;20;1.2 0]] | tangent to the parabola | horizontal ; vertical ; to the ground, straight down | $\vec v=\vec v_x+\vec v_y$ is along the path
Phl | The height is 4 times bigger, the same v₀. The ball lands: | 2 times farther | 4 times farther ; at the same place ; 16 times farther | t = √(h ÷ 5): 2 times bigger
""",[('zhX',4),('zhV',6),('zhS',5),('zhE',4)]),(r"""
Phl | A plane flies at 100 m/s, at a height of 2000 m (g = 10). It drops a box. The distance before the target must be: | 2000 m | 1000 m ; 4000 m ; 0 | 2000 = 5t²: t = 20 s ; 100 × 20 = 2000 m
Phl | The plane keeps its speed. When the box touches the ground, the plane is: | just over the box | behind the box ; in front of the box ; we cannot know | The same v<sub>x</sub> for the two (no air)
Phx | For the pilot, the box goes: | straight down | on a parabola ; back ; forward | x of the box = x of the plane
Phx | v₀ = 10 m/s (g = 10). The angle of $\vec v$ with the horizontal is 45° at: | t = 1 s | t = 0.5 s ; t = 2 s ; t = 10 s | $\tan 45°=1$: v<sub>y</sub> = v<sub>x</sub> ; 10t = 10
Phx | A ball passes at (2 m, 1 m) after a horizontal launch, y down (g = 10). v₀ = ? | 4.5 m/s | 2 m/s ; 20 m/s ; 10 m/s | y = 5x² ÷ v₀² ; v₀² = 5 × 4 ÷ 1 = 20
""",[('zhS',5),('zhV',5),('zhE',4),('zhX',3)])],
'physics-21-3':[(r"""
Pbc | $v_{0x}$ = ? (α with the horizontal)[[S ~pr:12;40 0]] | v₀ cos α | v₀ sin α ; v₀ ; v₀ tan α | x touches α: cos
Pbc | $v_{0y}$ = ? (α with the horizontal)[[S ~pr:12;40 0]] | v₀ sin α | v₀ cos α ; g ; v₀ tan α | y is in front of α: sin
Pbm | y goes up. $a_y$ = ? | −g | g ; 0 ; −g sin α | The weight goes down
Pbm | y = ? | $−\f{1}{2}gt^2+v_0\sin α\,t$ | $\f{1}{2}gt^2+v_0\sin α\,t$ ; $−\f{1}{2}gt^2+v_0\cos α\,t$ ; $v_0\sin α\,t$ | a = −g, v₀ᵧ = v₀ sin α
Pbt | At the top: | $v_y$ = 0 | $v_x$ = 0 ; v = 0 ; a = 0 | v<sub>x</sub> never changes
Pbt | At the top, the acceleration is: | g, down | 0 ; g, up ; horizontal | Only the weight, everywhere
""",[('zbC',5),('zbT',4),('zbV',4),('zbN',3)]),(r"""
Pbm | We throw a ball. $\vec a$ in the air: | is constant | changes at the top ; is tangent to the path ; is bigger at the start | $\vec a=\vec g$ always
Pbt | The slowest point of the path is: | the top | the start ; the end ; all the same | v² = v<sub>x</sub>² + v<sub>y</sub>², and v<sub>y</sub> = 0 at the top
""",[('zbP',6),('zbV',4),('zbE',5),('zbS',4)]),(r"""
Pbm | The trajectory with α and v₀: | $y=−\f{g}{2v_0^2\cos^2α}x^2+x\tan α$ | $y=−\f{g}{2v_0^2}x^2+x\tan α$ ; $y=−\f{g}{2v_0^2\cos^2α}x^2+x\sin α$ ; $y=\f{g}{2v_0^2\cos^2α}x^2+x\tan α$ | $t=\f{x}{v_0\cos α}$ ; Put it in y
Pbm | $y=−x^2+3x$ is the path. tan α = ? | 3 | −1 ; 1.5 ; −3 | The number with x is tan α
Pbm | $y=−0.2x^2+2x$ is the path (g = 10). $v_{0x}$ = ? | 5 m/s | 25 m/s ; 2 m/s ; 10 m/s | 5 ÷ v₀ₓ² = 0.2 ; v₀ₓ² = 25
Pbm | $y=−0.2x^2+2x$ is the path (g = 10). $v_{0y}$ = ? | 10 m/s | 2 m/s ; 5 m/s ; 20 m/s | v₀ₓ = 5 ; tan α = v₀ᵧ ÷ v₀ₓ = 2
Pbt | v₀ = 20 m/s. At the top v = 10 m/s. α = ? | 60° | 30° ; 45° ; 50° | cos α = 10 ÷ 20
""",[('zbS',6),('zbE',5),('zbP',3),('zbV',3)])],
'physics-21-4':[(r"""
Plh | To find the top, we write: | $v_y$ = 0 | y = 0 ; $v_x$ = 0 ; x = 0 | The top: no more up
Pld | To find where it lands (the same level), we write: | y = 0 | $v_y$ = 0 ; x = 0 ; v = 0 | On the ground y = 0
Pla | The biggest range on flat ground is for α = ? | 45° | 90° ; 30° ; 60° | D = v₀² sin 2α ÷ g ; sin 2α = 1 for 2α = 90°
Pla | The biggest height is for α = ? | 90° | 45° ; 0° ; 60° | All the speed goes up
Plh | Which point is the top?[[S ~pr:13;55;0;;SD 0]] | S | D ; O ; there is none | v<sub>y</sub> = 0 at S
""",[('zlT',5),('zlH',5),('zlD',4),('zlA',4)]),(r"""
Pld | v₀ becomes 2 times bigger, the same α. The range is: | 4 times bigger | 2 times bigger ; the same ; 8 times bigger | D has v₀²
Plh | A and B have the same v₀, α = 30° and 60°. The longer flight is: | 60° | 30° ; the same ; it depends on m | t = 2v₀ sin α ÷ g
""",[('zlR',5),('zlD',5),('zlH',4),('zlG',4)]),(r"""
Pld | $D=\f{v_0^2\sin 2α}{g}$ comes from: | $2\sin α\cos α=\sin 2α$ | $\sin^2α+\cos^2α=1$ ; $\tan α=\sin α÷\cos α$ ; $v^2−v_0^2=2ad$ | t = 2v₀ sin α ÷ g ; D = v₀ cos α × t
Pla | v₀ = 20 m/s, D = 20 m (g = 10). α = ? | 15° or 75° | 30° or 60° ; 45° ; 15° only | sin 2α = 20 × 10 ÷ 400 = 0.5 ; 2α = 30° or 150°
Pla | v₀ = 10 m/s, target at 12 m on flat ground (g = 10). We can touch it: | never | with α = 45° ; with 2 angles ; with α = 90° | The biggest range: 100 ÷ 10 = 10 m
Plh | For α = 45°, D ÷ H = ? | 4 | 2 ; 1 ; 0.5 | D = v₀² ÷ g ; H = v₀² ÷ 4g
Pla | To find α with a target (x, y), use $\f{1}{\cos^2α}$ = ? | $1+\tan^2α$ | $1−\tan^2α$ ; $\tan^2α$ ; $1+\sin^2α$ | Then we have an equation of degree 2 with tan α
""",[('zlW',6),('zlG',6),('zlR',4)])]}
WX['physics-21-1']=[
P2('A ball is thrown up at 30 m/s (g = 10). Find the time to the top and the height.',[('t =',3),('H =',45)],'−10t + 30 = 0: t = 3 s ; 900 ÷ 20 = 45 m',g_='zuH'),
P2('A ball is thrown up at 30 m/s (g = 10). Find $v_z$ and z at t = 4 s.',[('$v_z=$',-10),('z =',40)],'−40 + 30 = −10: it comes down ; −5 × 16 + 120 = 40',g_='zuZ'),
g_('Match the place and the ball (axis up).','going up ; at the top ; coming down','v > 0, a = −10 ; v = 0, a = −10 ; v < 0, a = −10','a never changes'),
c_('A ball is thrown up, no air. Tap ALL that is true.','a is the same all the time ; up and down take the same time ; it comes back with v₀','a = 0 at the top ; v₀ is a force ; a heavy ball goes higher','Only the weight: a = g, down'),
P2('A stone falls from 80 m, from rest (g = 10). Find the time and the speed at the ground.',[('t =',4),('v =',40)],'80 = 5t²: t = 4 s ; v = 10 × 4 = 40 m/s',g_='zuG'),
dict(t='f',q='A ball is thrown up at 12 m/s from a height of 2 m (g = 10). Write z (use x for the time t).',a=['@-5*x*x+12*x+2','−5x^{2}+12x+2'],l='$z(t)=$',s=['½a = −5','v₀ = 12, z₀ = 2']),
P2('A ball is thrown up at 5 m/s from a height of 10 m (g = 10). When does it touch the ground, and with what speed?',[('t =',2),('v =',15)],'−5t² + 5t + 10 = 0: t = 2 s ; v² = 25 + 200 = 225: 15 m/s',g_='zuJ'),
n('A ball comes back to the hand after 3 s (g = 10). Find v₀.',15,'Up: 1.5 s ; v₀ = 10 × 1.5 = 15 m/s','v₀ =',g_='zuR'),
o_('Find the maximum height.','The forces: only the weight ; ΣF = ma: a = −g (axis up) ; v = −gt + v₀ ; v = 0 gives the time ; Put t in z','Force, a, v, time, z'),
s_('Show that a free fall does not depend on the mass.',r'The only force: $m\vec g$ ; $m\vec g=m\vec a$, so $\vec a=\vec g$ ; No m in a: all the bodies fall the same way (no air)'),
s_('A ball is thrown up at 10 m/s from 1.6 m over the ground (g = 10). Find the top, the time to the ground and the speed there.','z = −5t² + 10t + 1.6 ; Top: t = 1 s, z = 6.6 m ; Ground: 5t² − 10t − 1.6 = 0: t = 2.15 s ; v = −10 × 2.15 + 10 = −11.5 m/s'),
s_('A is thrown up at 25 m/s. B is thrown up at 25 m/s one second later. When and where do they meet (g = 10)?','A: 25t − 5t². B: 25(t − 1) − 5(t − 1)² ; Equal: −30 + 10t = 0: t = 3 s ; z = 75 − 45 = 30 m. A comes down, B goes up')]
WX['physics-21-2']=[
P2('A ball leaves a table of 0.8 m at 3 m/s, horizontally (g = 10). Find the time of the fall and the distance.',[('t =',.4),('x =',1.2)],'0.8 = 5t²: t = 0.4 s ; x = 3 × 0.4 = 1.2 m',g_='zhX'),
P2('Horizontal launch at 24 m/s (g = 10). After 0.7 s find $v_x$, $v_y$ (axis down) and v.',[('$v_x=$',24),('$v_y=$',7),('v =',25)],'v<sub>x</sub> = 24, always ; v<sub>y</sub> = 7 ; √(576 + 49) = 25',g_='zhS'),
n('A ball lands 6 m from the foot of a wall of 1.8 m (g = 10). The launch is horizontal. Find v₀.',10,'1.8 = 5t²: t = 0.6 s ; 6 ÷ 0.6 = 10 m/s','v₀ =',g_='zhV'),
g_('Match (axis y down).','$a_x$ ; $a_y$ ; x ; y','0 ; g ; v₀t ; ½gt²','Uniform on x, accelerated on y'),
c_('Two balls leave the same table, A faster than B. Tap ALL that is true.','they touch the ground together ; A lands farther ; the two have the same acceleration','A touches the ground first ; B falls faster ; A has the bigger $v_y$ at the ground','The vertical motion is the same'),
dict(t='f',q='Horizontal launch at 5 m/s (g = 10), y down. Write the trajectory.',a=['@x*x/5','0.2x^{2}'],l='$y=$',s=['t = x ÷ 5','y = 5 × x² ÷ 25','y = 0.2x²'],g_='zhE'),
o_('Find where the ball lands.','The only force is the weight ; $a_x$ = 0 and $a_y$ = g ; x = v₀t and y = ½gt² ; y = h gives the time ; Put t in x','Force, a, equations, time, x'),
P2('A plane at 540 km/h, height 4500 m (g = 10). Find v₀ in m/s, the fall time and the distance d before the target.',[('v₀ =',150),('t =',30),('d =',4500)],'540 ÷ 3.6 = 150 ; 4500 = 5t²: t = 30 s ; 150 × 30 = 4500 m'),
n('The path is y = 0.05x² (y down, g = 10). Find v₀.',10,'5 ÷ v₀² = 0.05 ; v₀² = 100','v₀ ='),
s_('Show that the trajectory of a horizontal launch is a parabola.','a = (0, g), v₀ = (v₀, 0) ; x = v₀t and y = ½gt² ; $t=\\f{x}{v_0}$ ; $y=\\f{g}{2v_0^2}x^2$: a parabola'),
s_('A child on a cart (10 m/s) lets a ball go from a height of 4 m (g = 10). Find the time, the speed at the ground and its angle.','4 = 5t²: t = 0.89 s ; v<sub>y</sub> = 8.9 m/s, v<sub>x</sub> = 10 ; v = √(100 + 80) = 13.4 m/s ; tan = 0.89: 42° under the horizontal'),
s_('A tennis ball leaves at 25 m/s, horizontally, from 2.4 m. The net is at 12 m and has 0.9 m (g = 10). Does it pass? Where does it land?','At the net: t = 12 ÷ 25 = 0.48 s ; It fell 5 × 0.23 = 1.15 m: height 1.25 m > 0.9 m, it passes ; Ground: t = √(2.4 ÷ 5) = 0.69 s ; x = 17.3 m')]
WX['physics-21-3']=[
P2('v₀ = 20 m/s, cos α = 0.6, sin α = 0.8. Find $v_{0x}$ and $v_{0y}$.',[('$v_{0x}=$',12),('$v_{0y}=$',16)],'20 × 0.6 = 12 ; 20 × 0.8 = 16',g_='zbC'),
P2('v₀ₓ = 12 m/s, v₀ᵧ = 16 m/s (g = 10). Find x and y at t = 2 s.',[('x =',24),('y =',12)],'x = 12 × 2 = 24 ; y = −20 + 32 = 12',g_='zbP'),
P2('v₀ₓ = 12 m/s, v₀ᵧ = 16 m/s (g = 10). Find $v_y$ and v at t = 2.5 s.',[('$v_y=$',-9),('v =',15)],'−25 + 16 = −9: it comes down ; √(144 + 81) = 15',g_='zbS'),
g_('Match.','$v_x$ ; $v_y$ ; $a_x$ ; $a_y$','v₀ cos α ; −gt + v₀ sin α ; 0 ; −g','x: uniform. y: accelerated'),
c_('At the top of the path. Tap ALL that is true.','$v_y$ = 0 ; v = v₀ cos α ; a = g, down','v = 0 ; a = 0 ; $v_x$ = 0','Only v<sub>y</sub> becomes 0'),
dict(t='f',q='v₀ₓ = 5 m/s, v₀ᵧ = 10 m/s (g = 10). Write the trajectory.',a=['@-x*x/5+2*x','−0.2x^{2}+2x'],l='$y=$',s=['t = x ÷ 5','y = −5x² ÷ 25 + 10x ÷ 5','y = −0.2x² + 2x'],g_='zbE'),
o_('Find the equation of the trajectory.','ΣF = mg, so a = (0, −g) ; Find $v_x$ and $v_y$ ; Find x and y ; Find t from x ; Put t in y','a, v, position, t, y'),
n('v₀ = 40 m/s. At the top the speed is 20 m/s. Find α (in degrees).',60,'cos α = 20 ÷ 40 = 0.5 ; α = 60°','α ='),
P2('The path is y = −0.05x² + x (g = 10). Find $v_{0x}$ and $v_{0y}$.',[('$v_{0x}=$',10),('$v_{0y}=$',10)],'5 ÷ v₀ₓ² = 0.05: v₀ₓ = 10 ; tan α = 1: v₀ᵧ = 10'),
s_('v₀ makes α with the horizontal. Show that $y=−\\f{g}{2v_0^2\\cos^2α}x^2+x\\tan α$.','a = (0, −g) ; x = v₀ cos α t and y = −½gt² + v₀ sin α t ; $t=\\f{x}{v_0\\cos α}$ ; Put t in y'),
s_('Show that $\\vec a$ is constant for a ball in the air (no air force).',r'The only force is $m\vec g$ ; $m\vec g=m\vec a$ ; $\vec a=\vec g$: the same direction (down) and the same size all the time'),
s_('v₀ = 10 m/s, α = 60° (g = 10). Find x(t), y(t), the path, and the angle of $\\vec v$ at t = 1 s.','x = 5t, y = −5t² + 8.66t ; y = −0.2x² + 1.73x ; v = (5, −1.34) at 1 s ; tan = 0.27: 15° under the horizontal')]
WX['physics-21-4']=[
P2('v₀ₓ = 15 m/s, v₀ᵧ = 20 m/s, flat ground (g = 10). Find H and D.',[('H =',20),('D =',60)],'H = 400 ÷ 20 = 20 m ; Flight: 4 s, D = 15 × 4 = 60 m',g_='zlH'),
n('v₀ = 30 m/s, α = 45°, flat ground (g = 10). Find the range.',90,'D = 900 × 1 ÷ 10 = 90 m','D =',g_='zlR'),
n('α = 35° gives a range D. Find the other angle with the same D (degrees).',55,'90° − 35° = 55°','α =',g_='zlA'),
P2('From a height of 15 m: v₀ₓ = 8 m/s, v₀ᵧ = 10 m/s up (g = 10). Find the time and where it lands.',[('t =',3),('x =',24)],'−5t² + 10t + 15 = 0: t = 3 s ; 8 × 3 = 24 m',g_='zlG'),
g_('Match the question and the equation.','the top ; where it lands ; does it pass over a wall at x = d ; does it touch the target (d, h)','$v_y$ = 0 ; y = 0 ; y when x = d ; y = h when x = d','One condition for each question'),
c_('The same v₀, flat ground. Tap ALL that is true.','45° gives the biggest range ; 30° and 60° give the same range ; 60° goes higher than 30°','90° gives the biggest range ; 30° has the longer flight ; the range depends on m','D has sin 2α, H has sin² α'),
n('A ball: v₀ₓ = 6 m/s, v₀ᵧ = 12 m/s (g = 10). Find its height when x = 9 m.',6.75,'t = 9 ÷ 6 = 1.5 s ; y = −11.25 + 18 = 6.75 m','y =',g_='zlW'),
o_('Does the ball pass over the net?','Find x(t) and y(t) ; Put x = the distance of the net ; Find t ; Find y at this time ; Compare y and the height of the net','Time from x, then y'),
n('The range is 40 m for α = 45° (g = 10). Find v₀.',20,'v₀² = 40 × 10 = 400 ; v₀ = 20 m/s','v₀ ='),
s_('Show that $D=\\f{v_0^2\\sin 2α}{g}$ and that the biggest D is for α = 45°.','y = 0: $t=\\f{2v_0\\sin α}{g}$ ; $D=v_0\\cos α×t=\\f{2v_0^2\\sin α\\cos α}{g}$ ; 2 sin α cos α = sin 2α ; The biggest sin 2α is 1: 2α = 90°, α = 45°'),
s_('Basketball: the ball leaves at 2 m from the ground, v₀ = 8 m/s, α = 45° (g = 10). The basket is at 3 m. How far must the player be?','x = 5.66t, so y = −0.156x² + x + 2 ; y = 3: 0.156x² − x + 1 = 0 ; x = 1.24 m or x = 5.16 m ; The ball must come down in the basket: 5.16 m'),
s_('v₀ = 20 m/s. The target is at x = 20 m, y = 5 m (g = 10). Find the angles.','y = −(5x² ÷ v₀²)(1 + tan² α) + x tan α ; 5 = −5(1 + T²) + 20T with T = tan α ; T² − 4T + 2 = 0 ; T = 0.586 or 3.414 ; α = 30.4° or 73.7°')]
MD['physics-21-1']=['# Only one force','After the hand leaves the ball, there is only the weight (no air).',r'- Newton || m\vec g=m\vec a','- So || \\vec a=\\vec g','[[S ~vu:u 0]]','! v₀ is a speed, not a force. Nobody pushes the ball now.','# The equations (axis up)','= a=−g','- The velocity || v=−gt+v_0','- The height || z=−\\f{1}{2}gt^2+v_0t+z_0','# The top','At the top **v = 0**, but a is still g.','- The time || t=\\f{v_0}{g}','- The height || H=\\f{v_0^2}{2g}','# Example: 20 m/s, g = 10','- To the top || t=\\f{20}{10}=2\\ \\text{s}','- The height || H=\\f{400}{20}=20\\ \\text{m}','- Back to the hand || t=4\\ \\text{s},\\quad v=−20\\ \\text{m/s}','The graph of v is one line:','[[S ~vt:0,20;4,-20 0]]','# Falling from rest','- Axis down || y=\\f{1}{2}gt^2','- At the ground || t=\\r{\\f{2h}{g}},\\quad v=\\r{2gh}']
MD['physics-21-2']=['# Two motions together','The ball leaves the table with a horizontal v₀. The axis y goes **down**.','| on x || no force: uniform, $v_x=v_0$','| on y || the weight: accelerated, $v_y=gt$','- x || x=v_0t','- y || y=\\f{1}{2}gt^2','@ khz','! The time of the fall does not depend on v₀. Fast or slow, the balls touch the ground together.','# The trajectory','- t from x || t=\\f{x}{v_0}','- Put it in y || y=\\f{g}{2v_0^2}x^2','It is a parabola.','# Where does it land?','- y = h gives the time || t=\\r{\\f{2h}{g}}','- Then x || x=v_0t','# Example','h = 0.8 m, v₀ = 3 m/s, g = 10.','- The time || 0.8=5t^2\\ ⟹\\ t=0.4\\ \\text{s}','- The distance || x=3×0.4=1.2\\ \\text{m}','- The speed at the ground || v=\\r{3^2+4^2}=5\\ \\text{m/s}']
MD['physics-21-3']=['# Cut v₀ in two','[[S ~pr:13;50 0]]','α is with x.','- x touches α || v_{0x}=v_0\\cos α','- y is in front || v_{0y}=v_0\\sin α','# Newton','Only the weight, down. The axis y goes **up**.',r'- So || a_x=0,\quad a_y=−g','# The equations','- On x: uniform || v_x=v_0\\cos α,\\quad x=v_0\\cos α\\;t','- On y || v_y=−gt+v_0\\sin α','- And || y=−\\f{1}{2}gt^2+v_0\\sin α\\;t','Move t. Look at the two arrows.','@ kpr','! At the top v is **not** 0. Only $v_y$ is 0. The ball still moves with $v_x$.','# The trajectory','- t from x || t=\\f{x}{v_0\\cos α}','- Put it in y || y=−\\f{g}{2v_0^2\\cos^2α}x^2+x\\tan α','A parabola.','# Example','v₀ = 10 m/s, cos α = 0.6, sin α = 0.8, g = 10.','- The parts || v_{0x}=6,\\quad v_{0y}=8','- Position || x=6t,\\quad y=−5t^2+8t','- At t = 1 s || v=(6, −2):\\ \\text{it comes down}']
MD['physics-21-4']=['# One question, one equation','[[S ~pr:13;55;0;;SD 0]]','| the top S || $v_y=0$','| it lands at D || y = 0 (the level of the ground)','| over a wall at x = d? || find t from x, then y','# The height H','- Time to the top || t=\\f{v_0\\sin α}{g}','- The height || H=\\f{v_0^2\\sin^2α}{2g}','# The range D','- The flight: two times more || t=\\f{2v_0\\sin α}{g}','- The range || D=\\f{v_0^2\\sin 2α}{g}','@ krg','| biggest range || α = 45°','| the same range || α and 90° − α','! These formulas are for the same level at the start and at the end. From a height h, write y with + h and solve y = 0.','# Example: from a height','h = 15 m, v₀ₓ = 8, v₀ᵧ = 10, g = 10.','- y || y=−5t^2+10t+15','- y = 0 || t^2−2t−3=0\\ ⟹\\ t=3\\ \\text{s}','- x || x=8×3=24\\ \\text{m}','# A target','The target is (x, y) and α is unknown. Use:','= \\f{1}{\\cos^2α}=1+\\tan^2α','You get an equation of degree 2 with tan α. Two roots: a low shot and a high shot.']
