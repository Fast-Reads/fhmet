UNIT={'k':20,'n':'Space','l':['Lines and planes','Orthogonal lines, line ⊥ plane','Angles and perpendicular planes','Mediator plane and proofs']}
RN={'dr':'How to draw','dp':'What makes a plane','rl':'Two lines','lp':'A line and a plane','pp':'Two planes','@llE':'Two lines','@lpE':'A line and a plane','@ppC':'Two planes','@ppP':'Two planes',
'od':'Orthogonal lines','ld':'Line ⊥ plane','pr':'Properties','@orE':'Orthogonal lines','@pE':'Line ⊥ plane','al':'Angle of two lines','ap':'Angle of a line and a plane','a2':'Angle of two planes','p2':'Perpendicular planes','@aL':'Angle of two lines','@aP':'Angle of a line and a plane','@ppO':'Perpendicular planes','@nP':'Angle of a line and a plane',
'me':'Mediator plane','cp':'Common perpendicular','te':'Tetrahedron','ax':'Axis of a circle','@mE':'Mediator plane','@cP':'Common perpendicular','@vT':'Tetrahedron'}
TG={'rl':'llE','lp':'lpE','od':'orE','ld':'pE','al':'aL','ap':'aP','a2':'nD','p2':'ppO','me':'mE','cp':'cP'}
QS={}
QS['math-20-1']=[("""
dr | In a space figure, a hidden line is drawn: | with dashes | in full ; in red ; we do not draw it | Rule 4: hidden lines are dashed
dr | Two lines are parallel in space. In the drawing they are: | parallel | perpendicular ; dashed ; always the same length | Rule 1: parallel lines stay parallel
dr | Which plane keeps its real shape and angles in the drawing? | the frontal plane | the base ; the side plane ; no plane | Rule 2: all the details of the frontal plane are respected
dp | How many planes contain 3 points that are not on one line? | 1 | 0 ; 2 ; infinitely many | 3 non-collinear points make one and only one plane
dp | Which one does <b>not</b> always make one plane? | 3 points | 2 parallel lines ; 2 intersecting lines ; a line and a point not on it | If the 3 points are on one line, infinitely many planes contain them ; We need 3 <b>non-collinear</b> points
dp | A and B are in the plane (P). The line (AB) is: | inside (P) | parallel to (P), outside it ; cutting (P) in one point ; perpendicular to (P) | Two points of the line are in (P) ; So the whole line is in (P)
lp | The line (d) and the plane (P):[[S lc 0]] | (d) cuts (P) in one point | (d) // (P) ; (d) ⊂ (P) ; no common point | They have one common point, I
lp | The line (d) and the plane (P):[[S lp 0]] | (d) // (P) | (d) ⊂ (P) ; (d) cuts (P) ; two common points | (d) is over the plane, no common point
lp | The line (d) and the plane (P):[[S li 0]] | (d) ⊂ (P) | (d) // (P), outside it ; (d) cuts (P) in one point ; (d) ⊥ (P) | The whole line is in the plane
pp | Two different planes have a common point. They cut in: | a line | one point only ; two points ; a circle | Like two pages of an open book: they cut in a line
""",[('llE',5),('lpE',5)]),("""
dp | How many planes contain a given line (d)? | infinitely many | 1 ; 2 ; 0 | Like the pages of a book around its spine
rl | Two lines have no common point. They are: | parallel or skew | always parallel ; always skew ; always perpendicular | In a plane: parallel ; In space there is one more case: skew
rl | Coplanar lines are lines that are: | in one plane | always parallel ; always perpendicular ; never in one plane | Coplanar = in the same plane ; They are parallel or they cut each other
rl | Tetrahedron ABCD. (AB) and (CD) are:[[S t:AB.r,CD.b 0]] | skew | parallel ; cutting each other ; perpendicular at a point | If one plane contained them, A, B, C, D would be in one plane ; But a tetrahedron is not flat
pp | (P) // (Q). A third plane cuts them in two lines. The two lines are: | parallel | skew ; perpendicular ; the same line | They are in the third plane ; They have no common point, because (P) and (Q) have none
""",[('llF',5),('lpF',4),('ppC',4),('ppP',2)]),("""
lp | (d) // (P). A line of (P) is, with (d): | parallel or skew | always parallel ; always skew ; cutting (d) | No common point, because (d) does not touch (P) ; The direction can be the same or not
lp | (d) // (P) and (d) // (Q), and (P) cuts (Q) in (D). Then: | (d) // (D) | (d) ⊥ (D) ; (d) cuts (D) ; (d) and (D) are skew | A line parallel to two intersecting planes is parallel to their common line
rl | (a) // (b). A plane cuts (a) in one point. Then the plane: | cuts (b) too | is parallel to (b) ; contains (b) ; does not touch (b) | (a) and (b) have the same direction ; If one goes through the plane, the other goes through too
dp | 4 points are not in one plane. How many planes contain 3 of them? | 4 | 1 ; 3 ; 6 | It is a tetrahedron: ABC, ABD, ACD, BCD
rl | Find the mistake.<br>① (AB) and (CG) do not cut<br>② So they are parallel<br>③ So one plane contains them[[S c:AB.r,CG.b 0]] | step ② | step ① ; step ③ only ; no mistake | No common point is not enough ; They have different directions: skew
lp | Pyramid SABCD, ABCD is a square. (AB) and the plane (SCD):[[S p:SCD.y,AB.r 0]] | parallel | (AB) cuts (SCD) ; (AB) is in (SCD) ; perpendicular | (AB) // (CD) and (CD) is in (SCD) ; So (AB) // (SCD)
pp | Pyramid SABCD, ABCD is a square. (SAB) and (SCD) cut in: | the line through S parallel to (AB) | the point S only ; (SO), O the center of the base ; they do not cut | S is in the two planes ; (AB) // (CD), so the common line is parallel to them
pp | Pyramid SABCD, O is the center of ABCD. (SAC) and (SBD) cut in:[[S p:SAC.y,SBD.b 0]] | (SO) | the point S only ; (AC) ; (BD) | S is in the two planes ; O is on (AC) and on (BD): it is in the two planes too
rl | Tetrahedron ABCD. I is the midpoint of [AB] and J of [AC]. (IJ) and the plane (BCD): | parallel | (IJ) cuts (BCD) ; (IJ) is in (BCD) ; perpendicular | Midpoint theorem: (IJ) // (BC) ; (BC) is in (BCD), so (IJ) // (BCD)
""",[('llF',3),('lpF',3),('ppC',3),('ppP',3)])]
QS['math-20-2']=[("""
od | Two lines are orthogonal when their angle is: | 90° | 0° ; 45° ; 180° | Definition: the angle is right
od | "Orthogonal" and "perpendicular" for two lines. Perpendicular lines also: | cut each other | are skew ; are parallel ; are in different planes | Orthogonal: right angle, they may not cut ; Perpendicular: right angle and they cut
ld | (d) ⊥ (P). Then (d) is orthogonal to: | every line of (P) | only one line of (P) ; only two lines of (P) ; only the lines through its foot | This is the definition
ld | To prove (d) ⊥ (P), it is enough that (d) is orthogonal to: | two intersecting lines of (P) | one line of (P) ; two parallel lines of (P) ; one point of (P) | The two lines must cut each other: they make the plane
pr | (d) ⊥ (P) and (d′) ⊥ (P). Then: | (d) // (d′) | (d) ⊥ (d′) ; (d) and (d′) are skew ; (d) cuts (d′) | Like two columns on the floor
pr | (d) // (d′) and (P) ⊥ (d). Then: | (P) ⊥ (d′) | (P) // (d′) ; (P) contains (d′) ; we cannot know | A plane ⊥ to one of two parallel lines is ⊥ to the other
pr | (P) // (Q) and (d) ⊥ (P). Then: | (d) ⊥ (Q) | (d) // (Q) ; (d) ⊂ (Q) ; we cannot know | A line ⊥ to one of two parallel planes is ⊥ to the other
pr | (P) ⊥ (d) and (Q) ⊥ (d), (P) and (Q) different. Then: | (P) // (Q) | (P) ⊥ (Q) ; they cut in (d) ; we cannot know | Like the floor and the ceiling with one column
pr | Through a point A, how many planes are ⊥ to a line (d)? | 1 | 0 ; 2 ; infinitely many | One and only one
pr | (a) // (b) and (c) is orthogonal to (a). Then (c) and (b) are: | orthogonal | parallel ; always skew ; at 45° | A line orthogonal to one of two parallel lines is orthogonal to the other
""",[('orE',5),('pE',5)]),("""
pr | Through a point A of (P), how many lines are ⊥ to (P)? | 1 | 0 ; 2 ; infinitely many | One and only one
pr | Through a point A of a line (d), how many lines are ⊥ to (d) in space? | infinitely many | 1 ; 2 ; 0 | All the lines through A in the plane ⊥ to (d)
ld | (d) is orthogonal to two <b>parallel</b> lines of (P). Then: | we cannot say (d) ⊥ (P) | (d) ⊥ (P) ; (d) // (P) ; (d) ⊂ (P) | Two parallel lines give only one direction ; We need two intersecting lines
pr | (P) ⊥ (d) at A. A line passes through A and is ⊥ to (d). This line is: | in (P) | parallel to (P), outside it ; ⊥ to (P) ; anywhere | Property: all the lines ⊥ to (d) at A are in (P)
ld | (SA) ⊥ (ABC). Which one is true?[[S k:ABC.y,SA.r 0]] | (SA) ⊥ (BC) | (SB) ⊥ (AB) ; (SC) ⊥ (AC) ; (SB) ⊥ (SC) | (SA) ⊥ (ABC) and (BC) is in (ABC) ; So (SA) is orthogonal to (BC)
""",[('orE',3),('orF',5),('pD',4),('pL',4)]),("""
od | In space, (a) ⊥ (c) and (b) ⊥ (c). Then (a) and (b) are: | we cannot know | always parallel ; always perpendicular ; always skew | In a plane they are parallel. In space, no ; Cube: (AB) and (AD) are both ⊥ to (AE), but they cut
kt | (SA) ⊥ (ABC) and ABC has a right angle at B. Then (BC) ⊥:[[S k:SAB.y,BC.r 0]] | (SAB) | (SAC) ; (SBC) ; (ABC) | (BC) ⊥ (AB): right angle at B ; (BC) ⊥ (SA): (SA) ⊥ (ABC) ; Two intersecting lines of (SAB)
kt | (SA) ⊥ (ABC) and ABC has a right angle at B. The triangle SBC has a right angle at: | B | S ; C ; no right angle | (BC) ⊥ (SAB) ; (SB) is in (SAB), so (BC) ⊥ (SB)
kt | (BC) ⊥ (SAB) and (AH) ⊥ (SB), H on (SB). Then (AH) ⊥:[[S k:AH.r,SBC.y,^AHB 0]] | (SBC) | (ABC) ; (SAB) ; (SAC) | (AH) is in (SAB), so (AH) ⊥ (BC) ; (AH) ⊥ (SB) ; (SB) and (BC) cut in (SBC)
cu | Cube. To prove (EF) ⊥ (ED), the best plane is:[[S c:EF.r,ED.b 0]] | (EHA) | (EFG) ; (BDE) ; (ABC) | (EF) ⊥ (EH) and (EF) ⊥ (EA), so (EF) ⊥ (EHA) ; (ED) is in (EHA), so (EF) ⊥ (ED)
cu | Cube. (DE) ⊥ (AH) and (DE) ⊥ (GH). So (DE) ⊥:[[S c:DE.r,AH.b,GH.g 0]] | (AGH) | (ADH) ; (EGH) ; (BDE) | (AH) and (GH) cut at H ; They make the plane (AGH) ; It contains (AG), so (DE) ⊥ (AG)
cu | Cube. (AG) is orthogonal to (BE) and to (DE). Then: | (AG) ⊥ (BDE) | (AG) // (BDE) ; (AG) ⊥ (ABC) ; (AG) ⊂ (BDE) | (BE) and (DE) cut at E ; They make the plane (BDE)
""",[('orF',4),('pD',5),('pL',4)])]
QS['math-20-3']=[("""
al | The angle of two skew lines (d) and (d′) is the angle of: | two lines parallel to them, through one point | their projections on any plane ; their common perpendicular and (d) ; there is no angle | We move the lines without turning them ; Then we take the acute angle
al | The angle of two lines is always between: | 0° and 90° | 0° and 180° ; 90° and 180° ; 0° and 45° | We take the acute angle
ap | The angle of (d) and (P) is:[[S an 0]] | ∠HIA | ∠IAH ; ∠AHI ; the angle of (d) and any line of (P) | H is the orthogonal projection of A ; The angle is at I, the common point of (d) and (P)
ap | H is the orthogonal projection of A on (P). It means: | (AH) ⊥ (P) and H is in (P) | (AH) // (P) ; H is the midpoint of [IA] ; AH = IH | We go down from A with a right angle
ap | (d) // (P). Their angle is: | 0° | 90° ; 45° ; 180° | (d) and its projection have the same direction
ap | (d) ⊥ (P). Their angle is: | 90° | 0° ; 45° ; 180° | By definition of ⊥
a2 | (P) and (Q) cut in (d). To find their angle, at a point A of (d) we draw:[[S di 0]] | in each plane, the line ⊥ to (d) | in each plane, the line parallel to (d) ; one line ⊥ to (P) ; any line in each plane | One ⊥ to (d) in (P) and one ⊥ to (d) in (Q) ; The angle is between these two lines
p2 | Two planes are ⊥ if one of them contains: | a line ⊥ to the other | a line parallel to the other ; a point of the other ; a line of the other | One line ⊥ to the other plane is enough
p2 | (BC) ⊥ (P). Every plane that contains (BC) is: | ⊥ to (P) | parallel to (P) ; equal to (P) ; at 45° with (P) | It contains a line ⊥ to (P)
""",[('aL',4),('aP',4),('ppO',4)]),("""
p2 | (P) ⊥ (Q). A line of (P) is ⊥ to (Q) when it is: | ⊥ to the common line of (P) and (Q) | parallel to the common line ; any line of (P) ; the common line | Property: in (P), take the line ⊥ to the intersection
p2 | (P) and (Q) are both ⊥ to (R), and they cut in (d). Then: | (d) ⊥ (R) | (d) // (R) ; (d) ⊂ (R) ; we cannot know | Like the corner of two walls: ⊥ to the floor
p2 | (P) // (Q) and (P) ⊥ (R). Then: | (Q) ⊥ (R) | (Q) // (R) ; (Q) = (R) ; we cannot know | (Q) has the same direction as (P)
""",[('aL',3),('aP',3),('nP',5),('nD',4),('ppO',3)]),("""
p2 | (P) ⊥ (R) and (Q) ⊥ (R). Then (P) and (Q) are: | we cannot know | always parallel ; always perpendicular ; always the same | Two walls are ⊥ to the floor ; They can be parallel, or they can cut
p2 | (P) ⊥ (Q). A line (d) is in (P). Then: | we cannot know if (d) ⊥ (Q) | (d) ⊥ (Q) ; (d) // (Q) ; (d) ⊂ (Q) | Only the lines ⊥ to the intersection are ⊥ to (Q)
kt | (SA) ⊥ (ABC), right angle at B. The angle of (SBC) and (ABC) is:[[S k:SBC.b,ABC.y 0]] | ∠SBA | ∠SCA ; ∠ASB ; ∠SCB | The common line is (BC) ; (AB) ⊥ (BC) and (SB) ⊥ (BC) ; So the angle is ∠SBA
kt | (SA) ⊥ (ABC). The angle of (SC) and (ABC) is:[[S k:ABC.y,SC.r 0]] | ∠SCA | ∠SCB ; ∠ASC ; ∠SAC | (SC) cuts the plane at C ; The projection of S is A ; So ∠SCA
ca | Cube of side a. sin of the angle of (AG) and (ABC):[[S c:ABCD.y,AG.r 0]] | $\\f{1}{\\r{3}}$ | $\\f{1}{\\r{2}}$ ; $\\f{\\r{2}}{\\r{3}}$ ; $\\f{1}{2}$ | The projection of G is C, the angle is ∠CAG ; CG = a and AG = a√3 ; sin = CG ÷ AG = 1/√3
ca | Cube of side a. tan of the angle of (AG) and (ABC): | $\\f{1}{\\r{2}}$ | $\\r{2}$ ; $\\f{1}{\\r{3}}$ ; $1$ | CG = a and AC = a√2 ; tan = CG ÷ AC = 1/√2
ca | Cube. The angle of the planes (ABG) and (ABC):[[S c:ABGH.b,ABCD.y 0]] | 45° | 30° ; 60° ; 90° | The common line is (AB) ; (BC) ⊥ (AB) and (BG) ⊥ (AB) ; ∠CBG = 45°, a side and a diagonal of a square
ca | Cube of side a, O is the center of ABCD. tan of the angle of (BDE) and (ABC):[[S c:BDE.b,AO.g,EO.r,O 0]] | $\\r{2}$ | $\\f{1}{\\r{2}}$ ; $1$ ; $\\r{3}$ | The common line is (BD). (AO) ⊥ (BD) and (EO) ⊥ (BD) ; AE = a and AO = a√2 ÷ 2 ; tan = AE ÷ AO = √2
te | Regular tetrahedron. I is the midpoint of [BC]. The angle of (ABC) and (BCD) is:[[S t:AI.r,DI.b,BC.k,I 0]] | ∠AID | ∠ABD ; ∠BAC ; ∠ADI | (AI) ⊥ (BC) and (DI) ⊥ (BC) ; The angle is at I
te | Regular tetrahedron. cos of the angle of two faces: | $\\f{1}{3}$ | $\\f{1}{2}$ ; $\\f{\\r{3}}{2}$ ; $\\f{1}{\\r{3}}$ | H, the foot of A, is the centroid of BCD: IH = DI ÷ 3 ; AI = DI ; cos = IH ÷ AI = 1/3
""",[('nP',4),('nD',4),('aL',3)])]
QS['math-20-4']=[("""
me | The mediator plane of [AB] is ⊥ to (AB) at: | the midpoint of [AB] | A ; B ; any point of (AB) | It passes through the midpoint I ; And it is ⊥ to (AB)
me | M is in the mediator plane of [AB]. Then:[[S me 0]] | MA = MB | MA = AB ; MA ⊥ MB ; M is the midpoint of [AB] | It is the set of the points at the same distance from A and B
me | MA = MB, NA = NB and KA = KB. M, N, K are not on one line. Then (MNK) is: | the mediator plane of [AB] | parallel to (AB) ; a plane that contains (AB) ; we cannot know | The three points are in the mediator plane ; Three non-collinear points: this is the plane
cp | The common perpendicular of two skew lines:[[S cp 0]] | cuts the two lines with right angles | is parallel to the two lines ; cuts only one line ; does not exist | (HH′) is ⊥ to (d) and to (d′), and cuts them
cp | HH′ on the common perpendicular is: | the shortest distance between the two lines | the longest distance between them ; the length of (d) ; always 0 | No other segment between the two lines is shorter
te | A regular tetrahedron has: | 6 equal edges | 4 equal edges ; 8 equal edges ; 12 equal edges | 4 faces, all equilateral ; 6 edges, all equal
te | The volume of a tetrahedron is: | $\\f{1}{3}$ base × height | base × height ; $\\f{1}{2}$ base × height ; $\\f{1}{6}$ base × height | V = base × height ÷ 3
ax | The axis of a circle is the line: | ⊥ to its plane, through its center | in its plane, through its center ; tangent to the circle ; ⊥ to its plane, through a point of the circle | Two conditions: ⊥ and the center
ax | M is on the axis of the circle of ABC. Then: | MA = MB = MC | MA ⊥ MB ; MA = AB ; M is in (ABC) | All the points of the axis are at the same distance from A, B and C
""",[('mE',5),('cP',4),('vT',3)]),("""
te | Regular tetrahedron ABCD. (AD) and (BC) are:[[S t:AD.r,BC.b 0]] | orthogonal | parallel ; perpendicular at a point ; at 60° | I midpoint of [BC]: (BC) ⊥ (AI) and (BC) ⊥ (DI) ; (BC) ⊥ (AID), and (AD) is in it ; They do not cut
te | I is the midpoint of [BC] in a regular tetrahedron. (BC) ⊥:[[S t:AI.r,DI.b,I 0]] | (AID) | (ABD) ; (ACD) ; (BCD) | ABC is equilateral: (AI) ⊥ (BC) ; DBC is equilateral: (DI) ⊥ (BC)
te | Regular tetrahedron. The mediator plane of [BC] contains: | A and D | B and C ; only A ; only D | AB = AC and DB = DC
ax | AB = AC = AD, and H is the projection of A on (BCD). H is, for the triangle BCD: | the center of the circumscribed circle | always the centroid ; always the orthocenter ; the midpoint of [BC] | A is at the same distance from B, C and D ; So A is on the axis of the circle of BCD
ax | Cube of side a. AB = AD = AE = a and GB = GD = GE =[[S c:BDE.y,AG.r 0]] | $a\\r{2}$ | $a$ ; $a\\r{3}$ ; $2a$ | [GB], [GD], [GE] are diagonals of faces
p2 | (BC) ⊥ (AEO). The plane (ABC) is, with (AEO): | perpendicular | parallel ; at 45° ; the same plane | (ABC) contains (BC) ; (BC) ⊥ (AEO), so (ABC) ⊥ (AEO)
""",[('mE',5),('cP',5),('vT',4)]),("""
ax | Cube. To prove that (AG) is the axis of the circle of BDE, we show:[[S c:BDE.y,AG.r 0]] | AB = AD = AE and GB = GD = GE | AB = GB ; (AG) // (BDE) ; AG = BD | A and G are each at the same distance from B, D and E ; Two points of the axis: (AG) is the axis
ax | From (AG) is the axis of the circle of BDE, we get: | (AG) ⊥ (BDE) | (AG) // (BDE) ; (AG) ⊥ (ABC) ; AG = BD | The axis is ⊥ to the plane of the circle
or | (AH) ⊥ (BCD) and (AD) ⊥ (BC). Then (BC) ⊥: | (ADH) | (ABC) ; (BCD) ; (ABH) | (BC) ⊥ (AD): given ; (BC) ⊥ (AH): (AH) ⊥ (BCD) ; Two intersecting lines of (ADH)
or | (BC) ⊥ (ADH), H in (BCD). In the triangle BCD, (DH) is: | the altitude from D | the median from D always ; the bisector from D always ; parallel to (BC) | (DH) is in (ADH), so (BC) ⊥ (DH)
or | (BH) and (DH) are altitudes of BCD. H is: | the orthocenter | the centroid ; the incenter ; the midpoint of [BD] | The altitudes meet at the orthocenter ; Two altitudes are enough
co | In space, (AB) ⊥ (RP) and (BC) ⊥ (RP). Are A, B, C on one line? | not always | always ; never ; only if RP = AB | (AB) and (BC) are in the plane ⊥ to (RP) at B ; They can be different lines ; If A, B, C and (RP) are in one plane, then yes
me | Regular tetrahedron of side a. AI, I the midpoint of [BC], is:[[S t:AI.r,I 0]] | $\\f{a\\r{3}}{2}$ | $\\f{a}{2}$ ; $a\\r{3}$ ; $\\f{a\\r{2}}{2}$ | AIB has a right angle at I, and IB = a/2 ; AI² = a² − a²/4 = 3a²/4
te | Regular tetrahedron of side a. Its height is: | $\\f{a\\r{6}}{3}$ | $\\f{a\\r{3}}{2}$ ; $\\f{a\\r{2}}{2}$ ; $\\f{a\\r{3}}{3}$ | HD = 2/3 of a√3/2 = a√3/3 ; AH² = a² − a²/3 = 2a²/3 ; AH = a√6/3
cp | Regular tetrahedron of side a. I and J are the midpoints of [BC] and [AD]. IJ =[[S t:IJ.r,BC.b,AD.g 0]] | $\\f{a\\r{2}}{2}$ | $\\f{a\\r{3}}{2}$ ; $\\f{a}{2}$ ; $a$ | IA = ID, so (IJ) ⊥ (AD) ; IJ² = IA² − JA² = 3a²/4 − a²/4 = a²/2
cp | In a regular tetrahedron, (IJ) joins the midpoints of [BC] and [AD]. It is: | the common perpendicular of (BC) and (AD) | parallel to (AB) ; the axis of the circle of BCD ; ⊥ to (BCD) | IA = ID: (IJ) ⊥ (AD) ; JB = JC: (IJ) ⊥ (BC)
""",[('mE',5),('cP',5)])]
n=lambda q,v,s,l='',t=None,**k:dict(t='n',q=q,a=[[l,v,t or str(v)]],s=s.split(' ; '),**k)
c_=lambda q,g,b,s:dict(t='c',q=q,o=[[z,1] for z in g.split(' ; ')]+[[z,0] for z in b.split(' ; ')],s=s.split(' ; '))
g_=lambda q,A,B,s:dict(t='g',q=q,A=A.split(' ; '),B=B.split(' ; '),s=s.split(' ; '))
o_=lambda q,l,s:dict(t='o',q=q,l=l.split(' ; '),s=s.split(' ; '))
s_=lambda q,s:dict(t='s',q=q,s=s.split(' ; '))
for p,l in(('EHA','EF'),('AGH','DE'),('BDE','AG')):assert perp(l,p)
WX['math-20-1']=[
g_('Match the position and the way to write it.','(d) is inside (P) ; (d) is parallel to (P) ; (d) cuts (P) at I','(d) ⊂ (P) ; (d) // (P) ; (d) ∩ (P) = {I}','⊂: inside ; //: no common point ; ∩: the common part'),
c_('Tap ALL that make one and only one plane.','3 points not on one line ; 2 intersecting lines ; 2 different parallel lines ; a line and a point not on it','2 skew lines ; 2 points','The 4 ways to make a plane ; Skew lines are never in one plane'),
n('Cube ABCDEFGH. How many edges are parallel to (AB), without [AB]?[[S c:AB.r 0]]',3,'(DC), (EF) and (HG)'),
n('Cube ABCDEFGH. How many edges are on lines skew to (AB)?[[S c:AB.r 0]]',sum(ll('AB',z)=='s' for z in ED),'12 edges: 3 parallel, 4 cut (AB) ; 12 − 1 − 3 − 4 = 4: (CG), (DH), (EH), (FG)'),
c_('Cube ABCDEFGH. Tap ALL the lines parallel to the plane (EFG).[[S c:EFGH.y 0]]','(AB) ; (BC) ; (AC) ; (BD)','(AE) ; (AG) ; (EG)','(ABC) // (EFG): all the lines of (ABC) are parallel to it ; (EG) is <b>in</b> the plane'),
n('4 points are not in one plane. How many lines pass through 2 of them?',6,'AB, AC, AD, BC, BD, CD ; The 6 edges of a tetrahedron'),
g_('Cube ABCDEFGH. Match the two planes and their common line.','(ABC) and (ABF) ; (BCG) and (DCG) ; (ACG) and (BDH)','(AB) ; (CG) ; the line of the two centers','Look for two common points ; (AC) and (BD) cut at the center of ABCD, (EG) and (FH) at the center of EFGH'),
o_('Pyramid SABCD, ABCD is a parallelogram. Find the common line of (SAB) and (SCD).','S is in the two planes ; (AB) // (CD) ; (AB) is in (SAB) and (CD) is in (SCD) ; The common line passes through S and is parallel to (AB)','One common point first ; Then the direction'),
c_('Tetrahedron ABCD. Tap ALL that is true.[[S t: 0]]','(AB) and (CD) are skew ; (AB) and (AC) make a plane ; D is not in (ABC)','(AC) // (BD) ; (AD) is in (BCD) ; (BC) and (AD) cut each other','Opposite edges are skew ; Edges with a common point make a face'),
s_('Tetrahedron ABCD. I, J, K are the midpoints of [AB], [AC], [AD]. Show that (IJK) // (BCD).','In ABC: (IJ) // (BC), midpoint theorem ; In ACD: (JK) // (CD), midpoint theorem ; (IJ) and (JK) cut at J in (IJK) ; (BC) and (CD) cut at C in (BCD) ; Two intersecting lines parallel to two lines: (IJK) // (BCD)'),
s_('A, B, C, D are not in one plane. Show that (AB) and (CD) are skew.','Suppose one plane contains (AB) and (CD) ; Then A, B, C, D are in this plane ; It is impossible: they are not in one plane ; So (AB) and (CD) are skew'),
s_('Pyramid SABCD, ABCD is a square with center O. Find the common line of (SAC) and (SBD).','S is in the two planes ; O is on (AC), so O is in (SAC) ; O is on (BD), so O is in (SBD) ; The common line is (SO)')]
WX['math-20-2']=[
c_('Cube ABCDEFGH. Tap ALL the lines orthogonal to (AE).[[S c:AE.r 0]]','(AB) ; (BC) ; (FH) ; (AC)','(CG) ; (BG) ; (AG)','(AE) ⊥ (ABC) and (AE) ⊥ (EFG) ; Every line of these planes is orthogonal to (AE)'),
n('Cube ABCDEFGH. How many edges are orthogonal to (AB)?[[S c:AB.r 0]]',sum(orth('AB',z) for z in ED),'(AB) ⊥ (ADH) and (AB) ⊥ (BCG) ; 4 edges in each face: 8'),
n('Cube ABCDEFGH. How many faces are ⊥ to (AE)?[[S c:AE.r 0]]',2,'ABCD and EFGH'),
c_('Tap ALL the ways that prove (d) ⊥ (P).','(d) is orthogonal to 2 intersecting lines of (P) ; (d) ⊥ (Q) and (Q) // (P) ; (d) // (d′) and (d′) ⊥ (P) ; (P) is the mediator plane of a segment on (d)','(d) is orthogonal to 1 line of (P) ; (d) is orthogonal to 2 parallel lines of (P)','One direction in (P) is not enough'),
g_('Match what you know and what you get.','(d) ⊥ (P) and (d′) ⊥ (P) ; (P) ⊥ (d) and (Q) ⊥ (d) ; (P) // (Q) and (d) ⊥ (P)','(d) // (d′) ; (P) // (Q) ; (d) ⊥ (Q)','Two columns on one floor ; Floor and ceiling with one column ; The column is ⊥ to both'),
o_('Cube. Prove that (EF) ⊥ (ED).[[S c:EF.r,ED.b 0]]','(EF) ⊥ (EH) and (EF) ⊥ (EA) ; (EH) and (EA) cut at E ; So (EF) ⊥ (EHA) ; (ED) is in (EHA) ; So (EF) ⊥ (ED)','Two intersecting lines, then the plane, then the line in it'),
o_('Cube. Prove that (DE) ⊥ (AG).[[S c:DE.r,AG.b 0]]','(DE) ⊥ (AH): the diagonals of a square ; (GH) ⊥ (ADH), so (DE) ⊥ (GH) ; So (DE) ⊥ (AGH) ; (AG) is in (AGH) ; So (DE) ⊥ (AG)','Take a plane that contains (AG): (AGH)'),
s_('(SA) ⊥ (ABC) and ABC has a right angle at B. Show that SBC has a right angle at B.[[S k:SAB.y,BC.r 0]]','(BC) ⊥ (AB): right angle at B ; (SA) ⊥ (ABC), so (SA) ⊥ (BC) ; (AB) and (SA) cut at A: (BC) ⊥ (SAB) ; (SB) is in (SAB): (BC) ⊥ (SB)'),
s_('(SA) ⊥ (ABC), right angle at B, and H is the foot of the altitude from A in SAB. Show that (AH) ⊥ (SBC).[[S k:SBC.y,AH.r,^AHB 0]]','(BC) ⊥ (SAB), see the last question ; (AH) is in (SAB), so (AH) ⊥ (BC) ; (AH) ⊥ (SB): altitude ; (SB) and (BC) cut at B: (AH) ⊥ (SBC)'),
s_('Cube. Show that (BD) ⊥ (ACG).[[S c:ACGE.y,BD.r 0]]','(BD) ⊥ (AC): the diagonals of a square ; (CG) ⊥ (ABC), so (CG) ⊥ (BD) ; (AC) and (CG) cut at C ; So (BD) ⊥ (ACG)'),
n('(SA) ⊥ (ABC), SA = 6 and AC = 8. SC = ?[[S k:SA.r,AC.b 0]]',10,'(SA) ⊥ (AC): right angle at A ; SC² = 36 + 64 = 100','SC ='),
s_('Cube. Show that (AG) ⊥ (BDE).[[S c:BDE.y,AG.r 0]]','(DE) ⊥ (AGH), so (DE) ⊥ (AG) ; In the same way: (BE) ⊥ (AF) and (BE) ⊥ (FG), so (BE) ⊥ (AG) ; (DE) and (BE) cut at E ; So (AG) ⊥ (BDE)')]
WX['math-20-3']=[
n('Cube. Find the angle of (AF) and (AC), in degrees.[[S c:AF.r,AC.b 0]]',60,'[AF], [AC] and [CF] are 3 diagonals of faces ; AFC is equilateral: 60°'),
n('Cube. Find the angle of (AB) and (EG), in degrees.[[S c:AB.r,EG.b 0]]',45,'(EG) // (AC) ; ∠BAC = 45°'),
n('Cube. Find the angle of (BG) and (ABC), in degrees.[[S c:ABCD.y,BG.r 0]]',45,'The projection of G is C ; ∠CBG = 45°'),
n('AH = 3 and IA = 6. Find the angle of (d) and (P), in degrees.[[S an 0]]',30,'sin α = AH ÷ IA = 3 ÷ 6 = 0.5 ; α = 30°',g_='nP'),
n('IH = 12 and AH = 5. Find sin of the angle of (d) and (P).[[S an 0]]',5/13,'IA² = 144 + 25 = 169: IA = 13 ; sin = AH ÷ IA = 5/13',t='\\f{5}{13}',g_='nP'),
n('Regular pyramid SABCD: AB = 8, SO = 3, I is the midpoint of [BC]. SI = ?[[S p:SO.b,OI.g,SI.r 0]]',5,'OI = 8 ÷ 2 = 4 ; SI² = 9 + 16 = 25','SI ='),
n('The same pyramid: AB = 8, SO = 3. Find tan of the angle of (SBC) and (ABC).[[S p:SO.b,OI.g,SI.r 0]]',.75,'The angle is ∠SIO ; tan = SO ÷ OI = 3 ÷ 4',t='\\f{3}{4}',g_='nD'),
c_('Cube. Tap ALL the planes ⊥ to (ABC).[[S c:ABCD.y 0]]','(ABF) ; (ACG) ; (BDH) ; (BCG)','(EFG) ; (BDE) ; (ABG)','They contain a vertical line: (BF), (CG), (DH) ; Such a line is ⊥ to (ABC)'),
o_('Find the angle of two planes (P) and (Q).','Find their common line (d) ; Take a point A of (d) ; In (P), draw the line ⊥ to (d) at A ; In (Q), draw the line ⊥ to (d) at A ; Take the acute angle of these two lines','The common line first'),
g_('Match the two objects and how we find the angle.','two skew lines ; a line and a plane ; two planes','draw parallels through one point ; project a point on the plane ; draw two ⊥ to the common line','Always come back to an angle in one plane'),
s_('(SA) ⊥ (ABC). Show that (SAB) ⊥ (ABC).[[S k:SAB.b,ABC.y 0]]','(SA) ⊥ (ABC) ; (SAB) contains (SA) ; A plane that contains a line ⊥ to the other plane is ⊥ to it ; So (SAB) ⊥ (ABC)'),
s_('Cube. Show that (BDH) ⊥ (ACG).[[S c:BDHF.b,ACGE.y 0]]','(BD) ⊥ (AC): the diagonals of a square ; (BD) ⊥ (CG): (CG) ⊥ (ABC) ; So (BD) ⊥ (ACG) ; (BDH) contains (BD): (BDH) ⊥ (ACG)')]
WX['math-20-4']=[
c_('Cube. Tap ALL the vertices in the mediator plane of [BD].[[S c:BD.r 0]]',' ; '.join(x for x in 'ABCDEFGH' if D2(x,'B')==D2(x,'D')),'F ; H ; B','AB = AD, CB = CD, EB = ED, GB = GD ; It is the plane (ACG)'),
n('M is in the mediator plane of [AB]. MA = 7. MB = ?[[S me 0]]',7,'MA = MB','MB ='),
n('I is the midpoint of [AB], AB = 6 and MI = 4, M in the mediator plane. MA = ?[[S me 0]]',5,'(MI) ⊥ (AB), IA = 3 ; MA² = 9 + 16 = 25','MA ='),
n('Cube of side 5. Find the distance between the lines (AB) and (CG).[[S c:AB.r,CG.b 0]]',5,'The common perpendicular is (BC) ; BC = 5'),
n('Cube of side 5. Find the distance between the lines (AB) and (GH).[[S c:AB.r,GH.b 0]]',5*math.sqrt(2),'They are parallel ; (BG) ⊥ (AB): the distance is BG = 5√2',t='5\\r{2}'),
n('Tetrahedron: (SA) ⊥ (ABC), SA = 6, right angle at B, AB = 3, BC = 4. Find its volume.[[S k:ABC.y,SA.r 0]]',12,'Base: 3 × 4 ÷ 2 = 6 ; V = 6 × 6 ÷ 3 = 12','V =',g_='vT'),
o_('Regular tetrahedron ABCD, I midpoint of [BC]. Prove that (AD) and (BC) are orthogonal.[[S t:AD.r,BC.b,I 0]]','ABC is equilateral: (AI) ⊥ (BC) ; DBC is equilateral: (DI) ⊥ (BC) ; (AI) and (DI) cut at I: (BC) ⊥ (AID) ; (AD) is in (AID) ; So (BC) is orthogonal to (AD)','Two medians, then the plane'),
o_('Cube of side a. Prove that (AG) is the axis of the circle of BDE.[[S c:BDE.y,AG.r 0]]','AB = AD = AE = a ; So A is on the axis ; GB = GD = GE = a√2 ; So G is on the axis ; (AG) is the axis','Two points make the line'),
c_('Tap ALL that is true for the mediator plane of [AB].','it passes through the midpoint of [AB] ; it is ⊥ to (AB) ; all its points M have MA = MB','it contains A ; it is parallel to (AB) ; it contains only one point M with MA = MB','Midpoint, ⊥, same distance'),
g_('Match the point of a triangle and its lines.','centroid ; incenter ; circumcenter ; orthocenter','medians ; bisectors ; perpendicular bisectors ; altitudes','The four points of a triangle'),
s_('Tetrahedron ABCD: (AH) ⊥ (BCD), (AD) ⊥ (BC) and (AB) ⊥ (CD), H in (BCD). Show that H is the orthocenter of BCD.','(BC) ⊥ (AD) and (BC) ⊥ (AH): (BC) ⊥ (ADH) ; So (DH) ⊥ (BC): (DH) is an altitude ; (CD) ⊥ (AB) and (CD) ⊥ (AH): (CD) ⊥ (ABH) ; So (BH) ⊥ (CD): (BH) is an altitude ; H is the orthocenter of BCD'),
s_('Regular tetrahedron. I and J are the midpoints of [BC] and [AD]. Show that (IJ) is the common perpendicular of (BC) and (AD).[[S t:IJ.r,BC.b,AD.g 0]]','IA = ID: two medians of equal triangles ; So in IAD, (IJ) ⊥ (AD) ; In the same way JB = JC, so (IJ) ⊥ (BC) ; (IJ) cuts the two lines at I and J')]
MD['math-20-1']=['# Draw in space','| 1 || Parallel lines stay parallel','| 2 || The front plane keeps its real shape','| 3 || On parallel segments, the ratio of lengths stays','| 4 || Hidden lines are dashed','[[S c: 0]]',
'# What makes one plane?','| 3 points || not on one line','| a line and a point || the point is not on the line','| 2 lines || that cut each other','| 2 lines || that are parallel','! If A and B are in (P), the whole line (AB) is in (P).',
'# Two lines','In one plane (coplanar): they cut, or they are parallel. In space there is a third case: **skew**. No plane contains them.','@ spos','! No common point does not mean parallel. They can be skew.',
'# A line and a plane','(d) // (P): no common point','[[S lp 0]]','(d) cuts (P): one common point','[[S lc 0]]','(d) ⊂ (P): the line is in the plane','[[S li 0]]',
'# Two planes','| they cut || in a **line**, like an open book','| (P) // (Q) || no common point','| (P) = (Q) || the same plane','Here (ABF) and (BCG) cut in (BF):','[[S c:ABFE.y,BCGF.b,BF.r 0]]',
'# Find the common line','- Find two points that are in the two planes','- The line through them is the common line','Pyramid: S and O are in (SAC) and in (SBD). The common line is (SO).','[[S p:SAC.y,SBD.b,SO.r,O 0]]']
MD['math-20-2']=['# Orthogonal lines','Two lines are orthogonal when their angle is **90°**. They can be far from each other.','| perpendicular || 90° and they cut','| orthogonal || 90°, they may not cut','@ sort',
'# Line ⊥ plane','(d) ⊥ (P): (d) is orthogonal to **every** line of (P).','To prove it, two lines are enough:','- (d) is orthogonal to two lines of (P)','- The two lines **cut each other**','! Two parallel lines are not enough. One line is not enough.',
'# More ways to prove (d) ⊥ (P)','| (d) ⊥ (Q) || and (Q) // (P)','| (d) // (d′) || and (d′) ⊥ (P)','| (d) = (Q) ∩ (R) || and (Q), (R) are both ⊥ to (P)','| (P) || is the mediator plane of a segment of (d)',
'# Prove that two lines are orthogonal','- Find a plane that contains one of them','- Show that the other line is ⊥ to this plane','- So it is orthogonal to every line of the plane',
'# Example','Cube: show that (EF) ⊥ (ED).','[[S c:EF.r,ED.b,ADHE.y 0]]','- (EF) ⊥ (EH) and (EF) ⊥ (EA)','- (EH) and (EA) cut at E, so (EF) ⊥ (EHA)','- (ED) is in (EHA), so (EF) ⊥ (ED)',
'# Know these','| 2 lines ⊥ to one plane || they are parallel','| 2 planes ⊥ to one line || they are parallel','| 2 parallel lines || a plane ⊥ to one is ⊥ to the other','| 2 parallel planes || a line ⊥ to one is ⊥ to the other','| through a point || only one plane ⊥ to a line, only one line ⊥ to a plane']
MD['math-20-3']=['# Angle of two lines','They do not cut? Draw parallels through one point. Take the **acute** angle.','Cube: (AB) and (EG). (EG) // (AC), so the angle is ∠BAC = 45°.','[[S c:AB.r,EG.b,AC.g 0]]',
'# Angle of a line and a plane','- (d) cuts (P) at I. Take a point A of (d)','- Go down to H: (AH) ⊥ (P)','- The angle is ∠HIA','@ sang','| tan α || AH ÷ IH','| sin α || AH ÷ IA','| cos α || IH ÷ IA',
'# Angle of two planes','- Find the common line (d)','- Take a point A of (d)','- In each plane, draw the line ⊥ to (d) at A','- The angle is between these two lines','[[S di 0]]',
'# Example: a pyramid','ABCD is a square of side 6, SO = 4. Find the angle of (SBC) and (ABC).','[[S p:SO.b,OI.g,SI.r,BC.k 0]]','- The common line is (BC). I is its midpoint','- (SI) ⊥ (BC) and (OI) ⊥ (BC): the angle is ∠SIO','- OI = 6 ÷ 2 = 3 || \\tan α=\\f{4}{3}',
'# Perpendicular planes','Two planes are ⊥ when their angle is 90°.','To prove it: one of them contains a line ⊥ to the other.','[[S c:ACGE.b,ABCD.y,CG.r 0]]','(CG) ⊥ (ABC) and (CG) is in (ACG), so (ACG) ⊥ (ABC).','! (P) ⊥ (Q) does not mean that every line of (P) is ⊥ to (Q). Only the lines ⊥ to the common line.','| (P), (Q) ⊥ (R) || if (P) and (Q) cut, their common line is ⊥ to (R)']
MD['math-20-4']=['# Mediator plane','The plane ⊥ to [AB] at its midpoint I.','[[S me 0]]','M is in the mediator plane: **MA = MB**. If MA = MB, M is in the plane.','@ smed',
'# Common perpendicular','Two skew lines have one line that cuts both with right angles. HH′ is the **shortest distance** between them.','[[S cp 0]]','Cube: the common perpendicular of (AB) and (CG) is (BC).',
'# Regular tetrahedron','4 equilateral faces, 6 equal edges. Opposite edges are orthogonal.','@ stet','- (AI) ⊥ (BC) and (DI) ⊥ (BC): medians of equilateral triangles','- So (BC) ⊥ (AID)','- (AD) is in (AID), so (BC) is orthogonal to (AD)','| volume || $V=\\f{1}{3}$ base × height',
'# Axis of a circle','The line ⊥ to the plane of the circle, through its center. Each point of the axis is at the same distance from all the points of the circle.','Cube of side a: (AG) is the axis of the circle of BDE.','[[S c:BDE.y,AG.r 0]]','- AB = AD = AE = a: A is on the axis','- GB = GD = GE = a√2: G is on the axis','- So (AG) is the axis, and (AG) ⊥ (BDE)',
'# Orthocenter','(AH) ⊥ (BCD), (AD) ⊥ (BC) and (AB) ⊥ (CD). Show that H is the orthocenter of BCD.','- (BC) ⊥ (AD) and (BC) ⊥ (AH), so (BC) ⊥ (ADH)','- (DH) is in (ADH): (DH) ⊥ (BC), an altitude','- In the same way, (BH) ⊥ (CD)','- Two altitudes meet at H: the orthocenter',
'# Careful: points on one line','(AB) ⊥ (RP) and (BC) ⊥ (RP). In **one plane**, A, B, C are on one line.','! In space it is not always true: (AB) and (BC) can be two lines of the plane ⊥ to (RP).']
