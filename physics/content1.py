# Physics, unit 20: Motion (6 lessons)
PUN=[{'k':20,'n':'Motion','l':['Position, velocity, acceleration','Motion on a line','The graph of v','Motion on a circle','Tangential and normal acceleration','The air table']}]
ri=rn.randint
FN=lambda x:m_(f'{round(x,3):g}')
SG=lambda a,t='':(' + ' if a>=0 else ' − ')+FN(abs(a))+t                 # signed term
def QN(q,v,u,al,st,typ=True):                                              # numeric question: answer, wrong ones, steps
    v=round(v,3);f=lambda x:(FN(x)+' '+u).strip();c=f(v);return (q,c,D3(c,[f(x) for x in al]+[f(v*2),f(v+1),f(v/2)]),st)+((['n',v,FN(v),'('+u+')' if u else ''],) if typ else ())
def PO(a,b,c=0,x='t'):                                                    # a t² + b t + c
    o=''
    for k,e in((a,x+'²'),(b,x),(c,'')):
        if k:o+=('' if not o and k>0 else '−' if not o else ' + ' if k>0 else ' − ')+('' if abs(k)==1 and e else FN(abs(k)))+e
    return o or '0'
TRI=[(3,4,5),(6,8,10),(9,12,15),(5,12,13),(8,15,17),(12,16,20),(15,20,25),(7,24,25),(10,24,26),(18,24,30)]
# --- 1
@gen
def zkV():
    a,b,c=ri(1,6),pk([-5,-4,-3,-2,2,3,4,5,6,7]),ri(1,9);y=PO(0,2*a,b);return f'x = {PO(a,b,c)} (m). The velocity v<sub>x</sub> = ?',y,D3(y,[PO(0,a,b),PO(0,2*a,b+c),FN(2*a),PO(0,2*a,-b)]),['v is the derivative of x',f'v<sub>x</sub> = {y}']
@gen
def zkA():
    a,b,c=ri(1,9),ri(-6,8),ri(0,9);return QN(f'x = {PO(a,b,c)} (m). The acceleration a<sub>x</sub> = ?',2*a,'m/s²',[a,b if b else 0,2*a+b if b else 4*a],[f'v = {PO(0,2*a,b)}',f'a = v′ = {2*a}'])
@gen
def zkN():
    a,b,t=ri(1,4),pk([-4,-3,-2,2,3,4,5]),ri(1,4);v=2*a*t+b;assert v;return QN(f'x = {PO(a,b)} (m). v at t = {t} s:',v,'m/s',[a*t*t+b*t,a*t+b,2*a*t],[f'v = x′ = {PO(0,2*a,b)}',f'v = {2*a} × {t}{SG(b)} = {FN(v)}'])
@gen
def zkP():
    a,b,c,t=ri(1,4),ri(-4,5),ri(0,6),ri(1,4);x=a*t*t+b*t+c;return QN(f'x = {PO(a,b,c)} (m). Where is the body at t = {t} s?',x,'m',[2*a*t+b,a*t+b+c,-x],['Put t in x',f'x = {FN(x)}'])
@gen
def zkS():
    p,q,r=pk(TRI);p,q=pk([(p,q),(q,p)]);s=pk([1,-1]);return QN(rf'$\vec v={p}\vec i{"+" if s>0 else "−"}{q}\vec j$ (m/s). The speed v = ?',r,'m/s',[p+q,abs(p-q),r*r],['$v=\\r{v_x^2+v_y^2}$',f'√({p}² + {q}²) = √{r*r} = {r}'])
@gen
def zkT():
    k=ri(1,3);a=pk([-3,-2,-1,1,2,3]);b=ri(-3,5);y=PO(a,0,b,'x');f=lambda u,v:PO(u,0,v,'x');return f'x = {PO(0,k)} and y = {PO(a*k*k,0,b)}. The trajectory:','y = '+y,D3('y = '+y,['y = '+f(-a,b),'y = '+PO(0,a,b,'x'),'y = '+f(a*k*k*(k+1),b),'y = '+f(a+4,b)]),[f't = x' if k==1 else f't = x/{k}','Put it in y: a parabola']
@gen
def zkM():
    t1=ri(0,4);d=ri(2,5);v=pk([-6,-4,-3,-2,2,3,4,5,6]);x1=ri(-5,9);return QN(f'x = {FN(x1)} m at t = {t1} s, and x = {FN(x1+v*d)} m at t = {t1+d} s. The average velocity:',v,'m/s',[-v,v*d,(x1+v*d)/(t1+d)],['$v=\\f{x_2−x_1}{t_2−t_1}$',f'{FN(v*d)} ÷ {d} = {FN(v)}'])
@gen
def zkU():
    k=ri(1,12);kh=18*k;ms=5*k
    if rn.random()<.6:return QN(f'{kh} km/h = ?',ms,'m/s',[kh*3.6,kh/36,kh/6],['÷ 3.6',f'{kh} ÷ 3.6 = {ms}'])
    return QN(f'{ms} m/s = ?',kh,'km/h',[ms/3.6,ms*36,ms*6],['× 3.6',f'{ms} × 3.6 = {kh}'])
# --- 2
@gen
def zrE():
    a,b,c=ri(1,5)*pk([1,1,-1]),pk([-6,-4,-3,-2,2,3,5,6]),pk([-5,-3,-2,2,4,7,8]);w=pk([0,1,2]);v=[2*a,b,c][w];return QN(f'x = {PO(a,b,c)} (m). {["The acceleration a","The velocity at the start v₀","The position at the start x₀"][w]} = ?',v,['m/s²','m/s','m'][w],[a if w==0 else 2*a,b if w!=1 else c,c if w!=2 else b,-v],['$x=\\f{1}{2}at^2+v_0t+x_0$',[f'½a = {FN(a)}, so a = {FN(2*a)}',f'The number with t: {FN(b)}',f'The number alone: {FN(c)}'][w]])
@gen
def zrV():
    a,v0,t=pk([-3,-2,-1,1,2,3,4]),ri(0,12),ri(2,6);v=a*t+v0;return QN(f'v₀ = {v0} m/s, a = {FN(a)} m/s². v after {t} s:',v,'m/s',[v0-a*t,a*t,v0+a],['v = at + v₀',f'{FN(a)} × {t} + {v0} = {FN(v)}'])
@gen
def zrX():
    a,v0,t=2*ri(1,3),ri(0,8),ri(2,5);d=a*t*t/2+v0*t;return QN(f'v₀ = {v0} m/s, a = {a} m/s². The distance after {t} s:' ,d,'m',[a*t*t+v0*t,a*t+v0,v0*t if v0 else a*t],['d = ½at² + v₀t',f'½ × {a} × {t*t} + {v0} × {t} = {FN(d)}'])
@gen
def zrF():
    v0,v=ri(0,14),ri(2,20);a=pk([1,2,3,4,5]);d=(v*v-v0*v0)/(2*a);assert v>v0 and d==int(d) and 2<=d<=90;d=int(d)
    if rn.random()<.5:return QN(f'v₀ = {v0} m/s, a = {a} m/s². v after {d} m:',v,'m/s',[v*v,v0+a*d,v-v0 if v0 else a*d],['No time given: v² − v₀² = 2ad',f'v² = {v0*v0} + 2 × {a} × {d} = {v*v}',f'v = {v}'])
    return QN(f'The speed goes from {v0} to {v} m/s in {d} m. a = ?',a,'m/s²',[(v-v0)/d,2*a,(v*v-v0*v0)/d],['v² − v₀² = 2ad',f'{v*v} − {v0*v0} = 2 × a × {d}',f'a = {a}'])
@gen
def zrS():
    a=ri(1,6);t=ri(2,6);v=a*t;d=v*t/2
    if rn.random()<.5:return QN(f'v₀ = {v} m/s, a = −{a} m/s². The body stops after:',t,'s',[v*a,d,t/2],['v = 0',f'−{a}t + {v} = 0: t = {t}'])
    return QN(f'v₀ = {v} m/s, a = −{a} m/s². The distance before it stops:',d,'m',[v*t,t,v*v/a/4],['0 − v₀² = 2ad',f'−{v*v} = −{2*a}d: d = {FN(d)}'])
NT={1:'accelerated',-1:'decelerated',0:'uniform'}
@gen
def zrN():
    v=pk([-1,1])*ri(1,12);a=pk([-1,1])*ri(0,5);k=(v*a>0)-(v*a<0);return f'v = {FN(v)} m/s and a = {FN(a)} m/s². The motion is:',NT[k],[NT[z] for z in(1,-1,0) if z!=k]+['at rest'],['a = 0: v does not change'] if k==0 else ['Look at the sign of v × a',f'v × a {">" if k>0 else "<"} 0: {NT[k]}']
@gen
def zrQ():
    a,b=pk([-4,-3,-2,-1,1,2,3,4]),pk([-1,1])*ri(4,20);t=ri(1,4);v=a*t+b;assert v;k=1 if v*a>0 else -1;return f'v = {PO(0,a,b)} (m/s). At t = {t} s the motion is:',NT[k],[NT[-k],'uniform','at rest'],[f'v = {FN(v)} and a = {FN(a)}',('Same sign' if k>0 else 'Opposite signs')+f': {NT[k]}']
@gen
def zrM():
    a,b,t=ri(4,20),ri(2,15),ri(2,9);d=(a+b)*t;assert a!=b
    if rn.random()<.5:return QN(f'Two cars go toward each other: {a} m/s and {b} m/s. The distance is {d} m. They meet after:',t,'s',[d/a,d/b,d/abs(a-b)],[f'A: x = {a}t. B: x = {d} − {b}t',f'{a+b}t = {d}: t = {t}'])
    a,b=max(a,b),min(a,b);d=(a-b)*t;return QN(f'A goes at {a} m/s behind B ({b} m/s, the same way). B is {d} m in front. A catches B after:',t,'s',[d/a,d/(a+b),d/b],[f'A: x = {a}t. B: x = {d} + {b}t',f'{a-b}t = {d}: t = {t}'])
@gen
def zrT():
    a,t=ri(1,6),ri(2,8);s=pk([1,-1]);v=PO(0,-a*s,a*t*s);return QN(f'v = {v} (m/s). The body turns back at:',t,'s',[a*t,a,t/a],['It turns back when v = 0 and v changes its sign',f'{v} = 0: t = {t}'])
# --- 3
def tz():                                                                  # trapezoid: up, flat, down
    a,t1=ri(1,4),ri(1,4);v=a*t1;assert 2<=v<=9;b=pk([z for z in range(1,5) if v%z==0]);t3=v//b;h=ri(1,5);assert t3<=5 and t1+h+t3<=12;return a,t1,v,h,b,t3,f'[[S ~vt:0,0;{t1},{v};{t1+h},{v};{t1+h+t3},0 0]]'
@gen
def zgA():
    a,t1,v,h,b,t3,F=tz();return QN(f'The acceleration in the first part:{F}',a,'m/s²',[v,-a,v*t1/2,1/a if a>1 else 0],['a = the slope of the line',f'{v} ÷ {t1} = {a}'])
@gen
def zgB():
    a,t1,v,h,b,t3,F=tz();return QN(f'The acceleration in the last part:{F}',-b,'m/s²',[b,-v,0,-v/(t1+h+t3)],['a = the slope. The line goes down: −',f'−{v} ÷ {t3} = −{b}'])
@gen
def zgP():
    a,t1,v,h,b,t3,F=tz();k=pk([1,0,-1]);t={1:f'0 to {t1}',0:f'{t1} to {t1+h}',-1:f'{t1+h} to {t1+h+t3}'}[k];return f'From {t} s, the motion is:{F}',NT[k],[NT[z] for z in(1,-1,0) if z!=k]+['at rest'],[{1:'v goes up: faster',0:'v is constant (and not 0)',-1:'v goes down to 0: slower'}[k]]
@gen
def zgD():
    a,t1,v,h,b,t3,F=tz();d=v*t1/2+v*h+v*t3/2;return QN(f'The total distance:{F}',d,'m',[v*(t1+h+t3),v*h,v*t1+v*h+v*t3/2,d-v],['Distance = the area under the graph',f'½ × {t1} × {v} + {h} × {v} + ½ × {t3} × {v}',f'= {FN(d)}'])
@gen
def zgT():
    a,t1,v,h,b,t3,F=tz();k=pk([0,1,2]);d=[v*t1/2,v*h,v*t3/2][k];p=['first','middle','last'][k];return QN(f'The distance in the {p} part:{F}',d,'m',[d*2 if k!=1 else d/2,v,v*(t1+h+t3)],['The area under this part',f'{"" if k==1 else "½ × "}{[t1,h,t3][k]} × {v} = {FN(d)}'])
@gen
def zgL():
    a,b=pk([-2,-1,1,2,3]),ri(-4,8);t=pk([4,5,6]);e=a*t+b;assert -8<=e<=12 and b and a!=b;y='v = '+PO(0,a,b);return f'The equation of this line:[[S ~vt:0,{b};{t},{e} 0]]',y,D3(y,['v = '+PO(0,b,a),'v = '+PO(0,-a,b),'v = '+PO(0,a,-b),'v = '+PO(0,a+1,b)]),[f'At t = 0: v₀ = {FN(b)}',f'Slope: ({FN(e)}{SG(-b)}) ÷ {t} = {FN(a)}']
@gen
def zgR():
    a,t1,v,h,b,t3,F=tz();k=pk([0,1,2]);return QN(f'{["How long is the uniform part?","How long is the braking (the last part)?","When does the body stop?"][k]}{F}',[h,t3,t1+h+t3][k],'s',[t1+h,v,t1,h,t3],['Read the t axis',[f'{t1+h} − {t1} = {h}',f'{t1+h+t3} − {t1+h} = {t3}',f'v = 0 again at t = {t1+h+t3} s'][k]])
# --- 4
@gen
def zcW():
    R,w=pk([.1,.2,.3,.4,.5,.6,.8,2,3,4,5]),pk([2,3,4,5,6,8,10,12,20]);v=R*w
    if rn.random()<.5:return QN(f'R = {FN(R)} m, ω = {w} rad/s. v = ?',v,'m/s',[w/R,R*w*w,w+R],['v = Rω',f'{FN(R)} × {w} = {FN(v)}'])
    return QN(f'R = {FN(R)} m, v = {FN(v)} m/s. ω = ?',w,'rad/s',[v*R,v*v/R,v],['ω = v ÷ R',f'{FN(v)} ÷ {FN(R)} = {w}'])
@gen
def zcA():
    R,v=pk([.5,1,2,4,5,8,10,20]),ri(2,20);a=v*v/R;assert a==round(a,1) and v!=R;return QN(f'A circle of radius {FN(R)} m, constant speed {v} m/s. a<sub>n</sub> = ?',a,'m/s²',[v/R,v*v*R,v*R],['a<sub>n</sub> = v² ÷ R',f'{v*v} ÷ {FN(R)} = {FN(a)}'])
@gen
def zcB():
    R,w=pk([.1,.2,.3,.4,.5,1,2,3]),pk([2,3,4,5,6,10]);return QN(f'R = {FN(R)} m, ω = {w} rad/s. a<sub>n</sub> = ?',R*w*w,'m/s²',[R*w,w*w/R,R*R*w],['a<sub>n</sub> = Rω²',f'{FN(R)} × {w*w} = {FN(R*w*w)}'])
@gen
def zcF():
    k=ri(1,20);N_=pk([30,60])*k;f=N_/60;return QN(f'A wheel makes {N_} turns in one minute. f = ?',f,'Hz',[N_*60,N_/6,1/f,N_],['f = turns in one second',f'{N_} ÷ 60 = {FN(f)}'])
@gen
def zcP():
    f=pk([.1,.2,.25,.4,.5,2,2.5,4,5,8,10,20,25,40,50]);
    if rn.random()<.5:return QN(f'f = {FN(f)} Hz. T = ?',1/f,'s',[f*2,f*6.28,f*60],['T = 1 ÷ f',f'1 ÷ {FN(f)} = {FN(1/f)}'])
    return QN(f'T = {FN(1/f)} s. f = ?',f,'Hz',[f*2,6.28*f,60*f],['f = 1 ÷ T',f'1 ÷ {FN(1/f)} = {FN(f)}'])
pi_=lambda x:(('' if x==1 else FN(x))+'π') if x else '0'
@gen
def zcO():
    if rn.random()<.5:
        f=pk([.5,1,1.5,2,3,4,5,6,8,10,20,25]);c=pi_(2*f)+' rad/s';return f'f = {FN(f)} Hz. ω = ?',c,D3(c,[pi_(f)+' rad/s',pi_(f*f+1)+' rad/s',FN(2*f)+' rad/s',FN(f)+' rad/s']),['ω = 2πf',f'2π × {FN(f)} = {pi_(2*f)}']
    T=pk([.1,.2,.25,.4,.5,1,2,4,5,10]);c=pi_(2/T)+' rad/s';return f'T = {FN(T)} s. ω = ?',c,D3(c,[pi_(2*T)+' rad/s',pi_(1/T)+' rad/s',FN(2/T)+' rad/s',pi_(4/T)+' rad/s']),['ω = 2π ÷ T',f'2π ÷ {FN(T)} = {pi_(2/T)}']
@gen
def zcR():
    d=pk([30,45,60,90,120,135,150,180,270,360]);t={30:'π/6',45:'π/4',60:'π/3',90:'π/2',120:'2π/3',135:'3π/4',150:'5π/6',180:'π',270:'3π/2',360:'2π'}
    if rn.random()<.5:return f'{d}° = ?',t[d]+' rad',[z+' rad' for z in rn.sample([t[z] for z in t if z!=d],3)],['180° = π rad',f'{d} × π ÷ 180 = {t[d]}']
    return f'{t[d]} rad = ?',f'{d}°',[f'{z}°' for z in rn.sample([z for z in t if z!=d],3)],['π rad = 180°',f'{d}°']
@gen
def zcS():
    R,q=pk([.2,.4,.5,1.5,2,3,4,5]),pk([2,3,4,5,6,10]);return QN(f'R = {FN(R)} m. The body turns by θ = {q} rad. The distance s on the circle:',R*q,'m',[q/R,R+q,R*R*q],['s = Rθ',f'{FN(R)} × {q} = {FN(R*q)}'])
@gen
def zcN():
    k=ri(1,60);return QN(f'θ goes from 0 to {k if k>1 else ""}π rad. The number of turns:',k/2,'',[k,k*2,k*180],['One turn = 2π rad',f'{k}π ÷ 2π = {FN(k/2)}'])
@gen
def zcE():
    a,b,t=ri(1,5),ri(0,6),ri(1,5);w=2*a*t+b;return QN(f'θ = {PO(a,b)} (rad). ω at t = {t} s:',w,'rad/s',[a*t*t+b*t,2*a,a*t+b],['ω = θ′ (the derivative)',f'ω = {PO(0,2*a,b)}',f'At {t} s: {w}'])
# --- 5
@gen
def ztT():
    a,b=ri(1,6),ri(0,8);return QN(f'On a curve, v = {PO(0,a,b)} (m/s). a<sub>t</sub> = ?',a,'m/s²',[b if b else 0,a+b if b else a*a+1,a/2],['a<sub>t</sub> = v′ (the derivative of the speed)',f'a<sub>t</sub> = {a}'])
@gen
def ztS():
    a,b=pk([.5,1,1.5,2,3,4]),ri(1,6);return QN(f'On a curve, s = {PO(a,b)} (m). a<sub>t</sub> = ?',2*a,'m/s²',[a,b,2*a+b],[f'v = s′ = {PO(0,2*a,b)}',f'a<sub>t</sub> = v′ = {FN(2*a)}'])
@gen
def ztN():
    a,b,t=pk([.5,1,1.5,2]),ri(0,4),ri(1,3);v=2*a*t+b;R=pk([.5,1,2,4,5,8,10]);x=v*v/R;assert x==round(x,2) and v!=R;return QN(f'On a circle of radius {FN(R)} m, s = {PO(a,b)} (m). a<sub>n</sub> at t = {t} s:',x,'m/s²',[v/R,2*a,v*v*R],[f'v = {PO(0,2*a,b)} = {FN(v)} m/s',f'a<sub>n</sub> = v² ÷ R = {FN(v*v)} ÷ {FN(R)} = {FN(x)}'])
@gen
def ztA():
    p,q,r=pk(TRI);p,q=pk([(p,q),(q,p)]);k=pk([1,1,.5,.1]);p,q,r=[round(z*k,2) for z in(p,q,r)];return QN(f'a<sub>t</sub> = {FN(p)} m/s² and a<sub>n</sub> = {FN(q)} m/s². a = ?',r,'m/s²',[p+q,abs(p-q),r*r],['a<sub>t</sub> ⊥ a<sub>n</sub>: Pythagoras',f'√({FN(p)}² + {FN(q)}²) = {FN(r)}'])
@gen
def ztB():
    p,q,r=pk(TRI);w=pk([0,1]);p,q=pk([(p,q),(q,p)]);return QN(f'a = {r} m/s² and a<sub>{"tn"[w]}</sub> = {p} m/s². a<sub>{"nt"[w]}</sub> = ?',q,'m/s²',[r-p,r+p,q*q],['a² = a<sub>t</sub>² + a<sub>n</sub>²',f'√({r}² − {p}²) = {q}'])
@gen
def ztR():
    v,a=ri(2,20),pk([.5,1,2,4,5,8,10]);R=v*v/a;assert R==round(R,1);return QN(f'v = {v} m/s and a<sub>n</sub> = {FN(a)} m/s². The radius of curvature R:',R,'m',[v/a,v*a,v*v*a],['a<sub>n</sub> = v² ÷ R, so R = v² ÷ a<sub>n</sub>',f'{v*v} ÷ {FN(a)} = {FN(R)}'])
@gen
def ztF():
    k=pk([1,-1,0]);d=-90 if k==0 else -5*ri(5,15) if k==1 else -5*ri(21,31);return f'M goes to the right. The motion is:[[S ~cu:{d} 0]]',{1:'accelerated',-1:'decelerated',0:'uniform'}[k],[NT[z] for z in(1,-1,0) if z!=k]+['at rest'],[{1:'The part of a on the tangent is with v: faster',-1:'The part of a on the tangent is against v: slower',0:'a ⊥ v: a<sub>t</sub> = 0'}[k]]
@gen
def ztP():
    R,w=pk([.1,.2,.25,.4,.5,.8]),pk([2,4,5,10,20,50]);return QN(f'A pulley of radius {FN(R)} m has the angular acceleration θ″ = {w} rad/s². a<sub>t</sub> on its edge:',R*w,'m/s²',[w/R,R*w*w,w],['a<sub>t</sub> = Rθ″',f'{FN(R)} × {w} = {FN(R*w)}'])
# --- 6
@gen
def zpR():
    d,s=pk([1.2,1.5,2,2.4,2.5,3,3.2,4,4.5,5]),pk([2,5,10]);return QN(f'The scale is 1/{s}. On the paper we measure {FN(d)} cm. The real distance:',d*s,'cm',[d/s,d+s,d],['Real = paper × '+str(s),f'{FN(d)} × {s} = {FN(d*s)}'])
@gen
def zpV():
    t,s,d=pk([50,100]),pk([1,2,5,10]),pk([1.6,2,2.4,2.5,3,3.6,4,4.8,5,6]);v=d*s/100/(2*t/1000);assert v==round(v,3)
    return QN(f'τ = {t} ms, scale 1/{s}. On the paper M₁M₃ = {FN(d)} cm. The speed at M₂:',v,'m/s',[2*v,v/s if s>1 else v/2,v*100],[f'Real: {FN(d*s)} cm = {FN(d*s/100)} m',f'V₂ = M₁M₃ ÷ 2τ = {FN(d*s/100)} ÷ {FN(2*t/1000)} = {FN(v)}'])
@gen
def zpA():
    t=pk([50,100]);a=pk([.5,1,1.5,2,2.5,3,4]);v=pk([.2,.3,.4,.5,.6,.8]);w=round(v+a*2*t/1000,3);return QN(f'τ = {t} ms. V₂ = {FN(v)} m/s and V₄ = {FN(w)} m/s, on a line. The acceleration at M₃:',a,'m/s²',[2*a,(w-v)*10 if t==50 else (w-v),(w+v)/2],['$a_3=\\f{V_4−V_2}{2τ}$',f'{FN(w-v)} ÷ {FN(2*t/1000)} = {FN(a)}'])
@gen
def zpF():
    k=pk([1,-1,0]);n_=ri(4,6);a=ri(1,3);b=ri(1,4);D=[b+a*i for i in range(n_)] if k else [pk([1,2])]*n_
    if k<0:D=D[::-1]
    P=[0]
    for z in D:P.append(P[-1]+z)
    return f'The puck goes to the right. The motion is:[[S ~dt:{",".join(map(str,P))} 0]]',NT[k],[NT[z] for z in(1,-1,0) if z!=k]+['circular'],['The time between two dots is always τ',{1:'The distances get bigger: faster',-1:'The distances get smaller: slower',0:'Equal distances: the same speed'}[k]]
@gen
def zpT():
    t=pk([20,40,50,60,80,100]);k=ri(3,10);return QN(f'τ = {t} ms. The time from M₁ to M{"₀₁₂₃₄₅₆₇₈₉"[k] if k<10 else "₁₀"}:',(k-1)*t,'ms',[k*t,(k-2)*t,(k+1)*t],[f'From M₁ to M{"₀₁₂₃₄₅₆₇₈₉"[k] if k<10 else "₁₀"} there are {k-1} intervals',f'{k-1} × {t} = {(k-1)*t}'])
@gen
def zpD():
    a=ri(1,3);b=ri(1,4);x=[0]
    for i in range(4):x.append(x[-1]+b+a*i)
    t=pk([50,100]);i=pk([1,2,3]);d=x[i+1]-x[i-1];v=d/100/(2*t/1000);S='₀₁₂₃₄';return QN(f'Real positions (cm): {", ".join(f"M{S[j]}: {x[j]}" for j in range(5))}. τ = {t} ms. The speed at M{S[i]}:',v,'m/s',[2*v,v/2,x[i]/100/(i*t/1000)],[f'The two neighbours: M{S[i-1]}M{S[i+1]} = {d} cm = {FN(d/100)} m',f'{FN(d/100)} ÷ {FN(2*t/1000)} = {FN(v)}'])
RN.update({'Pkp':'Position','Pkv':'Velocity','Pka':'Acceleration','Pkt':'Trajectory','@zkV':'Velocity','@zkA':'Acceleration','@zkP':'Position','@zkU':'Velocity','@zkM':'Velocity',
'Prn':'Faster or slower?','Pre':'The equations','@zrE':'The equations','@zrV':'The equations','@zrX':'The equations','@zrN':'Faster or slower?',
'Pgs':'Slope = a','Pga':'Area = distance','Pgr':'Read the graph','@zgA':'Slope = a','@zgB':'Slope = a','@zgP':'Read the graph','@zgR':'Read the graph',
'Pcw':'Angle and ω','Pcf':'T and f','Pcn':'Normal acceleration','@zcW':'Angle and ω','@zcF':'T and f','@zcP':'T and f','@zcR':'Angle and ω','@zcA':'Normal acceleration',
'Ptt':'Tangential','Ptn':'Normal','Ptf':'The arrow of a','@ztT':'Tangential','@ztR':'Normal','@ztA':'Size of a','@ztF':'The arrow of a','Pts':'Size of a',
'Ppt':'τ and the scale','Ppv':'Speed','Ppf':'Look at the dots','@zpR':'τ and the scale','@zpT':'τ and the scale','@zpF':'Look at the dots','@zpV':'Speed'})
TG.update({'Pkv':'zkV','Pka':'zkA','Pkt':'zkT','Pkp':'zkP','Prn':'zrN','Pre':'zrE','Pgs':'zgA','Pga':'zgT','Pgr':'zgP','Pcw':'zcW','Pcf':'zcP','Pcn':'zcA','Ptt':'ztS','Ptn':'ztR','Ptf':'ztF','Pts':'ztA','Ppt':'zpR','Ppv':'zpV','Ppf':'zpF'})
QS={**QS,'physics-20-1':[(r"""
Pkv | The velocity is: | the derivative of the position | the derivative of the acceleration ; the position × time ; the trajectory | v tells how fast the position changes
Pka | The acceleration is: | the derivative of the velocity | the derivative of the position ; the speed × time ; always positive | a tells how fast the velocity changes
Pkv | The unit of v is: | m/s | m/s² ; m ; s | Metres ÷ seconds
Pka | The unit of a is: | m/s² | m/s ; m ; N | (m/s) ÷ s
Pkt | The trajectory is: | the path of the body | its speed ; its mass ; the time | All the positions, one after the other
Pkv | On a curve, $\vec v$ is: | tangent to the path | perpendicular to the path ; always horizontal ; to the center | $\vec v$ shows where the body goes now
""",[('zkP',4),('zkV',5),('zkA',4),('zkU',3)]),(r"""
Pkt | x = 2t and y = 4t². The trajectory is: | a parabola | a line ; a circle ; a point | t = x/2 ; y = 4(x/2)² = x²
Pkt | x = 3t and y = 6t + 1. The trajectory is: | the line y = 2x + 1 | the line y = 6x + 1 ; a parabola ; the line y = 3x + 1 | t = x/3 ; y = 6 × x/3 + 1
Pka | $\vec{OM}=t\,\vec i−t^2\,\vec j$. $\vec a$ = ? | $−2\vec j$ | $\vec i−2\vec j$ ; $−2t\,\vec j$ ; $2\vec j$ | $\vec v=\vec i−2t\,\vec j$ ; $\vec a=−2\vec j$: constant
Pkv | $\vec{OM}=3t\,\vec i+4t\,\vec j$. The motion is: | uniform, v = 5 m/s | accelerated ; uniform, v = 7 m/s ; at rest | $\vec v=3\vec i+4\vec j$ ; √(9 + 16) = 5
""",[('zkN',5),('zkS',4),('zkT',4),('zkM',4)]),(r"""
Pkv | $\vec{OM}=t\,\vec i−t^2\,\vec j$. The speed at the time t: | $\r{1+4t^2}$ | $1−2t$ ; $\r{1−4t^2}$ ; $1+2t$ | $\vec v=\vec i−2t\,\vec j$ ; √(1² + (2t)²)
Pkv | x = 3t and y = 2t². The speed at t = 1 s: | 5 m/s | 7 m/s ; 3.6 m/s ; 4 m/s | v = (3, 4t) = (3, 4) ; √(9 + 16)
Pkv | x = t² − 4t (m). The body turns back at: | t = 2 s | t = 4 s ; t = 0 ; never | v = 2t − 4 = 0 ; v changes its sign at 2 s
Pkt | x = 2 cos t and y = 2 sin t. The trajectory is: | a circle of radius 2 | a line ; a parabola ; a circle of radius 4 | x² + y² = 4(cos² t + sin² t) = 4
Pka | x = 6t and y = −5t² + 8t. $\vec a$ is: | constant, down | constant, up ; 0 ; bigger with time | a = (0, −10)
Pkv | x = 6t and y = −5t² + 8t. The speed at t = 0: | 10 m/s | 14 m/s ; 6 m/s ; 8 m/s | v = (6, −10t + 8) = (6, 8) ; √(36 + 64)
""",[('zkN',4),('zkT',5),('zkS',3),('zkM',3)])],
'physics-20-2':[(r"""
Prn | Uniform means: | the speed is constant | the acceleration is constant ; the body is at rest ; the speed gets bigger | a = 0 on a line
Prn | v and a have the same sign. The motion is: | accelerated | decelerated ; uniform ; circular | a pushes with v
Prn | v = −5 m/s and a = −2 m/s². The motion is: | accelerated | decelerated ; uniform ; at rest | (−) × (−) > 0 ; It goes back, faster and faster
Pre | Constant acceleration, on a line. x = ? | $\f{1}{2}at^2+v_0t+x_0$ | $at^2+v_0t+x_0$ ; $at+v_0$ ; $\f{1}{2}at+v_0$ | The derivative is at + v₀
Pre | We do not know the time. We use: | $v^2−v_0^2=2ad$ | $v=at+v_0$ ; $d=vt$ ; $v^2+v_0^2=2ad$ | There is no t in it
""",[('zrE',5),('zrV',4),('zrN',4),('zrX',3)]),(r"""
Pre | A car brakes from 20 m/s to rest in 50 m. a = ? | −4 m/s² | 4 m/s² ; −0.4 m/s² ; −8 m/s² | 0 − 400 = 2 × a × 50 ; a = −4
Prn | v = −2t + 6. From t = 0 to 3 s, the motion is: | decelerated | accelerated ; uniform ; at rest | v > 0 and a = −2 < 0
Prn | v = −2t + 6. After t = 3 s, the motion is: | accelerated | decelerated ; uniform ; at rest | v < 0 and a = −2 < 0: the same sign
""",[('zrF',6),('zrS',5),('zrT',4),('zrQ',3)]),(r"""
Pre | x = t² − 6t + 5 (m). At t = 4 s the body has travelled: | 10 m | −8 m ; 8 m ; 3 m | It turns back at t = 3 s: x goes 5 → −4 ; Then −4 → −3 ; 9 + 1 = 10
Pre | From rest, a constant. In the 1st second it goes 3 m. In the 2nd second: | 9 m | 3 m ; 6 m ; 12 m | ½a = 3 ; After 2 s: 3 × 4 = 12 ; 12 − 3 = 9
Pre | A car starts from rest with 2 m/s². A bike passes it then at 8 m/s, constant. The car catches the bike at: | t = 8 s | t = 4 s ; t = 16 s ; t = 2 s | t² = 8t ; t = 8
Pre | The driver reacts after 1 s, then brakes with −5 m/s². v₀ = 20 m/s. The total distance: | 60 m | 40 m ; 20 m ; 100 m | 20 × 1 = 20 m ; 400 ÷ 10 = 40 m
Pre | A cyclist starts from rest and has 5 m/s after 10 m. The time: | 4 s | 2 s ; 0.5 s ; 8 s | a = 25 ÷ 20 = 1.25 ; t = 5 ÷ 1.25 = 4
""",[('zrM',6),('zrF',4),('zrQ',3),('zrS',3)])],
'physics-20-3':[(r"""
Pgs | On the graph of v, the slope is: | the acceleration | the distance ; the speed ; the time | a = Δv ÷ Δt
Pga | On the graph of v, the area is: | the distance | the acceleration ; the speed ; the force | v × t = d
Pgr | The graph of v is a horizontal line, v = 4. The motion is: | uniform | accelerated ; decelerated ; at rest | v does not change
Pgr | The graph of v is on the t axis (v = 0). The body is: | at rest | uniform ; accelerated ; turning back | v = 0 all the time
""",[('zgP',5),('zgA',5),('zgR',5),('zgB',3)]),(r"""
Pgr | When does the body turn back?[[S ~vt:0,6;6,-6 0]] | t = 3 s | t = 0 ; t = 6 s ; never | v = 0 and it changes its sign: 3 s
Pgs | a = ?[[S ~vt:0,6;6,-6 0]] | −2 m/s² | 2 m/s² ; −1 m/s² ; −6 m/s² | (−6 − 6) ÷ 6 = −2
Pgr | From 3 s to 6 s, the motion is:[[S ~vt:0,6;6,-6 0]] | accelerated, going back | decelerated, going back ; accelerated, going forward ; uniform | v < 0: it goes back ; v and a are both −: faster
""",[('zgT',5),('zgD',5),('zgL',5),('zgB',2)]),(r"""
Pga | The total distance (the path) from 0 to 6 s:[[S ~vt:0,6;6,-6 0]] | 18 m | 0 ; 36 m ; 9 m | ½ × 3 × 6 = 9 m forward ; 9 m back ; 9 + 9 = 18
Pga | Where is the body at 6 s? (x = 0 at the start)[[S ~vt:0,6;6,-6 0]] | x = 0 | x = 18 m ; x = 9 m ; x = −9 m | +9 − 9 = 0: back at the start
Pga | The graph of the acceleration of this body:[[S ~vt:0,0;2,4;6,4;8,0 0]] | 2, then 0, then −2 | 4, then 0, then −4 ; 2, then 4, then −2 ; 0, then 2, then 0 | Slopes: 4 ÷ 2, 0, −4 ÷ 2
Pga | The average speed from 0 to 8 s:[[S ~vt:0,0;2,4;6,4;8,0 0]] | 3 m/s | 4 m/s ; 2 m/s ; 24 m/s | Area: 4 + 16 + 4 = 24 m ; 24 ÷ 8 = 3
""",[('zgD',8),('zgL',5),('zgT',4)])],
'physics-20-4':[(r"""
Pcw | v, R and ω: | v = Rω | ω = Rv ; R = vω ; v = R + ω | s = Rθ, then take the derivative
Pcf | T is: | the time of one turn | the turns in one second ; the radius ; the angle | T in seconds
Pcf | f and T: | $f=\f{1}{T}$ | $f=2πT$ ; $f=T$ ; $f=\f{2π}{T}$ | f = the turns in one second
Pcn | Uniform motion on a circle. The acceleration is: | to the center | 0 ; along v ; away from the center | $\vec v$ turns, so a is not 0 ; It is normal
Pcn | $a_n$ = ? | $\f{v^2}{R}$ | $\f{v}{R}$ ; $v^2R$ ; $\f{R}{v^2}$ | Also Rω²
""",[('zcW',5),('zcP',4),('zcF',3),('zcR',4),('zcA',4)]),(r"""
Pcn | The speed becomes 2 times bigger, on the same circle. $a_n$ is: | 4 times bigger | 2 times bigger ; the same ; 2 times smaller | v² gives 4
Pcw | Two points on a turning disk, at R and at 2R. They have: | the same ω | the same v ; the same a ; different ω | They turn together. v = Rω is different
""",[('zcO',5),('zcB',5),('zcS',4),('zcN',4),('zcA',2)]),(r"""
Pcw | A wheel of radius 0.3 m makes 2 turns each second. The speed of the bike (π ≈ 3.14): | 3.77 m/s | 0.6 m/s ; 1.88 m/s ; 7.54 m/s | ω = 4π = 12.57 rad/s ; 0.3 × 12.57
Pcf | The Earth turns once in 24 h. T = ? | 86 400 s | 1440 s ; 3600 s ; 24 s | 24 × 3600
Pcw | A point on the Earth at the latitude λ turns on a circle of radius: | R cos λ | R sin λ ; R ; R tan λ | λ is with the plane of the equator ; The distance to the axis touches λ
Pcw | Two wheels with one belt: R₁ = 10 cm, R₂ = 5 cm. ω₁ = 6 rad/s. ω₂ = ? | 12 rad/s | 3 rad/s ; 6 rad/s ; 24 rad/s | The belt has one speed: R₁ω₁ = R₂ω₂ ; 10 × 6 ÷ 5
Pcw | θ = 2t² + 3 (rad). The motion is: | accelerated | uniform ; decelerated ; at rest | ω = 4t grows
Pcw | R = 2 m and s = 0.5t² + t (m). The first turn ends when: | s = 4π m | s = 2π m ; s = 2 m ; s = π m | One turn = 2πR = 4π
""",[('zcE',6),('zcB',4),('zcN',4),('zcO',4)])],
'physics-20-5':[(r"""
Ptt | $a_t$ is: | the derivative of the speed | v² ÷ R ; the derivative of s ; always 0 | It says if the speed changes
Ptn | $a_n$ is: | v² ÷ R | the derivative of v ; R ÷ v² ; v × R | It says if the direction changes
Ptt | On a curve, the speed is constant. $a_t$ = ? | 0 | v² ÷ R ; v ; g | The derivative of a constant is 0
Ptn | On a straight line, $a_n$ = ? | 0 | v² ; v ; $a_t$ | R is infinite: no turn
Pts | a = ? | $\r{a_t^2+a_n^2}$ | $a_t+a_n$ ; $a_t−a_n$ ; $a_t×a_n$ | They are perpendicular: Pythagoras
""",[('ztT',4),('ztF',5),('ztA',4),('ztR',3)]),(r"""
Ptf | Which picture is impossible? (M goes to the right) | [[S ~cu:70 0]] | [[S ~cu:-60 0]] ; [[S ~cu:-90 0]] ; [[S ~cu:-120 0]] | a is always on the inside of the curve ; Here a is outside
Ptf | $\vec a$ is perpendicular to $\vec v$ all the time. The motion is: | uniform | accelerated ; decelerated ; on a line | $a_t$ = 0
Ptf | The angle of $\vec a$ and $\vec v$ is 120°. The motion is: | decelerated | accelerated ; uniform ; at rest | More than 90°: $a_t$ is against v
""",[('ztS',4),('ztN',5),('ztB',4),('ztF',4)]),(r"""
Pts | $\vec{OM}=t\,\vec i−t^2\,\vec j$. $a_t$ at the time t: | $\f{4t}{\r{1+4t^2}}$ | $2$ ; $\r{1+4t^2}$ ; $\f{2}{\r{1+4t^2}}$ | v = √(1 + 4t²) ; $(\r u)′=\f{u′}{2\r u}$ ; 8t ÷ 2√(1 + 4t²)
Pts | v = 5 m/s, a = 5 m/s², $a_t$ = 3 m/s². R = ? | 6.25 m | 5 m ; 12.5 m ; 1 m | $a_n$ = √(25 − 9) = 4 ; R = 25 ÷ 4
Ptn | A ball is thrown. At the top, v = 6 m/s and a = g = 10 m/s². R = ? | 3.6 m | 0.6 m ; 6 m ; 60 m | At the top v is horizontal and g is vertical: $a_n$ = g ; 36 ÷ 10
Ptt | A ball is thrown. At the top, $a_t$ = ? | 0 | g ; −g ; v² ÷ R | g ⊥ v at the top
Ptn | From rest on a circle, $a_t$ = 2 m/s², R = 8 m. $a_n$ = $a_t$ at: | t = 2 s | t = 4 s ; t = 1 s ; t = 8 s | v = 2t, so 4t² ÷ 8 = 2 ; t² = 4
""",[('ztN',5),('ztP',5),('ztB',4),('ztR',3)])],
'physics-20-6':[(r"""
Ppt | τ is: | the time between two dots | the time of all the motion ; the distance between two dots ; the scale | The puck makes one dot each τ
Ppt | 100 ms = ? | 0.1 s | 1 s ; 0.01 s ; 10 s | ÷ 1000
Ppv | The speed at M₃ is: | $\f{M_2M_4}{2τ}$ | $\f{M_2M_4}{τ}$ ; $\f{M_1M_3}{2τ}$ ; $\f{M_3M_4}{2τ}$ | The dot before and the dot after ; Between them: 2τ
Ppt | Scale 1/5 means: | 1 cm on the paper is 5 cm | 5 cm on the paper is 1 cm ; the puck is 5 times slower ; τ = 5 | Real = paper × 5
""",[('zpF',5),('zpR',5),('zpT',4),('zpV',4)]),(r"""
Ppv | The direction of $\vec V_3$ is: | the direction of $M_2M_4$ | the direction of $M_1M_2$ ; perpendicular to $M_2M_4$ ; to the center | The line of the two neighbours
Ppt | The dots are on one line. The normal acceleration is: | 0 | g ; V² ; τ | A straight line: no turn
""",[('zpV',6),('zpA',6),('zpD',6)]),(r"""
Ppv | $Δ\vec V_3$ = ? | $\vec V_4−\vec V_2$ | $\vec V_4+\vec V_2$ ; $\vec V_3−\vec V_2$ ; $\vec V_2−\vec V_4$ | After minus before
Ppv | V₂ = V₄ = 0.5 m/s, with an angle of 60° between them. ΔV₃ = ? | 0.5 m/s | 0 ; 1 m/s ; 0.87 m/s | The triangle is equilateral
Ppv | ΔV₃ = 0.5 m/s and τ = 50 ms. a₃ = ? | 5 m/s² | 10 m/s² ; 0.5 m/s² ; 0.05 m/s² | 0.5 ÷ 0.1
Ppf | On an inclined air table, no friction, $\vec a$ is: | the same at all the points | bigger at the bottom ; 0 at the top ; along $\vec v$ | a = g sin α, down the slope
Ppf | On a horizontal air table, no push, the dots are: | on a line, equal distances | on a circle ; closer and closer ; on a parabola | ΣF = 0: v is constant
Ppf | a = 1.7 m/s² on an inclined air table, g = 9.8 m/s². The angle: | 10° | 17° ; 1.7° ; 30° | sin α = 1.7 ÷ 9.8 = 0.173
""",[('zpD',6),('zpA',5),('zpV',4)])]}
P2=lambda q,A,s,**k:dict(t='n',q=q,a=[[l,v,FN(v)] for l,v in A],s=s.split(' ; '),**k)
WX['physics-20-1']=[
P2('x = 3t² − 2t + 1 (m). Find v and a at t = 2 s.',[('v =',10),('a =',6)],'v = 6t − 2 = 10 m/s ; a = 6 m/s²',g_='zkN'),
P2(r'$\vec{OM}=3t\,\vec i+2t^2\,\vec j$. Find $v_x$, $v_y$ and v at t = 1 s.',[('$v_x=$',3),('$v_y=$',4),('v =',5)],'v = (3, 4t) = (3, 4) ; √(9 + 16) = 5'),
g_('Match x and v.','x = 2t² ; x = 2t ; x = t² + 2 ; x = 5','v = 4t ; v = 2 ; v = 2t ; v = 0','v is the derivative of x'),
o_(r'Find the acceleration from $\vec{OM}$, then its size.',r'Write x and y ; Derive: $v_x$ and $v_y$ ; Derive again: $a_x$ and $a_y$ ; $a=\r{a_x^2+a_y^2}$','Position, velocity, acceleration, size'),
dict(t='f',q='x = 2t and y = 8t² − 3. Write the trajectory, y with x.',a=['@2*x*x-3','2x^{2}−3'],l='$y=$',s=['t = x/2','y = 8 × x²/4 − 3','y = 2x² − 3'],g_='zkT'),
n('A car goes at 90 km/h. Find v in m/s.',25,'90 ÷ 3.6 = 25','v =',g_='zkU'),
c_('x = t² − 6t (m). Tap ALL that is true.','a = 2 m/s² ; v = 0 at t = 3 s ; at t = 1 s the body goes back (v < 0)','v = 0 at t = 6 s ; a = 0 ; the body never turns back','v = 2t − 6 ; v < 0 before 3 s'),
P2('x = −t² + 8t (m). When does the body turn back, and where?',[('t =',4),('x =',16)],'v = −2t + 8 = 0: t = 4 s ; x = −16 + 32 = 16 m'),
n('At t = 2 s, x = −4 m. At t = 6 s, x = 8 m. Find the average velocity.',3,'8 − (−4) = 12 m ; 12 ÷ 4 = 3 m/s','v =',g_='zkM'),
s_(r'$\vec{OM}=t\,\vec i−t^2\,\vec j$. Find the trajectory, $\vec v$, v and $\vec a$.',r'x = t and y = −t²: y = −x², a parabola ; $\vec v=\vec i−2t\,\vec j$ ; $v=\r{1+4t^2}$ ; $\vec a=−2\vec j$: constant, a = 2 m/s²'),
s_('x = 4 cos t and y = 4 sin t (m). Show that the path is a circle and that the speed is constant.','x² + y² = 16(cos² t + sin² t) = 16: a circle, center O, R = 4 m ; v = (−4 sin t, 4 cos t) ; v² = 16: v = 4 m/s, constant'),
s_('x = 6t and y = −5t² + 8t. Find the time when y = 0 again, and the speed then.','−5t² + 8t = 0: t = 1.6 s ; v = (6, −10t + 8) = (6, −8) ; v = √(36 + 64) = 10 m/s')]
WX['physics-20-2']=[
P2('x = 2t² − 5t + 3 (m). Find a, v₀ and x₀.',[('a =',4),('v₀ =',-5),('x₀ =',3)],'½a = 2: a = 4 ; The number with t: −5 ; The number alone: 3',g_='zrE'),
P2('From rest, a = 3 m/s². Find v and d after 4 s.',[('v =',12),('d =',24)],'v = 3 × 4 = 12 ; d = ½ × 3 × 16 = 24',g_='zrX'),
n('A car goes from 10 to 20 m/s in 50 m. Find a.',3,'400 − 100 = 2 × a × 50 ; a = 3 m/s²','a =',g_='zrF'),
P2('v₀ = 24 m/s and the brakes give a = −6 m/s². Find the time and the distance to stop.',[('t =',4),('d =',48)],'−6t + 24 = 0: t = 4 s ; 576 ÷ 12 = 48 m',g_='zrS'),
g_('Match the signs and the motion.','v > 0, a > 0 ; v > 0, a < 0 ; v < 0, a < 0 ; a = 0','forward, faster ; forward, slower ; back, faster ; same speed','Same sign: faster'),
c_('v = −4t + 12 (m/s). Tap ALL that is true.','it stops at t = 3 s ; it slows down from 0 to 3 s ; after 3 s it goes back, faster','a = 4 m/s² ; it slows down after 3 s ; v₀ = −4 m/s','a = −4 and v₀ = 12 ; v = 0 at 3 s'),
dict(t='f',q='a = 4 m/s², v₀ = −3 m/s, x₀ = 5 m. Write x (use x for the time t).',a=['@2*x*x-3*x+5','2x^{2}−3x+5'],l='$x(t)=$',s=['½ × 4 = 2','2t² − 3t + 5']),
P2('A: 15 m/s. B comes from the other side at 10 m/s. At t = 0 they are 200 m apart. When and where do they meet (from A)?',[('t =',8),('x =',120)],'15t = 200 − 10t: t = 8 s ; x = 15 × 8 = 120 m',g_='zrM'),
o_('A cyclist: starts, then keeps his speed, then brakes. Find the total distance.','Find a in the first part ; Find d₁ and the speed at the end ; d₂ = v × t ; d₃ with 0 − v² = 2ad ; Add d₁ + d₂ + d₃','One part after the other'),
s_('A cyclist starts from rest and has 6 m/s after 12 m. Then uniform for 5 s. Then he brakes with −0.5 m/s². Find all the distances and times.','Part 1: a = 36 ÷ 24 = 1.5 m/s², t = 4 s ; Part 2: d = 6 × 5 = 30 m ; Part 3: t = 6 ÷ 0.5 = 12 s, d = 36 ÷ 1 = 36 m ; Total: 78 m in 21 s'),
s_('Show that $v^2−v_0^2=2a(x−x_0)$.','v = at + v₀, so $t=\\f{v−v_0}{a}$ ; Put it in $x−x_0=\\f{1}{2}at^2+v_0t$ ; $=\\f{(v−v_0)^2}{2a}+\\f{v_0(v−v_0)}{a}=\\f{v^2−v_0^2}{2a}$'),
s_('x = t² − 6t + 5 (m). Study the motion from 0 to 5 s and find the total path.','v = 2t − 6, a = 2 ; 0 to 3 s: v < 0, a > 0: decelerated, going back, from 5 to −4 ; 3 to 5 s: accelerated, forward, from −4 to 0 ; Path: 9 + 4 = 13 m')]
VG='[[S ~vt:0,0;2,6;7,6;10,0 0]]'
WX['physics-20-3']=[
P2('Find the acceleration in each part.'+VG,[('$a_1=$',3),('$a_2=$',0),('$a_3=$',-2)],'6 ÷ 2 = 3 ; Horizontal: 0 ; −6 ÷ 3 = −2',g_='zgA'),
P2('Find the distance in each part.'+VG,[('$d_1=$',6),('$d_2=$',30),('$d_3=$',9)],'½ × 2 × 6 = 6 ; 5 × 6 = 30 ; ½ × 3 × 6 = 9',g_='zgT'),
g_('Match the graph of v and the motion.','a line that goes up from 0 ; a horizontal line, not 0 ; a line that goes down to 0 ; the t axis','accelerated ; uniform ; decelerated ; at rest','Look at v only'),
dict(t='f',q='Write v (use x for the time t).[[S ~vt:0,-2;4,6 0]]',a=['@2*x-2','2x−2'],l='$v(t)=$',s=['v₀ = −2','Slope: (6 + 2) ÷ 4 = 2','v = 2t − 2'],g_='zgL'),
c_('Tap ALL that is true.[[S ~vt:0,4;6,-8 0]]','a = −2 m/s² ; it turns back at t = 2 s ; after 2 s it goes faster','it turns back at t = 4 s ; a = 2 m/s² ; after 2 s it goes slower','(−8 − 4) ÷ 6 = −2 ; v = 0 at t = 2 s'),
n('An elevator goes up. Find the height.[[S ~vt:0,0;2,4;8,4;10,0 0]]',32,'½ × 2 × 4 = 4 ; 6 × 4 = 24 ; ½ × 2 × 4 = 4 ; 32 m','h =',g_='zgD'),
n('Find the average speed from 0 to 10 s.[[S ~vt:0,0;2,4;8,4;10,0 0]]',3.2,'Distance = 32 m ; 32 ÷ 10 = 3.2 m/s','v ='),
o_('Find the total distance on a graph of v.','Cut the area in triangles and rectangles ; Find each area ; Add them ; The unit: m/s × s = m','Shapes, areas, sum, unit'),
P2('Find the path and the final position (x = 0 at the start).[[S ~vt:0,4;6,-8 0]]',[('path =',20),('x =',-12)],'Forward: ½ × 2 × 4 = 4 m ; Back: ½ × 4 × 8 = 16 m ; Path 20 m, x = 4 − 16 = −12 m'),
s_('Draw the graph of v: from rest, a = 2 m/s² for 3 s, then uniform for 4 s, then it stops in 2 s. Find the total distance.','v goes 0 → 6 in 3 s, stays 6 for 4 s, goes to 0 at t = 9 s ; ½ × 3 × 6 = 9 ; 4 × 6 = 24 ; ½ × 2 × 6 = 6 ; 39 m'),
s_('Draw the graph of a for this motion.'+VG,'0 to 2 s: a = 3 (horizontal line) ; 2 to 7 s: a = 0 ; 7 to 10 s: a = −2'),
s_('Two cars start together. A: uniform, 6 m/s. B: from rest, a = 2 m/s². Draw the two graphs of v. When do they have the same speed? When does B catch A?','Same speed: 2t = 6, t = 3 s ; B catches A when the areas are equal: t² = 6t ; t = 6 s, at 36 m')]
WX['physics-20-4']=[
P2('R = 0.5 m, v = 4 m/s, constant. Find ω and $a_n$.',[('ω =',8),('$a_n=$',32)],'ω = 4 ÷ 0.5 = 8 rad/s ; 16 ÷ 0.5 = 32 m/s²',g_='zcW'),
P2('A disk makes 300 turns in one minute. Find f and T.',[('f =',5),('T =',.2)],'300 ÷ 60 = 5 Hz ; 1 ÷ 5 = 0.2 s',g_='zcF'),
P2('A disk makes 300 turns in one minute. Find ω (π = 3.14).',[('ω =',31.4)],'ω = 2πf = 2 × 3.14 × 5 = 31.4 rad/s'),
g_('Match the name and the unit.','ω ; f ; T ; $a_n$ ; θ','rad/s ; Hz ; s ; m/s² ; rad','ω = θ ÷ t'),
c_('Uniform motion on a circle. Tap ALL that is true.','the speed is constant ; ω is constant ; a goes to the center','$\\vec v$ is constant ; a = 0 ; a is along v','The direction of $\\vec v$ changes'),
P2('θ = 3t² + 2t (rad), R = 0.5 m. Find ω and v at t = 1 s.',[('ω =',8),('v =',4)],'ω = 6t + 2 = 8 ; v = 0.5 × 8 = 4',g_='zcE'),
n('Two pulleys with one belt: R₁ = 20 cm and ω₁ = 9 rad/s, R₂ = 6 cm. Find ω₂.',30,'R₁ω₁ = R₂ω₂ ; 20 × 9 ÷ 6 = 30 rad/s','ω₂ ='),
n('A bend has the radius 50 m. $a_n$ must stay under 8 m/s². Find the biggest speed.',20,'v² = 8 × 50 = 400 ; v = 20 m/s','v =',g_='zcA'),
o_('From "turns in one minute" to $a_n$.','f = turns ÷ 60 ; ω = 2πf ; v = Rω ; $a_n=\\f{v^2}{R}$','Frequency, ω, speed, acceleration'),
s_('A satellite turns at r = 8000 km with θ = 9 × 10⁻⁴ t (rad, s). Find v, T and a.','ω = 9 × 10⁻⁴ rad/s: constant, so uniform ; v = 8 × 10⁶ × 9 × 10⁻⁴ = 7200 m/s ; T = 2π ÷ ω = 6981 s, about 116 min ; a = v² ÷ r = 6.5 m/s², to the center'),
s_('The Earth: R = 6400 km, T = 24 h. Find v and a for a point at the latitude 60°.','r = R cos 60° = 3200 km ; ω = 2π ÷ 86 400 = 7.27 × 10⁻⁵ rad/s ; v = rω = 233 m/s ; a = rω² = 0.017 m/s², to the axis'),
s_('A wheel of diameter 60 cm rolls and makes 120 turns in one minute. Find the speed of its center and the distance in 10 s.','f = 2 Hz, ω = 4π rad/s ; v = 0.3 × 4π = 3.77 m/s ; d = 37.7 m')]
WX['physics-20-5']=[
P2('R = 2 m, s = t² + 2t (m). At t = 1 s find v, $a_t$ and $a_n$.',[('v =',4),('$a_t=$',2),('$a_n=$',8)],'v = 2t + 2 = 4 ; $a_t$ = v′ = 2 ; $a_n$ = 16 ÷ 2 = 8',g_='ztN'),
n('$a_t$ = 6 m/s² and $a_n$ = 8 m/s². Find a.',10,'√(36 + 64) = 10','a =',g_='ztA'),
n('v = 12 m/s and $a_n$ = 9 m/s². Find the radius of curvature.',16,'R = 144 ÷ 9 = 16 m','R =',g_='ztR'),
g_('Match the angle of $\\vec v$ and $\\vec a$, and the motion.','less than 90° ; 90° ; more than 90°','accelerated ; uniform ; decelerated','The part of a along v'),
c_('A car goes faster and faster in a bend. Tap ALL that is true.','$a_t$ is with v ; $a_n$ goes to the inside ; a is not 0','$a_n$ = 0 ; a is along v ; a goes to the outside','The speed changes: $a_t$. The direction changes: $a_n$'),
o_('v and R are known with the time. Find a.','$a_t$ = v′ ; $a_n$ = v² ÷ R ; $a=\\r{a_t^2+a_n^2}$ ; Draw a on the inside of the curve','The two parts, then Pythagoras'),
P2('A pulley: R = 0.2 m, ω = 5t (rad/s). At t = 1 s find $a_t$ and $a_n$.',[('$a_t=$',1),('$a_n=$',5)],'$a_t$ = Rθ″ = 0.2 × 5 = 1 ; $a_n$ = Rω² = 0.2 × 25 = 5',g_='ztP'),
n('From rest on a circle, R = 9 m, $a_t$ = 4 m/s². When is $a_n$ = $a_t$?',1.5,'v = 4t ; 16t² ÷ 9 = 4 ; t = 1.5 s','t ='),
P2('a = 13 m/s², $a_t$ = 5 m/s², v = 6 m/s. Find $a_n$ and R.',[('$a_n=$',12),('R =',3)],'√(169 − 25) = 12 ; 36 ÷ 12 = 3',g_='ztB'),
s_(r'$\vec{OM}=t\,\vec i−t^2\,\vec j$. At t = 2 s find v, $a_t$, $a_n$ and R.','v = √(1 + 4t²) = √17 = 4.12 m/s ; $a_t$ = 4t ÷ v = 8 ÷ 4.12 = 1.94 ; a = 2, so $a_n$ = √(4 − 3.765) = 0.485 ; R = 17 ÷ 0.485 = 35 m'),
s_('R = 2 m, s = 0.2t² + 1.2t (m). At t = 2 s find v, $a_t$, $a_n$, a, ω and θ″.','v = 0.4t + 1.2 = 2 m/s ; $a_t$ = 0.4 ; $a_n$ = 4 ÷ 2 = 2 ; a = √(0.16 + 4) = 2.04 m/s² ; ω = 1 rad/s and θ″ = 0.4 ÷ 2 = 0.2 rad/s²'),
s_('A ball is thrown with $v_0$ = 10 m/s at 60° (g = 10). Find R at the top and at the start.','Top: v = 10 cos 60° = 5 and $a_n$ = g: R = 25 ÷ 10 = 2.5 m ; Start: $a_n$ = g cos 60° = 5 ; R = 100 ÷ 5 = 20 m')]
WX['physics-20-6']=[
n('τ = 100 ms, scale 1/5. On the paper M₁M₃ = 3 cm. Find V₂.',.75,'Real: 15 cm = 0.15 m ; 2τ = 0.2 s ; 0.15 ÷ 0.2 = 0.75 m/s','V₂ =',g_='zpV'),
P2('Real positions (cm): M₀: 0, M₁: 1, M₂: 4, M₃: 9, M₄: 16. τ = 100 ms. Find V₁, V₂ and V₃.',[('V₁ =',.2),('V₂ =',.4),('V₃ =',.6)],'0.04 ÷ 0.2 = 0.2 ; 0.08 ÷ 0.2 = 0.4 ; 0.12 ÷ 0.2 = 0.6',g_='zpD'),
n('τ = 100 ms, V₁ = 0.2 m/s, V₃ = 0.6 m/s, on a line. Find a₂.',2,'0.4 ÷ 0.2 = 2 m/s²','a₂ =',g_='zpA'),
g_('Match the dots and the motion.','[[S ~dt:0,2,4,6,8 0]] ; [[S ~dt:0,1,3,6,10 0]] ; [[S ~dt:0,4,7,9,10 0]]','uniform ; accelerated ; decelerated','The time between two dots is always τ'),
o_('Find the speed at M₃ from the paper.','Measure M₂M₄ on the paper ; Multiply by the scale ; Change cm to m ; Divide by 2τ (in s)','Paper, real, metres, speed'),
c_('The dots are on a circle, with equal distances. Tap ALL that is true.','the speed is constant ; a goes to the center ; $a_t$ = 0','a = 0 ; $a_n$ = 0 ; the motion is accelerated','Uniform on a circle'),
n('The dots are on a circle of real radius 20 cm. The speed is 0.6 m/s. Find a.',1.8,'0.36 ÷ 0.2 = 1.8 m/s²','a ='),
n('Scale 1/2. The real distance is 9 cm. Find the distance on the paper (cm).',4.5,'9 ÷ 2 = 4.5','d =',g_='zpR'),
n('τ = 60 ms. How many ms from M₀ to M₅?',300,'5 intervals ; 5 × 60 = 300','t =',g_='zpT'),
s_('Real positions (cm): 0, 1, 4, 9, 16, 25 with τ = 100 ms. Find V₁ to V₄, draw V(t), and find V₀.','V₁ = 0.2, V₂ = 0.4, V₃ = 0.6, V₄ = 0.8 m/s ; The graph is a line with the slope 0.2 ÷ 0.1 = 2 m/s² ; It passes through (0, 0): V₀ = 0'),
s_('V₂ = 0.6 m/s and V₄ = 0.6 m/s with a right angle between them, τ = 50 ms. Draw ΔV₃ and find a₃.','Draw V₂ and V₄ from one point. ΔV₃ goes from the end of V₂ to the end of V₄ ; ΔV₃ = 0.6 × √2 = 0.85 m/s ; a₃ = 0.85 ÷ 0.1 = 8.5 m/s²'),
s_('A puck goes up and down an inclined air table (α = 10°, g = 9.8, no friction). Say what $\\vec a$ is at each point and find its size.','Forces: the weight and the air push (normal). Along the slope only mg sin α ; a = g sin α = 1.7 m/s² ; $\\vec a$ is constant, down the slope, at all the points')]
MD['physics-20-1']=['# Where is the body?','We choose an origin O and two axes. The position is a vector:',r'= \vec{OM}=x\,\vec i+y\,\vec j','x and y change with the time t. They are the **parametric equations**.','# Velocity and acceleration','- Derive the position || \\vec v=x′\\,\\vec i+y′\\,\\vec j','- Derive the velocity || \\vec a=v_x′\\,\\vec i+v_y′\\,\\vec j','- The size || v=\\r{v_x^2+v_y^2},\\quad a=\\r{a_x^2+a_y^2}','| $\\vec v$ || tangent to the path, in m/s','| $\\vec a$ || in m/s²','! v = √(x′² + y′²). Do not add the two parts: 3 and 4 give 5, not 7.',
'# The trajectory','The trajectory is y with x. Remove t.','- Example || x=2t,\\quad y=8t^2−3','- Find t || t=\\f{x}{2}','- Put it in y || y=8(\\f{x}{2})^2−3=2x^2−3','It is a parabola.','# km/h and m/s','| km/h → m/s || ÷ 3.6','| m/s → km/h || × 3.6']
MD['physics-20-2']=['# Uniform','The speed is constant, so a = 0.','= x=vt+x_0','# Constant acceleration','= x=\\f{1}{2}at^2+v_0t+x_0','- Derive || v=at+v_0','- Without t || v^2−v_0^2=2a(x−x_0)','! In x = 2t² − 5t + 3, the acceleration is 4, not 2. (½a = 2)','# Faster or slower?','Look at the signs of v **and** a.','| same sign || accelerated (faster)','| opposite signs || decelerated (slower)','| a = 0 || uniform','@ kvt','! a < 0 does not always mean slower. With v < 0 it goes faster, backwards.',
'# Example: braking','A car goes at 20 m/s and brakes with a = −4 m/s².','- The time: v = 0 || −4t+20=0\\ ⟹\\ t=5\\ \\text{s}','- The distance || 0−20^2=2(−4)d\\ ⟹\\ d=50\\ \\text{m}','# Two bodies meet','Write x for each one, with the same origin. They meet when $x_A=x_B$.']
MD['physics-20-3']=['# Two things to read','[[S ~vt:0,0;2,4;8,4;10,0 0]]','| the **slope** || the acceleration a','| the **area** || the distance','# The three parts','- 0 to 2 s: faster || a=\\f{4−0}{2}=2\\ \\text{m/s}^2','- 2 to 8 s: uniform || a=0','- 8 to 10 s: slower || a=\\f{0−4}{2}=−2\\ \\text{m/s}^2','# The distance','- A triangle || \\f{1}{2}×2×4=4\\ \\text{m}','- A rectangle || 6×4=24\\ \\text{m}','- A triangle || \\f{1}{2}×2×4=4\\ \\text{m}','- The total || 4+24+4=32\\ \\text{m}',
'# When v < 0','[[S ~vt:0,6;6,-6 0]]','Under the t axis, the body goes **back**. It turns back when the line cuts the axis: t = 3 s.','| the path || add the areas: 9 + 9 = 18 m','| the position || back is −: 9 − 9 = 0','! A horizontal line on this graph is not "at rest". It is a constant speed.']
MD['physics-20-4']=['# The angle','[[S ~ci:50;Rqv 0]]','We follow M with the angle θ, in **radians**. (π rad = 180°)','= s=Rθ','s is the distance on the circle.','# The angular speed ω','- Derive θ || ω=θ′\\quad(\\text{rad/s})','- Derive s || v=Rω','# Period and frequency','| T || the time of one turn, in s','| f || the turns in one second, in Hz','= f=\\f{1}{T}\\qquad ω=\\f{2π}{T}=2πf','! 120 turns **in one minute** is f = 120 ÷ 60 = 2 Hz.','# There is an acceleration','In uniform circular motion the speed is constant, but the direction of $\\vec v$ changes. So a is not 0. It goes **to the center**:','= a_n=\\f{v^2}{R}=Rω^2','# Example','A disk, R = 0.3 m, 120 turns in one minute.','- f || f=120÷60=2\\ \\text{Hz}','- ω || ω=2π×2=12.57\\ \\text{rad/s}','- v || v=0.3×12.57=3.77\\ \\text{m/s}','- a || a_n=\\f{3.77^2}{0.3}=47.4\\ \\text{m/s}^2']
MD['physics-20-5']=['# Two parts of a','On a curve we cut $\\vec a$ in two parts.','| $a_t$ || on the tangent: the **speed** changes','| $a_n$ || to the inside of the curve: the **direction** changes','= a_t=\\f{dv}{dt}\\qquad a_n=\\f{v^2}{R}','- They are perpendicular || a=\\r{a_t^2+a_n^2}','@ kci','# Read the picture','[[S ~cu:-55;c 0]]','| angle of v and a < 90° || accelerated','| = 90° || uniform','| > 90° || decelerated','! $\\vec a$ is always on the **inside** of the curve. Never outside.','# The radius of curvature','Any curve looks like a circle near M. Its radius:','= R=\\f{v^2}{a_n}','# Example','R = 2 m, s = t² + 2t. At t = 1 s:','- v = s′ || v=2t+2=4\\ \\text{m/s}','- a on the tangent || a_t=v′=2\\ \\text{m/s}^2','- a to the center || a_n=\\f{16}{2}=8\\ \\text{m/s}^2','- The size || a=\\r{4+64}=8.25\\ \\text{m/s}^2','# On a circle, with angles','= a_t=Rθ″\\qquad a_n=Rθ′^2']
MD['physics-20-6']=['# What is it?','A puck moves on air, so there is no friction. It makes one dot on the paper each time τ.','@ kdt','# The speed at a dot','Take the dot **before** and the dot **after**. The time between them is 2τ.','= V_3=\\f{M_2M_4}{2τ}','| direction || the line $M_2M_4$','! The scale: 1/5 means real distance = paper × 5. And change cm to m.','# The acceleration at a dot','- The change of the velocity || Δ\\vec V_3=\\vec V_4−\\vec V_2','- Divide by the time || \\vec a_3=\\f{Δ\\vec V_3}{2τ}','On a line, subtract the numbers. On a curve, draw the two vectors from one point: ΔV goes from the end of V₂ to the end of V₄.','# Example','τ = 100 ms, scale 1/5. On the paper M₁M₃ = 2.5 cm.','- Real || 2.5×5=12.5\\ \\text{cm}=0.125\\ \\text{m}','- The time || 2τ=0.2\\ \\text{s}','- The speed || V_2=\\f{0.125}{0.2}=0.625\\ \\text{m/s}','# Two tables','| horizontal || no force on x: a line, constant speed','| inclined || a = g sin α, down the slope, everywhere']
