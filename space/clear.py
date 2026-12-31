# Turns a short question ("Domain:", "m = ?", "The slope:") into a full, clear sentence.
import re
V=r"(?:[a-zA-ZΔθαωφλμτ]′?″?|\$[a-zA-Z]_\{?\w+\}?\$|\([a-z, ]+\))"
def _cut(q):
    # start of the last sentence, never inside $...$
    p=0
    for m in re.finditer(r"[.?!)] (?=\S)|<br>|: (?=\S)",q):
        if q.count('$',0,m.start())%2==0 and not (m[0]==': ' and not re.match(r"[A-Zf$]",q[m.end():])) and not (m[0]==') ' and not q[m.end():m.end()+1].isupper()):p=m.end()
    return p
def _find(v,phys=0):
    v=re.sub(r"^(Then|So) ","",v)
    m=re.match(r"\(([a-z](?:, [a-z])+)\)$",v)
    if m:
        L=m[1].split(', ');return f"Find {', '.join(L[:-1])} and {L[-1]}. Write {v}."
    m=re.match(r"(Given that|For|At|In|To|On|After|With|When) ([^,$]*(?:\$[^$]*\$[^,$]*)*), (.*)$",v)
    if m:return f"{m[1]} {m[2]}, find {m[3]}."
    if re.match(r"[ampbckqt]$",v) and not phys:return f"Find the number {v}."
    return f"Find {re.sub('^The ','the ',v)}."
def _when(q):
    p=_cut(q);pre,s=q[:p],re.sub(r"\s*(?:when|for):$","",q[p:])
    if not re.search(r"(?<![a-zA-Z\\])(?:[mk](?![a-wyz])|tx)",q):return q
    v='k' if '= k' in q else 't' if 'tx' in q else 'm'
    s=re.sub(r"^So ","",s)
    if re.match(r"(No|One|Two|Three|\d) ",s):return f"{pre}For which {v} {'is' if s.startswith(('No','One +')) else 'are'} there {s[0].lower()+s[1:]}?"
    for a,b in((' has ',' have '),(' have ',' have '),(' cuts ',' cut '),(' passes ',' pass '),(' touches ',' touch '),(' touch ',' touch ')):
        if a in s:
            x,y=s.split(a,1);x=x.replace('They','they')
            return f"{pre}For which {v} {'do' if a in(' have ',' touch ') else 'does'} {x}{b}{y}?"
    for a in(' is ',' are '):
        if a in s:
            x,y=s.split(a,1);return f"{pre}For which {v} {a.strip()} {x} {y}?"
    return f"{pre}For which {v} is this true: {s}?"
PRE=[
 (r"C and the x-axis: C$","What does C do on the x-axis?"),
 (r"The line of ([xy])\b([^:]*):$",r"Write Newton’s law (ΣF = ma) on the \1-axis\2."),
 (r"\bV\.A x","the vertical asymptote x"),(r"\bthe the\b","the"),(r"\bH\.A y","the horizontal asymptote y"),(r"\bO\.A y","the oblique asymptote y"),
 (r"^Blue f, red g\.","The blue curve is f and the red curve is g."),(r"^Blue: f\.","The blue curve is f."),
 (r"^(\$f\(x\)=[^$]*\$|f\(x\) = [^,.]*), \(d\): y = ([^.]*)\. ",r"C is the curve of \1. (d) is the line y = \2. "),
 (r"^(\$f\(x\)=[^$]*\$|f\(x\) = [^,.]*)(?:,|\.) T at (?:x = )?(-?\w): (\$?y[ =][^.]*)\. ",r"C is the curve of \1. T is its tangent at x = \2: \3. "),
 (r"^The table: ","In the table of f: "),
 (r"\b(f|g) ([↗↘])",lambda m:f"{m[1]} is {'increasing' if m[2]=='↗' else 'decreasing'}"),
 (r"\bis ([↗↘])",lambda m:f"is {'increasing' if m[1]=='↗' else 'decreasing'}"),
 (r"^A ball: h\(t\) = ([^.]*)\.",r"We throw a ball. Its height in metres after t seconds is h(t) = \1."),
 (r"^\$C_m\$: (\$?y[^.]*?\$?)(\.| has | passes )",lambda m:f"The curve $C_m$: {m[1]}{m[2]}"),
]
R=[
 (r"^Domain:$","Look at the graph. Find the domain of f."),(r"^Range:$","Look at the graph. Find the range of f."),
 (r"<br>Domain:$","<br>Find the domain of f."),(r"<br>Range:$","<br>Find the range of f."),
 (r"^(\$[^$]*f\(x\)=[^$]*\$|f\(x\) = [^.<]*)(?:\. |<br>)f is:$",None),
 (r"^(\$[^$]*=0\$|\$[^$]*=[^$]*\$)\. The (?:real )?(?:roots|solutions?):$",r"Solve the equation \1."),
 (r"^(\$[^$]*[<>≤≥][^$]*\$)\. The solutions:$",r"Solve \1."),
 (r"^(\$[^$]*\$) has a double root\. x = \?$",r"The equation \1 has a double root. Find this root."),
 (r"^(\$[^$]*\$) has the root ([^.]*)\. The other roots?( \(without Δ\))?:$",lambda m:f"One root of the equation {m[1]} is {m[2]}. Find the other root{'s' if 'roots:' in m[0] or 'roots (' in m[0] else ''}{m[3] or ''}."),
 (r"^(\$[^$]*\$) has the root ([^.]*)\. m = \?$",r"One root of the equation \1 is \2. Find the number m."),
 (r"^(\$[^$]*=0\$)\. (Δ′?) = \?$",r"Find \2 for the equation \1."),
 (r"^(\$[^$]*=0\$) has:$",r"How many real roots does the equation \1 have?"),
 (r"^(\$[^$]*=0\$)\. How many real roots\?$",r"How many real roots does the equation \1 have?"),
 (r"^(\$[^$]*=0\$)\. The (sum|product) of the roots ([SP]) = \?$",r"Find the \2 \3 of the roots of the equation \1."),
 (r"^The roots of (\$[^$]*=0\$): (\$[^$]*\$) = \?$",r"x′ and x″ are the roots of the equation \1. Find \2."),
 (r"^(\$[^$]*=0\$)\. The roots are:$",r"What are the signs of the roots of the equation \1?"),
 (r"^Factor (.*):$",r"Factor \1."),(r"^Factor: (\$[^$]*\$) = \?$",r"Factor \1."),
 (r"^Write (.*) with a square:$",r"Write \1 as a square plus or minus a number."),
 (r"^The equation with (.*):$",r"Which equation has \1?"),
 (r"^(.*)\. The sign of f\(x\):$",r"\1. What is the sign of f(x)?"),
 (r"^(.*)\. f\(x\) is ([+−]) for:$",lambda m:f"{m[1]}. For which x is f(x) {'positive' if m[2]=='+' else 'negative'}?"),
 (r"^Continuous at ([^?.]*)\?$",r"Is f continuous at x = \1?"),(r"<br>Continuous at ([^?.]*)\?$",r"<br>Is f continuous at x = \1?"),
 (r"<br>Continuous at ([^?.]*)\. (m|a) = \?$",r"<br>For which \2 is f continuous at x = \1?"),
 (r"<br>Continuous at ([^?.]*)\. (\(a, b\)) = \?$",r"<br>f is continuous at x = \1. Find a and b. Write (a, b)."),
 (r"^(\$f\(x\)=[^$]*\$)\. (Vertical|Horizontal|Oblique) asymptote( at [−+]∞)?:$",lambda m:f"{m[1]}. What is the {m[2].lower()} asymptote of the curve of f{m[3] or ''}?"),
 (r"^(\$f\(x\)=[^$]*\$)\. Vertical asymptotes:$",r"\1. What are the vertical asymptotes of the curve of f?"),
 (r"^(\$\\l\{[^$]*\$)\. Asymptote:$",r"\1. Which asymptote does the curve of f have?"),
 (r"^(Vertical|Horizontal|Oblique) asymptote:$",lambda m:f"Look at the graph. What is the {m[1].lower()} asymptote?"),
 (r"^The (?:two )?asymptotes:$","Look at the graph. What are the two asymptotes?"),
 (r"^(\$\\l\{[^$]*f\(x\)\$) = \?$",r"Look at the graph. Find \1."),
 (r"^How many (vertical|horizontal) asymptotes\?$",r"Look at the graph. How many \1 asymptotes are there?"),
 (r"^x → (\$[^$]*\$)\. (\$[^$]*\$) → \?$",r"x goes to \1. Where does \2 go?"),
 (r"^A(\([^)]*\)) and B(\([^)]*\))\. AB = \?$",r"A\1 and B\2 are two points. Find the length AB."),
 (r"^A(\([^)]*\)) and B(\([^)]*\))\. The slope of \(AB\):$",r"A\1 and B\2 are two points. Find the slope of the line (AB)."),
 (r"^A(\([^)]*\)) and B(\([^)]*\))\. (\$\\over[^$]*\$) = \?$",r"A\1 and B\2 are two points. Find the vector \3."),
 (r"^A(\([^)]*\)) and B(\([^)]*\))\. The midpoint of \[AB\]:$",r"A\1 and B\2 are two points. Find the midpoint of [AB]."),
 (r"^New origin (O′\([^)]*\))\. M is (\([^)]*\)) with (O′?)\. With (O′?), M is:$",r"We move the origin from O to \1. The coordinates of M with the origin \3 are \2. Find its coordinates with the origin \4."),
 (r"^A(\([^)]*\)), B(\([^)]*\)), C(\([^)]*\))\. Are they on one line\?$",r"Are the points A\1, B\2 and C\3 on one line?"),
 (r"^The line through (.*?)(?: with direction (\$[^$]*\$))?(: y = \?|:)$",lambda m:f"Find the equation of the line that passes through {m[1]}{' and has the direction vector '+m[2] if m[2] else ''}{m[3] if '?' in m[3] else '.'}"),
 (r"^A direction vector of (\$[^$]*\$):$",r"Find a direction vector of the line \1."),
 (r"^(\$[^$]*\$)\. The slope:$",r"Find the slope of the line \1."),
 (r"^(\$[^$]*\$) cuts the ([xy])-axis at ([xy]) = \?$",r"At which \3 does the line \1 cut the \2-axis?"),
 (r"^Which (table|curve) is this (table|curve)\?$",lambda m:f"Which {m[1]} goes with this {m[2]}?"),
 (r"^How many solutions has (.*)\?$",r"How many solutions does the equation \1 have?"),
 (r"^(f\(x\) = [\d.−m]+) has:$",r"Look at the graph. How many solutions does the equation \1 have?"),
 (r"^(f\(x\) = [\d.−]+|f\(x\) [<>] 0|f\(x\) = g\(x\)|f′\(x\) [<>=] 0) for:$",r"Look at the graph. For which x is \1?"),
 (r"^(f\(\d\)) = \?$",r"Look at the graph. Find \1."),
 (r"^The (local (?:max|min)|max|min)(?: of f)?:$",lambda m:f"Look at the graph. Find the {m[1]}imum of f, and its x."),
 (r"<br>For x ([<>][^,]*), f′\(x\) = \?$",r"<br>Find f′(x) for x \1."),
 (r"\bThe (local )?(max|min):$",lambda m:f"Find the {m[1] or ''}{m[2]}imum of f."),
 (r"\bThe (max|min) of f:$",lambda m:f"Find the {m[1]}imum of f."),
 (r"\. Center:$",". Find the center of symmetry of the curve."),(r"\. Axis:$",". Find the axis of symmetry of the curve."),
 (r"\. Center of symmetry:$",". Find the center of symmetry of the curve."),
 (r"<br>Vertex S = \?$","<br>Find the vertex S of the parabola."),
 (r"^(f is [^.]*|.*)\. (f\([^)]*\)) = \?$",r"\1. Find \2."),
]
def clear(t,a='',phys=0):
    # a = the correct answer (it helps to choose the sentence)
    m=re.search(r'(\[\[.*\]\])$',t);fig=m[1] if m else '';q=t[:m.start()] if m else t
    for p,r in PRE:q=re.sub(p,r,q)
    q0=q
    if q.endswith('f is:') and a in('even','odd','neither'):q=q[:-5]+'Is f even, odd or neither?'
    elif q.endswith(' is:') and a in('even','odd','neither') and q.count('.')==0:q='Is '+q[:-4]+' even, odd or neither?' if not q.startswith('$f(x)=') else q[:-4]+'. Is f even, odd or neither?'
    elif re.match(r'\$f\(x\)=[^$]*\$ is:$',q) and re.search('increasing|decreasing',a):q=q[:-4]+'. Is f increasing or decreasing?'
    elif q.endswith('f is:') and re.search('increasing|decreasing|constant',a) and not fig:q=q[:-5]+'Is f increasing or decreasing?'
    else:
        for p,r in R:
            if r is None:continue
            n=re.sub(p,r,q)
            if n!=q:q=n;break
    if q!=q0:return q+fig
    if re.search(r' (when|for):$',q) and not phys:
        q=_when(q)
        if q!=q0:return q+fig
    m=re.match(r"(.*?)( = \?|:) \(([^?]*)\)$",q)
    if m:
        w=clear(m[1]+m[2],a,phys)
        if w!=m[1]+m[2]:return w[:-1]+f" ({m[3]})"+w[-1]+fig if w[-1] in '.?' else w+f" ({m[3]})"+fig
    p=_cut(q);pre,z=q[:p],q[p:]
    x=re.sub(r"\s*\(([^()]*°?[^()]*)\)$","",z) if z.endswith(')') and ' = ? (' in z else z
    note=z[len(x):]
    if x.endswith(' = ?'):
        if re.match(r"The (perpendicular|parallel) to .*: y = \?$",q):return re.sub(r"^The","Find the equation of the",q)+fig
        if z=='y = ?' or re.search(r"equation|line|normal",z) :return q+fig
        v=re.sub(r"^(Then|So) ","",x[:-4])
        m=re.match(r"(.*) (is|are) (.*?) (?:for|when|at) (\$?[\w²]+\$?)$",v)
        if m:return f"{pre}For which {m[4]} {m[2]} {m[1][0].lower()+m[1][1:] if m[1].startswith('The ') else m[1]} {m[3]}?{note}{fig}"
        m=re.match(r"(−?[\d.,π/]+(?: ?× ?10\S+)? [a-zA-Zμ°/²³]+)$",v)
        if m and p==0:
            u=re.search(r"[a-zA-Zμ/²³]+$",a) or re.search("°",a);return f"Convert {v}{' to '+(u[0] if u[0]!='°' else 'degrees') if u else ''}.{fig}"
        if p==0 and v.startswith('$') and v.endswith('$') and v.count('$')==2:q=('Look at the picture. Find ' if fig else 'Calculate ')+v+'.'
        elif re.match(r"(For|At|In|To|On|After|With|When) [^,]*, ",v):q=pre+_find(v,phys)
        elif re.search(r"\b(is|are|has|goes|stops?|lands?|turns|catches|pushes|comes|gives?|meets?|cuts?|touches|falls|does|not)\b",v) and 'that' not in v and not v.startswith('P('):q=pre+'Complete: '+(v[0].lower()+v[1:] if re.match(r"(The|It|They|We|This) ",v) else v)+' = …'
        else:q=pre+_find(v,phys)
        q+=note
    elif re.search(r"[^=] =$",z):return f"{pre}Find {z[:-2]}.{fig}"
    elif '(\\;?\\;)' in z and z.endswith('$'):return q+' Find the missing part.'+fig
    elif z.endswith(':'):
        c=z[:-1];d=re.sub(r"^So |^Then ","",c)
        BAD=r"\b(is|are|has|have|can|cannot|must|does|do|goes|go|shows?|uses|gives?|means|becomes?|touch|cuts?|pass|meet|needs?|pulls|moves|stops?|makes?|leaves|depends|use|find|take|put|forgot|starts?|gets?|test|looks?|catches|pushes|lands?|turns|acts|stays?|carries|contains|seems|ends|comes|touches|keeps|holds|falls|works|returns|leaves|reads|turns over|passes|breaks|rises|stay|carry)\b|\b(when|if|then)$"
        for pt,rp in(
            (r"^(Then|So)( near \S+)?$","What can we say?"),(r"^(Then|So) the two curves$","What do the two curves do?"),(r"^The two curves$","What do the two curves do?"),
            (r"^(?:So )?C is$",f"Is C above or below {'T' if 'T is' in pre or ' T' in pre else '(d)'}?"),(r"^For x ([<>] \S+), C is$",r"Is C above or below (d) for x \1?"),
            (r"^C is (above|below) (.*) for$",r"For which x is C \1 \2?"),
            (r"^(C|They|It|T|\(d\)|This line|All these lines|All the curves) (cuts?|meet|pass(?:es)?) ?(.*?) (at|through|where|in)$",lambda m:f"Where {'do' if m[1] in('They','All these lines','All the curves') else 'does'} {m[1] if len(m[1])<4 and m[1]!='It' else m[1].lower()} {re.sub('es$','',m[2]) if m[2]=='passes' else re.sub('s$','',m[2]) if m[2]=='cuts' else m[2]} {m[3]}?".replace(' ?','?')),
            (r"^(f[′″]?\(x\) [=<>] ?0) (?:for|at)$",r"For which x is \1?"),
            (r"^(f\(x\) = \S+) has$",r"How many solutions does the equation \1 have?"),
            (r"^(\$.*=.*\$|[^.]*= 0) has$",r"How many solutions does the equation \1 have?"),
            (r"^(Axis|Center) of symmetry$",lambda m:f"Find the {m[1].lower()} of symmetry of this curve."),
            (r"^(Center|Axis|Vertex|Domain|Range|Equation|Number|Sum|Local max and min|Local min|Local max|Extrema|Sum and product|Δ)\b(.*)$",lambda m:f"Find {'' if m[1]=='Δ' else 'the '}{m[1] if m[1]=='Δ' else m[1][0].lower()+m[1][1:]}{m[2]}."),
            (r"^the two lines are$|^The two lines are$","Are these two lines parallel, perpendicular, the same line, or do they only cut?"),
            (r"^(\$[^$]*\$) and (\$[^$]*\$) are$",r"Are the lines \1 and \2 parallel, perpendicular, the same line, or do they only cut?"),
            (r"^(\$[^$]*\$) and (\$[^$]*\$) cut at$",r"At which point do the lines \1 and \2 cut?"),
            (r"^f has$","What does f have?"),(r"^f is (increasing|decreasing) on$",r"On which interval is f \1?"),
            (r"^(\$f\(x\)=[^$]*\$) is (increasing|decreasing) on$",r"\1. On which interval is f \2?"),
            (r"^Signs of (.*)$",r"What are the signs of \1?"),
            (r"^(?:Then |So )?(.*) goes$",lambda m:f"In which direction does {m[1][0].lower()+m[1][1:] if not m[1].startswith(('F','B','E','Σ')) else m[1]} go?"),
        ):
            if 'direction does' in str(rp) or callable(rp) and 'goes' in pt:
                if re.match(r"(For|At|In|On|When|After|If) ",c):continue
            if phys and 'C is' in pt:continue
            n=re.sub(pt,rp,c)
            if n.startswith('Where') and re.match(r"t ?=",a):n=n.replace('Where','When',1) if 'it pass' not in n else 'At which times does it'+n[13:]
            if n!=c:return pre+n+fig
        if re.match(r"(The|Its|Their|His|A) ",d) and not re.match(r"The .* and the ",d) and not re.search(BAD,re.sub(r"\bthat .*$|\bto \w+$|\bneeded\b","",d)) and not re.search(r"\b(with|of|at|for|from|by)$",d):
            q=pre+"Find "+d[0].lower()+d[1:]+"."
        elif re.match(r"f\(\S+\) and ",d):q=pre+"Find "+d+"."
        else:
            q=pre+"Complete: "+(d[0].lower()+d[1:] if re.match(r"(?!A (?:is|has|goes|cuts|and) )(He|Another|After|There|Every|Their|Its|Coplanar|Local|Expand|Perpendicular|From|Test|Outside|Between|Red|True|Tangents|Write|The|A|An|It|We|If|For|To|On|In|With|At|They|All|Two|When|This|One|Same|Our) ",d) else d)+" …"
    return q+fig

def walk(o,phys=0,seen=None):
    # o = lists of questions [question, correct, w1, w2, w3, [steps], ...]: writes every question again
    if isinstance(o,dict):
        for k,v in o.items():
            if not str(k).startswith(('chemistry','biology','english')):walk(v,phys or str(k).startswith('physics'),seen)   # chemistry, biology: already full sentences
    elif isinstance(o,list):
        if len(o)>5 and isinstance(o[0],str) and isinstance(o[1],str) and isinstance(o[5],list):
            w=clear(o[0],o[1],phys)
            if not phys:w=curve(w)
            if seen is not None:seen.append((o[0],w,o[1]))
            o[0]=w
        else:
            for v in o:walk(v,phys,seen)

def curve(t):
    # "C" alone, not explained -> "the curve of f"
    if re.search(r'A, B, C|Cube|etrahedron|point C|C\(|C is not on|C is the curve|curve C|parabola C|line C|C: ',t):return t
    n='the curve'+(' of f' if re.search(r'(?<![a-z])f(?![a-z])',t) else '')
    o='';last=0
    for m in re.finditer(r"(?<![\w$(\[{,/′])C(?![\w₁₂(,\])°'′{_}:])",t):
        if t.count('$',0,m.start())%2:continue
        a=t[:m.start()];cap=not a or re.search(r'(?:[.?!] |<br>)$',a)
        o+=t[last:m.start()]+(n[0].upper()+n[1:] if cap else n);last=m.end()
    return o+t[last:]
