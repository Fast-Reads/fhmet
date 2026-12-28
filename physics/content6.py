# Physics, units 25 Waves, 26 Interference, 27 Sound (6 lessons)
PUN+=[{'k':25,'n':'Waves','l':['Period, wavelength, speed','The stroboscope']},{'k':26,'n':'Interference','l':['Bright and dark','Standing waves on a string']},{'k':27,'n':'Sound','l':['Sound intensity','Decibels']}]
@gen
def yuL():
    l,f=pk([.02,.05,.1,.2,.25,.4,.5,1,2,3,4,5]),pk([2,4,5,10,20,25,40,50,100,200]);V_=l*f;assert ok3(V_);k=pk([0,1,2]);return QN([f'V = {FN(V_)} m/s and f = {f} Hz. λ = ?',f'λ = {FN(l)} m and f = {f} Hz. V = ?',f'V = {FN(V_)} m/s and λ = {FN(l)} m. f = ?'][k],[l,V_,f][k],['m','m/s','Hz'][k],[[V_*f,f/V_],[f/l,l/f],[V_*l,l/V_]][k],[['λ = V ÷ f',f'{FN(V_)} ÷ {f} = {FN(l)}'],['V = λf',f'{FN(l)} × {f} = {FN(V_)}'],['f = V ÷ λ',f'{FN(V_)} ÷ {FN(l)} = {f}']][k])
@gen
def yuT():
    T=pk([2,4,5,8,10,20,25,40,50,100,200,250,500]);k=pk([0,1]);f=1000/T;return QN([f'T = {T} ms. f = ?',f'f = {FN(f)} Hz. T = ?'][k],[f,T][k],['Hz','ms'][k],[[1/T,T*1000,f/10],[f/1000,f*1000,T/10]][k],[['f = 1 ÷ T, with T in s',f'1 ÷ {FN(T/1000)} = {FN(f)}'],['T = 1 ÷ f',f'1 ÷ {FN(f)} = {FN(T/1000)} s = {T} ms']][k])
@gen
def yuG():
    T=pk([1,2,3,4,5,6,8,10]);k=pk([0,1]);n_=pk([2,3]);return QN([f'The period of this wave:[[S ~si:{T},{T*n_},ms 0]]',f'The wavelength of this wave:[[S ~si:{T},{T*n_},cm 0]]'][k],T,['ms','cm'][k],[T/2,T*n_,T*1.5],[['The x axis is the time: we read T','The x axis is the distance: we read λ'][k],f'One full wave (up and down) = {T}'])
@gen
def yuV():
    T,l=pk([1,2,4,5,8,10,20]),pk([1,2,3,4,5,6,8,10,12,20]);V_=l*10/T;assert ok3(V_);return QN(f'T = {T} ms and λ = {l} cm. V = ?',V_,'m/s',[l/T,l*T/10,V_*100],['V = λ ÷ T',f'{FN(l/100)} ÷ {FN(T/1000)} = {FN(V_)}'])
@gen
def yuD():
    V_,t=pk([300,340,1500]),pk([.1,.2,.3,.4,.5,.6,.8,1,1.2,2,3]);return QN(f'An echo comes back after {FN(t)} s. The speed is {V_} m/s. The distance to the wall:',V_*t/2,'m',[V_*t,V_/t,V_*t/4],['The wave goes and comes back: 2d = Vt',f'{V_} × {FN(t)} ÷ 2 = {FN(V_*t/2)}'])
@gen
def yuP():
    l,n_=ri(1,12)*2,ri(2,9);h=n_%2;c=['in phase','opposite'][h];return f'λ = {l} cm. Two points are {FN(l*n_/2)} cm apart, on the direction of the wave. They are:',c,[['in phase','opposite'][1-h],'at rest','never moving'],[f'{FN(l*n_/2)} ÷ {l} = {FN(n_/2)}',['A whole number: in phase','A number and a half: opposite'][h]]
@gen
def yuM():
    V_,d_=pk([2,4,5,10,20,50,340]),ri(1,20);t=d_*V_/10;return QN(f'A wave goes at {V_} m/s. The time to go {FN(t)} m:',d_/10,'s',[t*V_,V_/t,d_],['t = d ÷ V',f'{FN(t)} ÷ {V_} = {FN(d_/10)}'])
TT('Pua','f and T','yuT');TT('Pub','λ = V ÷ f','yuL yuV');TT('Puc','Read the graph','yuG');TT('Pud','Echo and time','yuD yuM');TT('Pue','In phase','yuP')
# --- stroboscope
@gen
def yoA():
    f=ri(2,30)*5;k=pk([1,2,3,4]);k2=pk([1,2,3]);r=pk([0,1]);fe=f/k if r==0 else f*k2;c='1 spot, not moving' if r==0 or k2==1 else f'{k2} spots, not moving';return f'A disk with one white spot makes {f} turns/s. The flashes: {FN(fe)} each second. We see:',c,[z for z in['1 spot, not moving','2 spots, not moving','3 spots, not moving','1 spot, turning slowly'] if z!=c][:3],[(f'Between two flashes: {f} ÷ {FN(fe)} = {FN(f/fe)} turn'+('s' if f/fe>1 else '')) if r==0 or k2==1 else f'Between two flashes: 1/{k2} of a turn',('Always the same place' if r==0 or k2==1 else f'{k2} places on the disk')]
@gen
def yoS():
    f,e=ri(4,40)*5,pk([1,2,-1,-2]);fe=f+e;c='slowly backward' if e>0 else 'slowly forward';return f'A disk with one spot makes {f} turns/s. The flashes: {fe} each second. The spot seems to turn:',c,['slowly forward' if e>0 else 'slowly backward','not at all','very fast'],[f'Between two flashes: a little {"less" if e>0 else "more"} than one turn',c]
@gen
def yoF():
    f,e=ri(4,40)*5,pk([.5,1,2,4,-.5,-1,-2,-4]);return QN(f'A disk: {f} turns/s. The flashes: {FN(f+e)} each second. The spot seems to make one turn in:',1/abs(e),'s',[abs(e),1/f,abs(e)*2],['f<sub>a</sub> = the difference of the two frequencies',f'f<sub>a</sub> = {FN(abs(e))} Hz',f'T = 1 ÷ {FN(abs(e))} = {FN(1/abs(e))}'])if abs(e)!=1 else QN(f'A disk: {f} turns/s. The flashes: {FN(f+e)} each second. The spot seems to make one turn in:',1,'s',[f,2,.5],['f<sub>a</sub> = the difference of the two frequencies','f<sub>a</sub> = 1 Hz','T = 1 ÷ 1 = 1'])
@gen
def yoM():
    f=ri(3,30)*12;return QN(f'The spot does not move for {f}, {f//2} and {f//3} flashes/s, and {f} is the biggest. The disk makes:',f,'turns/s',[f//2,f*2,f//3],['One flash for each turn is the biggest','f = the biggest frequency with 1 spot'])
@gen
def yoD():
    f=ri(2,30)*5;k=pk([1,2]);c=['the diameter, not moving','2 diameters (a cross), not moving'][k-1];return f'A disk with a white <b>diameter</b> makes {f} turns/s. The flashes: {f*2*k} each second. We see:',c,[['the diameter, not moving','2 diameters (a cross), not moving'][2-k],'4 diameters, not moving','the diameter, turning fast'],[f'Between two flashes: 1/{2*k} of a turn',['Half a turn: the diameter comes back on itself','A quarter of a turn: a cross'][k-1]]
TT('Poa','Turns between flashes','yoA yoD');TT('Pos','Slow motion','yoS yoF');TT('Pom','Find f','yoM')
# --- interference
@gen
def yxA():
    l,n_=pk([1,2,3,4,5,6,8,10]),ri(0,9);h=n_%2;d_=l*n_/2;a=ri(4,20);c=['bright: big amplitude','dark: amplitude 0'][h];return f'Two sources in phase, λ = {l} cm. M is at {FN(a+d_)} cm and {a} cm from them. M is:[[S ~in: 0]]',c,[['bright: big amplitude','dark: amplitude 0'][1-h],'between the two','always at rest, for every λ'],[f'δ = {FN(a+d_)} − {a} = {FN(d_)}',f'δ ÷ λ = {FN(d_/l)}: '+['a whole number','a number and a half'][h]]
@gen
def yxL():
    n_,l=ri(3,9),pk([1,2,3,4,5,6,8]);k=pk([0,1]);D_=(n_-1)*l/(2 if k==0 else 4);return QN(f'On [S₁S₂] we count {n_} fringes in a row{" of the same kind" if k==0 else ", bright and dark"}: {FN(D_)} cm from the first to the last. λ = ?',l,'cm',[D_/(n_-1),2*D_/n_ if k==0 else 4*D_/n_,l*2 if k==0 else l/2],[f'{n_} fringes: {n_-1} spaces of λ ÷ {[2,4][k]}',f'{FN(D_)} ÷ {n_-1} = {FN(D_/(n_-1))}',f'λ = {[2,4][k]} × {FN(D_/(n_-1))} = {l}'])
@gen
def yxC():
    l,d_=ri(1,6),ri(3,20);q=d_/l;assert d_%l and q<9 and abs((q-.5)-round(q-.5))>.01;k=pk([0,1]);n_=2*int(q)+1 if k==0 else 2*int(q+.5);assert n_>0;return QN(f'S₁S₂ = {d_} cm, λ = {l} cm, sources in phase. How many {["bright","dark"][k]} fringes cut [S₁S₂]?',n_,'',[n_+1,n_-1 if n_>1 else n_+2,n_+2 if n_>1 else n_+3],[['δ = kλ','δ = (k + ½)λ'][k],f'−{d_} < {["k","(k + ½)"][k]} × {l} < {d_}',f'{n_} values of k'])
@gen
def yxS():
    d_,V_=pk([.2,.25,.4,.5,.8,1,1.7,2,3.4]),pk([300,320,340]);k=pk([0,1]);f=V_/d_/(1 if k==0 else 2);assert ok3(f);return QN(f'Two speakers in phase. δ = {FN(d_)} m at the ear, V = {V_} m/s. The lowest frequency for a {["strong","weak"][k]} sound:',f,'Hz',[f*2 if k else f/2,V_*d_,f*4],[['Strong: δ = λ','Weak: δ = λ ÷ 2'][k],f'λ = {FN(d_ if k==0 else 2*d_)} m',f'f = {V_} ÷ {FN(d_ if k==0 else 2*d_)} = {FN(f)}'])
@gen
def yxB():
    f,e=ri(20,120)*10,ri(1,12);k=pk([1,-1]);return QN(f'Two sounds of {f} Hz and {f+k*e} Hz together. The frequency of the beats:',e,'Hz',[2*f+k*e,f+k*e/2,2*e],['Beats: the difference of the two frequencies',f'{max(f,f+k*e)} − {min(f,f+k*e)} = {e}'])
@gen
def yxP():
    a=ri(1,20);k=pk([0,1]);return QN(f'Each source has the amplitude {a} mm. The amplitude on a {["bright","dark"][k]} fringe:',[2*a,0][k],'mm',[a,[0,2*a][k],a*a+3],[['Together: the two amplitudes add','Opposite: they cancel'][k],[f'{a} + {a} = {2*a}',f'{a} − {a} = 0'][k]])
TT('Pxa','δ and λ','yxA yxP');TT('Pxl','Distance of the fringes','yxL yxC');TT('Pxs','Sound','yxS yxB')
# --- strings
@gen
def yzN():
    n_,L_=ri(1,6),pk([.3,.6,.9,1.2,1.5,1.8,2.4,3]);l=2*L_/n_;assert ok3(l);return QN(f'A string of {FN(L_)} m has {n_} loop{"s" if n_>1 else ""}. λ = ?[[S ~sw:{n_} 0]]',l,'m',[L_/n_,L_*n_/2,L_ if n_!=2 else L_/2],['L = n × λ ÷ 2',f'λ = 2 × {FN(L_)} ÷ {n_} = {FN(l)}'])
@gen
def yzV():
    v=ri(2,40)*5;u=pk([.001,.002,.004,.005,.01,.02]);F=v*v*u;assert ok3(F) and F<2000;return QN(f'A string: tension F = {FN(F)} N, μ = {FN(u*1000)} g/m. The speed of the wave:',v,'m/s',[v*v,F/u/1000 if F/u/1000!=v else v/3,v*10],['V = √(F ÷ μ), μ in kg/m',f'{FN(F)} ÷ {FN(u)} = {v*v}',f'V = {v}'])
@gen
def yzF():
    n_,L_,v=ri(1,5),pk([.25,.5,1,2]),ri(2,30)*10;f=n_*v/2/L_;return QN(f'L = {FN(L_)} m, V = {v} m/s, {n_} loop{"s" if n_>1 else ""}. f = ?',f,'Hz',[2*f,v/L_*n_*n_ if n_>1 else v*L_,v/L_/4],['L = nV ÷ 2f',f'f = {n_} × {v} ÷ {FN(2*L_)} = {FN(f)}'])
@gen
def yzH():
    f1,n_=ri(2,60)*5,ri(2,6);k=pk([0,1]);return QN([f'The first harmonic (1 loop) is {f1} Hz. The harmonic {n_} is:',f'With {n_} loops the frequency is {f1*n_} Hz. The first harmonic is:'][k],[f1*n_,f1][k],'Hz',[[f1/n_,f1+n_],[f1*n_*n_,f1*n_-n_]][k],['fₙ = n × f₁',[f'{n_} × {f1} = {f1*n_}',f'{f1*n_} ÷ {n_} = {f1}'][k]])
@gen
def yzU():
    m,L_=ri(1,40),pk([1,2,4,5,10]);return QN(f'{L_} m of a string have a mass of {m} g. μ = ?',m/L_,'g/m',[m*L_,L_/m,m],['μ = m ÷ L',f'{m} ÷ {L_} = {FN(m/L_)}'])
@gen
def yzK():
    n_=ri(1,9);k=pk([0,1]);return QN(f'A string fixed at the two ends has {n_} loop{"s" if n_>1 else ""}. How many {["nodes","antinodes"][k]}?',[n_+1,n_][k],'',[[n_,n_+1][k],2*n_+1,n_+2 if k==0 else n_+3],[['Nodes: the points that do not move, with the two ends','Antinodes: the middle of each loop'][k],f'{[n_+1,n_][k]}'])
TT('Pza','L = nλ ÷ 2','yzN yzK');TT('Pzb','V = √(F ÷ μ)','yzV yzU');TT('Pzc','Harmonics','yzH yzF')
# --- sound
@gen
def ybI():
    P_,S=ri(1,40),pk([2,4,5,8,10,20,25,50]);k=pk([0,1]);return QN([f'A power of {P_} μW arrives on {S} cm². The intensity:',f'The intensity is {FN(P_/S)} μW/cm². The power on {S} cm²:'][k],[P_/S,P_][k],['μW/cm²','μW'][k],[[P_*S,S/P_],[P_/S/S,S]][k],['I = P ÷ S',[f'{P_} ÷ {S} = {FN(P_/S)}',f'{FN(P_/S)} × {S} = {P_}'][k]])
@gen
def ybR():
    I,k=ri(1,50),pk([2,3,4,5,10]);d_=ri(1,9);return QN(f'I = {I*k*k} μW/m² at {d_} m from a small speaker. I at {d_*k} m:',I,'μW/m²',[I*k,I*k*k,I*k*k*k*k],['I = P ÷ 4πr²',f'r × {k}: I ÷ {k*k}',f'{I*k*k} ÷ {k*k} = {I}'])
@gen
def ybE():
    P_,t=ri(1,20),pk([10,20,30,60,120,300,3600]);return QN(f'An ear receives {P_} μW for {t} s. The energy:',P_*t,'μJ',[P_/t,P_*t/60 if t!=60 else P_*2,P_+t],['E = P × t',f'{P_} × {t} = {P_*t}'])
@gen
def ybF():
    f=pk([5,8,10,15,60,100,200,300,400,700,1000,1500,2000,2500,4000,5000,8000,10000,15000,25000,30000,40000,50000]);c='infrasound' if f<20 else 'a deep sound' if f<500 else 'a medium sound' if f<3000 else 'a sharp sound' if f<=20000 else 'ultrasound';return f'f = {f} Hz. It is:',c,[z for z in['infrasound','a deep sound','a sharp sound','ultrasound','a medium sound'] if z!=c][:3],['We hear from 20 Hz to 20 000 Hz','Deep < 500, medium < 3000, then sharp']
@gen
def ybA():
    k,I=pk([2,3,4,5,10]),ri(1,20);return QN(f'I = {I} μW/m². The amplitude becomes {k} times bigger. I = ?',I*k*k,'μW/m²',[I*k,I,I*k**3],['I is like a²',f'{I} × {k*k} = {I*k*k}'])
TT('Pba','I = P ÷ S','ybI ybE');TT('Pbf','Which sound?','ybF');TT('Pbr','Distance and amplitude','ybR ybA')
Iw=lambda k,m=1:(f'{m} × ' if m!=1 else '')+E10(k)+' W/m²'
LG={1:(0,''),2:(3,' (log 2 = 0.3)'),5:(7,' (log 5 = 0.7)'),4:(6,' (log 4 = 0.6)')}
@gen
def ydL():
    k,m=ri(-11,1),pk([1,1,2,4,5]);e,t=LG[m];v=120+10*k+e;return QN(f'I = {Iw(k,m)}. L = ?{t}',v,'dB',[-10*k+e if k else 10,v+10,120-10*k-e if e or k else 100],['L = 10 log(I ÷ I₀), I₀ = 10⁻¹²',f'I ÷ I₀ = {f"{m} × " if m>1 else ""}{E10(k+12)}',f'L = 10 × ({k+12} + {FN(e/10)}) = {v}' if e else f'L = 10 × {k+12} = {v}'])
@gen
def ydI():
    k,m=ri(-11,1),pk([1,1,2,4,5]);e,t=LG[m];v=120+10*k+e;return f'L = {v} dB. The intensity I = ?{t}',Iw(k,m),[Iw(k+1,m),Iw(k-1,m),Iw(k+2,m)],[f'log(I ÷ I₀) = {FN(v/10)}'+(f' = {k+12} + {FN(e/10)}' if e else ''),f'I ÷ I₀ = {f"{m} × " if m>1 else ""}{E10(k+12)}',f'× 10⁻¹²: I = {Iw(k,m)}']
@gen
def ydN():
    L_,n_=ri(3,11)*10+pk([0,5]),pk([(10,10),(100,20),(1000,30),(2,3)]);return QN(f'One machine gives {L_} dB. {n_[0]} machines together give about:',L_+n_[1],'dB',[L_*n_[0],L_+n_[0] if n_[0] not in(10,) else L_+1,L_],['The intensities add: I × '+str(n_[0]),f'10 log {n_[0]} = {n_[1]}',f'{L_} + {n_[1]} = {L_+n_[1]}'])
@gen
def ydR():
    L_,n_=ri(5,14)*10+pk([0,5]),pk([(10,20),(2,6),(100,40)]);d_=ri(1,8);return QN(f'L = {L_} dB at {d_} m from a small source. L at {d_*n_[0]} m is about:',L_-n_[1],'dB',[L_/n_[0],L_-n_[1]/2,L_-n_[0] if n_[0]!=2 else L_-2],[f'r × {n_[0]}: I ÷ {n_[0]**2}',f'10 log {n_[0]**2} = {n_[1]}',f'{L_} − {n_[1]} = {L_-n_[1]}'])
@gen
def ydD():
    a,k=ri(2,9)*10,ri(1,4);return QN(f'The level goes from {a} dB to {a+10*k} dB. I is multiplied by:',10**k,'',[10*k,k,k+1],['ΔL = 10 log(I₂ ÷ I₁)',f'{10*k} = 10 × log(…): the number is {10**k}'])
@gen
def ydA():
    L_,n_=ri(2,10)*10+pk([0,5]),pk([(10,20),(2,6),(100,40)]);return QN(f'L = {L_} dB. The amplitude becomes {n_[0]} times bigger. L is about:',L_+n_[1],'dB',[L_+n_[1]/2,L_*n_[0],L_],[f'I × {n_[0]**2}',f'10 log {n_[0]**2} = {n_[1]}',f'{L_} + {n_[1]} = {L_+n_[1]}'])
TT('Pda','L = 10 log(I ÷ I₀)','ydL ydI');TT('Pdb','+10 dB = I × 10','ydD ydN');TT('Pdc','Distance and amplitude','ydR ydA')
QS={**QS,'physics-25-1':[(r"""
Pub | λ is: | the distance of one full wave | the time of one wave ; the height ; the speed | In metres
Pua | f and T: | f = 1 ÷ T | f = T ; f = 2T ; f = V ÷ T | T in s, f in Hz
Pub | V, λ and T: | λ = V × T | λ = V ÷ T ; λ = T ÷ V ; V = λ × T | One period, one wavelength
Pub | The wave goes into another medium. What does not change? | f | λ ; V ; λ and V | The source gives f
""",[('yuL',6),('yuT',5),('yuG',6)]),(r"""
Pub | Sound is a wave: | longitudinal | transverse ; with no matter ; that does not move | The air moves along the direction of the wave
Pub | A wave carries: | energy, not matter | matter ; water from one place to another ; nothing | A cork only goes up and down
Pua | V is constant and f is 2 times bigger. λ is: | 2 times smaller | 2 times bigger ; the same ; 4 times smaller | λ = V ÷ f
""",[('yuV',6),('yuP',6),('yuD',6)]),(r"""
Pud | A radar signal (3 × 10⁸ m/s) comes back after 0.0001 s. The plane is at: | 15 km | 30 km ; 3 km ; 150 km | 3 × 10⁸ × 0.0001 = 30000 m, go and back ; 15000 m
Pue | The smallest distance of two opposite points: | λ ÷ 2 | λ ; λ ÷ 4 ; 2λ | Half of a wave
Pub | Water waves: f = 30 Hz, V = 45 cm/s. λ = ? | 1.5 cm | 0.67 cm ; 15 cm ; 1350 cm | 45 ÷ 30 = 1.5
Puc | A wave reflects on a <b>fixed</b> end. It comes back: | upside down | the same way up ; faster ; with another f | A free end: not upside down
""",[('yuM',5),('yuD',4),('yuV',4),('yuL',4)])],
'physics-25-2':[(r"""
Poa | A stroboscope gives: | short flashes, at equal times | light all the time ; sound ; a slow light | f<sub>e</sub> flashes each second
Poa | Between two flashes the disk makes exactly 1 turn. The spot: | seems not to move | turns fast ; turns slowly ; disappears | Always the same place at the flash
Pos | A little <b>more</b> than one turn between two flashes. The spot seems to go: | slowly forward | slowly backward ; fast ; nowhere | Each flash shows it a little farther
Pos | A little <b>less</b> than one turn between two flashes. The spot seems to go: | slowly backward | slowly forward ; fast ; nowhere | Each flash shows it a little before
""",[('yoA',8),('yoS',8),('yoM',3)]),(r"""
Poa | Half a turn between two flashes. We see: | 2 spots | 1 spot ; 4 spots ; no spot | Two places, one after the other
Pom | The spot does not move for f<sub>e</sub> = f, f ÷ 2, f ÷ 3… because the disk makes: | 1, 2, 3… turns between flashes | ½, ⅓… turn ; no turn ; 10 turns | A whole number of turns
""",[('yoF',8),('yoD',6),('yoA',5)]),(r"""
Poa | f = 40 Hz, f<sub>e</sub> = 100 flashes/s, one radius. Between two flashes: 0.4 turn. We see: | 5 radii | 2 radii ; 1 radius ; 4 radii | 5 × 0.4 = 2 turns: back after 5 flashes
Pos | f<sub>e</sub> = 50 Hz. The spot turns slowly backward, one turn in 2 s. f = ? | 49.5 Hz | 50.5 Hz ; 48 Hz ; 52 Hz | f<sub>e</sub> − f = 1 ÷ 2 = 0.5
Pom | f is between 10 and 100 Hz, f<sub>e</sub> = 20 Hz, we see 2 spots. The smallest f: | 10 Hz | 20 Hz ; 40 Hz ; 5 Hz | f = (k + ½) × 20: 10, 30, 50, 70, 90
""",[('yoF',8),('yoD',5),('yoM',5)])],
'physics-26-1':[(r"""
Pxa | Bright (big amplitude) when: | δ = kλ | δ = (k + ½)λ ; δ = λ ÷ 4 ; δ = 3 | The two waves arrive in phase
Pxa | Dark (amplitude 0) when: | δ = (k + ½)λ | δ = kλ ; δ = 0 ; δ = 2λ | The two waves arrive opposite
Pxa | δ is: | d₂ − d₁ | d₁ + d₂ ; d₁ × d₂ ; S₁S₂ | The difference of the two paths
Pxa | Two sources are coherent when they have: | the same f and a constant phase | the same place ; different f ; no phase | We need it for interference
""",[('yxA',10),('yxP',7)]),(r"""
Pxl | On [S₁S₂], between two bright fringes in a row: | λ ÷ 2 | λ ; λ ÷ 4 ; 2λ | δ changes by λ when M moves by λ ÷ 2
Pxl | On [S₁S₂], between a bright fringe and the next dark one: | λ ÷ 4 | λ ÷ 2 ; λ ; λ ÷ 8 | Half of λ ÷ 2
Pxa | The middle of [S₁S₂] (sources in phase) is: | bright | dark ; at rest ; between | δ = 0
""",[('yxL',8),('yxS',6),('yxA',4)]),(r"""
Pxl | The shape of the fringes on the water: | parts of hyperbolas | circles ; squares ; parallel waves | δ = d₂ − d₁ is constant
Pxs | At O: 4 m from one speaker, 3 m between the speakers (right angle). δ = ? | 1 m | 5 m ; 3 m ; 7 m | √(16 + 9) = 5 ; 5 − 4 = 1
Pxs | The Koenig tube goes out by 33 cm between two silences. λ = ? | 66 cm | 33 cm ; 16.5 cm ; 132 cm | The path grows 2 × 33
Pxs | We hear beats when the two f are: | almost equal | equal ; very different ; 0 | Strong, weak, strong, weak…
""",[('yxC',7),('yxB',5),('yxS',5)])],
'physics-26-2':[(r"""
Pza | A node is a point that: | does not move | moves the most ; is at the middle only ; goes along the string | Antinode: moves the most
Pza | A string fixed at the two ends. L = ? | nλ ÷ 2 | nλ ; nλ ÷ 4 ; λ ÷ n | Each loop is λ ÷ 2
Pza | How many loops?[[S ~sw:3 0]] | 3 | 4 ; 2 ; 6 | We count the "eyes"
Pzc | The first harmonic (fundamental) has: | 1 loop | 2 loops ; 0 loop ; 3 loops | n = 1
""",[('yzN',7),('yzK',4),('yzH',6)]),(r"""
Pzb | The tension is 4 times bigger. V is: | 2 times bigger | 4 times bigger ; the same ; 16 times bigger | V = √(F ÷ μ)
Pzb | A thick string (big μ) gives a sound: | deeper | sharper ; the same ; stronger | V is smaller, so f is smaller
Pza | Between a node and the next antinode: | λ ÷ 4 | λ ÷ 2 ; λ ; λ ÷ 8 | Half of a loop
""",[('yzV',7),('yzU',5),('yzF',6)]),(r"""
Pzc | A shorter string gives a sound: | sharper | deeper ; the same ; with no f | f₁ = V ÷ 2L
Pza | A standing wave comes from: | a wave and its reflection | one wave only ; two strings ; the air | They go in opposite ways
Pzb | L = 0.5 m, μ = 5 g/m, F = 968 N. V = ? | 440 m/s | 193600 m/s ; 14 m/s ; 220 m/s | 968 ÷ 0.005 = 193600 ; √193600 = 440
Pzc | A string: L = 0.34 m, f₁ = 440 Hz. V in the string: | 299 m/s | 150 m/s ; 340 m/s ; 598 m/s | λ = 2 × 0.34 = 0.68 ; 0.68 × 440 = 299.2
""",[('yzF',6),('yzH',5),('yzV',6)])],
'physics-27-1':[(r"""
Pba | Sound cannot go through: | the vacuum | water ; steel ; air | It needs matter
Pba | The unit of the intensity: | W/m² | W ; dB ; J | A power on an area
Pbf | We hear from: | 20 Hz to 20 000 Hz | 0 to 100 Hz ; 200 to 2000 Hz ; 20 000 to 40 000 Hz | Under: infrasound. Over: ultrasound
Pbf | A high frequency gives a sound: | sharp | deep ; strong ; slow | Strong or weak: it is the amplitude
""",[('ybI',9),('ybF',8)]),(r"""
Pbr | A small source, no loss. At 2 times the distance, I is: | 4 times smaller | 2 times smaller ; the same ; 8 times smaller | I = P ÷ 4πr²
Pbr | The smallest intensity we hear, I₀: | 10⁻¹² W/m² | 0 ; 1 W/m² ; 100 W/m² | The limit of pain is about 100 W/m²
""",[('ybR',8),('ybE',5),('ybI',6)]),(r"""
Pbr | A source of 25 W. I at 2.5 m = ? | 0.32 W/m² | 4 W/m² ; 1.27 W/m² ; 10 W/m² | 4π × 6.25 = 78.5 ; 25 ÷ 78.5 = 0.32
Pbr | I is 4 times smaller than at 2.5 m, at: | 5 m | 10 m ; 7.5 m ; 1.25 m | r × 2 gives I ÷ 4
Pbr | The power of a sound and its amplitude a: | P = ka² | P = ka ; P = k ÷ a ; P = k√a | Amplitude × 2: power × 4
Pba | 5 μW on 12 cm². I in W/m²: | 0.0042 W/m² | 0.42 W/m² ; 60 W/m² ; 2.4 W/m² | 5 × 10⁻⁶ ÷ (12 × 10⁻⁴) = 0.00417
""",[('ybA',9),('ybR',8)])],
'physics-27-2':[(r"""
Pda | L = ? | $10\log\f{I}{I_0}$ | $\log\f{I}{I_0}$ ; $10\log\f{I_0}{I}$ ; $\f{I}{I_0}$ | In decibels, dB
Pda | I = I₀. L = ? | 0 dB | 1 dB ; 10 dB ; 12 dB | log 1 = 0
Pdb | +10 dB means I is: | 10 times bigger | 10 more ; 2 times bigger ; 100 times bigger | 10 log 10 = 10
Pda | We measure the level with: | a sound level meter | a voltmeter ; a balance ; a stroboscope | It shows dB
""",[('ydL',7),('ydD',6),('ydI',6)]),(r"""
Pdb | Two equal sources together: | +3 dB | × 2 dB ; +2 dB ; +10 dB | 10 log 2 = 3
Pdb | 50 dB and 50 dB together give: | 53 dB | 100 dB ; 50 dB ; 60 dB | The intensities add, not the dB
""",[('ydN',8),('ydI',5),('ydL',6)]),(r"""
Pdb | One singer: 65 dB. For 75 dB we need: | 10 singers | 2 singers ; 100 singers ; 75 singers | +10 dB: I × 10
Pdc | The amplitude is 5 times bigger. ΔL = ? | 14 dB | 7 dB ; 5 dB ; 25 dB | I × 25 ; 10 log 25 = 14
Pdc | 160 dB at 5 m. We want 140 dB. The distance: | 50 m | 10 m ; 25 m ; 500 m | −20 dB: I ÷ 100, so r × 10
Pda | I = 2 × 10⁻⁴ W/m². L = ? (log 2 = 0.3) | 83 dB | 80 dB ; 82 dB ; 160 dB | I ÷ I₀ = 2 × 10⁸ ; 10 × (8 + 0.3) = 83
""",[('ydR',9),('ydA',8)])]}
WX['physics-25-1']=[WG('yuL',1),WG('yuT',2),WG('yuV',3),WG('yuD',4),WG('yuG',5),
g_('Match the letter and the unit.','λ ; T ; f ; V','m ; s ; Hz ; m/s','V = λ ÷ T = λf'),
c_('A wave goes from air into water. Tap ALL that is true.','f stays the same ; V changes ; λ changes','f changes ; the wave stops ; T changes','The source gives f'),
o_('Find V from two graphs.','On the graph with t, read T ; On the graph with x, read λ ; Change ms → s and mm → m ; V = λ ÷ T','Time graph, distance graph, units'),
P2('T = 4 ms and λ = 12 mm. Find f and V.',[('f =',250),('V =',3)],'1 ÷ 0.004 = 250 Hz ; 0.012 ÷ 0.004 = 3 m/s'),
s_('Two microphones are in phase at 34 cm and again at 68 cm, never between. f = 1000 Hz. Find λ and V.','In phase: kλ ; λ = 68 − 34 = 34 cm ; V = 0.34 × 1000 = 340 m/s'),
s_('A sonar: the echo comes back after 0.1 s. f = 25 kHz and λ = 6 cm in water. Find V and the depth.','V = 0.06 × 25000 = 1500 m/s ; 2D = 1500 × 0.1 = 150 m ; D = 75 m'),
s_('A radar wave: λ = 6 cm, c = 3 × 10⁸ m/s. Find f.','f = c ÷ λ = 3 × 10⁸ ÷ 0.06 ; f = 5 × 10⁹ Hz')]
WX['physics-25-2']=[WG('yoF',1),WG('yoM',2),WG('yoF',3),WG('yoM',4),
g_('Match the turns between two flashes and what we see.','1 turn ; ½ turn ; ⅓ turn ; a little more than 1 turn','1 spot at rest ; 2 spots at rest ; 3 spots at rest ; slowly forward','Where is the spot at each flash?'),
g_('A disk of 40 turns/s, one radius. Match the flashes and what we see.','20 ; 80 ; 120 ; 41','1 radius at rest ; 2 radii at rest ; 3 radii at rest ; 1 radius, slowly backward','40 ÷ f of the flashes'),
c_('A disk of 60 turns/s, one spot. Tap ALL the flashes for 1 spot at rest.','60 ; 30 ; 20 ; 15','120 ; 40 ; 61','60 ÷ k'),
o_('Find the speed of a disk with a stroboscope.','Start with a very big frequency ; Go down slowly ; Stop at the first time we see only 1 spot at rest ; f of the disk = this frequency','From the top: the first "1 spot"'),
P2('f = 40 turns/s and 41 flashes/s. Find the apparent frequency and the time of one apparent turn.',[('f =',1),('T =',1)],'41 − 40 = 1 Hz ; 1 ÷ 1 = 1 s'),
s_('A string vibrates at 100 Hz. Find the flashes that show one string at rest.','Between two flashes: a whole number of periods ; f of the flashes = 100 ÷ k: 100, 50, 33.3, 25…'),
s_('The same string with 200 flashes/s. What do we see?','Between two flashes: half a period ; We see 2 opposite strings, at rest'),
s_('In a film a car wheel seems to turn backward. Why?','The camera takes 24 pictures each second ; Between two pictures the wheel makes a little less than a whole step ; So we see it go slowly backward')]
WX['physics-26-1']=[WG('yxL',1),WG('yxC',2),WG('yxS',3),WG('yxB',4),WG('yxP',5),
g_('λ = 2 cm, sources in phase. Match δ and the point.','0 ; 1 cm ; 6 cm ; 2.5 cm','bright, the middle line ; dark ; bright, k = 3 ; between','δ ÷ 2'),
c_('Tap ALL that we need for a still picture of interference.','the same frequency ; a constant phase','the same place ; two different colors ; a strong wind','Coherent sources'),
o_('Is M bright or dark?','Find d₁ and d₂ ; δ = d₂ − d₁ ; Find δ ÷ λ ; Whole number: bright. A number and a half: dark','Distances, difference, division'),
P2('f = 25 Hz, V = 0.5 m/s, S₁S₂ = 5 cm. Find λ (cm) and the number of bright fringes on [S₁S₂].',[('λ =',2),('n =',5)],'50 ÷ 25 = 2 cm ; −5 < 2k < 5: k = −2, −1, 0, 1, 2'),
s_('Two speakers 3 m apart. The ear is at 4 m from one of them (right angle). V = 340 m/s. Which frequencies are strong?','The other distance: √(9 + 16) = 5 m ; δ = 1 m = kλ ; f = k × 340: 340, 680, 1020 Hz…'),
s_('In the last question, which frequencies are weak?','δ = (k + ½)λ ; f = (k + ½) × 340: 170, 510, 850 Hz…'),
s_('S₁S₂ = 1.4 cm, f = 200 Hz, V = 120 cm/s. How many points of [S₁S₂] do not move?','λ = 120 ÷ 200 = 0.6 cm ; −1.4 < (k + ½) × 0.6 < 1.4 ; −2.83 < k < 1.83: k = −2, −1, 0, 1 ; 4 points')]
WX['physics-26-2']=[WG('yzN',1),WG('yzV',2),WG('yzF',3),WG('yzH',4),WG('yzU',5),
g_('L = 1.2 m. Match the loops and λ.','1 ; 2 ; 3 ; 4','2.4 m ; 1.2 m ; 0.8 m ; 0.6 m','λ = 2L ÷ n'),
c_('Tap ALL the ways to make the sound of a string sharper.','pull it more ; make it shorter ; take a lighter string','pull it less ; make it longer ; take a heavier string','f₁ = V ÷ 2L and V = √(F ÷ μ)'),
o_('Find the mass that gives n loops (Melde).','λ = 2L ÷ n ; V = λf ; F = μV² ; m = F ÷ g','λ, speed, tension, mass'),
P2('A string: 10 m have 2 g. L = 1 m, 3 loops, f = 100 Hz. Find λ (3 decimals) and V (1 decimal).',[('λ =',.667),('V =',66.7)],'2 × 1 ÷ 3 = 0.667 ; 0.667 × 100 = 66.7'),
s_('In the last question, find the tension and the hanging mass (g = 9.8).','μ = 0.002 ÷ 10 = 0.0002 kg/m ; F = 0.0002 × 66.7² = 0.89 N ; m = 0.89 ÷ 9.8 = 0.091 kg = 91 g'),
s_('L = 0.5 m, V = 440 m/s. Find f for 1, 2 and 3 loops.','f = n × 440 ÷ (2 × 0.5) ; 440, 880 and 1320 Hz'),
s_('A string gives 440 Hz. What are f and λ of this sound in air (330 m/s)?','f is the same: 440 Hz ; λ = 330 ÷ 440 = 0.75 m')]
WX['physics-27-1']=[WG('ybI',1),WG('ybR',2),WG('ybE',3),WG('ybA',4),WG('ybI',5),
g_('Match the frequency and the name.','10 Hz ; 200 Hz ; 1000 Hz ; 8000 Hz ; 40 000 Hz','infrasound ; deep ; medium ; sharp ; ultrasound','20, 500, 3000, 20 000'),
c_('Tap ALL that is true for a sound.','it is a mechanical wave ; it needs matter ; it carries energy','it goes in the vacuum ; it is transverse in air ; it moves the air from one place to another','The air vibrates, it does not travel'),
o_('Find I at a distance r from a small source.','The power P goes on a sphere ; The area is 4πr² ; I = P ÷ 4πr²','Sphere, area, division'),
P2('I = 3.6 mW/m² at 2 m. Find I at 4 m and at 6 m (mW/m²).',[('4 m:',.9),('6 m:',.4)],'3.6 ÷ 4 = 0.9 ; 3.6 ÷ 9 = 0.4'),
s_('An ear (12 cm²) receives 5 μW all the time. Find the energy in one hour and I. Is it dangerous?','E = 5 × 10⁻⁶ × 3600 = 0.018 J ; I = 5 × 10⁻⁶ ÷ (12 × 10⁻⁴) = 0.0042 W/m² ; It is under 100 W/m²: no pain'),
s_('Why is a sound weaker far from the source?','The same power goes on a bigger sphere ; I = P ÷ 4πr² ; r × 2 gives I ÷ 4'),
s_('Name what a microphone and a speaker do.','A microphone: sound → electric signal (it receives) ; A speaker: electric signal → sound (it emits) ; f stays the same')]
WX['physics-27-2']=[WG('ydL',1),WG('ydN',2),WG('ydR',3),WG('ydD',4),WG('ydA',5),
g_('Match I and L.','10⁻¹² W/m² ; 10⁻⁶ W/m² ; 1 W/m² ; 100 W/m²','0 dB ; 60 dB ; 120 dB ; 140 dB','L = 120 + 10 × (the power of 10)'),
c_('Tap ALL that is true.','2 equal sources: +3 dB ; 10 equal sources: +10 dB ; r × 10: −20 dB','2 equal sources: the dB × 2 ; 0 dB means no sound at all ; I = 0 gives 0 dB','0 dB is I₀, not 0'),
o_('Add two sounds in dB.','Find I₁ from L₁ ; Find I₂ from L₂ ; I = I₁ + I₂ ; L = 10 log(I ÷ I₀)','Never add the dB'),
P2('A sound is 60 dB. Find L for 100 equal sources, and for 2 equal sources.',[('100:',80),('2:',63)],'60 + 20 = 80 ; 60 + 3 = 63'),
s_('5 μW arrive on 12 cm². Find L.','I = 0.00417 W/m² ; I ÷ I₀ = 4.17 × 10⁹ ; L = 10 × 9.62 = 96 dB'),
s_('A firecracker: 160 dB at 5 m. Find I there and its power.','I = 10¹⁶ × 10⁻¹² = 10⁴ W/m² ; P = 10⁴ × 4π × 25 = 3.14 × 10⁶ W'),
s_('Show that ΔL = 10 log(I₂ ÷ I₁).','L₂ − L₁ = 10 log(I₂ ÷ I₀) − 10 log(I₁ ÷ I₀) ; log a − log b = log(a ÷ b) ; I₀ goes away')]
MD['physics-25-1']=['# A wave carries energy, not matter','A cork on the water only goes up and down.','@ kwa','# Three numbers','| T || the time of one vibration, in s','| f || vibrations in one second, in Hz','| λ || the length of one wave, in m','= f=\\f{1}{T}\\qquad λ=V×T=\\f{V}{f}','! Look at the axis. With t you read **T**. With x you read **λ**.','[[S ~si:4,8,ms 0]]','Here the axis is t: T = 4 ms.','# Example','T = 4 ms and λ = 12 cm.','- f || f=\\f{1}{0.004}=250\\ \\text{Hz}','- V || V=\\f{0.12}{0.004}=30\\ \\text{m/s}','# Another medium','V and λ change. **f does not change.**','# In phase or opposite','| distance = kλ || in phase','| distance = (k + ½)λ || opposite','# Echo','The wave goes and comes back.','= d=\\f{V×t}{2}']
MD['physics-25-2']=['# Flashes on a disk','A stroboscope gives $f_e$ flashes each second. We see the disk only at the flash.','The question is: **how many turns between two flashes?**','= \\f{f}{f_e}','| 1, 2, 3… turns || 1 spot at rest','| ½ turn || 2 spots at rest','| ⅓ turn || 3 spots at rest','| a little more than 1 || slowly forward','| a little less than 1 || slowly backward','# Example: f = 40 turns/s','@ kst','| 20 flashes || 40 ÷ 20 = 2 turns: 1 spot','| 80 flashes || ½ turn: 2 spots','| 41 flashes || slowly backward','| 39 flashes || slowly forward','# The apparent speed','= f_a=|f−f_e|','- 41 flashes || f_a=1\\ \\text{Hz}:\\ \\text{one turn in 1 s}','# Find f','The biggest $f_e$ that shows only 1 spot at rest is f.','! With a white **diameter**, half a turn already looks the same.']
MD['physics-26-1']=['# Two waves meet','Two sources in phase, with the same f. The paths are different:','= δ=d_2−d_1','| δ = kλ || in phase: **bright**, amplitude 2a','| δ = (k + ½)λ || opposite: **dark**, amplitude 0','@ kin','# The fringes on the water','They are parts of hyperbolas. The middle line is bright (δ = 0).','On [S₁S₂]:','| bright → bright || λ ÷ 2','| bright → dark || λ ÷ 4','! 5 fringes have **4** spaces.','# How many bright fringes?','S₁S₂ = 5 cm, λ = 2 cm.','- The condition || −5<2k<5','- So || k=−2,−1,0,1,2:\\ 5\\ \\text{fringes}','# With sound','Bright = strong sound. Dark = weak sound.','# Beats','Two sounds with almost the same f: strong, weak, strong…','= f_b=|f_1−f_2|']
MD['physics-26-2']=['# A wave and its reflection','The string is fixed at the two ends. The wave comes back and meets itself. We see loops that stay in place.','@ ksw','| node || does not move','| antinode || moves the most','= L=n\\f{λ}{2}','# The speed on the string','= V=\\r{\\f{F}{μ}}\\qquad μ=\\f{m}{L}','F is the tension in N, μ is in kg/m.','# The frequencies','= f_n=n\\f{V}{2L}=n\\,f_1','| n = 1 || the fundamental','| n = 2, 3… || the harmonics','# Example','L = 0.5 m, F = 80 N, μ = 5 g/m = 0.005 kg/m.','- V || V=\\r{\\f{80}{0.005}}=126.5\\ \\text{m/s}','- f₁ || f_1=\\f{126.5}{1}=126.5\\ \\text{Hz}','! μ in g/m must become kg/m.','In the air the sound has the same f, but another λ.']
MD['physics-27-1']=['# What is sound?','Something vibrates. The air vibrates too, up to the ear. Sound needs matter: it does not go in the vacuum.','# Deep or sharp: the frequency','| under 20 Hz || infrasound','| 20 to 500 Hz || deep','| 500 to 3000 Hz || medium','| 3000 to 20 000 Hz || sharp','| over 20 000 Hz || ultrasound','# Strong or weak: the intensity','= I=\\f{P}{S}\\quad(\\text{W/m}^2)','| the smallest we hear || $I_0=10^{−12}$ W/m²','| pain || about 100 W/m²','# Far from the source','The power goes on a sphere of area 4πr².','= I=\\f{P}{4πr^2}','@ ksi','- r × 2 || I÷4','- r × 3 || I÷9','# Amplitude','P and I are like a².','! Amplitude × 2 gives I × **4**.','# Example','25 W, at 2.5 m.','- The area || 4π×2.5^2=78.5\\ \\text{m}^2','- I || \\f{25}{78.5}=0.32\\ \\text{W/m}^2']
MD['physics-27-2']=['# Why decibels?','I goes from 0.000000000001 to 100. So we use log.','= L=10\\log\\f{I}{I_0}','= I_0=10^{−12}\\ \\text{W/m}^2','# With powers of 10','I = 10⁻⁵ W/m².','- Divide || \\f{I}{I_0}=10^{−5+12}=10^7','- log gives the power || L=10×7=70\\ \\text{dB}','# From dB to I','L = 40 dB.','- So || \\f{I}{I_0}=10^4','- And || I=10^4×10^{−12}=10^{−8}\\ \\text{W/m}^2','# Small rules','| I × 10 || +10 dB','| I × 100 || +20 dB','| I × 2 || +3 dB','| distance × 10 || −20 dB','@ kdb','! 60 dB and 60 dB is **63** dB, not 120. Add the intensities, not the dB.','# The rules of log','= \\log(ab)=\\log a+\\log b','= \\log\\f{a}{b}=\\log a−\\log b']
