# lesson pages, same text format as the other lessons
A,B,U,N,O=r'A',r'B',r'\cup ',r'\cap ',r'\Omega'
MD={}
def L(k,t):MD['math-9-%d'%k]=[l for l in t.strip().split('\n') if l]
L(1,r'''
# The words
We roll a die. This is a **random experiment** (a trial).
| Outcome || one result, like 4
| Universe Ω || all the outcomes: Ω = {1, 2, 3, 4, 5, 6}
| Event || a set of outcomes, like “even” = {2, 4, 6}
| Simple event || only one outcome, like {5}
| card(A) || how many outcomes in A
| Ω: sure event || it always happens
| ∅: impossible event || it never happens
# Two events A and B
Tap each one. Look at the colored part.
@ venn
# Words and symbols
| or, at least one || $A\cup B$
| and, both || $A\cap B$
| not A || $\bar{A}$
| only A || $A\cap\bar{B}$
| neither A nor B || $\bar{A}\cap\bar{B}$
| only one || $(A\cap\bar{B})\cup(\bar{A}\cap B)$
# The bar changes the sign
= \overline{A\cup B}=\bar{A}\cap\bar{B}
= \overline{A\cap B}=\bar{A}\cup\bar{B}
! The long bar cuts: ∪ becomes ∩, and ∩ becomes ∪.
# Disjoint events
[[W dis 0]]
A and B cannot happen together. We also say **incompatible** or **mutually exclusive**.
= A\cap B=\varnothing
# B inside A
[[W sub 0]]
$B\subset A$: if B happens, then A happens.
= A\cap B=B\qquad A\cup B=A
# Example
Die. A = “even” = {2, 4, 6}. B = “more than 3” = {4, 5, 6}.
- And: in the two sets || A\cap B=\{4,6\}
- Or: put all together, no repeats || A\cup B=\{2,4,5,6\}
- Not A: the rest of Ω || \bar{A}=\{1,3,5\}
- Only A: in A, not in B || A\cap\bar{B}=\{2\}
''')
L(2,r'''
# Factorial
= n!=n(n-1)(n-2)\cdots×2×1
= 6!=6×5×4×3×2×1=720
= 0!=1!=1
n! = the number of ways to put n different objects in a line.
# Simplify
Stop when you see the bottom.
= \f{6!}{4!}=\f{6×5×4!}{4!}=6×5=30
# The boxes
Draw one box for each choice. Write how many possibilities. Multiply.
@ boxs
# Two rules
We choose r objects from n, and **the order is important**.
| With repetition || $n^r$
| No repetition || $_{n}P_{r}=\f{n!}{(n-r)!}$
| All n objects, no repetition || $n!$
“With replacement” = with repetition. “Without replacement” = no repetition.
# Example 1: words
Letters m, a, i, s, o, n. Words of 2 letters (with or without a meaning).
- With repetition || 6×6=6^2=36
- No repetition || _{6}P_{2}=6×5=30
# Example 2: president and vice president
6 people. One president and one vice president.
- One person cannot take the 2 jobs: no repetition || 6×5=30
# Example 3: numbers
Digits 0, 1, 2, 3, 4, 5, 6. Numbers of 4 digits, with repetition.
[[W x_,_,_,_;6,7,7,7 0]]
! The first digit is not 0. So 6 choices, not 7.
- Total || 6×7^3=2058
How many are less than 4030? Cut into two cases:
- First digit 1, 2 or 3: the rest is free || 3×7×7×7=1029
- First digit 4: then 0, then 0, 1 or 2, then any digit || 1×1×3×7=21
- Add the two cases || 1029+21=1050
''')
L(3,r'''
# People in a line
20 students in a line: 20! ways.
# Together = one block
3 girls, 4 boys, 5 teachers sit in a line. Each group stays together.
- 3 blocks: put the blocks in order || 3!
- Then order the people inside each block || 3!×4!×5!
- Multiply || 3!×3!×4!×5!
# Some together, some free
Girls together, boys together, teachers free.
- Girls: 1 block. Boys: 1 block. Teachers: 5 blocks. Total 7 || 7!
- Inside the blocks || 3!×4!
- Multiply || 7!×3!×4!
! A free person counts as one block. Do not forget to order inside each group.
All free: 3 + 4 + 5 = 12 people, so 12!
# One boy, one girl, one boy…
4 boys and 3 girls, boy beside girl. There is one more boy, so a boy starts.
[[W xb,g,b,g,b,g,b;4,3,3,2,2,1,1 0]]
= 4!×3!=144
! Same number (3 boys and 3 girls): a boy or a girl can start. Multiply by 2.
# Anagrams
Anagram: the same letters in another order.
- ZIAD: 4 different letters || 4!=24
- DALAL: 5 letters, 2 A and 2 L || \f{5!}{2!×2!}=30
- DALALOULA: 9 letters, 3 A and 3 L || \f{9!}{3!×3!}=10080
Divide by the factorial of each repeated letter.
# An anagram that ends with A
[[W x_,_,_,A;3,2,1,1 0]]
- ZIAD: A is fixed, 3 letters stay || 3!=6
- DALAL: A is fixed, D, A, L, L stay || \f{4!}{2!}=12
''')
L(4,r'''
# The formula
= P(A)=\f{\text{good outcomes}}{\text{all outcomes}}
= P(A)=\f{\text{card}(A)}{\text{card}(\Omega)}
This is for a fair experiment: all the outcomes have the same chance (**equiprobable**).
| Always || $0≤P(A)≤1$
| Sure event || $P(\Omega)=1$
| Impossible event || $P(\varnothing)=0$
| All the outcomes together || the sum is 1
# The rules
| Not A || $P(\bar{A})=1-P(A)$
| A or B || $P(A)+P(B)-P(A\cap B)$
| Only A || $P(A)-P(A\cap B)$
| Neither A nor B || $1-P(A\cup B)$
| Only one || $P(A)+P(B)-2P(A\cap B)$
! Why − P(A ∩ B)? The middle part is in A and in B: we counted it two times.
If A and B are disjoint, $P(A\cap B)=0$, so $P(A\cup B)=P(A)+P(B)$.
# Move the numbers
@ rule4
# Example: two soaps
45% of the students use soap A, 30% use B, 10% use both.
- At least one || P(A\cup B)=0.45+0.3-0.1=0.65
- None || 1-0.65=0.35
- Only A || 0.45-0.1=0.35
- Only one || 0.35+0.2=0.55
# Example: a die that is not fair
Each even number has 2 times the chance of each odd number. A = {1, 3, 4}.
- Odd: a. Even: 2a. The sum is 1 || a+2a+a+2a+a+2a=1
- So || 9a=1,\quad a=\f{1}{9}
- 1 and 3 are odd, 4 is even || P(A)=\f{1}{9}+\f{1}{9}+\f{2}{9}=\f{4}{9}
! Not fair: do not use 3/6.
''')
L(5,r'''
# Put it back or keep it out?
| With replacement || we put it back: the numbers do not change
| Without replacement || we keep it out: one less
@ draw2
# How to read the tree
- Along a path: multiply
- Different paths: add
# Example: fish
A pond has 40 fish: 8 carps (C), 12 trouts (T) and 20 red fish (R). We take 2, one after the other, without replacement.
[[W tC8,T12,R20 0]]
- All the outcomes || 40×39=1560
- A: no carp. 32 fish are not carps || 32×31=992
- B: at least one carp = not A || 1560-992=568
- C: one carp and one trout. Two orders: CT and TC || 8×12+12×8=192
! “At least one” is long. Do 1 − P(none).
# Example: ties
3 red, 2 black, 2 white. We take 3 ties, one after the other, with replacement.
- All || 7×7×7=343
- Same color: RRR or BBB or WWW || \f{3^3+2^3+2^3}{7^3}=\f{43}{343}
- 3 different colors: R, B, W in 3! orders || \f{(3×2×2)×3!}{7^3}=\f{72}{343}
- Not 3 different colors || 1-\f{72}{343}=\f{271}{343}
! “Not 3 different colors” is not “same color”. RRB is not 3 different colors, and it is not the same color.
''')
L(6,r'''
# Read the table
100 students. First, write the totals.
[[W bBoy,Girl;Black,Brown,Blue;24,22,9;26,18,1 0]]
One student:
- A boy: total of the line || P(\text{boy})=\f{55}{100}
- Blue eyes: total of the column || P(\text{blue})=\f{10}{100}
- A girl and blue eyes: the cell || P(\text{girl}\cap\text{blue})=\f{1}{100}
# Given that
“Given that” makes the group smaller. Its total goes to the bottom.
= P(A/B)=\f{\text{card}(A\cap B)}{\text{card}(B)}
= P(A/B)=\f{P(A\cap B)}{P(B)}
- Given a boy: only the 55 boys. Black eyes? || P(\text{black}/\text{boy})=\f{24}{55}
- Given brown eyes: only the 40. A boy? || P(\text{boy}/\text{brown})=\f{22}{40}
! P(black / boy) is not P(boy / black). Look at what is given.
# Two students
We choose 2 students, one after the other, without replacement. All: 100 × 99.
- Same sex: 2 boys or 2 girls || \f{55×54+45×44}{100×99}
- Same eye color || \f{50×49+40×39+10×9}{100×99}
- Given 2 girls, same color. Only the girls || \f{26×25+18×17+1×0}{45×44}
- Same color and same sex: use the 6 cells
- Boys || 24×23+22×21+9×8=1086
- Girls || 26×25+18×17+1×0=956
- Add, then divide || \f{1086+956}{100×99}=\f{2042}{9900}
- Same color, different sex: 2 orders || \f{2(24×26+22×18+9×1)}{100×99}
Check: same color = (same color, same sex) + (same color, different sex).
''')
