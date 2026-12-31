"""Last step of the build: every question must be clear alone. Rules + exact replacements (FIX: old || new). Runs on the text of index.html; running twice changes nothing."""
import re,json
FIX=r'''
Now f is <b>odd</b>. For x ≥ 0, f(x) = x² − 2x. Write f(x) for x < 0. || f is <b>odd</b>. For x ≥ 0, f(x) = x² − 2x. Write f(x) for x < 0.
The same: P(A) = 0.45, P(B) = 0.3, P(A ∩ B) = 0.1. Find P(only A) and P(only one). || P(A) = 0.45, P(B) = 0.3 and P(A ∩ B) = 0.1. Find P(only A) and P(only one of the two).
The same lamp (10 N), but the ropes are nearly horizontal (5°). Complete: T is … || Two ropes hold a lamp of 10 N. The ropes are nearly horizontal: each one makes only 5° with the horizontal. How big is the force T in each rope?
Same force, two different axes. What is always the same? || We look at one force with two different systems of axes. What is always the same?
Same force, the mass is 2 times bigger. Complete: a is … || We keep the same force, and the mass is 2 times bigger. How does the acceleration a change?
Same mass, the force is 3 times bigger. Complete: a is … || We keep the same mass, and the force is 3 times bigger. How does the acceleration a change?
The same F gives 6 m/s² to A and 3 m/s² to B. We tie A and B. Complete: F gives … || A force F gives 6 m/s² to A alone, and 3 m/s² to B alone. We tie A and B together. Which acceleration does F give now?
The same box, the same speed, F = 10 N at 60° (cos 0.5). Find the friction f. || We pull a box on flat ground with F = 10 N, at 60° from the ground (cos 60° = 0.5). Its speed is constant. Find the friction f.
It goes up 4 m, then comes down with 2 m/s². Complete: the speed at the start point … || A box goes up 4 m on a slope and stops. Then it comes down with a = 2 m/s². Find its speed when it is back at the start point.
The same height, two slopes 30° and 60°, no friction. Complete: the time down is bigger for … || Two slopes have the same height: one is 30°, the other is 60°. No friction. A box slides down from rest. On which slope does it take more time?
The same box (0.5 kg, 30°, f = 1.5 N, g = 10) is thrown <b>up</b>, x goes up. Find a. || A box of 0.5 kg is thrown <b>up</b> a slope of 30°. The friction is f = 1.5 N, g = 10, and the x-axis goes up the slope. Find a.
The same v₀, flat ground. Tap ALL that is true. || We throw balls on flat ground with the same speed v₀ and different angles. Tap ALL that is true.
In the last question, what is the speed of G after the push? Why? || A child (40 kg) and a box (20 kg) are at rest, with no friction. The child pushes the box: the box goes at 2 m/s, and the child goes back at 1 m/s. What is the speed of G after the push? Why?
The same mass and the same R. Which one is harder to turn? || A hoop, a disk and a sphere have the same mass and the same radius R. Which one is harder to turn?
In the last question, how long to lift 6 m from rest? || A crank lifts a mass from rest with the acceleration a = 1.92 m/s². How long does it take to lift it 6 m?
Then it goes up a slope of 30° with friction f = 0.5 N. How far does it go? || A body of 200 g has E = 0.8 J at the bottom of a slope of 30° (z = 0, g = 10). It goes up the slope with a friction f = 0.5 N. How far does it go on the slope?
The same string with 200 flashes/s. What do we see? || A string vibrates at 100 Hz. We light it with 200 flashes/s. What do we see?
In the last question, which frequencies are weak? || Two speakers in phase. The ear is at 4 m from one and 5 m from the other. V = 340 m/s. Which frequencies are weak?
In the last question, find the tension and the hanging mass (g = 9.8). || A string vibrates with V = 66.7 m/s. 10 m of this string have a mass of 2 g. Find the tension and the hanging mass (g = 9.8).
In the last question A (20 g) hangs on a string. Find the angle (g = 9.8). || A small charged ball A (20 g) hangs on a string. An electric force F = 0.115 N pulls it horizontally. Find the angle of the string with the vertical (g = 9.8).
The same question for SO₄²⁻. || SO₄²⁻ goes from A to B with $U_{AB}$ = 100 V. Find W in eV and in J, and the change of the potential energy.
In the last question, find its speed at the middle. || A helium nucleus (6.64 × 10⁻²⁷ kg, 3.2 × 10⁻¹⁹ C) enters between two plates and is stopped by 1330 V. Find its speed at the middle of the plates.
Then it is isolated and d is 2 times bigger. Find C, Q, U and W. || A flat capacitor has C = 0.2 mF and is charged under 12 V. We disconnect it from the battery (isolated), then we make the distance d 2 times bigger. Find the new C, Q, U and W.
The same capacitors, + with −. Find U. || C₁ = 6 μF has the charge 1.5 mC, and C₂ = 2 μF has the charge 2 mC. We join the + of one with the − of the other. Find U.
The same R, three curves. Complete: the slowest curve has … || Three capacitors charge through the same resistor R. We draw the three curves of the voltage. What does the slowest curve have?
In the last question, find the moment about the middle axis. And for 20 turns? || A loop has two opposite forces of 0.0768 N on its sides of 8 cm. The distance between these two sides is 5 cm. Find the moment about the middle axis. What is it for 20 turns?
What are the signs of the roots of the equation $x^2−(m+3)x+3m=0$? || Find the two roots of the equation $x^2−(m+3)x+3m=0$.
F pulls straight up (90°) with F < mg. Find the box. || F pulls the box straight up (90°) with F < mg. What does the box do?
α = 90° in $a=g\sin α$. Find a. || On a slope with no friction, $a=g\sin α$. What is a for α = 90°?
Find the graph of the acceleration of this body. || Which values does the acceleration of this body take, one after the other?
Find the internal forces. || What do the internal forces do to the motion of G?
The cable is cut. Find the wagon. || A wagon goes on flat ground with friction. Its cable is cut. What does the wagon do?
A skater pulls his arms in. Find his I. || A skater pulls his arms in. How does his moment of inertia I change?
The pulley has a mass. Find the two tensions. || The pulley has a mass, and it turns faster and faster. What can we say about the two tensions?
M = m. Find the system from rest. || Two equal masses (M = m) hang on a pulley, at rest. What does the system do?
ΣW < 0. Find the body. || The sum of the works is negative: ΣW < 0. What happens to the speed of the body?
No friction. Find the mechanical energy. || There is no friction. How does the mechanical energy change?
Between two flashes the disk makes exactly 1 turn. Find the spot. || Between two flashes the disk makes exactly 1 turn. What does the spot do?
Find the shape of the fringes on the water. || What is the shape of the fringes on the water?
W > 0 for the electric force. Find the potential energy. || The work of the electric force is positive: W > 0. How does the potential energy change?
R is 2 times bigger. Find the final voltage. || We charge a capacitor again with R 2 times bigger. How does the final voltage change?
A rod on flat rails, no friction, constant F. Find the motion. || A rod is on flat rails with no friction. The force F is constant. What kind of motion does it have?
An alternating current in the rod (with a spring). Find the rod. || A rod is held by a spring, and an alternating current goes in it. What does the rod do?
A ball goes up, after the hand. Find the force on it (no air). || A ball goes up after it leaves the hand (no air). Which force acts on it?
Find the common perpendicular of two skew lines. || What does the common perpendicular of two skew lines do?
The slope is 30°. We double the mass. Find the part along the slope. || A box is on a slope of 30°. We double its mass. How does the part of the weight along the slope change?
In the table of f: 3 ↘ −∞ ‖ +∞ ↘ 3. Find the asymptotes. || The table of f shows: 3 ↘ −∞ ‖ +∞ ↘ 3. What are the asymptotes?
Calculate $0×(+∞)$. || In a limit we find $0×(+∞)$. What is this?
Find the potential energy of the weight. || What is the formula of the potential energy of the weight?
$\l{x→+∞}(\r{x^2+8x}−\r{x^2+2x})$ = ? || Find the limit $\l{x→+∞}(\r{x^2+8x}−\r{x^2+2x})$.
$f(x)=x^{3}−4x+7$<br>f′(x) = ? || $f(x)=x^{3}−4x+7$<br>Find the derivative f′(x).
$f(x)=(3x−1)^{4}$<br>f′(x) = ? || $f(x)=(3x−1)^{4}$<br>Find the derivative f′(x).
f′(x) = 2x. Write one f. || The derivative of f is f′(x) = 2x. Write one possible function f(x).
$f′(x)=\cos x−\f{1}{x^2}$. Write one f. || The derivative of f is $f′(x)=\cos x−\f{1}{x^2}$. Write one possible function f(x).
f′(x) = 2cos(2x). Write one f. || The derivative of f is f′(x) = 2cos(2x). Write one possible function f(x).
$f′(x)=\f{x}{\r{x^{2}+1}}$. Write one f. || The derivative of f is $f′(x)=\f{x}{\r{x^{2}+1}}$. Write one possible function f(x).
Trick: $\f{3x^{2}+2}{x^{2}+1}=3+\,?$ || Write $\f{3x^{2}+2}{x^{2}+1}$ as 3 + a small fraction. Which fraction?
To solve $x^4−3x^2+2=0$, we put X = ? || We want to solve $x^4−3x^2+2=0$ with a new letter X. What do we put?
$x^2−(2m+1)x+m^2+m=0$. Show that Δ is the same for every m. Δ = ? || $x^2−(2m+1)x+m^2+m=0$. Δ is the same number for every m. Find this number.
Two perpendicular lines: slope × slope = ? || Two lines are perpendicular. What do we find when we multiply their slopes?
$(m−1)x+y=2$ and $x+(m−1)y=2$ are the same line for m = ? || For which m are $(m−1)x+y=2$ and $x+(m−1)y=2$ the same line?
$\begin{cases}x=3t−1\\y=−2t+2\end{cases}$<br>The point (−4, 4) is on this line. For which t? t = ? || $\begin{cases}x=3t−1\\y=−2t+2\end{cases}$<br>The point (−4, 4) is on this line. Which value of t gives this point?
$f(x)=\f{2}{x−5}$<br>Domain: || $f(x)=\f{2}{x−5}$<br>Find the domain of f.
$f(x)=\r{x}−3$<br>Range: || $f(x)=\r{x}−3$<br>Find the range of f.
$\l{x→−∞}\f{\r{x^{2}+3}}{x}$ = ? || Find the limit $\l{x→−∞}\f{\r{x^{2}+3}}{x}$.
1/x is smaller than 0.01 when x is bigger than: || x is positive. From which number do we have 1/x smaller than 0.01? Write the number that x must pass.
$f(x)=\f{x}{\r{x^{2}+1}}$. Horizontal asymptote at −∞: || $f(x)=\f{x}{\r{x^{2}+1}}$. What is the horizontal asymptote of the curve at −∞?
$f(x)=\r{x^2+1}$. Oblique asymptote at −∞: || $f(x)=\r{x^2+1}$. What is the oblique asymptote of the curve at −∞?
M is on the curve. Its x is: || The point M is on the curve. What is its x?
M is on the curve. Its y is: || The point M is on the curve. What is its y?
f(−4) = ? || Look at the graph. Find f(−4).
f(4) = 1. Then this point is on the curve: || f(4) = 1. Which point is on the curve?
x goes far to the right (x → +∞). y goes near: || Look at the graph. x goes far to the right (x → +∞). Which number does y go near?
x goes near −1 from the left. y goes to: || Look at the graph. x goes near −1 from the left. Where does y go?
Table: x → −1⁺. Then y → || Look at the table. x goes to −1 from the right (x → −1⁺). Where does y go?
The numbers on the bottom line of the table are: || What are the numbers on the bottom line of the table?
The table of this curve: || Which table goes with this curve?
The curve of this table: || Which curve goes with this table?
$f(x)=\begin{cases}x&x<0\\3x&x≥0\end{cases}$. $f′(0)$: || $f(x)=\begin{cases}x&x<0\\3x&x≥0\end{cases}$. What can we say about $f′(0)$?
$f(x)=\r{x−2}$ is not differentiable at || At which x is $f(x)=\r{x−2}$ not differentiable?
card(A ∩ B) = ? and $\text{card}(\bar{A})$ = ? || The numbers say how many outcomes are in each part. Find card(A ∩ B) and $\text{card}(\bar{A})$.
P(A) = 0.6, P(B) = 0.5, P(A ∪ B) = 0.8. P(A ∩ B) = ? || P(A) = 0.6, P(B) = 0.5 and P(A ∪ B) = 0.8. Find P(A ∩ B).
A and B are disjoint. P(A) = 0.35 and P(A ∪ B) = 0.8. P(B) = ? || A and B are disjoint. P(A) = 0.35 and P(A ∪ B) = 0.8. Find P(B).
2 girls and 3 boys in a line at random. P(the girls are side by side) = ? || 2 girls and 3 boys stand in a line at random. Find the probability that the 2 girls are side by side.
3 red, 2 black, 2 white ties. We take 3 with replacement. P(3 different colors) = ? || There are 3 red, 2 black and 2 white ties. We take 3 ties, one by one, with replacement. Find the probability of 3 different colors.
3 red, 2 black, 2 white ties, 3 draws with replacement. P(same color) = ? || There are 3 red, 2 black and 2 white ties. We take 3 ties, one by one, with replacement. Find the probability that the 3 ties have the same color.
A coin 4 times. P(at least one head) = ? || We toss a coin 4 times. Find the probability of at least one head.
2 red and 3 blue balls. We take 3 without replacement. P(exactly 2 red) = ? || A bag has 2 red and 3 blue balls. We take 3 balls without replacement. Find the probability of exactly 2 red balls.
3 red and 5 blue balls, 2 draws. P(2 red) with replacement? Without? || A bag has 3 red and 5 blue balls. We take 2 balls. Find the probability of 2 red balls with replacement, then without replacement.
P(B) = 0.4 and P(A ∩ B) = 0.1. P(A / B) = ? || P(B) = 0.4 and P(A ∩ B) = 0.1. Find P(A / B).
P(black / boy) = ? and P(boy / brown) = ? || Read the table. Find P(black / boy) and P(boy / brown).
P(boy <b>or</b> blue eyes) = ? || Read the table. We take one person at random. Find P(boy or blue eyes).
60% of the students are girls. 10% of the girls and 30% of the boys have a bike. P(bike) = ? P(girl / bike) = ? || 60% of the students are girls. 10% of the girls and 30% of the boys have a bike. Find P(bike), then P(girl / bike).
On a straight line, $a_n$ = ? || A body moves on a straight line. What is its normal acceleration $a_n$?
y = ? || We launch a ball from O with the speed v₀ at the angle α. The y-axis goes up. Which equation gives y at the time t?
From the smallest $F_x$ to the biggest. (F = 10 N each time) || The force is F = 10 N each time. Put these from the smallest $F_x$ to the biggest.
Signs of S and P? || This is the parabola y = x² − Sx + P. What are the signs of S and P?
Complete: a student writes: "$F_x$ is always F cos α." This is … || A student writes: "$F_x$ is always F cos α." Is this true?
F turns from 0° to 90°. Complete: $F_x$ … || F turns from 0° to 90° (angle with x). How does $F_x$ change?
Two forces of 5 N. Complete: the biggest and the smallest size of the sum … || We add two forces of 5 N. We can choose their directions. What are the biggest and the smallest sizes of the sum?
$ΣF$ = (−6, 8). Complete: the size and the direction … || $ΣF$ = (−6, 8), in N. Find its size and its direction.
α is with x and grows from 0° to 90°. Complete: $F_y$ … || The angle α of F with x grows from 0° to 90°. How does $F_y$ change?
F makes 20° with x. Complete: another way to write $F\cos 20°$ … || F makes 20° with x. What is another way to write $F\cos 20°$?
A lift goes <b>up</b> and gets slower. Complete: T and W … || A lift goes up and gets slower. T is the tension of the cable and W is the weight. Compare T and W.
A lift goes down with the same speed. Complete: T and W … || A lift goes down with a constant speed. T is the tension of the cable and W is the weight. Compare T and W.
f(x) = (x + 1)(3x² − 3x − 1). Complete: expand f(x) … || Expand f(x) = (x + 1)(3x² − 3x − 1).
$f(x)=\f{x−1}{x+1}$. Complete: f(|x|) has a vertical asymptote … || $f(x)=\f{x−1}{x+1}$. Does the curve of f(|x|) have a vertical asymptote?
f(|x|) for a function with f′(0) ≠ 0. Complete: at x = 0 … || f is a function with f′(0) ≠ 0. What does the curve of f(|x|) have at x = 0?
Complete: local extrema of ||x| − 1| … || How many local extrema does ||x| − 1| have?
$g(x)=x^2−2|x−1|$. Complete: g′(1⁻) and g′(1⁺) … || $g(x)=x^2−2|x−1|$. Find the left slope g′(1⁻) and the right slope g′(1⁺).
Complete: for a faster charge … || What do we do to have a faster charge?
Complete: P(black / boy) and P(boy / black) … || Are P(black / boy) and P(boy / black) equal?
Complete: two lines with $\vec S(1, 2)$ and $\vec S'(2, 1)$ … || Two lines have the direction vectors $\vec S(1, 2)$ and $\vec S'(2, 1)$. What do they do?
Two balls fall from the same height, no friction: one straight, one on a slope. Complete: at the bottom … || Two balls go down from the same height with no friction: one falls straight, one goes on a slope. What do they have at the bottom?
Complete: f and T … || What is the relation between f and T?
Complete: V, λ and T … || What is the relation between V, λ and T?
Two equal + charges. Complete: E at the middle … || Two equal + charges are fixed. What is the field E at the middle?
We turn back the current. Complete: B … || We turn back the current in a wire. What does B do?
We turn back I <b>and</b> B. Complete: F … || We turn back I and B together. What does F do?
We dilute 10 times, then 5 times again. What is the total factor? || We dilute a solution 10 times. Then we dilute the new solution 5 times. What is the total factor of dilution?
A DNA has two strands. How many T are in it? || A DNA has two strands. The number of T is the same as the number of which base?
A DNA has two strands. How many G are in it? || A DNA has two strands. The number of G is the same as the number of which base?
Complete: Anagrams of BANANA … || How many anagrams does the word BANANA have?
Complete: r objects from n, in order, no repetition … || We take r objects from n, in order, with no repetition. How many ways are there?
We have two different paths. Complete: We … || A tree has two different paths for the event. What do we do with their probabilities?
Complete: v, R and ω … || What is the relation between v, R and ω?
Complete: I of a small ball at the distance d … || What is the moment of inertia I of a small ball at the distance d from the axis?
Complete: I of a homogeneous disk about its axis … || What is the moment of inertia I of a homogeneous disk about its axis?
Complete: I of a hoop (all the mass at R) … || What is the moment of inertia I of a hoop (all the mass at the distance R)?
Complete: I of a homogeneous rod about its center … || What is the moment of inertia I of a homogeneous rod about its center?
Complete: Newton's law for rotation … || Which formula is Newton's law for rotation?
A door (M, width a) turns around its side: I = ⅓Ma². Complete: for 24 kg and 1 m … || A door (mass M, width a) turns around its side: I = ⅓Ma². Find I for M = 24 kg and a = 1 m.
Complete: $3x−2y+6=0$ in the form y = ax + b … || Write the equation $3x−2y+6=0$ in the form y = ax + b.
Complete: $y=\f{2}{3}x−1$ in standard form … || Write the equation $y=\f{2}{3}x−1$ in standard form (ax + by + c = 0).
Complete: in parallel, the same for all … || Capacitors in parallel: what is the same for all of them?
Complete: in series, the same for all … || Capacitors in series: what is the same for all of them?
From small to big. || Put these numbers in order, from the smallest to the biggest.
From slow to fast at +∞. Tap the slowest first. || x goes to +∞. Put these functions in order, from the slowest to the fastest.
From the smallest to the biggest. || Put these in order, from the smallest to the biggest.
Complete: at the top … || A ball is launched with an angle. What is true at the top of its path?
'''
FX={a.strip():b.strip() for a,b in(l.split(' || ',1) for l in FIX.strip().split('\n'))}
FIND=r"(all the roots|the (number|turns|time|voltage)\b|(v|ω|I|B|x|y|a|θ″|θ′|T|V|τ|W|AG|L|E|sin|cos|tan|\$[av]_\{?\w+\}?\$) (of|after|at|about|inside|in|on)\b)(?!.*\b(is|are|has|have)\b)"
S=r'"((?:[^"\\\n]|\\.)*)"'
LOG=[]
def one(q,a,key):
    m=re.match(r'(.*?)((?:\[\[.*\]\])*)$',q,re.S);t,fig=m[1],m[2]
    if q.startswith('$ΣF_x$ = ?[['):return 'Look at the forces. Find $ΣF_x$.'+q[len('$ΣF_x$ = ?'):]
    if t in FX:return FX[t]+fig
    t0=t
    # P(...) = ?   and   ... The reaction is:
    m=re.match(r'(.*?(?:\. |<br>|^))((?:\$(?:\\text|\\over|\\f|\\l)[^$]*\$|P\([^=]*\))) = \?$',t)
    if m:t=f'{m[1]}Find {m[2]}.'
    for p,r in((r"<br>f′\(x\) = \?$","<br>Find the derivative f′(x)."),(r"For which t\? t = \?$","Which value of t gives this point?"),(r"<br>Domain:$","<br>Find the domain of f."),(r"<br>Range:$","<br>Find the range of f."),(r"^(f\(−?\d+\)) = \?$",r"Look at the graph. Find \1."),(r"^(\d+!) = \?$",r"How much is \1 ?"),(r"\\end\{cases\}\$<br>(\$\\l[^$]*\$)$",lambda m:m[0].replace('<br>','<br>Find ')+'.'),(r"^Here y goes <b>down</b>\.","In this question, the y-axis goes <b>down</b>."),(r"^Here the slope goes","In this question, the slope goes"),(r"back to the ground\? t = \?$","back to the ground? Find t."),(r"^DNA base → mRNA base\.$","Match each base of the DNA with the base that it gives in the mRNA.")):t=re.sub(p,r,t)
    t=re.sub(r'The reaction is:$','What can we say about this reaction?',t)
    if 'Complete: ' in t and 'Complete the sentence' not in t:
        pre,c=t.split('Complete: ',1);x=re.sub(r'\s*…\s*$','',c);pre=pre.rstrip();j=pre+' ' if pre and pre[-4:]!='<br>' else pre
        L=r'(\([A-Z]{2}\)|\(d\)|the line \(d\))';Pl=r'the plane (\([A-Z]+\))'
        h=re.match(r'(q₁ = \S+ μC) and (q₂ = \S+ μC)$',x)
        m=re.match(L+' and '+Pl+'$',x);n=re.match(r'the angle of (.*)$',x);w=re.sub(r'\$[^$]*\$','',x)
        if h:t=f'{j}What do the two charges {h[1]} and {h[2]} do?'
        elif re.match(r'L with w$',x):t=j+'Write L with w.'
        elif m:t=f"{j}What is the position of {m[1]if 'line'in m[1]else 'the line '+m[1]} and the plane {m[2]}?"
        elif n and a.startswith('∠') and x.endswith((')','is')):t=f"{j}Which angle is the angle of {re.sub(' is$','',n[1])}?"
        elif re.match(FIND,x) and not re.search(r'[a-z]{4}',re.sub(r'\$[^$]*\$','',a)):t=f'{j}Find {x}.'
        else:t=(pre+('<br>' if pre and pre[-4:]!='<br>' else ''))+'Complete the sentence: '+c
    if t!=t0:LOG.append((key,t0,t,a))
    return t+fig
def run(s,names):
    u=lambda x:json.loads('"'+x+'"');e=lambda x:json.dumps(x,ensure_ascii=False)[1:-1].replace('</','<\\/')
    used=set()
    def r(m):
        k,q=m[1],m[2]
        if len(q)<4:return m[0]
        try:v=u(q);a=u(m[4]) if m[4] is not None else ''
        except ValueError:return m[0]
        n=one(v,a,'')
        if n==v:return m[0]
        return k+'"'+e(n)+'"'+(m[3] or '')
    s=re.sub(r'(\[|"q":\s*)'+S+r'(,\s*'+S+r')?',r,s)
    # Biology: say the topic in "Which sentence is true?"
    P=list(re.finditer(r'"(biology-\d+-\d+)":\s*\[',s));o=[];p=0
    for i,m in enumerate(P):
        z=P[i+1].start() if i+1<len(P) else m.end()+200000
        o.append(s[p:m.end()]);g=s[m.end():z];t=names.get(m[1])
        if t:g=re.sub(r'"Which sentence is (true|false)\?"',lambda y:f'"Topic: {t}. Which sentence is {y[1]}?"',g)
        o.append(g);p=z
    return ''.join(o)+s[p:]
