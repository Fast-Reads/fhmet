from lib import *
import re
from collections import Counter
# ---------------- 3 Groups and anagrams
def ana(w):
    c=f_(len(w))
    for v in Counter(w).values():c//=f_(v)
    return c
def brute(w,ok=lambda p:1):return sum(1 for p in set(permutations(w)) if ok(p))
def anf(w):
    d=[(k,v) for k,v in Counter(w).items() if v>1];return f'{len(w)}!' if not d else r'$\f{%d!}{%s}$'%(len(w),'×'.join(f'{v}!' for _,v in d))
def rep(w):
    d=[f'{k} {v} times' for k,v in Counter(w).items() if v>1];return ', '.join(d) or 'all different'
W4=['SAMI','LINE','ROAD','HUDA','GATE','FIRE','LEMON','TIGER','CEDAR','HOUSE'];W2=['SALMA','PAPER','LEVEL','DALAL','APPLE','TRIPOLI','CARROT','SUMMER','BANANA','HAMMAM','LETTER','COFFEE','MATH','KARAM']
@P(3,1,'Different letters',3)
def a(r):
    w=r.choice(W4);n=len(w);return num(f'How many anagrams has the word {w}?',f_(n),[n*n,f_(n-1),n**n,f_(n)//2],[f'{n} different letters',f'{n}! = {f_(n)}'])
@P(3,1,'Repeated letters',4)
def a(r):
    w=r.choice(['SALMA','PAPER','APPLE','HALA','NADA','LEVEL','DALAL','CARROT','ROOM']);c=ana(w);assert c==brute(w);n=len(w);return num(f'How many anagrams has the word {w}?',c,[f_(n),f_(n-1),f_(n)//(4 if c*2==f_(n) else 2),n*n],[f'{n} letters: {rep(w)}',f'{anf(w)} = {c}'])
@P(3,1,'People in a line',3)
def a(r):
    n=r.randint(3,6);w=r.choice(['students stand in a line','books on a shelf','cars in a line of parking places']);return num(f'{n} {w}. How many ways?',f_(n),[n*n,f_(n-1),2**n,n],['All of them, in order: n!',f'{n}! = {f_(n)}'])
@P(3,1,'One block',4)
def a(r):
    a,b=r.randint(2,3),r.randint(2,4);c=f_(b+1)*f_(a);return num(f'{a} girls and {b} boys sit in a line. The girls stay together, the boys are free. How many ways?',c,[f_(a+b),f_(a)*f_(b),f_(b+1),2*f_(a)*f_(b)],[f'Girls = 1 block, and {b} boys: {b+1} blocks, {b+1}!',f'Inside the girls: {a}!',f'{b+1}! × {a}! = {c}'])
@P(3,1,'Two blocks',3)
def a(r):
    a,b=r.randint(2,4),r.randint(2,4);c=2*f_(a)*f_(b);return num(f'{a} girls and {b} boys sit in a line. Each group stays together. How many ways?',c,[f_(a)*f_(b),f_(a+b),f_(a)+f_(b),2*(f_(a)+f_(b))],['2 blocks: 2!',f'Inside: {a}! and {b}!',f'2! × {a}! × {b}! = {c}'])
F(3,1,'How to count',('5 people want to stay together, 3 others are free. How many blocks?','4',['8','2','3'],'The 5 together: 1 block ; The 3 free: 3 blocks ; Total 4'),('A word has 6 letters, with the letter E 3 times and no other repeated letter. Number of anagrams:','$\\f{6!}{3!}$',['6!','$\\f{6!}{3}$','3!'],'Divide by the factorial of the repeated letter'),('A group of 4 stays together. Inside this block, there are:','4! ways',['4 ways','1 way','4² ways'],'We must order the 4 people'))
@P(3,2,'',4)
def a(r):
    w=r.choice(W4+['ZIAD']);e=r.choice(w);n=len(w);k=r.choice(['ends','starts']);return num(f'Anagrams of {w}. How many {"end" if k=="ends" else "start"} with {e}?',f_(n-1),[f_(n),f_(n-2),n,f_(n-1)*2],[f'{e} is fixed: 1 choice',f'{n-1} letters stay: {n-1}! = {f_(n-1)}'])
@P(3,2,'',4)
def a(r):
    w=r.choice(['DALAL','SALMA','PAPER','APPLE','LEVEL','CARROT','SUMMER']);e=r.choice([k for k,v in Counter(w).items()]);x=w.replace(e,'',1);c=ana(x);assert c==brute(w,lambda p:p[-1]==e);return num(f'Anagrams of {w}. How many end with {e}?',c,[ana(w),f_(len(x)),c*2,f_(len(x)-1)],[f'{e} is fixed. These letters stay: {", ".join(x)}',f'{len(x)} letters: {rep(x)}',f'{anf(x)} = {c}'])
@P(3,2,'',3)
def a(r):
    a,b,t=r.randint(2,3),r.randint(2,3),r.randint(2,3);return text(f'{a} girls, {b} boys and {t} teachers sit in a line. Each group stays together. The number of ways:',f'3! × {a}! × {b}! × {t}!'.replace(' × ','×'),[f'{a}!×{b}!×{t}!',f'{a+b+t}!',f'3×{a}!×{b}!×{t}!',f'3!×{a+b+t}!'],['3 blocks: 3!',f'Inside each block: {a}!, {b}!, {t}!'])
@P(3,2,'',3)
def a(r):
    a,b,t=r.randint(2,4),r.randint(2,4),r.randint(2,5);n=t+2;return text(f'{a} girls together, {b} boys together, {t} teachers free. The number of ways to sit in a line:',f'{n}!×{a}!×{b}!',[f'3!×{a}!×{b}!×{t}!',f'{n}!',f'{n}!×{a}!×{b}!×{t}!',f'{a+b+t}!'],[f'Blocks: 1 + 1 + {t} = {n}, so {n}!',f'Inside the girls {a}!, inside the boys {b}!'])
@P(3,2,'',3)
def a(r):
    g=r.randint(2,4);b=g+r.choice([0,1]);c=f_(g)*f_(b)*(2 if b==g else 1);assert c==sum(1 for p in permutations(range(g+b)) if all((x<g)!=(y<g) for x,y in zip(p,p[1:]))) if g+b<8 else 1;return num(f'{b} boys and {g} girls in a line: boy, girl, boy, girl… (never two of the same side by side). How many ways?',c,[f_(g+b),f_(g)*f_(b),2*f_(g)*f_(b),f_(g)*f_(b)+2],[f'{b} boys and {g} girls: '+('a boy or a girl can start, × 2' if b==g else 'one more boy, so a boy starts'),(f'2 × ' if b==g else '')+f'{b}! × {g}! = {c}'])
F(3,2,'',('Find the mistake: 3 girls together, 2 boys free.<br>① blocks: 1 + 2 = 3<br>② 3! ways','we must also × 3!',['the blocks are 5','it is 3 × 3','no mistake'],'Order inside the girls too: 3! ; 3! × 3! = 36'),('Which word has the most anagrams?','LEMON',['LEVEL','DALAL','APPLE'],'All have 5 letters ; LEMON has no repeated letter: 5! = 120'),('ZIAD and DALAL: how many anagrams?','24 and 30',['24 and 120','24 and 60','16 and 25'],'ZIAD: 4! ; DALAL: $\\f{5!}{2!×2!}=30$'))
@P(3,3,'',5)
def a(r):
    w=r.choice(['DALAL','SALMA','PAPER','APPLE','LEVEL','CARROT','SUMMER','ZIAD','LETTER']);e=r.choice(sorted(set(w)));c=Fr(w.count(e),len(w));assert c==Fr(brute(w,lambda p:p[-1]==e),ana(w));x=w.replace(e,'',1);return frac(f'We take one anagram of {w} at random. Probability that it ends with {e}?',c,[Fr(1,len(w)),Fr(2,len(w)),Fr(1,2),Fr(1,len(w)-1)],[f'All: {ana(w)}',f'End with {e}: {anf(x)} = {ana(x)}',f'$\\f{{{ana(x)}}}{{{ana(w)}}}={ft(c)}$'])
@P(3,3,'',5)
def a(r):
    n=r.randint(4,6);c=f_(n)-2*f_(n-1);q=r.random()<.5;return num(f'{n} students in a line. Ali and Rana {"stay side by side" if q else "are never side by side"}. How many ways?',f_(n)-c if q else c,[f_(n),f_(n-1),f_(n)-f_(n-1),c,f_(n)-c],[f'Side by side: 1 block, {n-1} blocks in all: {n-1}! × 2! = {2*f_(n-1)}']+([] if q else [f'All: {n}! = {f_(n)}',f'{f_(n)} − {2*f_(n-1)} = {c}']))
@P(3,3,'',4)
def a(r):
    a,b=r.randint(2,3),r.randint(2,4);t=f_(a+b);c=Fr(f_(b+1)*f_(a),t);return frac(f'{a} girls and {b} boys sit in a line at random. Probability that the girls are all together?',c,[Fr(f_(a)*f_(b),t),Fr(1,a+b),Fr(f_(b+1),t),Fr(1,2)],[f'All: {a+b}! = {t}',f'Girls together: {b+1}! × {a}! = {f_(b+1)*f_(a)}',f'Simplify: ${ft(c)}$'])
@P(3,3,'',4)
def a(r):
    w=r.choice(['LEMON','TIGER','CEDAR','HOUSE','PLANE','MUSIC','SAMI','HUDA']);V_=[x for x in w if x in 'AEIOU'];n=len(w);v=len(V_);c=v*f_(n-1);return num(f'Anagrams of {w}. How many start with a vowel ({", ".join(V_)})?',c,[f_(n-1),f_(n),v*f_(n-2),v*n],[f'First box: {v} vowels',f'The other letters: {n-1}! = {f_(n-1)}',f'{v} × {f_(n-1)} = {c}'])
F(3,3,'',('Anagrams of BANANA:','60',['720','120','360'],'6 letters: A 3 times, N 2 times ; $\\f{6!}{3!×2!}=\\f{720}{12}=60$'),('n different letters give 720 anagrams. n = ?','6',['5','7','72'],'6! = 720'))
# ---------------- 4 Rules of probability
DI={'an even number':3,'more than 4':2,'less than 6':5,'a multiple of 3':2,'the number 5':1,'at least 3':4,'at most 2':2,'a prime number (2, 3, 5)':3}
@P(4,1,'Good ÷ all',4)
def a(r):
    k=r.choice(list(DI));return frac(f'We roll a fair die. P({k}) = ?',Fr(DI[k],6),[Fr(1,6),Fr(1,2),Fr(1,3),Fr(2,3)],[f'Good outcomes: {DI[k]}. All: 6',f'$\\f{{{DI[k]}}}{{6}}$'+('' if Fr(DI[k],6).denominator==6 else f' = {fr(Fr(DI[k],6))}')])
@P(4,1,'Good ÷ all',3)
def a(r):
    a,b,c=[r.randint(2,7) for _ in range(3)];n=a+b+c;return frac(f'A bag has {a} red, {b} blue and {c} green balls. We take one. P(red) = ?',Fr(a,n),[Fr(a,b+c) if a<b+c else Fr(1,3),Fr(1,3),Fr(1,n),Fr(b,n)],[f'All: {a} + {b} + {c} = {n}',f'Red: {a}. So ${ft(Fr(a,n))}$'])
@P(4,1,'Not A',4)
def a(r):
    x=r.choice([.1,.2,.3,.35,.4,.45,.6,.7,.85,.9]);b=r.random()<.5;return deci(f'P(A) = {dec(x)}. $P(\\bar{{A}})$ = ?' if b else f'$P(\\bar{{A}})={dec(x)}$. P(A) = ?',1-x,[x,x/2,1-x/2],[f'P(not A) = 1 − P(A)',f'1 − {dec(x)} = {dec(1-x)}'])
def tr(r,m=.05):
    while 1:
        a,b,c=r.randrange(20,65,5)/100,r.randrange(15,60,5)/100,r.randrange(5,30,5)/100
        if c<min(a,b) and a+b-c<.96 and a!=b:return a,b,c
@P(4,1,'A or B',4)
def a(r):
    a,b,c=tr(r);u=a+b-c;return deci(f'P(A) = {dec(a)}, P(B) = {dec(b)}, P(A ∩ B) = {dec(c)}.<br>P(A ∪ B) = ?',u,[a+b,a+b+c,a-c,1-u],['P(A) + P(B) − P(A ∩ B)',f'{dec(a)} + {dec(b)} − {dec(c)} = {dec(u)}'])
F(4,1,'Know the rules',('P(Ω) = ?','1',['0','100','6'],'Ω always happens'),('Which number cannot be a probability?','1.2',['0','0.01','1'],'0 ≤ P ≤ 1'),('A and B are disjoint. P(A ∪ B) = ?','P(A) + P(B)',['P(A) × P(B)','P(A) − P(B)','0'],'P(A ∩ B) = 0 ; Nothing to take away'),('P(only A) = ?','P(A) − P(A ∩ B)',['P(A)','P(A) − P(B)','1 − P(B)'],'Take the middle out of A'),('“Equiprobable” means:','all the outcomes have the same chance',['the event is sure','the event is impossible','there are only 2 outcomes'],'Equal probabilities, like a fair die'))
@P(4,2,'',4)
def a(r):
    a,b,c=tr(r);u=a+b-c;q,v,s=r.choice([('neither of them',1-u,[f'At least one: {dec(a)} + {dec(b)} − {dec(c)} = {dec(u)}',f'1 − {dec(u)} = {dec(1-u)}']),('only A',a-c,[f'{dec(a)} − {dec(c)} = {dec(a-c)}']),('only one of them',a+b-2*c,[f'Only A: {dec(a-c)}. Only B: {dec(b-c)}',f'Add: {dec(a+b-2*c)}']),('at least one of them',u,[f'{dec(a)} + {dec(b)} − {dec(c)} = {dec(u)}'])])
    p=lambda x:f'{round(x*100)}%';t=r.choice([('people use soap A','use soap B'),('students like math (A)','like physics (B)'),('families have a car (A)','have a bike (B)')]);return deci(f'{p(a)} of the {t[0]}, {p(b)} {t[1]}, {p(c)} the two. We take one at random. P({q}) = ?',v,[a+b,u,1-u,a-c,a+b-2*c],s)
@P(4,2,'',4)
def a(r):
    a,b,c=tr(r);u=a+b-c;return deci(f'P(A) = {dec(a)}, P(B) = {dec(b)}, P(A ∪ B) = {dec(u)}.<br>P(A ∩ B) = ?',c,[a+b,1-u,u-a,u-b,a*b],['P(A) + P(B) − P(A ∪ B)',f'{dec(a)} + {dec(b)} − {dec(u)} = {dec(c)}'])
@P(4,2,'',4)
def a(r):
    k=r.choice([2,3,4]);w=r.choice([0,1]);S=r.choice([[1,3,4],[1,2],[2,4,5],[3,6],[2,4],[1,5,6],[2,4,6],[1,3,5]]);d=3+3*k;big=lambda x:(x%2==0)==(w==0);c=Fr(sum(k if big(x) else 1 for x in S),d);n1,n2=('even','odd') if w==0 else('odd','even');return frac(f'A die is not fair: each {n1} number has {k} times the chance of each {n2} number. A = {st(S)}. P(A) = ?',c,[Fr(len(S),6),Fr(len(S),d),Fr(1,d),1-c],[f'{n2}: a, {n1}: {k}a. Sum: 3a + {3*k}a = 1, so a = 1/{d}',' + '.join(f'{k}a' if big(x) else 'a' for x in S)+f' = {fr(c)}'])
@P(4,2,'',3)
def a(r):
    n,x,y=r.choice([(20,2,5),(20,3,4),(30,2,3),(30,3,5),(24,3,4),(40,4,5),(12,2,3)]);A={i for i in range(1,n+1) if i%x==0};B={i for i in range(1,n+1) if i%y==0};c=Fr(len(A|B),n);return frac(f'We take a number from 1 to {n}. P(multiple of {x} or of {y}) = ?',c,[Fr(min(len(A)+len(B),n-1),n),Fr(len(A&B),n),Fr(len(A),n)],[f'Multiples of {x}: {len(A)}. Of {y}: {len(B)}. Of the two: {len(A&B)}',f'{len(A)} + {len(B)} − {len(A&B)} = {len(A|B)}',f'${ft(c)}$'])
@P(4,2,'',2)
def a(r):
    a,b=r.choice([(.2,.5),(.3,.4),(.1,.6),(.25,.35),(.3,.15)]);return deci(f'A and B are disjoint. P(A) = {dec(a)}, P(B) = {dec(b)}. P(neither) = ?',1-a-b,[a+b,1-a*b,a*b,1-a],[f'P(A ∪ B) = {dec(a)} + {dec(b)} = {dec(a+b)}',f'1 − {dec(a+b)} = {dec(1-a-b)}'])
F(4,2,'',('Find the mistake: P(A) = 0.5, P(B) = 0.4, P(A ∩ B) = 0.1.<br>① at least one = 0.5 + 0.4 = 0.9<br>② none = 1 − 0.9 = 0.1','step ①',['step ②','no mistake','the two steps'],'Take away the middle: 0.5 + 0.4 − 0.1 = 0.8 ; So none = 0.2'),('P(A) = 0.6 and P(B) = 0.7. A and B can be disjoint?','no: the sum is more than 1',['yes','yes, if Ω is big','we cannot know'],'Disjoint: P(A ∪ B) = 0.6 + 0.7 = 1.3 ; A probability is never more than 1'),('$P(\\bar{A}\\cap\\bar{B})$ = ?','1 − P(A ∪ B)',['1 − P(A ∩ B)','1 − P(A) − P(B)','P(A ∪ B)'],'It is neither A nor B ; The opposite of “at least one”'))
@P(4,3,'',5)
def a(r):
    a,b,c=tr(r);o=a+b-2*c;return deci(f'P(only A) = {dec(a-c)}, P(only B) = {dec(b-c)}, P(neither) = {dec(1-a-b+c)}. P(A ∩ B) = ?',c,[o,1-o,a-c+b-c+c,a],['The 4 parts make 1',f'1 − {dec(a-c)} − {dec(b-c)} − {dec(1-a-b+c)} = {dec(c)}'])
@P(4,3,'',5)
def a(r):
    a,b,c=tr(r);u=a+b-c;return deci(f'P(A) = {dec(a)}, P(A ∩ B) = {dec(c)}, P(A ∪ B) = {dec(u)}. P(B) = ?',b,[u-a,u-c,a+c,1-a],['P(A ∪ B) = P(A) + P(B) − P(A ∩ B)',f'P(B) = {dec(u)} − {dec(a)} + {dec(c)} = {dec(b)}'])
@P(4,3,'',4)
def a(r):
    a,b,c=tr(r);return deci(f'P(A) = {dec(a)}, P(B) = {dec(b)}, P(neither) = {dec(1-a-b+c)}. P(only one) = ?',a+b-2*c,[a+b-c,a+b,c,a-c],[f'At least one: 1 − {dec(1-a-b+c)} = {dec(a+b-c)}',f'The two: {dec(a)} + {dec(b)} − {dec(a+b-c)} = {dec(c)}',f'Only one: {dec(a+b-c)} − {dec(c)} = {dec(a+b-2*c)}'])
@P(4,3,'',4)
def a(r):
    L=r.choice([[1,2,3],[1,2,3,4],[1,1,2],[1,3,4],[2,3,5],[1,2,2],[1,1,3,5]]);k=r.randrange(len(L));s=sum(L);n='abcd'[:len(L)];return frac(f'Ω = {{{", ".join(n)}}}. '+', '.join(f'P({x}) = {(str(v) if v>1 else "")}t' for x,v in zip(n,L))+f'. P({n[k]}) = ?',Fr(L[k],s),[Fr(1,s),Fr(1,len(L)),Fr(L[k-1],s)],[f'The sum is 1: {s}t = 1, t = 1/{s}',f'P({n[k]}) = {fr(Fr(L[k],s))}'])
F(4,3,'',('$B\\subset A$, P(A) = 0.7, P(B) = 0.3. P(only A) = ?','0.4',['0.7','0.3','1'],'B is inside A: P(A ∩ B) = 0.3 ; 0.7 − 0.3 = 0.4'),('P(A) = 0.5, P(B) = 0.8. The smallest possible P(A ∩ B):','0.3',['0','0.5','0.4'],'P(A ∪ B) is not more than 1 ; 0.5 + 0.8 − 1 = 0.3'))
