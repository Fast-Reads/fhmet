# Biology: helpers and question makers. Lessons: content1.py (units 1 to 4), content2.py (units 5 to 7)
AW={};BUN=[];CODE={}
def gen(f):
    assert 'z'+f.__name__ not in G;G['z'+f.__name__]=f;return f                 # its own names in G: qCv is also a question maker of Chemistry
for _i,_a in enumerate('UCAG'):
    for _j,_b in enumerate('UCAG'):
        for _k,_c in enumerate('UCAG'):
            CODE[_a+_b+_c]=['Phe Phe Leu Leu','Ser Ser Ser Ser','Tyr Tyr Stop Stop','Cys Cys Stop Trp','Leu Leu Leu Leu','Pro Pro Pro Pro','His His Gln Gln','Arg Arg Arg Arg','Ile Ile Ile Met','Thr Thr Thr Thr','Asn Asn Lys Lys','Ser Ser Arg Arg','Val Val Val Val','Ala Ala Ala Ala','Asp Asp Glu Glu','Gly Gly Gly Gly'][_i*4+_j].split()[_k]
assert CODE['AUG']=='Met' and CODE['UGG']=='Trp' and [c for c in CODE if CODE[c]=='Stop']==['UAA','UAG','UGA'] and CODE['CAC']=='His' and CODE['AAG']=='Lys' and CODE['GAG']=='Glu'
DD=str.maketrans('ATCG','TAGC');DR=str.maketrans('ATCG','UAGC');RD_=str.maketrans('AUCG','TAGC');RR=str.maketrans('AUCG','UAGC')
tri=lambda s:' '.join(s[i:i+3] for i in range(0,len(s),3))
aas=lambda m:[CODE[m[i:i+3]] for i in range(0,len(m)-2,3)]
def nb(v):
    s=f'{v:,.6g}'.replace(',',' ') if abs(v)<1e6 else f'{int(v):,}'.replace(',',' ');return s.replace('-','−')
def D3(c,al):
    w=[x for x in dict.fromkeys(al) if x!=c];assert len(w)>=3;return rn.sample(w,3)
def QN(q,v,u,al,st):
    f=lambda z:nb(z)+(u if u in('%',) else ' '+u if u else '');c=f(v);w=[f(z) for z in dict.fromkeys(al) if z>=0 and f(z)!=c];assert len(set(w))>=3
    return q,c,rn.sample(list(dict.fromkeys(w)),3),st,['n',v,nb(v),f'({u})' if u else '=']
up=lambda z:z if z[:2] in('mR','tR','pH') else z[0].upper()+z[1:]                 # a big first letter, but mRNA, tRNA and pH stay
# two words of one lesson that must not be choices of the same question: one is an example of the other
NO={'1-2':[('an analysis','an observation')],'2-2':[('a gamete','a haploid cell')],'2-4':[('a trisomy','Down syndrome'),('a trisomy','Klinefelter syndrome'),('a monosomy','Turner syndrome')],'3-1':[('DNA','a double helix')],'5-4':[('the start codon','a codon'),('a stop codon','a codon')],'5-6':[('a mutation',z) for z in('a substitution','a deletion','an insertion','a silent mutation','a missense mutation','a nonsense mutation','a frameshift')]+[('a frameshift','a deletion'),('a frameshift','an insertion')],'6-1':[('an enzyme','a biological catalyst'),('an enzyme','salivary amylase'),('a biological catalyst','salivary amylase')]}
def bank(K,terms,tf):
    """4 question makers from the words and the sentences of one lesson"""
    k=K.replace('-','');assert all(a in {t[0] for t in terms} and b in {t[0] for t in terms} for a,b in NO.get(K,[])),K
    ok=lambda a,b:(a,b) not in NO.get(K,[]) and (b,a) not in NO.get(K,[])
    def D():
        t,d,*q=pk(terms);return (q[0] if q else f'What is {t}?'),d,D3(d,[x[1] for x in terms if ok(t,x[0])]),[up(t)+': '+d]
    def R():
        t,d,*q=pk(terms);return f'What is this? “{up(d)}.”',t,D3(t,[x[0] for x in terms if ok(t,x[0])]),[up(t)+': '+d]
    def Tr():
        i=rn.randrange(len(tf));w=rn.sample([j for j in range(len(tf)) if j!=i],3);return 'Which sentence is true?',tf[i][0],[tf[j][1] for j in w],['The other three are false. Correct them:']+[tf[j][0] for j in w]
    def Fa():
        i=rn.randrange(len(tf));w=rn.sample([j for j in range(len(tf)) if j!=i],3);return 'Which sentence is false?',tf[i][1],[tf[j][0] for j in w],['Correct it: '+tf[i][0]]
    for n,f,z in(('bD',D,len(terms)),('bR',R,len(terms)),('bT',Tr,len(tf)),('bF',Fa,len(tf))):assert n+k not in G;G[n+k]=f;CAP[n+k]=z;RN['@'+n+k]={'bD':'The words','bR':'The words','bT':'True or false','bF':'True or false'}[n]
CAP={}
def mdl(l):
    # "- a || \\text{b}" is only words or a number: a row of the table is easier to read. A long formula 46,XY,+21,t(14;21) may go to the next line after a comma
    if l[:2]=='- ' and ' || ' in l and '\\f{' not in l:a,b=l[2:].split(' || ');l=f"| {a} || {re.sub(r'.text{([^}]*)}',lambda m:m[1],b).replace(chr(92)+' ',' ').replace(chr(92)+'%','%')}";assert chr(92) not in l,l
    if l[:2]=='| ' and ' || ' in l:a,b=l.split(' || ',1);l=a+' || '+re.sub(r'(?<=[\d)%])([−+÷×=])(?=[\d(])',r' \1 ',b)
    return l if l[:2]=='[[' else re.sub(r'(?<=[XY\d]),(?=[+XYt])',',\u200b',l)
def les(K,terms,tf,h1,g1,h2,g2,h3,g3,aw,wx,md):
    k=K.replace('-','');assert len(terms)>=4 and len(tf)>=6,K;assert len({t[0] for t in terms})==len(terms)==len({t[1] for t in terms}),K
    bank(K,terms,tf);left={n+k:CAP[n+k] for n in('bD','bR','bT','bF')};out=[]
    for h,g,pr in((h1,g1,'DRTF'),(h2,g2,'RTFD'),(h3,g3,'FTRD')):
        L=[x for x in h.strip().split('\n') if x.strip()];p=[('z'+a.split(':')[0],int(a.split(':')[1])) for a in g.split()];need=20-len(L)-sum(n for _,n in p)
        if need>0:                                                        # the rest comes from the words and the sentences, a little of each
            u=dict.fromkeys(('b'+c+k for c in pr),0)
            while need>0:
                ch=[z for z in u if left[z]>0];assert ch,(K,'not enough questions',need)
                z=min(ch,key=lambda q:(u[q]*(1+.6*list(u).index(q)),list(u).index(q)));u[z]+=1;left[z]-=1;need-=1
            p+=[(z,n) for z,n in u.items() if n]
        out.append(('\n'.join('hc | '+x for x in L),p))
    K='biology-'+K;QS[K]=out;AW[K]=['z'+a for a in aw.split()];MD[K]=[mdl(l) for l in md]
    n4=[terms[i:i+4] for i in range(0,len(terms)-3,4)];j=' ; '.join                     # more written questions, from the words and the sentences
    WX[K]=[dict(x,q='Match each item with the right one.') if x['q']=='Match.' else x for x in wx]+[g_('Match the word and its meaning.',j(t[0] for t in x),j(t[1] for t in x),'Read the meaning, then find the word') for x in n4 if not any(';' in t[0]+t[1] for t in x)]
    for i in range(0,min(len(tf)-5,3),3) if len(tf)<12 else (0,6):WX[K].append(c_('Tap ALL the true sentences.',j(t[0] for t in tf[i:i+3]),j(t[1] for t in tf[i+3:i+6]),'The false ones, corrected ; '+j(t[0] for t in tf[i+3:i+6])))
    for a in (g1+' '+g2+' '+g3).split():RN['@z'+a.split(':')[0]]='Practice'
rs=lambda n:''.join(pk('ATCG') for _ in range(n))
# ---------- DNA, RNA, proteins
@gen
def qCo():
    s=rs(9);c=s.translate(DD);w=[s.translate(DR),s,s[::-1].translate(DD),c[:4]+c[4:].translate(DD),s.translate(str.maketrans('ATCG','CGAT'))];assert 'A' in s and len(set(s))>2
    return f'One strand of DNA is {tri(s)}. What is the other strand?',tri(c),D3(tri(c),[tri(x) for x in w]),['A faces T, and C faces G','Do it letter by letter: '+tri(c)]
@gen
def qPa():
    b=pk('ATCG');c=b.translate(DD);n={'A':'Adenine','T':'Thymine','C':'Cytosine','G':'Guanine'};h=2 if b in'AT' else 3
    if rn.random()<.5:return f'In DNA, which base faces {n[b]} ({b})?',f'{n[c]} ({c})',D3(f'{n[c]} ({c})',[f'{n[z]} ({z})' for z in'ATCG' if z!=b]+['Uracil (U)']),['A with T, C with G']
    return f'How many hydrogen bonds are between {b} and {c}?',str(h),D3(str(h),['1','2','3','4']),['A = T: 2 bonds. C ≡ G: 3 bonds'],['n',h,str(h),'=']
@gen
def qPc():
    b=pk('ATCG');v=rn.randint(11,39);assert v!=25;c=b.translate(DD);r=50-v;t=pk('ATCG');assert t!=b;x=v if t==c else r
    return QN(f'A DNA molecule has {v}% of {b}. What is the percentage of {t}?',x,'%',[v,r,100-v,2*v,100-2*v],[f'{b} = {c} = {v}%',*([] if t==c else [f'{b} + {c} = {2*v}%','The two others together: '+f'100 − {2*v} = {100-2*v}%',f'{t} = {100-2*v} ÷ 2 = {r}%'])])
@gen
def qPn():
    a=rn.randint(2,9)*pk([5,10,100]);g=rn.randint(2,9)*pk([5,10,100]);assert a!=g;k=pk([0,1,2,3])
    if k==0:return QN(f'A DNA molecule has {nb(a)} A and {nb(g)} G. How many nucleotides are in it?',2*(a+g),'',[a+g,2*a,2*g,4*(a+g)],['T = A and C = G',f'2 × {nb(a)} + 2 × {nb(g)} = {nb(2*(a+g))}'])
    if k==1:return QN(f'A DNA molecule has {nb(a)} A and {nb(g)} G. How many pairs of bases are in it?',a+g,'',[2*(a+g),a,g,2*a+3*g],[f'{nb(a)} pairs A–T and {nb(g)} pairs C–G',f'{nb(a)} + {nb(g)} = {nb(a+g)}'])
    if k==2:return QN(f'A DNA molecule has {nb(a)} pairs A–T and {nb(g)} pairs C–G. How many hydrogen bonds are in it?',2*a+3*g,'',[3*a+2*g,a+g,2*(a+g),3*(a+g)],['A = T: 2 bonds. C ≡ G: 3 bonds',f'2 × {nb(a)} + 3 × {nb(g)} = {nb(2*a+3*g)}'])
    n=2*(a+g);return QN(f'A DNA molecule has {nb(n)} nucleotides. {nb(a)} of them have the base T. How many have the base G?',g,'',[a,n-a,n-2*a,a+g],[f'A = T = {nb(a)}, so A + T = {nb(2*a)}',f'C + G = {nb(n)} − {nb(2*a)} = {nb(2*g)}',f'G = {nb(2*g)} ÷ 2 = {nb(g)}'])
@gen
def qPm():
    p=pk([.1,.15,.2,.3,.35,.4]);n=pk([100,200,400,500,1000]);b=pk('ATCG');o=pk('ATCG');assert o!=b;c=b.translate(DD);tot=2*n;x=round(tot*(p if o==c else .5-p))
    return QN(f'A DNA molecule is {n} base pairs long. It has {nb(p*100)}% of {b}. How many {o} are in it?',x,'',[round(n*p),round(tot*p),round(tot*(.5-p)),round(n*(.5-p)),n],[f'{n} pairs = {tot} nucleotides',f'{b} = {c} = {nb(p*100)}%'+('' if o==c else f', so {o} = 50 − {nb(p*100)} = {nb(50-p*100)}%'),f'{nb((p if o==c else .5-p)*100)}% of {tot} = {nb(x)}'])
def gene(n,stop=True):
    """mRNA: AUG + n-1 codons (+ stop)"""
    ok=[c for c in CODE if CODE[c]!='Stop' and c!='AUG'];return 'AUG'+''.join(pk(ok) for _ in range(n-1))+(pk(['UAA','UAG','UGA']) if stop else '')
key=lambda m:', '.join(f'{c}: {CODE[c]}' for c in sorted({m[i:i+3] for i in range(0,len(m),3)}))
@gen
def qMr():
    s=rs(9);c=s.translate(DR);assert len(set(s))>2 and 'A' in s
    if rn.random()<.6:return f'The transcribed strand of DNA is {tri(s)}. What is the mRNA?',tri(c),D3(tri(c),[tri(x) for x in(s.translate(DD),s.replace('T','U'),c[::-1],s)]),['mRNA is complementary to the transcribed strand','A → U, T → A, C → G, G → C: '+tri(c)]
    m=s.replace('T','U');assert 'T' in s;return f'The non-transcribed strand of DNA is {tri(s)}. What is the mRNA?',tri(m),D3(tri(m),[tri(x) for x in(s.translate(DR),s.translate(DD),m[::-1],s)]),['mRNA is like the non-transcribed strand','Only T becomes U: '+tri(m)]
@gen
def qRt():
    m=''.join(pk('AUCG') for _ in range(9));t=m.translate(RD_);n=m.replace('U','T');assert 'U' in m and 'A' in m and t!=n
    if rn.random()<.5:return f'The mRNA is {tri(m)}. What is the transcribed strand of DNA?',tri(t),D3(tri(t),[tri(x) for x in(n,m.translate(RR),t[::-1],m)]),['It is complementary to the mRNA, with T and no U','U → A, A → T, C → G, G → C: '+tri(t)]
    return f'The mRNA is {tri(m)}. What is the non-transcribed strand of DNA?',tri(n),D3(tri(n),[tri(x) for x in(t,m.translate(RR),n[::-1],m)]),['It is like the mRNA, with T in the place of U',tri(n)]
@gen
def qAa():
    m=gene(4,False);a=aas(m);c=' – '.join(a);o=[' – '.join(x) for x in(a[::-1],[a[0],a[2],a[1],a[3]],[a[0],a[1],a[3],a[2]],[a[1],a[0],a[2],a[3]],[a[0],a[3],a[2],a[1]])]
    if rn.random()<.5:return f'The mRNA is {tri(m)}. What are the amino acids? ({key(m)})',c,D3(c,o),['Cut the mRNA into codons of 3 letters','One codon gives one amino acid: '+c]
    t=m.translate(RD_);return f'The transcribed strand is {tri(t)}. What are the amino acids? (Codons: {key(m)})',c,D3(c,o),['First the mRNA: '+tri(m),'Then one codon gives one amino acid: '+c]
@gen
def qAs():
    m=gene(rn.randint(3,5));a=aas(m)[:-1];x=gene(2,False)[3:];f=m+x;return QN(f'The mRNA is {tri(f)}. How many amino acids are in the peptide? (UAA, UAG and UGA are stop codons)',len(a),'',[len(a)+1,len(a)+2,len(a)-1,len(f)],['Start at AUG',f'Stop at {m[-3:]}: it gives no amino acid',f'Before it: {len(a)} codons, {len(a)} amino acids'])
@gen
def qAn():
    c=pk([z for z in CODE if CODE[z]!='Stop']);a=c.translate(RR);k=rn.random();assert a!=c
    if k<.5:return f'The codon on the mRNA is {c}. What is the anticodon of its tRNA?',a,D3(a,[c,c.translate(RD_),a[::-1],c[::-1]]),['The anticodon is complementary to the codon','A with U, C with G: '+a]
    return f'A tRNA has the anticodon {a}. Which codon does it face?',c,D3(c,[a,a.translate(RD_),c[::-1],a[::-1]]),['A with U, C with G: '+c]
@gen
def qLe():
    n=rn.randint(20,400);k=pk([0,1,2])
    if k==0:return QN(f'A protein has {n} amino acids. How many nucleotides of the mRNA code for these amino acids (without the stop codon)?',3*n,'',[n,n//3+1,6*n,3*n+30],['1 amino acid = 1 codon = 3 nucleotides',f'3 × {n} = {nb(3*n)}'])
    if k==1:return QN(f'A coding mRNA has {nb(3*n+3)} nucleotides, from the start codon to the stop codon included. How many amino acids does it give?',n,'',[n+1,3*n,3*n+3,n+2],[f'{nb(3*n+3)} ÷ 3 = {n+1} codons','The stop codon gives no amino acid',f'{n+1} − 1 = {n}'])
    return QN(f'A peptide has {n} amino acids. How many peptide bonds are in it?',n-1,'',[n,n+1,2*n,3*n],['One bond between two neighbours',f'{n} − 1 = {n-1}'])
@gen
def qPe():
    k=rn.randint(2,5);import math as _m
    if rn.random()<.5:
        n=rn.randint(3,5);v=_m.factorial(n);L_=rn.sample(['Arg','Trp','Cys','Val','Ala','Gly','Ser','Leu','Lys','His'],n);return QN(f'We use {", ".join(L_[:-1])} and {L_[-1]}, each one once. How many different peptides can we make?',v,'',[n,n*n,n**n,2**n,v//2],[f'{n} choices for the first place, then {n-1}…',' × '.join(str(i) for i in range(n,0,-1))+f' = {v}'])
    n=pk([2,3,4]);b=pk([2,3,4,5,20]);assert b**n<=160000;return QN(f'We have {b} types of amino acids. How many different peptides of {n} amino acids can we make? (The same one can come again)',b**n,'',[b*n,n**b if b<9 else n*b*2,b+n,b**n//2],[f'{b} choices for each place',' × '.join([str(b)]*n)+f' = {nb(b**n)}'])
@gen
def qMu():
    m=gene(4,False);i=rn.randrange(3,12);b=pk([z for z in'AUCG' if z!=m[i]]);x=m[:i]+b+m[i+1:];a,c=aas(m),aas(x);j=i//3;d=m.replace('U','T');e=x.replace('U','T')
    t='silent' if a[j]==c[j] else 'nonsense' if c[j]=='Stop' else 'missense';assert t!='missense' or rn.random()<.55
    N={'silent':'Silent: the same amino acid','missense':'Missense: one other amino acid','nonsense':'Nonsense: a stop codon, the protein is shorter','fs':'Frameshift: all the codons after it change'}
    return f'Non-transcribed strand: normal {tri(d)}, mutant {tri(e)}. Which mutation is it? ({key(m+x)})',N[t],[N[z] for z in N if z!=t],[f'One base is replaced: {d[i]} → {e[i]}',f'Codon {m[j*3:j*3+3]} ({a[j]}) becomes {x[j*3:j*3+3]} ({c[j]})',N[t]]
@gen
def qMk():
    s=rs(12);i=rn.randint(2,9);k=pk([0,1,2]);b=pk([z for z in'ATCG' if z!=s[i]])
    if k==1:assert s[i]!=s[i-1] and s[i]!=s[i+1]
    if k==2:assert b!=s[i-1]
    x=[s[:i]+b+s[i+1:],s[:i]+s[i+1:],s[:i]+b+s[i:]][k];c=['Substitution','Deletion','Insertion'][k]
    return f'Normal gene: {tri(s)}. Mutant: {tri(x)}. What is this mutation?',c,[z for z in('Substitution','Deletion','Insertion') if z!=c]+['No mutation'],[['The same length: one base takes the place of another','One base is missing: it is shorter','One base more: it is longer'][k],f'At the place {i+1}: '+[f'{s[i]} becomes {b}',f'{s[i]} is lost',f'{b} is added'][k]]
# ---------- cells and chromosomes
@gen
def qNc():
    n=rn.randint(2,8);k=pk([0,1,2]);a=pk([1,1,2,3,5,10])
    if k<2:return QN(f'{a} cell{"s" if a>1 else ""} divide{"" if a>1 else "s"} by mitosis {n} times. How many cells do we get?',a*2**n,'',[a*2*n,a*n,2**n+a,a*2**(n-1),a*n*n],['Each mitosis: × 2',f'{str(a)+" × " if a>1 else ""}2 to the power {n} = {nb(a*2**n)}'])
    return QN(f'One cell gives {2**n} cells by mitosis. How many divisions one after the other?',n,'',[n+1,n-1,2**n//2,n+2],['2 → '+' → '.join(str(2**i) for i in range(2,n+1)) if n>1 else '2',f'2 multiplied {n} times by itself = {2**n}, so {n}'])
@gen
def qCd():
    n=rn.randint(2,6);d=pk([10,12,15,16,18,20,22,24,30]);k=pk([0,1])
    if k:return QN(f'One cell gives {2**n} cells in {n*d} hours. How long is one cell cycle?',d,'h',[n*d,round(n*d/2**n,2),d+n,2*d,n],[f'{2**n} cells: {n} divisions',f'{n*d} ÷ {n} = {d} h'])
    return QN(f'A cell cycle takes {d} hours. How many cells does one cell give after {n*d} hours?',2**n,'',[2*n,n,2**(n+1),n*n,2**n+2],[f'{n*d} ÷ {d} = {n} cycles',f'2 multiplied {n} times by itself = {2**n}'])
SPC=[('a human cell',46),('an onion cell',16),('a mouse cell',40),('a dog cell',78),('a pea cell',14),('a corn cell',20),('a tomato cell',24),('a fruit fly cell',8),('a rat cell',42),('a potato cell',48)]
@gen
def qCh():
    n,c=pk(SPC);k=pk([0,1,2,3,4,5]);P=[('G1',c,c),('G2',c,2*c),('metaphase',c,2*c),('prophase',c,2*c)]
    if k<2:
        p,a,b=pk(P);w='chromatids' if k else 'molecules of DNA';return QN(f'2n = {c} for {n}. How many {w} are in it at {p}?',b,'',[c//2,c,2*c,4*c],[f'{c} chromosomes at {p}',f'Each one has {b//a} chromatid{"s" if b>a else ""}, and 1 chromatid = 1 molecule of DNA',f'{c} × {b//a} = {b}'])
    if k==2:return QN(f'2n = {c} for {n}. How many chromosomes has each daughter cell after mitosis?',c,'',[c//2,2*c,4*c,c+2],['Mitosis keeps the number of chromosomes',f'2n = {c}'])
    if k==3:return QN(f'2n = {c} for {n}. How many chromosomes are in a gamete of this species?',c//2,'',[c,2*c,c//2+1,c-1],['Gametes are haploid: n',f'{c} ÷ 2 = {c//2}'])
    if k==4:return QN(f'2n = {c} for {n}. How many pairs of homologous chromosomes are in it?',c//2,'',[c,2*c,c-1,c//2-1],[f'{c} ÷ 2 = {c//2} pairs'])
    return QN(f'2n = {c} for {n}. In anaphase, how many chromosomes go to each pole?',c,'',[c//2,2*c,4*c,c+1],['Each chromosome splits: one chromatid to each pole',f'{c} to one pole, {c} to the other'])
@gen
def qQd():
    q=pk([2,3,3.2,4,5,6,6.6,7,8,10]);k=pk([0,1,2,3,4]);u='pg';st='A normal body cell has '+nb(q)+' pg of DNA at G1. '
    if k==0:return QN(st+'How much at G2?',2*q,u,[q,q/2,3*q,4*q],['In S, the DNA doubles',f'2 × {nb(q)} = {nb(2*q)} pg'])
    if k==1:return QN(st+'How much in each daughter cell after mitosis?',q,u,[2*q,q/2,4*q,3*q],['G2: '+nb(2*q)+' pg','Mitosis shares it in two: '+nb(q)+' pg'])
    if k==2:return QN(st+'How much in a gamete (after meiosis)?',q/2,u,[q,2*q,q/4,4*q],['G2: '+nb(2*q)+' pg','Two divisions: ÷ 4',nb(q/2)+' pg'])
    if k==3:return QN(st+'How much at metaphase of mitosis?',2*q,u,[q,q/2,3*q,4*q],['The chromosomes still have 2 chromatids','2 × '+nb(q)+' = '+nb(2*q)+' pg'])
    return QN(f'A cell has {nb(2*q)} pg of DNA at prophase of mitosis. How much at G1, before S?',q,u,[2*q,4*q,q/2,3*q],['Prophase: after S, so it is double',nb(2*q)+' ÷ 2 = '+nb(q)+' pg'])
@gen
def qPh():
    p,k=pk([(a,b) for a in'IPMAT' for b in(0,1)]);N={'I':'Interphase','P':'Prophase','M':'Metaphase','A':'Anaphase','T':'Telophase'};W={'I':'The nucleus is there, and the chromosomes are thin threads (chromatin)','P':'The chromosomes appear, the nuclear membrane disappears','M':'The chromosomes are on a line in the middle: the equatorial plate','A':'The chromatids go to the two poles','T':'Two groups at the poles, and the cell starts to divide in two'}
    v=rn.randint(1,3);return f'A{" plant" if k else "n animal"} cell. Which phase is it?[[S =mit:{p},{k},{v} 0]]',N[p],D3(N[p],list(N.values())),[W[p]]
KF=[('a normal male','46,XY','46 chromosomes, X and Y'),('a normal female','46,XX','46 chromosomes, X and X'),('a male with Down syndrome (trisomy 21)','47,XY,+21','One more chromosome 21: 47'),('a female with Down syndrome (trisomy 21)','47,XX,+21','One more chromosome 21: 47'),('a person with Klinefelter syndrome','47,XXY','A male with one more X'),('a person with Turner syndrome','45,X','A female with only one X'),('a female with trisomy X','47,XXX','Three X'),('a male with trisomy 18','47,XY,+18','One more chromosome 18'),('a female with trisomy 13','47,XX,+13','One more chromosome 13'),('a female with monosomy 13','45,XX,−13','One chromosome 13 is missing: 45'),('a male with monosomy 21','45,XY,−21','One chromosome 21 is missing: 45'),('a normal oocyte','23,X','A gamete: n = 23, always X'),('a normal sperm cell with Y','23,Y','A gamete: n = 23'),('a sperm cell with Y and one more chromosome 21','24,Y,+21','23 + 1 = 24'),('an oocyte with one more chromosome 21','24,X,+21','23 + 1 = 24'),('a normal male with chromosome 21 on chromosome 14','45,XY,t(14;21)','Two chromosomes are joined: 45 to count'),('a normal female with chromosome 21 on chromosome 14','45,XX,t(14;21)','Two chromosomes are joined: 45 to count'),('a male with Down syndrome by translocation of 21 on 14','46,XY,+21,t(14;21)','Two chromosomes 21, and a third one joined to 14')]
@gen
def qKf():
    d,f,w=pk(KF);k=rn.random()
    if k<.5:return f'Write the chromosomal formula of {d}.',f,D3(f,[z[1] for z in KF]),[w,'Order: number, sex chromosomes, abnormality',f]
    return f'Who has the chromosomal formula {f}?',d,D3(d,[z[0] for z in KF]),[w]
@gen
def qKr():
    s,x,t=pk([('XY','',''),('XX','',''),('XY','21','+'),('XX','21','+'),('XY','18','+'),('XX','13','+'),('XY','13','+'),('XX','18','+'),('XXY','',''),('X','',''),('XXX','',''),('XX','21','-'),('XY','13','-'),('XX','18','-')])
    n=44+len(s)+(1 if t=='+' else -1 if t else 0);f=lambda n,s,e='':f'{n},{s}'+(f',{e}' if e else '');e=('+' if t=='+' else '−')+x if t else '';c=f(n,s,e)
    o=[f(46,'XY'),f(46,'XX'),f(47,'XY','+21'),f(47,'XX','+21'),f(47,'XXY'),f(45,'X'),f(47,'XXX'),f(47,s,'+13'),f(47,s,'+18'),f(45,s,'−21'),f(45,s,'−13')]
    return f'Which chromosomal formula has this karyotype?[[S =kar:{s},{t+x} 0]]',c,D3(c,o),['Look for a group with 3 or 1, not 2'+(f': number {x}' if t else ''),f'Sex chromosomes: {s}',f'Total: {n}. The formula: {c}']
@gen
def qFr():
    k=pk([0,1,2]);n=rn.randint(1,4)
    if k==0:L_=[rn.randint(2,14)*100 for _ in range(n+1)];return QN(f'A restriction enzyme cuts a linear DNA. The gel shows {len(L_)} bands: {", ".join(nb(z) for z in sorted(L_,reverse=True))} base pairs. What is the size of the DNA?',sum(L_),'bp',[max(L_),sum(L_)//2,sum(L_)+100,min(L_),sum(L_)-min(L_)],['The fragments together make the DNA',' + '.join(nb(z) for z in L_)+' = '+nb(sum(L_))]) if len(set(L_))==len(L_) else (_ for _ in ()).throw(AssertionError())
    if k==1:return QN(f'A linear DNA has {n} site{"s" if n>1 else ""} for a restriction enzyme. How many fragments do we get?',n+1,'',[n,n+2,2*n+3,n-1],['Cut a rope 1 time: 2 pieces',f'{n} + 1 = {n+1}'])
    n+=1;return QN(f'After one enzyme, a linear DNA gives {n} different fragments. How many sites has this enzyme?',n-1,'',[n,n+1,2*n,n+3],['fragments = sites + 1',f'{n} − 1 = {n-1}'])
# ---------- enzymes: read a table
TBE=[('pH','the pH',[('salivary amylase',[4,5,6,6.8,8,9],[0,1,3,5,2.7,0]),('pepsin',[1,1.5,2,3,4,5],[6,14,20,9,3,0]),('trypsin',[5,6,7,8,9,10],[1,5,12,18,10,2])]),('temperature (°C)','the temperature',[('an enzyme',[0,10,20,30,37,50,60],[0,2,6,12,18,7,0]),('an enzyme',[5,15,25,35,40,55,70],[1,4,9,17,20,6,0])])]
@gen
def qTb():
    h,nm,L_=pk(TBE);e,X,Y=pk(L_);k=pk([0,1,2,3]);j=Y.index(max(Y));m=pk([1,2,10]);Y=[y*m for y in Y];t=f'{up(h)}: {", ".join(nb(x) for x in X)}. Rate of the reaction of {e}: {", ".join(nb(y) for y in Y)}. ';u='' if h=='pH' else ' °C';q_='pH ' if h=='pH' else ''
    if k==0:return t+f'What is the optimum {"pH" if h=="pH" else "temperature"}?',nb(X[j])+u,D3(nb(X[j])+u,[nb(x)+u for x in X]),['The optimum: the rate is at its maximum',f'Maximum {nb(Y[j])} at {q_}{nb(X[j])}{u}']
    if k==1:
        i=rn.randrange(0,j);return t+f'What happens to the rate from {q_}{nb(X[i])}{u} to {q_}{nb(X[j])}{u}?',f'The rate increases from {nb(Y[i])} to {nb(Y[j])}',[f'The rate decreases from {nb(Y[j])} to {nb(Y[i])}','The rate is constant',f'The rate increases from {nb(X[i])} to {nb(X[j])}'],[f'At {q_}{nb(X[i])}{u}: {nb(Y[i])}. At {q_}{nb(X[j])}{u}: {nb(Y[j])}','Give the two values of the **rate**'.replace('**','')]
    if k==2:
        i=rn.randrange(j+1,len(X));return t+f'What happens to the rate from {q_}{nb(X[j])}{u} to {q_}{nb(X[i])}{u}?',f'The rate decreases from {nb(Y[j])} to {nb(Y[i])}',[f'The rate increases from {nb(Y[i])} to {nb(Y[j])}','The rate is constant',f'The rate decreases from {nb(X[i])} to {nb(X[j])}'],[f'At {q_}{nb(X[j])}{u}: {nb(Y[j])}. At {q_}{nb(X[i])}{u}: {nb(Y[i])}']
    z=[x for x,y in zip(X,Y) if y==0];assert z;x=pk(z);return t+f'What do we say about the enzyme at {q_}{nb(x)}{u}?','It is not active',['It works at its best','It is a little slower','It makes more product'],[f'The rate is 0 at {q_}{nb(x)}{u}: no reaction']
@gen
def qSp():
    a=rn.randint(2,9);v=rn.randint(2,12);t=pk([5,10,15,20,30,60]);k=pk([0,1]);u='mg/min'
    if k:return QN(f'An enzyme makes {nb(v*t)} mg of product in {t} min. What is the rate of the reaction?',v,u,[v*t,round(t/(v*t),3),v+t,2*v],['rate = product ÷ time',f'{nb(v*t)} ÷ {t} = {v} mg/min'])
    t1=t;t2=t+pk([5,10,20]);p=rn.randint(1,9)*5;return QN(f'At {t1} min there are {p} mg of product. At {t2} min there are {p+v*(t2-t1)} mg. What is the rate between these two times?',v,u,[p+v*(t2-t1),v*(t2-t1),round((p+v*(t2-t1))/t2,2),v+2],['rate = change of product ÷ change of time',f'({p+v*(t2-t1)} − {p}) ÷ ({t2} − {t1}) = {v*(t2-t1)} ÷ {t2-t1} = {v}'])
@gen
def qSu():
    m=pk([30,40,50,60,80]);n=pk([5,6]);s=pk([10,20,5]);X=[s*i for i in range(n+3)];Y=[min(m,round(m*i/n)) for i in range(n+3)];assert m%n==0;k=pk([0,1,2]);t=f'Substrate (g/L): {", ".join(map(str,X))}. Rate (g/min): {", ".join(map(str,Y))}. '
    if k==0:return QN(t+'What is the maximum rate?',m,'g/min',[X[n],Y[n-1],Y[1],X[-1]],['The rate stops at one value',f'{m} g/min, and it does not change after'])
    if k==1:return QN(t+'From which concentration is the enzyme saturated?',X[n],'g/L',[m,X[n-1],X[-1],X[1],X[n+1]],[f'The rate is {m} at {X[n]} g/L, and it stays {m}'])
    return t+f'Why does the rate stay at {m}?','All the active sites are busy',['The enzyme is destroyed','There is no more substrate','The substrate becomes an enzyme'],['More substrate finds no free active site','The enzyme is saturated']
# ---------- how to answer
VB=[(v,'A',w) for v,w in[('Specify','the answer, and why'),('Identify','the answer, and why'),('Determine','the answer, and why'),('Deduce','since…, therefore…'),('Verify that','the reason first, then: it is true or it is false'),('Show that','the reason: it is always true'),('Explain','scientific reasoning, with what you learned'),('Interpret','the analysis, and what it means'),('Analyze','what you see: it increases, it decreases, with values'),('Compare','what is the same, and what is different'),('Distinguish','only the differences'),('Justify','the reason')]]+[(v,'B',w) for v,w in[('Indicate','only the answer'),('Pick out','the words of the text'),('Conclude','one sentence: the result'),('Name','only the name'),('List','the items, one under the other'),('Pose a problem','a question, with ?'),('Formulate a hypothesis','a possible answer: maybe…')]]+[(v,'C',w) for v,w in[('Schematize','a drawing, with labels and a title'),('Tabulate','a table, with a title'),('Transform the table into a graph','axes, units, scale, points and a title'),('Describe','the steps in order, with verbs')]]
VC={'A':'With justification','B':'Without justification','C':'Communication: draw, table, text'}
@gen
def qVb():
    v,g,w=pk(VB);k=rn.random()
    if k<.45:return f'“{v}…” Which type of question is it?',VC[g],[VC[z] for z in VC if z!=g]+['A calculation only'],[f'{v}: {w}']
    if k<.75:return f'The question starts with “{v}…”. What do we write?',w,D3(w,[z[2] for z in VB]),[f'{v}: {w}',VC[g]]
    o=[z for z in VB if z[1]!=g];return f'Which verb is of the type “{VC[g].lower()}”?',v,D3(v,[z[0] for z in o]),[f'{v}: {w}']
DT=[('the mass of a plant (g)','time (days)',[0,5,10,15,20]),('the number of cells','time (h)',[0,10,20,30,40]),('the temperature of the water (°C)','time (min)',[0,2,4,6,8]),('the concentration of glucose (g/L)','time (h)',[0,1,2,3,4]),('the rate of the reaction (mg/min)','pH',[4,5,6,7,8]),('the consumption of O2 (mL/h)','temperature (°C)',[10,15,20,25,30])]
@gen
def qAz():
    y,x,X=pk(DT);u=rn.random()<.5;a=rn.randint(1,9);s=rn.randint(1,6);Y=[a+s*i for i in range(5)];Y=Y if u else Y[::-1];t=f'{up(x)}: {", ".join(map(str,X))}. {up(y)}: {", ".join(map(str,Y))}. ';ch,dn=('increases','decreases') if u else('decreases','increases');xn=x.split(' (')[0];yn=re.sub(r' \(.*','',y)
    un=lambda z:(lambda m:(m[1] if m[1][0]=='°' else ' '+m[1]) if m else '')(re.search(r'\((.*)\)',z));c=f'When the {xn} increases from {X[0]} to {X[-1]}{un(x)}, {yn} {ch} from {Y[0]} to {Y[-1]}{un(y)}'.replace('the pH','pH')
    if rn.random()<.6:return t+'Which sentence is a good analysis?',c,[c.replace(f'{yn} {ch} from',f'{yn} {dn} from'),f'{up(yn)} changes with the {xn}'.replace('the pH','pH'),f'{up(yn)} is {Y[0]}'],['Say the change (increases or decreases), and give the values',f'From {Y[0]} to {Y[-1]}: it {ch}']
    return QN(t+f'By how much does {yn} change from {X[1]} to {X[3]}?',2*s,'',[s,3*s,4*s,Y[1],Y[3]],[f'At {X[1]}: {Y[1]}. At {X[3]}: {Y[3]}',f'The difference: {2*s}'])
@gen
def qGr():
    y,x,X=pk(DT);k=pk([0,1,2]);yn=re.sub(r' \(.*','',y);xn=x.split(' (')[0]
    if k==0:return f'We draw {y} as a function of {x}. What is on the horizontal axis?',up(x),[up(y),'The title','The two together'],['“y as a function of x”: x is on the horizontal axis']
    if k==1:return f'We draw {y} as a function of {x}. Which title is good?',f'Variation of {yn} as a function of {xn}',[f'Variation of {xn} as a function of {yn}',f'{up(yn)}','A graph with two axes'],['Title: variation of (vertical axis) as a function of (horizontal axis)']
    m=pk([20,30,40,50,60,80,100,120,150,200,300,400]);c=pk([4,5,8,10]);return QN(f'The values go from 0 to {m}. We have {c} cm on the axis. What is the scale: 1 cm for …?',m/c,'',[c,m,m*c,c/m*100 if c/m*100!=m/c else 1,2*m/c],['biggest value ÷ length',f'{m} ÷ {c} = {nb(m/c)}'])
# ---------- alleles
@gen
def qAl():
    k=pk([0,1,2,3]);a,b=pk([('A','a'),('B','b'),('N','m'),('R','r')])
    if k==0:g=pk([a+a,b+b,a+b]);h='homozygous' if g[0]==g[1] else 'heterozygous';return f'A person has the genotype {g[0]}//{g[1]}. What is this person?',h,D3(h,['homozygous','heterozygous','haploid','a gamete']),['Two identical alleles: homozygous. Two different alleles: heterozygous']
    if k==1:g,h=pk([((a,b),a),((a,a),a),((b,b),b)]);return f'{a} is dominant, {b} is recessive. The genotype is {g[0]}//{g[1]}. Which phenotype do we see?',f'[{h}]',D3(f'[{h}]',[f'[{a}]',f'[{b}]',f'[{a}{b}]','[0]']),['One dominant allele is enough to see it' if h==a else 'The recessive one shows only with two copies']
    p,q=pk([((a,b),(a,b)),((a,b),(b,b)),((a,a),(b,b)),((a,a),(a,b))]);n=sum(x==b and y==b for x in p for y in q);v=25*n
    return QN(f'{b} is recessive. The parents are {p[0]}//{p[1]} and {q[0]}//{q[1]}. What is the chance that a child is {b}//{b}?',v,'%',[0,25,50,75,100],[f'One parent gives {" or ".join(dict.fromkeys(p))}, the other gives {" or ".join(dict.fromkeys(q))}',f'{n} of the 4 boxes is {b}//{b}: {v}%' if n==1 else f'{n} of the 4 boxes are {b}//{b}: {v}%'])
# ---------- more question makers
@gen
def qCp():
    L_=[('chromosomes','number of chromosomes',[46,40,78,14,16,20,48]),('amino acids','number of amino acids',[21,30,51,86,110,124]),('base pairs','size',[200,300,500,700,900])];w,n,V=pk(L_);a,b=rn.sample(V,2);x,y=pk([('A','B'),('M','N'),('X','Y')]);k=pk([0,1,2]);T_={'chromosomes':'cell','amino acids':'protein','base pairs':'DNA'}[w];t=f'{T_[0].upper()+T_[1:]} {x} has {a} {w}. {T_[0].upper()+T_[1:]} {y} has {b} {w}. '
    if k==0:c=f'{x} has {a} {w}, while {y} has {b}';return t+'Which sentence compares them well?',c,[f'{x} and {y} are different',f'{x} has {a} {w}',f'Maybe {x} has more {w} than {y}'],['Give the two, with “while”',c]
    if k==1:c=f'{x} has {"more" if a>b else "fewer"} {w} than {y}';return t+'Which difference is right?',c,[f'{x} has {"fewer" if a>b else "more"} {w} than {y}',f'{x} has the same number of {w} as {y}',f'{y} has no {w}'],[f'{a} {">" if a>b else "<"} {b}']
    c=f'Both have {w}';return t+'Which sentence is a similarity?',c,[f'{x} has {a} and {y} has {b}',f'{x} has {"more" if a>b else "fewer"} than {y}',f'Maybe {x} is bigger'],['A similarity: what is the same in the two. “Both …”']
@gen
def qKi():
    s,x,t=pk([('XY','',''),('XX','',''),('XY','21','+'),('XX','21','+'),('XY','18','+'),('XX','13','+'),('XY','13','+'),('XX','18','+'),('XX','21','-'),('XY','13','-'),('XX','18','-'),('XX','8','+'),('XY','9','+')]);k=pk([0,1,2]);f=f'[[S =kar:{s},{t+x} 0]]'
    if k==0:c='A female' if s=='XX' else 'A male';return 'What is the sex of this person?'+f,c,['A male' if s=='XX' else 'A female','We cannot know','A gamete, no sex'],[f'Pair 23 is {s}']
    if k==1:n=46+(1 if t=='+' else -1 if t else 0);return QN('How many chromosomes are in this karyotype?'+f,n,'',[45,46,47,23,48],['23 pairs = 46'+({'+':f', and one more chromosome {x}','-':f', but one chromosome {x} is missing','':''}[t]),f'{n} chromosomes'])
    c={'':'No anomaly','+':f'Trisomy {x}','-':f'Monosomy {x}'}[t];o=['No anomaly','Trisomy 21','Trisomy 18','Trisomy 13','Monosomy 21','Turner syndrome']+([f'Monosomy {x}' if t=='+' else f'Trisomy {x}'] if t else []);return 'What is the anomaly in this karyotype?'+f,c,D3(c,o),['Look for a group with 3 or with 1',{'':'All the groups have 2','+':f'There are 3 chromosomes {x}','-':f'There is only 1 chromosome {x}'}[t]]
FO=[('G1',0,1),('G2',0,2),('prophase',1,2),('metaphase',1,2),('anaphase',1,1),('the end of telophase',0,1)]
@gen
def qFo():
    p,c,n=pk(FO);k=pk([0,1,2,3]);W=lambda c,n:('Condensed' if c else 'A thin thread')+f', with {n} chromatid{"s" if n>1 else ""}'
    if k==0:return f'How is a chromosome at {p}?',W(c,n),[W(a,b) for a in(0,1) for b in(1,2) if (a,b)!=(c,n)],[('Mitosis: condensed' if c else 'No condensation: a thin thread'),('After S and before anaphase: 2 chromatids' if n==2 else 'Before S, or after the separation: 1 chromatid')]
    if k==1:return QN(f'How many molecules of DNA are in one chromosome at {p}?',n,'',[3-n,4,46,0],['1 chromatid = 1 molecule of DNA',f'At {p}: {n} chromatid{"s" if n>1 else ""}'])
    m=pk([4,6,8,16,20,46]);
    if k==2:return QN(f'A body cell has 2n = {m}. How many chromatids are in it at {p}?',m*2 if n==2 or p=='anaphase' else m,'',[m,2*m,m//2,4*m],([f'{m} chromosomes, each with {n} chromatid{"s" if n>1 else ""}'] if p!='anaphase' else [f'{m} go to one pole and {m} to the other: the cell is not cut yet'])+[f'{m*2 if n==2 or p=="anaphase" else m} chromatids']) if p!='the end of telophase' else (_ for _ in ()).throw(AssertionError())
    p,q=pk([('a thin thread with 1 chromatid','G1'),('a thin thread with 2 chromatids','G2'),('condensed, with 2 chromatids','Metaphase'),('condensed, with 1 chromatid','Anaphase')]);return f'A chromosome is {p}. When is it?',q,[z for z in('G1','G2','Metaphase','Anaphase') if z!=q],['Thin thread: interphase. Condensed: mitosis','2 chromatids: from the end of S to metaphase']
@gen
def qCl():
    a,s,g,m=rn.randint(5,14),rn.randint(5,9),rn.randint(2,6),rn.randint(1,2);t=a+s+g+m;k=pk([0,1,2,3])
    if k==0:return QN(f'A cell cycle takes {t} h: S = {s} h, G2 = {g} h, mitosis = {m} h. How long is G1?',a,'h',[t-s,s+g+m,a+m,a+g],['cycle = G1 + S + G2 + mitosis',f'{t} − {s} − {g} − {m} = {a} h'])
    if k==1:return QN(f'G1 = {a} h, S = {s} h, G2 = {g} h, mitosis = {m} h. How long is the interphase?',a+s+g,'h',[t,a+s,s+g,a+g],['interphase = G1 + S + G2',f'{a} + {s} + {g} = {a+s+g} h'])
    if k==2:return QN(f'G1 = {a} h, S = {s} h, G2 = {g} h, mitosis = {m} h. How long is the cell cycle?',t,'h',[a+s+g,2*t,t+m,a+s],['cycle = interphase + mitosis',f'{a} + {s} + {g} + {m} = {t} h'])
    p=pk([10,20,25,40,50,75]);q=pk([60,80,120]);return QN(f'A mitosis takes {q} min. Prophase takes {p}% of it. How many minutes is the prophase?',p*q/100,'min',[q-p*q/100,p,q/p,q+p],[f'{p}% of {q} = {p} × {q} ÷ 100 = {nb(p*q/100)} min'])
@gen
def qRe():
    n=rn.randint(2,7);k=pk([0,1,2]);b=pk([100,200,300,400,500,600,700,800,900,1000,1200,1500])
    if k==0:return QN(f'One DNA molecule replicates {n} times. How many molecules do we get?',2**n,'',[2*n,n*n,2**(n-1),2**n-2,n],['Each time: × 2',f'2 multiplied {n} times by itself = {2**n}'])
    if k==1:return QN(f'A DNA of {b} base pairs is replicated one time. How many free nucleotides are used?',2*b,'',[b,4*b,b//2,3*b],['Two new strands',f'2 × {b} = {nb(2*b)}'])
    return QN(f'One DNA molecule replicates {n} times. How many of the molecules have one of the two old strands?',2,'',[1,0,2**n,n+2],['The two first strands are kept','Each one is in one molecule: 2'])
@gen
def qMm():
    n,c=pk(SPC);k=pk([0,1,2,3,4]);t=f'2n = {c} for {n}. '
    if k==0:return QN(t+'How many chromosomes has each cell after meiosis I?',c//2,'',[c,2*c,c//4,c-1],['Meiosis I separates the pairs: 2n → n',f'{c} ÷ 2 = {c//2}'])
    if k==1:return QN(t+'How many chromatids has each cell after meiosis I?',c,'',[c//2,2*c,4*c,c+2],[f'{c//2} chromosomes, each with 2 chromatids',f'{c//2} × 2 = {c}'])
    if k==2:return QN(t+'How many chromatids has each cell after meiosis II?',c//2,'',[c,2*c,c//4,c+1],[f'{c//2} chromosomes, each with 1 chromatid'])
    if k==3:g=c//2;return QN(f'A gamete of a species has {g} chromosomes. How many chromosomes has a body cell of this species?',c,'',[g,g//2,2*c,g+2],['n + n = 2n',f'2 × {g} = {c}'])
    m=rn.randint(2,9);o=rn.random()<.5;return QN(f'{m} cells do {"meiosis" if o else "mitosis one time"}. How many cells do we get?',m*(4 if o else 2),'',[m,2*m,4*m,8*m],[f'One cell gives {4 if o else 2}',f'{m} × {4 if o else 2} = {m*(4 if o else 2)}'])
CO=['black','gray','white','brown']
@gen
def qNu():
    a,b,c=rn.sample(CO,3);k=pk([0,1,2]);d=pk([z for z in CO if z not in(a,b,c)]);t=f'The nucleus of a body cell of a {a} mouse goes into the egg of a {b} mouse, without its nucleus. A {c} mouse carries the embryo. '
    if k==0:return t+'What color is the baby?',a,[b,c,d],['The genetic information is in the nucleus',f'The nucleus is from the {a} mouse']
    if k==1:return t+'Which mouse has the same DNA in the nucleus as the baby?',f'The {a} one',[f'The {b} one',f'The {c} one','None of them'],['The baby is a clone of the owner of the nucleus']
    s,z=pk(['XX','XY']),0;c_='A female' if s=='XX' else 'A male';return t.replace(f'a {a} mouse goes',f'a {a} {"female" if s=="XX" else "male"} mouse goes')+'What is the sex of the baby?',c_,['A male' if s=='XX' else 'A female','We cannot know','Half and half'],['The sex chromosomes are in the nucleus',f'The nucleus has {s}']
GF=[('living S',1,'living S'),('living R',0,'living R'),('dead S',0,'no living bacteria'),('dead S and living R',1,'living S'),('living R and the DNA of S',1,'living S'),('living R and the proteins of S',0,'living R'),('living R and the DNA of S, after an enzyme that destroys DNA',0,'living R')]
@gen
def qGf():
    i,d,b=pk(GF);k=pk([0,1]);t=f'We inject a mouse with {i} (S: with capsule, R: without). '
    if k==0:return t+'What happens?','The mouse dies' if d else 'The mouse lives',['The mouse lives' if d else 'The mouse dies','The mouse changes its color','The mouse becomes a bacterium'],['Only living S kill',{'living S':'Here there are living S','living R':'Here there are only R','dead S':'Here S are dead'}.get(i,'The DNA of S changes R into S' if d else 'Without the DNA of S, R stays R')]
    return t+'Which bacteria are in its blood after some days?',up(b),[z for z in('Living S','Living R','No living bacteria','Dead R only') if z!=up(b)],['R changes into S only with the DNA of S' if 'R' in i else 'Living bacteria multiply, dead ones do not']
OIL,EGG='oil','egg white (protein)'
@gen
def qIo():
    s=pk(['starch','starch',EGG,OIL]);e,o=pk([('saliva (amylase)','starch'),('pepsin at pH 2',EGG),('trypsin at pH 8',EGG),('lipase',OIL),('water',''),('boiled saliva','starch'),('boiled pepsin',EGG)]);T_=pk([0,37]);b=e[:4]=='boil';assert (T_==37 or (o==s and not b)) and (not b or o==s);k=pk([0,1])
    y=T_==37 and o==s and not b;t=f'A tube has {s} and {e}, at {T_} °C for 30 min. ';a='No: '+('there is no enzyme' if e=='water' else 'the enzyme was destroyed' if b else 'the enzyme is not for this substrate' if o!=s else 'it is too cold');c='Yes' if y else a
    w=['The enzyme and its substrate are together, at 37 °C'] if y else [{'n':'There is no enzyme: nothing is digested','b':'Boiling destroyed the enzyme','s':f'{up(e.split(" ")[0])} does not digest {s.split(" (")[0]}','c':'It is too cold: the enzyme sleeps'}['n' if e=='water' else 'b' if b else 's' if o!=s else 'c']]
    if k and s=='starch':return t+'We add iodine water. What do we see?','No blue color' if y else 'A blue color',['A blue color' if y else 'No blue color','A red color','A green color'],w+['Iodine water is blue only with starch']
    return t+'Is there a digestion?',c,D3(c,['Yes','No: there is no enzyme','No: the enzyme was destroyed','No: the enzyme is not for this substrate','No: it is too cold']),w
PW=[('phenylalanine','tyrosine','melanin (black color)','PAH','TYR'),('A','B','C','E1','E2'),('X','Y','Z','E1','E2'),('white','yellow','red','E1','E2'),('P','Q','R','E3','E4')]
@gen
def qPw():
    a,b,c,e,f=pk(PW);k=pk([0,1,2,3]);t=f'{a} → ({e}) → {b} → ({f}) → {c}. '
    if k==0:return t+f'The enzyme {e} does not work. What accumulates in the cell?',a,[b,c,'Nothing'],[f'{up(a)} is not changed any more']
    if k==1:return t+f'The enzyme {f} does not work. What accumulates in the cell?',b,[a,c,'Nothing'],[f'{up(b)} is made, but it is not changed into {c}']
    if k==2:return t+f'A cell has no {c}. We give it {b}: it makes {c}. Which enzyme was missing?',e,[f,'The two','None'],[f'{b} → {c} works, so {f} is good',f'The step before is stopped: {e}']
    return t+f'A cell has no {c}. We give it {b}: still no {c}. Which enzyme is surely missing?',f,[e,'None','We need no enzyme'],[f'{b} is there, but it does not become {c}: {f} is missing']
@gen
def qFa():
    B=rn.sample(range(1,10),7);m=sorted(B[:3]);f=sorted(B[3:6]);g=sorted(rn.sample(B[:3],1)+rn.sample([z for z in range(1,10) if z not in f and z not in B[:3]],2));h=sorted(rn.sample(range(1,10),3));kid=sorted(rn.sample(m,2)+rn.sample(f,2));need=[z for z in kid if z not in m]
    ok=[n for n,v in(('X',f),('Y',g),('Z',h)) if all(z in v for z in need)];assert ok==['X'] and len({tuple(z) for z in(f,g,h)})==3;L_=[f,g,h];rn.shuffle(L_);c='XYZ'[L_.index(f)]
    j=lambda v:', '.join(map(str,v));return f'DNA bands. Child: {j(kid)}. Mother: {j(m)}. Man X: {j(L_[0])}. Man Y: {j(L_[1])}. Man Z: {j(L_[2])}. Who can be the father?',f'Man {c}',[f'Man {z}' for z in'XYZ' if z!=c]+['None of them'],[f'Remove the bands of the mother: {j(need)} must come from the father',f'Only man {c} has {j(need)}']
