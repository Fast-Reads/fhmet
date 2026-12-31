# English: question makers. Words: words.txt (units 1 to 8). Grammar and reading: content.py
import unicodedata as _u
AW={};EUN=[];VOC={};ERN={}
def gen(f):
    assert 'e'+f.__name__ not in G;G['e'+f.__name__]=f;return f
up=lambda z:z[0].upper()+z[1:]
iso=lambda a:'\u2068'+a+'\u2069'                                                   # Arabic inside an English line keeps its place
def D3(c,al):
    w=[x for x in dict.fromkeys(al) if x!=c];assert len(w)>=3;return rn.sample(w,3)
us=lambda w:w.replace(' ','_')
# words of one lesson that must not be a picture question: the picture can be two things
NOPIC=set('address|form|sign|start|office|cash|money|bill|buy|return|morning|night|evening|sunrise|sunset|noon|good morning|good night|test|take notes|pass|correct|mistake|break|half|whole|hundred|first|second|third|month|summer|weekend|celebrate|party|weather|thunderstorm|good|bad|same|loud|in|in the middle|above|below|on the left|on the right|outside|call|text message|voice message|press|man|adult|elderly|wavy|hair|cute|parents|grandmother|grandfather|dress|sing|play|praise|be born|start school|get married|graduate|tired|bored|nervous|confused|frustrated|disappointed|embarrassed|worried|relieved|surprised|calm|exhausted|furious|in pain|excited|bedroom|living room|bathroom|apartment|furnished|utilities|advertisement|lease|loan|building|exit|fire escape|upstairs|downstairs|peephole|urban area|suburbs|countryside|peaceful|shelter|farm|mobile home|take a nap|freezer|pot|sink|garden|flowers|grass|plate|cup|bowl|fork|sugar|salt|fan|teapot|lamp|sofa|faucet|closet|medicine cabinet|frame|outlet|photo|toy|blocks|night light|story|make the bed|do the laundry|empty the trash|wash the dishes|polish|mop|sweep|eat breakfast|have dinner|make lunch|get dressed|go to school|go to bed|relax|exercise|clean the house|drive to work|tall|big|little|soft|hard|light|cheap|beautiful|refuse|accept|agree|disagree|help|sorry|thank|ask|invite|explain|conversation|country|city|street|school|student|teacher|goal|score|grade|progress|write|read|draw|open|look up|match|hour|half past|cold|hot|freezing|cloudy|wave|smile|hug|kiss|upset|male|female|vacation|holiday|New Year’s Day|Labor Day|wedding|get engaged|fall in love|move|immigrate|travel|get a job|learn to drive|buy a home|roof|houseplant|fireplace|basket|speaker|toilet|crayons|window|door|dryer|dining room|computer|textbook|notebook'.split('|'))
def miss(w):
    """four wrong spellings of a word"""
    o=set();l=[i for i,c in enumerate(w) if c.isalpha()]
    V={'a':'e','e':'a','i':'e','o':'u','u':'o'}
    for i in l:
        c=w[i]
        if c.lower() in V:o.add(w[:i]+V[c.lower()]+w[i+1:])
        if i+1<len(w) and w[i+1]==c:o.add(w[:i]+w[i+1:])
        elif c in 'lnrstpmcfe' and 0<i<len(w)-1 and w[i-1]!=c:o.add(w[:i]+c+w[i:])
        if 0<i<len(w)-2 and w[i+1].isalpha() and w[i+1]!=c:o.add(w[:i]+w[i+1]+c+w[i+2:])
    o.discard(w);return sorted(o)
REAL=set('form from three there quite quiet diary dairy angel angle desert dessert scared sacred bad bed fan fen pan pen pot put red rad son sun fall full big beg man men ten tan tin nap pun pull poll ball bell bill bull thin than then hat hot hut cot cut cat cap cup cop but bat bet bit pot pat pet pit pin pun rug rag rig mug mag meg lamp lump limp desk disk dusk dust dost dish dash mop map wall well will hall hell hill hull till tall toll tell sell sall mall mell mull test tast rest rust rost rast bus bas boss buss lock luck lick lack back buck block black match metch much munch hose house horse close clase grass gross press prass clock cluck click clack fork firk door doer dour pray prey fence fance mirrer'.split())
def bank(K,W,pr):
    """7 question makers from the words of one lesson: English word → Arabic, Arabic → English, picture, sentence, listening, spelling"""
    k=K.replace('-','');P=[w for w in W if w[2]!='-' and w[0] not in NOPIC];Lc=[w for w in W if len(w[0])>4 and len([x for x in miss(w[0]) if x not in REAL])>=3]
    en=[w[0] for w in W];ar=[w[1] for w in W]
    def st(w):return [f'{up(w[0])}: {iso(w[1])}',w[3].replace('[','<b>').replace(']','</b>')]
    def M():w=pk(W);return f'What does “{w[0]}” mean?',w[1],D3(w[1],ar),st(w)
    def E():w=pk(W);return f'How do we say “{iso(w[1])}” in English?',w[0],D3(w[0],en),st(w)
    def Pi():w=pk(P);return f'What is in the picture?[[S &em:{w[2]} 0]]',w[0],D3(w[0],en),st(w)
    def Se():
        w=pk(W);m=re.search(r'\[(.+?)\]',w[3])[1];cap=m[0]!=w[0][0];f=(lambda z:up(z)) if cap else (lambda z:z);return 'Fill in the blank: '+re.sub(r'\[.+?\]','_____',w[3]),f(w[0]),[f(z) for z in D3(w[0],en)],[f'{up(w[0])}: {iso(w[1])}',w[3].replace('[','<b>').replace(']','</b>')]
    def Li():w=pk(W);return f'Listen. Which word do you hear?[[S &say:{us(w[0])} 0]]',w[0],D3(w[0],en),st(w)
    def Sp():w=pk(Lc);return f'Which spelling is right? {iso(w[1])}',w[0],rn.sample([x for x in miss(w[0]) if x not in REAL],3),[f'The right spelling: {w[0]}',w[3].replace('[','<b>').replace(']','</b>')]
    for n,f,c in(('eM',M,W),('eE',E,W),('eP',Pi,P),('eS',Se,W),('eL',Li,W),('eO',Sp,Lc)):
        G[n+k]=f;ERN[n+k]=len(c);RN['@'+n+k]={'eM':'Meaning','eE':'Say it in English','eP':'Pictures','eS':'Sentences','eL':'Listen','eO':'Spelling'}[n]
def words(K,title):
    W=VOC[K];k=K.replace('-','');bank(K,W,None);left={n+k:ERN[n+k] for n in('eM','eE','eP','eS','eL','eO')}
    def take(plan):
        o={};need=20
        for n,q in plan:
            c=min(q,left[n+k],need)
            if c>0:o[n+k]=o.get(n+k,0)+c;left[n+k]-=c;need-=c
        while need:
            n=max(left,key=lambda z:left[z]);assert left[n]>0,(K,need);o[n]=o.get(n,0)+1;left[n]-=1;need-=1
        return list(o.items())
    L=[take([('eP',6),('eM',14)]),take([('eE',11),('eL',9)]),take([('eS',14),('eO',6)])];K='english-'+K;QS[K]=[('',p) for p in L];AW[K]=[]
    r=type(rn)(k);w=r.sample([x for x in W],min(len(W),14));o=[];j=' ; '.join
    typ=lambda x,q:dict(t='w',q=q,a=[x[0]],h=f'It starts with “{x[0][0]}” and has {sum(c.isalpha() for c in x[0])} letters',s=[f'{up(x[0])}: {iso(x[1])}',x[3].replace('[','<b>').replace(']','</b>')])
    for i in range(4):o+=[typ(w[i],f'Write in English: {iso(w[i][1])}'),typ(w[i+4],f'Listen and write the word.[[S &say:{us(w[i+4][0])} 0]]')]
    q_=[x for x in W if sen(x)];s=r.sample(q_,min(3,len(q_)))
    o+=[g_('Match the word and its meaning.',j(x[0] for x in w[8:12]),j(iso(x[1]) for x in w[8:12]),'Read each word and find its meaning')]+[o_('Put the words in order to make a sentence.',j(sen(x)),' '.join(sen(x))) for x in s]
    WX[K]=[z for p in it.zip_longest(o[0::3],o[1::3],o[2::3]) for z in p if z]
    MD[K]=[f'[[S &voc:{K[8:]} 0]]']
def sen(x):
    """the words of the sentence, in order (only one simple sentence)"""
    w=x[0].lower();o=[z.split() for z in re.split(r'(?<=[.!?]) ',re.sub(r'[\[\]]','',x[3])) if w in z.lower() and re.fullmatch(r"[A-Za-z’' \-]+[.!?]",z)]
    o=[z for z in o if 4<=len(z)<=8 and len({y.lower() for y in z})==len(z) and z[0] not in('Yes','No')];return o[0] if o else []
def load_words(txt):
    k=None;U=[('First words','1'),('School','2'),('Numbers, time, weather','3'),('Describe things','4'),('Money and phone','5'),('People','6'),('Life','7'),('Home','8')];T_={}
    for l in txt.split('\n')[1:]:
        if not l.strip():continue
        if l[:3]=='== ':k,t=l[3:].split(' | ');VOC[k]=[];T_[k]=t.strip();continue
        VOC[k].append([z.strip() for z in l.split(' | ')])
    for n,u in U:EUN.append({'k':int(u),'n':n,'l':[T_[z] for z in VOC if z.split('-')[0]==u]})
    for z in VOC:words(z,T_[z])
# ---------- grammar
def S3(w):
    w=list(dict.fromkeys(w));assert len(w)>=3;return rn.sample(w,3)
SB=[('I','am','I'),('You','are','you'),('He','is','he'),('She','is','she'),('It','is','it'),('We','are','we'),('They','are','they')]
SN=[('My brother','is','He'),('My sister','is','She'),('Lina','is','She'),('Sami','is','He'),('The teacher','is','She'),('My parents','are','They'),('The students','are','They'),('Lina and Sami','are','They'),('My friends','are','They'),('The cat','is','It'),('The books','are','They'),('My mother','is','She'),('The door','is','It'),('Sami and I','are','We')]
HU=['tired','happy','at home','from Lebanon','in the classroom','late','very kind','sick today','ready','hungry'];TP={'The cat':['hungry','under the table','in the garden'],'The books':['on the desk','in my bag','in the box'],'The door':['open','closed'],'It':['cold','on the table','very easy']};TH={'The cat':['hungry','under the table','black','very small'],'The books':['on the desk','new','heavy','in my bag'],'The door':['open','closed','white','very big'],'It':['cold today','a big house','on the table','very easy']}
cmp_=lambda s:TH.get(s) or HU
@gen
def qBe():
    s,v,p=pk(SB+SN);c=pk(cmp_(s));k=pk([0,0,1,2,3]);why=f'“{s}” = {p}. ' if (s,v,p) in SN else '';w={'am':'I → am','is':'he, she, it → is','are':'you, we, they → are'}[v]
    if k==0:return f'Fill in the blank: {s} _____ {c}.',v,[z for z in('am','is','are','be') if z!=v],[why+w,f'{s} {v} {c}.']
    if k==1:n={'am':'am not','is':'isn’t','are':'aren’t'};return f'Make it negative: {s} {v} {c}.',f'{s} {n[v]} {c}.',[f'{s} not {v} {c}.',f'{s} don’t {v} {c}.',f'{s} {n["is" if v!="is" else "are"]} {c}.'],['be + not. No “do” with the verb be',f'{s} {n[v]} {c}.']
    l=s if s.split()[0] in('I','Lina','Sami') else s[0].lower()+s[1:]
    if k==2:return f'Make a question: {s} {v} {c}.',f'{up(v)} {l} {c}?',[f'{s} {v} {c}?',f'Do {l} {v} {c}?',f'{up("is" if v!="is" else "are")} {l} {c}?'],['Put the verb be first',f'{up(v)} {l} {c}?']
    assert (s,v,p) in SB;a={'am':'’m','is':'’s','are':'’re'};return f'What is the short form of “{s} {v} {c}”?',f'{s}{a[v]} {c}',[f'{s}{a[z]} {c}' for z in a if z!=v]+[f'{s}s {c}'],[f'{s} {v} = {s}{a[v]}']
NOU=[('book','books'),('pen','pens'),('student','students'),('chair','chairs'),('key','keys'),('boy','boys'),('day','days'),('box','boxes'),('bus','buses'),('glass','glasses'),('watch','watches'),('dish','dishes'),('class','classes'),('brush','brushes'),('city','cities'),('baby','babies'),('country','countries'),('party','parties'),('story','stories'),('knife','knives'),('shelf','shelves'),('wife','wives'),('leaf','leaves'),('man','men'),('woman','women'),('child','children'),('foot','feet'),('tooth','teeth'),('mouse','mice'),('person','people')]
def prule(a,b):
    return 'This one is special: learn it' if b in('men','women','children','feet','teeth','mice','people') else 'f or fe at the end → ves' if b[-3:]=='ves' and a[-1] in'fe' and a!='leave' else 'consonant + y → ies' if b[-3:]=='ies' else 's, x, ch, sh at the end → + es' if b[-2:]=='es' and a[-2:] in('ch','sh','ss','us','ox') else 'Most words: + s'
@gen
def qPl():
    a,b=pk(NOU);n=pk(['two','three','five','many','ten']);al=[a+'s',a+'es',(a[:-1]+'ies') if a[-1] in'yf' else a+'ies',a,a[:-1]+'ves' if a[-1] in 'fe' else a+'en'];w=[z for z in dict.fromkeys(al) if z not in(b,'persons')]
    if rn.random()<.7:return f'One {a}, {n} _____.',b,S3(w),[prule(a,b),f'{n} {b}']
    return f'Many {b}, one _____.',a,D3(a,[b,b+'s',b[:-1],a+'e',a+'s']),[prule(a,b),f'one {a}']
AN=[('apple',1),('egg',1),('orange',1),('umbrella',1),('eraser',1),('hour',1),('office',1),('elevator',1),('uncle',1),('aunt',1),('onion',1),('old man',1),('easy test',1),('armchair',1),('book',0),('car',0),('house',0),('teacher',0),('university',0),('uniform',0),('big apple',0),('pencil',0),('yellow bag',0),('new office',0),('desk',0),('hospital',0),('young uncle',0),('cup',0)]
SV_=['I have','This is','I see','She wants','There is','We need']
@gen
def qAn():
    n,v=pk(AN);c='an' if v else 'a';s=pk(SV_);r='“hour” starts with the sound “our”: the h is silent' if n=='hour' else f'“{n}” starts with the sound “you”: not a vowel sound' if n[:3]=='uni' else 'It starts with a vowel sound (a, e, i, o, u): an' if v else 'It does not start with a vowel sound: a'
    return f'Fill in the blank: {s} _____ {n}.',c,['an' if c=='a' else 'a','two','any'],[r,f'{s} {c} {n}.']
@gen
def qTheA():
    n=pk(['cat','dog','car','book','phone','boy','girl','house','bag','pen','teacher','doctor','bird','shop','ring']);a=pk(['new','nice','beautiful','very good','very old','small']);k=pk([0,1])
    if k:return f'Fill in the blank: I see a {n}. _____ {n} is {a}.','The',['A','An','Some'],['The first time: a','The second time, we know which one: the']
    return f'Fill in the blank: I see _____ {n}. The {n} is {a}.','a',['the','an','are'],['We speak of it for the first time: a']
TS=[(a,p,l.split('/')) for a,p,l in[('a sofa',0,'in the living room/in the picture/in my room'),('a big window',0,'in the kitchen/in the classroom/in my room'),('a cat',0,'in the garden/in the picture/under the table'),('an elevator',0,'in the building/in the hospital/in the shop'),('a map',0,'on the wall/in the book/in my bag'),('a swimming pool',0,'near the school/behind the house/in the picture'),('some milk',0,'in the fridge/on the table/in the glass'),('a bank',0,'near the school/in this street/in the village'),('one chair',0,'in the room/in the garden/near the door'),('two chairs',1,'in the room/in the garden/near the door'),('many books',1,'in the library/on the desk/in the box'),('three bedrooms',1,'in the house/upstairs/in the apartment'),('some pictures',1,'on the wall/in the book/on my phone'),('ten students',1,'in the classroom/in the library/on the bus'),('two balconies',1,'in the apartment/in the house/in the picture'),('five floors',1,'in the building/in the hospital/in the school'),('some flowers',1,'in the garden/on the table/in the vase'),('a lot of people',1,'on the beach/in the shop/in the street')]]
@gen
def qTh():
    n,p,l=pk(TS);l=pk(l);v='are' if p else 'is';k=pk([0,1,2,3])
    if k==0:return f'Fill in the blank: _____ {n} {l}.',f'There {v}',[f'There {"is" if p else "are"}',f'They {v}','It have'],[('More than one: there are' if p else 'One thing: there is'),f'There {v} {n} {l}.']
    if k==1:return f'Make a question: There {v} {n} {l}.',f'{up(v)} there {n} {l}?',[f'There {v} {n} {l}?',f'Do there {v} {n} {l}?',f'{up("is" if p else "are")} there {n} {l}?'],['Put the verb first',f'{up(v)} there {n} {l}?']
    if k==2:return f'Choose the short answer: {up(v)} there {n} {l}?',f'Yes, there {v}.',[f'Yes, there {"is" if p else "are"}.','Yes, it does.',f'Yes, they {"have" if p else "has"}.'],['Use the same verb in the answer',f'Yes, there {v}.']
    n=n.split(' ',1)[1] if n[:2] in('a ','an') and n!='a lot of people' else None;assert n;return f'Fill in the blank: There _____ {pk(["a","one"]) if n[0] not in "aeiou" else "an"} {n} {l}.','is',['are','have','be'],['One thing: is']
PO=[('I','my'),('you','your'),('he','his'),('she','her'),('it','its'),('we','our'),('they','their')];PT=['bag','phone','car','name','house','room','book','brother','teacher','school']
@gen
def qPo():
    s,p=pk(PO);t=pk(PT);k=pk([0,1,2]);assert not (s=='it' and t not in('name','room','house'))
    if k==0:
        h='has' if s in('he','she','it') else 'have';return f'Fill in the blank: {up(s)} {h} a {t}. It is _____ {t}.',p,D3(p,[z[1] for z in PO]),[f'{s} → {p}',f'It is {p} {t}.']
    n,q=pk([('Lina','her'),('Sami','his'),('my mother','her'),('my father','his'),('my sister','her'),('my uncle','his'),('the teacher','her')])
    if k==1:return f'“The {t} of {n}” is the same as:',f'{n}’s {t}',[f'{n} {t}’s',f'{t}’s {n}',f'{n}s’ {t}s'],['person + ’s + thing',f'{n}’s {t}']
    assert n!='the teacher';return f'Fill in the blank: This is {n}. I like _____ {t}.',q,D3(q,['his','her','their','my','its']),[f'{up(n)}: a {"woman" if q=="her" else "man"} → {q}']
VE=[('eat','eats','eating','ate',0,'an apple'),('drink','drinks','drinking','drank',0,'water'),('play','plays','playing','played',1,'football'),('watch','watches','watching','watched',1,'TV'),('study','studies','studying','studied',1,'English'),('go','goes','going','went',0,'to school'),('write','writes','writing','wrote',0,'a letter'),('read','reads','reading','read',0,'a book'),('run','runs','running','ran',0,'in the park'),('make','makes','making','made',0,'a cake'),('wash','washes','washing','washed',1,'the dishes'),('clean','cleans','cleaning','cleaned',1,'the house'),('cook','cooks','cooking','cooked',1,'dinner'),('take','takes','taking','took',0,'the bus'),('have','has','having','had',0,'lunch at one o’clock'),('do','does','doing','did',0,'the homework'),('buy','buys','buying','bought',0,'bread'),('open','opens','opening','opened',1,'the window'),('close','closes','closing','closed',1,'the door'),('walk','walks','walking','walked',1,'to the shop'),('carry','carries','carrying','carried',1,'the bags'),('sleep','sleeps','sleeping','slept',0,'in a big bed'),('sit','sits','sitting','sat',0,'on the chair'),('swim','swims','swimming','swam',0,'in the sea'),('stop','stops','stopping','stopped',1,'the car'),('teach','teaches','teaching','taught',0,'math'),('call','calls','calling','called',1,'a friend'),('sing','sings','singing','sang',0,'a song'),('help','helps','helping','helped',1,'the old man'),('wear','wears','wearing','wore',0,'a blue shirt'),('drive','drives','driving','drove',0,'a car'),('see','sees','seeing','saw',0,'a bird')]
P1=[('He',1),('She',1),('Lina',1),('My father',1),('My sister',1),('Sami',1),('I',0),('You',0),('We',0),('They',0),('My friends',0),('The boys',0)]
be_=lambda s,t:'am' if s=='I' else 'is' if t else 'are'
low=lambda s:s if s.split()[0] in('I','Lina','Sami') else s[0].lower()+s[1:]
def irule(b,g):
    return 'one short vowel + one consonant: double the last letter' if g==b+b[-1]+'ing' else 'e at the end: take it out' if g==b[:-1]+'ing' else 'verb + ing'
@gen
def qCo():
    b,s_,g,p,r,o=pk(VE);s,t=pk(P1);v=be_(s,t);k=pk([0,0,1,2,3])
    if k==0:return f'Now: {s} _____ {o}. (verb: {b})',f'{v} {g}',D3(f'{v} {g}',[f'{"are" if v!="are" else "is"} {g}',f'{v} {b}',g,s_ if t else b+'ing be',b if t else s_]),['Now: am, is, are + verb + ing',f'{b} → {g}: {irule(b,g)}',f'{s} {v} {g} {o}.']
    if k==1:w=[z for z in dict.fromkeys([b+'ing',b[:-1]+'ing',b+b[-1]+'ing',b+'eing',b[:-1]+'eing']) if z!=g];return f'What is the -ing form of “{b}”?',g,S3(w),[irule(b,g),g]
    if k==2:return f'Make it negative: {s} {v} {g} {o}.',f'{s} {v} not {g} {o}.',[f'{s} {v} {g} not {o}.',f'{s} not {g} {o}.',f'{s} do not {g} {o}.'],['be + not + verb + ing',f'{s} {v} not {g} {o}.']
    return f'Make a question: {s} {v} {g} {o}.',f'{up(v)} {low(s)} {g} {o}?',[f'{s} {v} {g} {o}?',f'Do {low(s)} {g} {o}?',f'{up(v)} {g} {low(s)} {o}?'],['Put am, is or are first',f'{up(v)} {low(s)} {g} {o}?']
EV=['every day','every week','on Sundays'];VU=[v for v in VE if v[0]!='stop']
@gen
def qPs():
    b,s_,g,p,r,o=pk(VU);s,t=pk(P1);e=pk(EV);c=s_ if t else b;k=pk([0,0,0,1])
    rl='he, she, it: consonant + y → ies' if s_[-3:]=='ies' else 'he, she, it: + es after ch, sh, o' if s_[-2:]=='es' and s_!=b+'s' else 'have → has' if b=='have' else 'he, she, it: verb + s'
    if k==0:return f'Fill in the blank: {s} _____ {o} {e}. (verb: {b})',c,D3(c,[b,s_,g,'is '+b,b+'ed']),[rl if t else 'I, you, we, they: the verb with no s',f'{s} {c} {o} {e}.']
    w=[z for z in dict.fromkeys([b+'s',b+'es',b[:-1]+'ies',b,b+'ing']) if z!=s_];return f'I {b}, he _____.',s_,S3(w),[rl,f'he {s_}']
@gen
def qQu():
    b,s_,g,p,r,o=pk(VU);s,t=pk(P1);k=pk([0,1,2]);d='does' if t else 'do';e=pk(EV)
    if k==0:return f'Fill in the blank: _____ {low(s)} {b} {o} {e}?',up(d),['Do' if t else 'Does','Is' if t else 'Are','Has' if t else 'Am'],['he, she, it → does' if t else 'I, you, we, they → do',f'{up(d)} {low(s)} {b} {o} {e}?']
    if k==1:return f'Make it negative: {s} {s_ if t else b} {o} {e}.',f'{s} {d}n’t {b} {o} {e}.',D3(f'{s} {d}n’t {b} {o} {e}.',[f'{s} {"don’t" if t else "doesn’t"} {b} {o} {e}.',f'{s} not {b} {o} {e}.',f'{s} {d}n’t {g} {o} {e}.']),[('doesn’t' if t else 'don’t')+' + the verb with no s',f'{s} {d}n’t {b} {o} {e}.']
    assert t;return f'Find the right question.',f'Does {low(s)} {b} {o} {e}?',[f'Does {low(s)} {s_} {o} {e}?',f'Do {low(s)} {b} {o} {e}?',f'Is {low(s)} {b} {o} {e}?'],['does takes the s: the verb has no s after it',f'Does {low(s)} {b} {o} {e}?']
WH=[('Where','the place','I live in Beirut.','do you live'),('When','the time','The class starts at eight o’clock.','does the class start'),('Who','the person','She is my teacher.','is she'),('What','the thing','I eat an apple.','do you eat'),('Why','the reason: because','I am happy because I passed.','are you happy'),('How','the way','I go to school by bus.','do you go to school'),('How many','the number','I have two brothers.','brothers do you have'),('How much','the price','This shirt is ten dollars.','is this shirt'),('How old','the age','He is sixteen.','is he'),('What time','the hour','I wake up at six o’clock.','do you wake up'),('Whose','the owner','It is Lina’s bag.','bag is it'),('Which','the choice','I want the red one, not the blue one.','one do you want'),('Where','the place','The keys are on the table.','are the keys'),('Who','the person','My uncle lives in this house.','lives in this house'),('How many','the number','There are ten floors.','floors are there'),('When','the time','My birthday is in May.','is your birthday'),('Why','the reason: because','I stay at home because I am sick.','do you stay at home'),('How much','the price','The book is five dollars.','is the book')]
@gen
def qWh():
    w,m,a,q=pk(WH)
    if rn.random()<.6:return f'The answer is: “{a}” Find the question: _____ {q}?',w,D3(w,[z[0] for z in WH if not(w=='What time' and z[0]=='When') and not(w=='When' and z[0]=='What time')]),[f'{w} asks for {m}',f'{w} {q}?']
    return f'What does “{w}” ask for?',m,D3(m,[z[1] for z in WH if not {z[0],w}=={'When','What time'}]),[f'{w}: {m}',f'{w} {q}? {a}']
YE=['yesterday','last week','last Sunday','two days ago']
def prl(b,p):
    return 'This verb is irregular: learn it' if (b,p) not in [(v[0],v[3]) for v in VE if v[4]] else 'consonant + y → ied' if p[-3:]=='ied' else 'e at the end → + d' if b[-1]=='e' else 'one short vowel + one consonant: double it, + ed' if p==b+b[-1]+'ed' else 'regular verb: + ed'
def past(R):
    b,s_,g,p,r,o=pk([v for v in VE if v[4]==R and v[0]!='read']);s,t=pk(P1);y=pk(YE);k=pk([0,0,1]);w=[z for z in dict.fromkeys([b,s_,b+'ed',b+'d' if b[-1]!='e' else b+'ed',g,b[:-1]+'ied',b+b[-1]+'ed']) if z!=p]
    if k:return f'What is the past of “{b}”?',p,S3([z for z in w if z!=g]),[prl(b,p),f'{b} → {p}']
    return f'Fill in the blank: {s} _____ {o} {y}. (verb: {b})',p,S3(w[:5]),[f'{up(y)}: past',prl(b,p),f'{s} {p} {o} {y}.']
@gen
def qPa():return past(1)
@gen
def qIr():return past(0)
@gen
def qDi():
    b,s_,g,p,r,o=pk(VE);s,t=pk(P1);y=pk(YE);assert b!='read'
    if rn.random()<.5:return f'Make it negative: {s} {p} {o} {y}.',f'{s} didn’t {b} {o} {y}.',[f'{s} didn’t {p} {o} {y}.',f'{s} not {p} {o} {y}.',f'{s} don’t {p} {o} {y}.'],['didn’t + the verb with no change',f'{s} didn’t {b} {o} {y}.']
    return f'Make a question: {s} {p} {o} {y}.',f'Did {low(s)} {b} {o} {y}?',[f'Did {low(s)} {p} {o} {y}?',f'Do {low(s)} {p} {o} {y}?',f'{s} did {b} {o} {y}?'],['Did + the verb with no change',f'Did {low(s)} {b} {o} {y}?']
@gen
def qWa():
    s,v,p=pk(SB+SN);c=pk(TP.get(s) or [z for z in HU if 'today' not in z and z not in('from Lebanon','very kind')]);y=pk(['yesterday','last week','last night','two days ago']);w='was' if v in('am','is') else 'were';return f'Fill in the blank: {s} _____ {c} {y}.',w,['were' if w=='was' else 'was',v,'did'],['I, he, she, it → was. You, we, they → were',f'{s} {w} {c} {y}.']
RQ=['the salt','the sugar','a glass of water','the menu','your pen','a cup of tea','some bread','the key','a napkin','the book','some milk','a blanket','the receipt','a pencil'];DO=['open the window','close the door','help me','repeat the word','call me later','wait a minute','speak slowly','carry this bag','turn on the light','write it down','pass the salt','show me the way','take a photo of us','explain the lesson']
@gen
def qRq():
    k=pk([0,1,2,3,4,5]);a=pk(RQ);d=pk(DO)
    if k==5:d=pk(['open the window','close the door','come in','sit here','use your phone','leave now','ask a question','turn on the light']);return f'You want to {d}. How do you ask politely?',f'May I {d}, please?',[f'May I to {d}, please?',f'I {d}, OK?',f'Do I {d}, please?'],['May I + the verb with no change',f'May I {d}, please?']
    if k==0:return f'Which is the most polite way to ask for {a}?',f'Could I have {a}, please?',[f'Give me {a}.',f'I want {a}.',f'{up(a)}! Now!'],['Could I have …, please?',f'“I want” and “Give me” are not polite']
    if k==1:return f'Fill in the blank: Could you _____, please?',d,D3(d,['to '+d,d.replace(d.split()[0],d.split()[0]+'s',1),d.replace(d.split()[0],d.split()[0]+'ed',1),'you '+d]),['could, can, would + the verb with no change',f'Could you {d}, please?']
    if k==2:return f'You need a person to {d}. What do you say?',f'Would you {d}, please?',[f'Do you {d}, please?',f'Are you {d}, please?',f'You {d}!'],['Would you …, please?']
    if k==3:return f'“May I have {a}?” What is a good answer?','Yes, of course. Here you are.',D3('',['Yes, I am.','I am sorry for you.','No, it does not.','You are welcome to me.','Yes, it was.']),['Of course. Here you are.']
    return f'Fill in the blank: _____ I have {a}, please?','May',D3('May',['Do','Am','Would','Have','Must']),['May I have …? Can I have …? Could I have …?']
CM=[('tall','taller','the tallest'),('short','shorter','the shortest'),('old','older','the oldest'),('fast','faster','the fastest'),('slow','slower','the slowest'),('cheap','cheaper','the cheapest'),('cold','colder','the coldest'),('big','bigger','the biggest'),('hot','hotter','the hottest'),('thin','thinner','the thinnest'),('easy','easier','the easiest'),('heavy','heavier','the heaviest'),('happy','happier','the happiest'),('noisy','noisier','the noisiest'),('expensive','more expensive','the most expensive'),('beautiful','more beautiful','the most beautiful'),('difficult','more difficult','the most difficult'),('comfortable','more comfortable','the most comfortable'),('interesting','more interesting','the most interesting'),('good','better','the best'),('bad','worse','the worst'),('far','farther','the farthest')]
def crule(a,b):
    return 'This one is special: learn it' if a in('good','bad','far') else 'long word: more, the most' if b[:4]=='more' else 'y at the end → ier, iest' if b[-3:]=='ier' else 'one short vowel + one consonant: double it' if b==a+a[-1]+'er' else 'short word: + er, + est'
@gen
def qCm():
    a,b,c=pk(CM);k=pk([0,1,2]);x,y=rn.sample(['This one','The red one','The first one','The blue one','The new one'],2);w=[z for z in dict.fromkeys(['more '+a,a+'er',a,c,a+'est','most '+a,'more '+a+'er']) if z!=b]
    if k==0:return f'Fill in the blank: {x} is _____ than {low(y)}. ({a})',b,S3(w),['Two things: compare with than',crule(a,b),f'{x} is {b} than {low(y)}.']
    if k==1:return f'Fill in the blank: Of all of them, {low(x)} is _____. ({a})',c,D3(c,[b,a,'the '+a,'the most '+a,'the '+a+'est','most '+a]),['One of a group: the … est, the most …',crule(a,b),c]
    return f'Which one is right? ({a}, two things)',f'{b} than',[z+' than' for z in rn.sample([z for z in w if z not in(a,c)],min(2,len([z for z in w if z not in(a,c)])))]+[f'{b} that'],[crule(a,b),f'{b} than']
FU=['tomorrow','next week','next month','next Sunday']
@gen
def qFu():
    b,s_,g,p,r,o=pk(VU);s,t=pk(P1);v=be_(s,t);y=pk(FU);k=pk([0,1,2])
    if k==0:return f'Fill in the blank: {s} _____ {o} {y}. (verb: {b})',f'will {b}',D3(f'will {b}',[f'will {g}',f'will {s_}',f'will to {b}',p]),[f'{up(y)}: future','will + the verb with no change',f'{s} will {b} {o} {y}.']
    if k==1:return f'Fill in the blank: {s} _____ {o} {y}. It is the plan. (be going to, verb: {b})',f'{v} going to {b}',[f'{v} going {b}',f'{"are" if v!="are" else "is"} going to {b}',f'{v} go to {g}'],['am, is, are + going to + verb',f'{s} {v} going to {b} {o} {y}.']
    return f'Make it negative: {s} will {b} {o} {y}.',f'{s} won’t {b} {o} {y}.',[f'{s} don’t will {b} {o} {y}.',f'{s} willn’t {b} {o} {y}.',f'{s} won’t {g} {o} {y}.'],['will not = won’t',f'{s} won’t {b} {o} {y}.']
def gram(K,pl,wx,md,typ=()):
    K='english-'+K;QS[K]=[('',[('e'+a.split(':')[0],int(a.split(':')[1])) for a in p.split()]) for p in pl];AW[K]=[]
    for p in pl:
        for a in p.split():RN['@e'+a.split(':')[0]]='Practice'
    WX[K]=[z for p in it.zip_longest(wx,[dict(t='w',q=q,a=a.split(' / '),s=s.split(' ; ')) for q,a,s in typ]) for z in p if z];MD[K]=md
def tell(K,hand,tf,md,wx,typ):
    """reading: hand = 3 texts of questions; each question shows the story"""
    k=K.replace('-','');S=f'[[S &st:{K} 0]]'
    def Tr():i=rn.randrange(len(tf));w=rn.sample([j for j in range(len(tf)) if j!=i],3);return 'Which sentence is true?'+S,tf[i][0],[tf[j][1] for j in w],['The other three are false. Correct them:']+[tf[j][0] for j in w]
    def Fa():i=rn.randrange(len(tf));w=rn.sample([j for j in range(len(tf)) if j!=i],3);return 'Which sentence is false?'+S,tf[i][1],[tf[j][0] for j in w],['Correct it: '+tf[i][0]]
    G['eT'+k]=Tr;G['eF'+k]=Fa;RN['@eT'+k]=RN['@eF'+k]='True or false';f=lambda t:'\n'.join('hc | '+l.split(' | ',1)[0]+S+' | '+l.split(' | ',1)[1] for l in t.strip().split('\n'))
    K='english-'+K;QS[K]=[(f(hand[0]),[('eT'+k,4)]),(f(hand[1]),[('eF'+k,4)]),(f(hand[2]),[('eT'+k,2)])];AW[K]=[];MD[K]=md
    WX[K]=[dict(x,q=x['q']+S) for x in wx]+[dict(t='w',q=q+S,a=a.split(' / '),s=s.split(' ; ')) for q,a,s in typ]

def hints():
    for K in WX:
        if K.startswith('english'):
            for x in WX[K]:
                if x['t']=='o':x['h']=f'Start with “{x["l"][0]}”'
