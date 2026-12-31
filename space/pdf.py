# Makes math-summary.pdf, physics-summary.pdf, chemistry-summary.pdf, biology-summary.pdf and english-summary.pdf from tricks.txt and summary.txt. Run it after probability/build.py: python3 space/pdf.py
import os,subprocess,time
from playwright.sync_api import sync_playwright as P
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sv=subprocess.Popen(['python3','-m','http.server','8391','--bind','127.0.0.1','-d',R],stdout=-3,stderr=-3);time.sleep(1)
CSS='''@page{size:A4}body{background:#fff!important;color:#171f5c;font-size:11pt;line-height:1.4;margin:0}#pd h1{font-size:22pt;margin:0 0 4pt}#pd h2{font-size:15pt;margin:14pt 0 6pt;break-after:avoid}#pd h3{font-size:12pt;margin:0 0 2pt;break-after:avoid}#pd>p{margin:0 0 6pt}
#pd .tr{display:grid;grid-template-columns:5fr 8fr;column-gap:14pt;padding:5pt 0;break-inside:avoid;border-top:1px solid #d5d8e2}#pd .tr .lk{grid-column:2;font-size:9.5pt;color:#5b606b}#pd .tr .lk a{padding:0;display:inline;color:#5b606b;text-decoration:none}#pd .tr ol{margin:0;padding-left:16pt}#pd .tr ol.o1{padding-left:0}#pd .tr li{margin:1pt 0}#pd .tr li:has(.mfrac){margin:7pt 0}#pd .trs{margin:0}#pd .tr .te{grid-column:2;margin:3pt 0 2pt}#pd .sx{margin:5pt 0 0;padding:6pt 9pt;break-inside:avoid}#pd .sx p{margin:0 0 2pt}#pd .sx ol{margin:2pt 0 0;padding-left:16pt}#pd .sx li{margin:1pt 0}#pd .sx li:has(.mfrac){margin:6pt 0}
#pd .tb>div{min-height:0!important;display:grid!important;grid-template-columns:5fr 8fr!important;column-gap:14pt;align-items:start;padding:3.5pt 0!important;break-inside:avoid;font-size:11pt;border-top:1px solid #d5d8e2}#pd .tb>div>*{margin:0;padding:0}#pd .tr>p:first-child{font-weight:600}#pd .tb{margin:0}#pd .no{break-inside:avoid;margin:4pt 0;padding:5pt 8pt}#pd .pdl{margin:0 0 14pt}#pd .pdn{break-before:page}#pd .pdw{margin:0 0 12pt}#pd .pdw table{width:100%;border-collapse:collapse}#pd .pdw td{border-top:1px solid #d5d8e2;padding:3pt 6pt 3pt 0;vertical-align:top;font-size:10.5pt}#pd .pdw td:first-child{width:25%}#pd .pdw td:last-child{width:22%;text-align:right;font-size:11pt}#pd .pdw tr{break-inside:avoid}'''
try:
  with P() as p:
    b=p.chromium.launch()
    for c,n in(('math','Math'),('physics','Physics'),('chemistry','Chemistry'),('biology','Biology'),('english','English')):
        g=b.new_context(viewport={'width':800,'height':1000},color_scheme='light',service_workers='block').new_page();g.goto('http://127.0.0.1:8391/index.html#'+c);g.wait_for_selector('.unit')
        g.evaluate('''([k,css,n])=>{document.querySelectorAll('body style').forEach(z=>document.head.append(z));const h=pdfT(k);document.body.innerHTML='<main class="w '+k+'" style="padding:0;margin:0;max-width:none">'+h+'</main>';document.title='Fhmet '+n+' summary';const s=document.createElement('style');s.textContent=css;document.head.append(s);document.querySelectorAll('#pd a').forEach(a=>a.href='https://fast-reads.github.io/fhmet/'+a.hash)}''',[c,CSS,n])
        g.evaluate('document.fonts.ready');g.wait_for_timeout(500)
        g.pdf(path=f'{R}/{c}-summary.pdf',format='A4',print_background=True,display_header_footer=True,header_template='<span></span>',footer_template=f'<div style="width:100%;text-align:center;font-size:9px;color:#5b606b">Fhmet {n} &nbsp; <span class="pageNumber"></span> / <span class="totalPages"></span></div>',margin=dict(top='14mm',bottom='16mm',left='15mm',right='15mm'))
finally:sv.kill()
