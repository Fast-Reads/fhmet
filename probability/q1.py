from lib import *
# ---------------- 1 Events and sets
R=[(7,AU,'All of A and all of B: or'),(2,AN,'Only the middle: and'),(1,AB,'In A, but not in B'),(4,BA,'In B, but not in A'),(12,NA,'All that is out of A'),(8,NU,'Out of A and out of B: neither'),(13,NN,'All but the middle: not the two together'),(5,ON,'Two sides, no middle: only one')]
@P(1,1,'Read the drawing',5)
def a(r):
    m,c,s=r.choice(R);return text('The colored part is:'+V(m),c,r.sample([x[1] for x in R if x[0]!=m],3),[s,f'It is {c}'])
F(1,1,'Words and symbols',('“A or B” is:',AU,[AN,AB,NU],'or = union ; The sign ∪'),('“A and B” is:',AN,[AU,NN,ON],'and = intersection ; The sign ∩'),('“Not A” is:',NA,[r'$\bar{B}$',AB,'$A$'],'The bar means not'),('“Neither A nor B” is:',r'$\bar{A}\cap\bar{B}$',[r'$\bar{A}\cup\bar{B}$',AN,AU],'Not A <b>and</b> not B ; The sign is ∩'),('“Only A” is:',AB,['$A$',BA,AU],'A happens and B does not ; A and not B'))
F(1,1,'Vocabulary',('The set of all the outcomes is called:','the universe Ω',['an event','a simple event','the empty set'],'Ω = all that can happen'),('An event with only one outcome is:','a simple event',['a sure event','an impossible event','the universe'],'One outcome: simple (elementary) event'),('The event ∅ is:','impossible',['sure','simple','the universe'],'No outcome in it ; It never happens'),('card(A) means:','the number of outcomes in A',['the probability of A','the biggest number in A','not A'],'card = how many elements'),('A ∩ B = ∅. A and B are:','disjoint',['equal','sure','one inside the other'],'No common outcome ; They cannot happen together'))
D={'even':[2,4,6],'odd':[1,3,5],'more than 4':[5,6],'less than 4':[1,2,3],'more than 2':[3,4,5,6],'a multiple of 3':[3,6],'at least 4':[4,5,6],'at most 2':[1,2]}
@P(1,1,'Write the event',5)
def a(r):
    k=r.choice(list(D));o=[list(x) for x in D.values() if x!=D[k]]+[[4],[1,2,3,4]];return text(f'We roll a die. A = “{k}”. A = ?',st(D[k]),[st(x) for x in r.sample(o,3)],['Ω = {1, 2, 3, 4, 5, 6}',f'Keep the numbers that are {k}: {st(D[k])}'])
def two(r):
    while 1:
        A,B=sorted(r.sample(range(1,10),r.choice([4,5]))),sorted(r.sample(range(1,10),r.choice([3,4])))
        I=[x for x in A if x in B]
        if 1<=len(I)<len(B) and len(I)<len(A)-1 and len(set(A+B))<9:return A,B,I
@P(1,2,'',6)
def a(r):
    A,B,I=two(r);U=sorted(set(A+B));OA=[x for x in A if x not in B];OB=[x for x in B if x not in A];W=list(range(1,10));NO=[x for x in W if x not in U];o=sorted(OA+OB)
    q,c,s=r.choice([(AU,U,'Put all together, no repeats'),(AN,I,'Keep what is in the two sets'),(AB,OA,'In A, not in B'),(BA,OB,'In B, not in A'),(r'$\bar{A}$',[x for x in W if x not in A],'All of Ω that is not in A'),(NU,NO,'Not in A and not in B'),(ON,o,'In only one of the two sets')])
    return text(f'Ω = {{1, 2, …, 9}}. A = {st(A)}, B = {st(B)}.<br>{q} = ?',st(c),[st(x) for x in r.sample([U,I,OA,OB,NO,o,[x for x in W if x not in A]],7) if x!=c],[s,f'{q} = {st(c)}'])
@P(1,2,'',4)
def a(r):
    m,c,s=r.choice(R);return text(f'Which drawing is {c}?',V(m),[V(x[0]) for x in r.sample([x for x in R if x[0]!=m],3)],[s])
@P(1,2,'',4)
def a(r):
    a,b,c,d=[r.randint(2,12) for _ in range(4)];q,v,s=r.choice([(AU,a+b+c,f'{a} + {b} + {c}'),(AB,a,'Only the left part'),(NU,d,'Only the outside'),(ON,a+c,f'{a} + {c}, no middle'),('$A$',a+b,f'{a} + {b}: the middle is in A too'),(NA,c+d,f'{c} + {d}'),(NN,a+c+d,f'All but the middle: {a} + {c} + {d}')])
    return num(f'The numbers say how many outcomes are in each part. $\\text{{card}}({q.strip('$')})$ = ?[[W n{a},{b},{c},{d} 0]]'.replace('$)','$ )'),v,[a+b,b+c,a,c,a+b+c,d],[s,f'= {v}'])
F(1,2,'',('$\\overline{A\\cup B}$ is equal to:',r'$\bar{A}\cap\bar{B}$',[r'$\bar{A}\cup\bar{B}$',AN,AU],'The bar changes the sign ; ∪ becomes ∩'),('$\\overline{A\\cap B}$ is equal to:',r'$\bar{A}\cup\bar{B}$',[r'$\bar{A}\cap\bar{B}$',AU,AN],'The bar changes the sign ; ∩ becomes ∪'),('$A\\cup\\bar{A}$ = ?','Ω',['∅','A','$\\bar{A}$'],'A or not A: always true ; It is all of Ω'),('$A\\cap\\bar{A}$ = ?','∅',['Ω','A','$\\bar{A}$'],'A and not A together: impossible'),('$B\\subset A$ (B is inside A). $A\\cup B$ = ?','A',['B','∅','Ω'],'B is already in A ; Nothing new: A'),('$B\\subset A$ (B is inside A). $A\\cap B$ = ?','B',['A','∅','Ω'],'The common part is all of B'))
F(1,3,'',('$A\\subset B$ means:','if A happens, then B happens',['if B happens, then A happens','A and B never happen together','A and B are equal'],'A is inside B ; Every outcome of A is in B'),('Die. A = {2, 4, 6}. Which event is disjoint from A?','“the number is odd”',['“the number is more than 3”','“the number is 6”','“the number is a multiple of 3”'],'Disjoint: no common number ; Odd = {1, 3, 5}'),('A: “the student plays football”. B: “the student plays tennis”. “The student plays at most one of the two” is:',NN,[NU,AU,ON],'At most one: 0 or 1 ; So not the two together'),('A: “has a car”. B: “has a bike”. “Has a car or a bike, but not the two” is:',ON,[AU,NN,AN],'Only one of them ; Only A, or only B'),('$(A\\cap B)\\cup(A\\cap\\bar{B})$ = ?','A',['B','Ω','∅'],'With B, or without B ; Together: all of A'),('$(A\\cap\\bar{B})\\cap(\\bar{A}\\cap B)$ = ?','∅',['Ω',AN,ON],'Only A and only B at the same time: impossible'),('Find the mistake.<br>① not (A or B)<br>② = (not A) or (not B)<br>③ = $\\bar{A}\\cup\\bar{B}$','step ②',['step ①','step ③ only','no mistake'],'The bar changes “or” to “and” ; It is (not A) <b>and</b> (not B)'))
@P(1,3,'',5)
def a(r):
    a,b,c,d=[r.randint(3,14) for _ in range(4)];n=a+b+c+d;x,y=a+b,b+c
    q,v,s=r.choice([('card('+AU.replace('$','')+')',a+b+c,[f'{x} + {y} − {b} = {a+b+c}']),('how many are in neither A nor B',d,[f'Union: {x} + {y} − {b} = {a+b+c}',f'{n} − {a+b+c} = {d}']),('how many are in only one of them',a+c,[f'Only A: {x} − {b} = {a}',f'Only B: {y} − {b} = {c}',f'{a} + {c} = {a+c}'])])
    q=q if q[0]=='h' else '$\\text{card}(A\\cup B)$';return num(f'card(Ω) = {n}, card(A) = {x}, card(B) = {y}, card(A ∩ B) = {b}. Find {q}.',v,[x+y,a+b+c,d,a+c,n-x],s)
@P(1,3,'',5)
def a(r):
    a,b,c=[r.randint(3,14) for _ in range(3)];x,y,u=a+b,b+c,a+b+c;return num(f'card(A) = {x}, card(B) = {y} and $\\text{{card}}(A\\cup B)={u}$. How many outcomes are in the two sets?',b,[x+y,u-x,u-y,abs(x-y)],[f'Together: {x} + {y} = {x+y}',f'The middle was counted two times: {x+y} − {u} = {b}'])
@P(1,3,'',3)
def a(r):
    n,x,y=r.choice([(30,2,3),(30,2,5),(24,3,4),(40,4,5),(36,2,3),(50,2,5),(60,3,5)]);A={i for i in range(1,n+1) if i%x==0};B={i for i in range(1,n+1) if i%y==0};q,S,s=r.choice([('A or B',A|B,f'{len(A)} + {len(B)} − {len(A&B)}'),('A and B',A&B,f'Multiples of {x*y}'),('only A',A-B,f'{len(A)} − {len(A&B)}'),('neither A nor B',set(range(n))-{0}|{n},'')])
    if q[0]=='n':S={i for i in range(1,n+1)}-A-B;s=f'{n} − {len(A|B)}'
    return num(f'Ω = {{1, 2, …, {n}}}. A: multiples of {x}. B: multiples of {y}. How many numbers are in “{q}”?',len(S),[len(A)+len(B),len(A),len(B),len(A|B),len(A-B)],[f'card(A) = {len(A)}, card(B) = {len(B)}, common: {len(A&B)}',f'{s} = {len(S)}' if '−' in s else f'{s}: {len(S)}'])
# ---------------- 2 Counting
@P(2,1,'n!',3)
def a(r):
    n=r.randint(3,7);return num(f'{n}! = ?',f_(n),[n*n,n*(n+1)//2,f_(n-1),f_(n)//2],[f'{n}! = '+' × '.join(map(str,range(n,0,-1))),f'= {f_(n)}'])
@P(2,1,'Simplify',4)
def a(r):
    n,k=r.randint(5,15),r.choice([1,2,2]);c=perm(n,k);return num(f'$\\f{{{n}!}}{{{n-k}!}}$ = ?',c,[k if k>1 else n-1,n,n*n,n*(n-1),n+n-1],['Write the top until you see the bottom',f'{n}! = '+' × '.join(str(n-i) for i in range(k))+f' × {n-k}!',f'Simplify: {c}'])
@P(2,1,'nPr',3)
def a(r):
    n,k=r.randint(4,9),r.choice([2,2,3]);return num(npr(n,k)+' = ?',perm(n,k),[n**k,n*k,perm(n,k)//f_(k),perm(n,k-1)],[f'{k} boxes, one less each time',' × '.join(str(n-i) for i in range(k))+f' = {perm(n,k)}'])
@P(2,1,'With repetition',3)
def a(r):
    n,k=r.choice([(3,2),(4,2),(5,2),(6,2),(3,3),(4,3),(5,3),(2,4),(7,2)]);return num(f'{n} different letters. How many words of {k} letters, with repetition?',n**k,[perm(n,k),n*k,k**n,n**k-n],[f'{k} boxes, {n} choices in each',f'${n}^{k}={n**k}$'])
@P(2,1,'No repetition',3)
def a(r):
    n,k=r.choice([(4,2),(5,2),(6,2),(4,3),(5,3),(6,3),(7,2)]);return num(f'{n} different letters. How many words of {k} letters, with no repetition?',perm(n,k),[n**k,n*k,f_(n),f_(k)],[f'{k} boxes, one less each time',' × '.join(str(n-i) for i in range(k))+f' = {perm(n,k)}'])
F(2,1,'Which rule?',('0! = ?','1',['0','it does not exist','10'],'We decide: 0! = 1 ; 1! = 1 too'),('5 different books in a line. The number of ways:','5!',['5²','$5^5$','5 × 2'],'All the objects, no repetition: n!'),('“With replacement” means:','with repetition',['no repetition','all the objects','order is not important'],'We put it back: it can come again'),('r objects from n, in order, no repetition:','$\\f{n!}{(n-r)!}$',['$n^r$','$n!$','$\\f{n!}{r}$'],'This is nPr'))
@P(2,2,'',3)
def a(r):
    n=r.randint(5,12);w=r.choice([('a president and a vice president',2),('a president, a vice president and a secretary',3),('a first, a second and a third prize',3)]);k=w[1];return num(f'{n} people. We give {w[0]}. One person cannot take two. How many ways?',perm(n,k),[n**k,n*k,perm(n,k)//f_(k)],['No repetition: one less each time',' × '.join(str(n-i) for i in range(k))+f' = {perm(n,k)}'])
@P(2,2,'',3)
def a(r):
    n,k=r.randint(4,7),r.choice([2,3]);c=n*(n+1)**(k-1);return num(f'Digits {st(range(n+1))}, with repetition. How many numbers of {k} digits?',c,[(n+1)**k,n*perm(n,k-1),perm(n+1,k),n**k],['The first digit is not 0',f'First: {n} choices. Then {n+1} each time',' × '.join([str(n)]+[str(n+1)]*(k-1))+f' = {c}'])
@P(2,2,'',3)
def a(r):
    n,k=r.randint(4,7),r.choice([2,3]);c=n*perm(n,k-1);assert c==sum(1 for p in permutations(range(n+1),k) if p[0]);return num(f'Digits {st(range(n+1))}, no repetition. How many numbers of {k} digits?',c,[perm(n+1,k),n*(n+1)**(k-1),perm(n,k)],[f'First digit: not 0, so {n} choices',f'Then 0 is possible, but one digit is out: {n}',' × '.join([str(n)]+[str(n-i) for i in range(k-1)])+f' = {c}'])
@P(2,2,'',3)
def a(r):
    a,b,m=r.randint(3,6),r.randint(2,5),r.randint(2,4);return num(f'{a} shirts, {b} trousers, {m} pairs of shoes. How many ways to choose one of each?',a*b*m,[a+b+m,a*b+m,a*b,a*b*m+m],['One box for each choice',f'{a} × {b} × {m} = {a*b*m}'])
@P(2,2,'',3)
def a(r):
    l,d=r.choice([(3,4),(4,5),(5,3),(2,6),(4,3),(5,6)]);z=r.random()<.5;c=l*(d*d if z else d*(d-1));return num(f'A code: one letter (from {l}), then 2 digits (from {d}), {"the digits can repeat" if z else "2 different digits"}. How many codes?',c,[l*d*d,l*d*(d-1),l+d+d,l*d*2],[f'Letter: {l}',f'Digits: {d} × {d if z else d-1}',f'Multiply: {c}'])
@P(2,2,'',3)
def a(r):
    n=r.choice([5,6,7]);m=r.choice([5,6]);w=f_(n)//m if f_(n)%m==0 else 0;assert w;return num(f'{n} students make a new line every day. A school week has {m} days. How many weeks for all the lines?',w,[f_(n),n*m,f_(n-1)+1,f_(n)//(m*2)],[f'All the lines: {n}! = {f_(n)}',f'{m} each week: {f_(n)} ÷ {m} = {w}'])
F(2,2,'',('Find the mistake: numbers of 3 digits with {0, 1, 2, 3}, with repetition.<br>① first box: 4<br>② other boxes: 4 and 4<br>③ multiply','step ①',['step ②','step ③','no mistake'],'The first digit cannot be 0 ; So 3 × 4 × 4 = 48'),('Which one is the biggest?','$6^3$',[npr(6,3),'5!','6 × 3'],'6³ = 216 ; 6P3 = 120, 5! = 120, 6 × 3 = 18'))
@P(2,3,'',4)
def a(r):
    n=r.randint(4,12);return num(f'$_{{n}}P_{{2}}={n*(n-1)}$. n = ?',n,[n-1,n+1,n*(n-1)//2],['n(n − 1) = '+str(n*(n-1)),f'Two numbers that follow: {n} × {n-1}'],'$n=$')
@P(2,3,'',4)
def a(r):
    n=r.choice([5,6,7]);d=r.randint(2,n-2);e=r.randint(1,n-1);T=d*1000+e*10;c=(d-1)*(n+1)**3+e*(n+1);assert c==sum(1 for p in product(range(n+1),repeat=4) if p[0] and int(''.join(map(str,p)))<T)
    return num(f'Digits {st(range(n+1))}, with repetition. How many numbers of 4 digits are less than {T}?',c,[d*e*(n+1),(d-1)*(n+1)**3,d*(n+1)**3,c+(n+1)],[f'First digit less than {d} (not 0): {d-1} × {n+1}³ = {(d-1)*(n+1)**3}',f'First digit {d}: then 0, then less than {e}: 1 × {e} × {n+1} = {e*(n+1)}',f'Add: {c}'])
@P(2,3,'',4)
def a(r):
    n=r.choice([4,5,6,7]);k=r.choice([2,3]);D=range(1,n+1);t=r.choice(['even','odd']);E=[x for x in D if x%2==(t=='odd')];rep=r.random()<.5;c=len(E)*(n**(k-1) if rep else perm(n-1,k-1));return num(f'Digits {st(D)}, {"with" if rep else "no"} repetition. How many {t} numbers of {k} digits?',c,[n**k,perm(n,k),len(E)*k,len(E)*n**(k-1),len(E)*perm(n-1,k-1)],[f'Start with the last box: {st(E)}, {len(E)} choices',f'The other boxes: {" × ".join(str(n if rep else n-1-i) for i in range(k-1))}',f'Multiply: {c}'])
@P(2,3,'',4)
def a(r):
    n,k=r.choice([(4,3),(5,3),(6,3),(5,2),(6,2),(4,4),(5,4)]);c=n**k-perm(n,k);return num(f'{n} different letters, words of {k} letters. How many words have <b>at least one</b> repeated letter?',c,[n**k,perm(n,k),n*k,n],[f'All: ${n}^{k}={n**k}$',f'With no repetition: {perm(n,k)}',f'{n**k} − {perm(n,k)} = {c}'])
F(2,3,'',('$\\f{(n+1)!}{n!}$ = ?','n + 1',['n','1','(n + 1)n'],'(n + 1)! = (n + 1) × n!'),('$\\f{n!}{(n-2)!}$ = ?','n(n − 1)',['n − 2','2','n(n − 2)'],'n! = n(n − 1)(n − 2)!'),('$_{n}P_{n}$ = ?','n!',['1','n','$n^n$'],'n!/(n − n)! = n!/0! ; 0! = 1'),('n! = 6 × (n − 1)!. n = ?','6',['5','7','3'],'n! = n × (n − 1)! ; So n = 6'))
