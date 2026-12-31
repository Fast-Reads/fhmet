// English: [[S &em:picture 0]] a small picture, &say:words a listen button, &voc:1-1 the word list of a lesson, &st:10-1 a story. Data: VOC and STO (words.txt, content.py)
const SPK='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9v6h4l5 4V5L8 9H4z"/><path d="M16.5 8.5a5 5 0 0 1 0 7M19 6a8.5 8.5 0 0 1 0 12"/></svg>',
enQ=s=>String(s).replace(/&/g,'&amp;').replace(/"/g,'&quot;'),
enB=(s,l,t='')=>`<button type="button" class="spk ${t?'big':''}" data-say="${enQ(s)}" aria-label="${enQ(l)}">${SPK}${t}</button>`,
enW=s=>s.replace('[','<b>').replace(']','</b>'),
ENF=s=>{const i=s.indexOf(':'),k=s.slice(0,i),r=s.slice(i+1);
if(k==='em')return `<span class="emo" role="img" aria-label="picture">${r}</span>`;
if(k==='say')return `<span class="lsn">${enB(r.replace(/_/g,' '),'Listen','Listen')}</span>`;
if(k==='st')return `<details class="sto" ${/-x\d/.test(location.hash)?'':'open'}><summary>Read the story${I.d}</summary><div>${enB(STO[r].join(' '),'Listen to the story','Listen to the story')}${STO[r].map(p=>`<p>${p}</p>`).join('')}</div></details>`;
if(k==='voc'){const v=VOC[r];return `<div class="voc"><p>Tap ${SPK} to hear the word. Tap the sentence to hear it.</p><div class="vcb"><button type="button" class="btn o" data-har aria-pressed="false">Hide the Arabic</button>${enB(v.map(w=>w[0]).join('. ')+'.','Listen to all the words','All the words')}</div>${v.map(w=>`<div class="vw"><span class="ve" aria-hidden="true">${w[2]==='-'?'':w[2]}</span><div><p class="vh"><b>${w[0]}</b><span class="va" lang="ar" dir="rtl">${w[1]}</span></p><p class="vs" role="button" tabindex="0" data-say="${enQ(w[3].replace(/[\[\]]/g,''))}">${enW(w[3])}</p></div>${enB(w[0],'Listen: '+w[0])}</div>`).join('')}</div>`}
return ''};
{let vo=null;const S=window.speechSynthesis,pick=()=>{const L=S?S.getVoices().filter(v=>/^en/i.test(v.lang)):[];vo=L.find(v=>/en[-_]US/i.test(v.lang)&&v.localService)||L.find(v=>/en[-_]US/i.test(v.lang))||L[0]||null};
if(S){pick();S.addEventListener&&S.addEventListener('voiceschanged',pick)}
const say=e=>{const t=e.dataset.say;if(!S||!window.SpeechSynthesisUtterance){if(!e.parentElement.querySelector('.nov'))e.insertAdjacentHTML('afterend',`<span class="nov">No voice on this phone. The words: ${enQ(t.slice(0,60))}</span>`);return}
if(S.speaking&&e.classList.contains('on')){S.cancel();e.classList.remove('on');return}S.cancel();document.querySelectorAll('[data-say].on').forEach(z=>z.classList.remove('on'));const u=new SpeechSynthesisUtterance(t);u.lang='en-US';if(vo)u.voice=vo;u.rate=.85;e.classList.add('on');u.onend=u.onerror=()=>e.classList.remove('on');S.speak(u)};
document.addEventListener('click',ev=>{const e=ev.target.closest('[data-say]'),h=ev.target.closest('[data-har]'),a=ev.target.closest('.voc.hid .va');if(e){ev.preventDefault();say(e)}
else if(h){const v=h.closest('.voc'),o=v.classList.toggle('hid');h.setAttribute('aria-pressed',o);h.textContent=o?'Show the Arabic':'Hide the Arabic';v.querySelectorAll('.va.see').forEach(z=>z.classList.remove('see'))}else if(a)a.classList.toggle('see')});
document.addEventListener('keydown',ev=>{const e=ev.target.closest&&ev.target.closest('.vs[data-say]');if(e&&(ev.key==='Enter'||ev.key===' ')){ev.preventDefault();say(e)}});addEventListener('hashchange',()=>S&&S.cancel())}
// a typed word is right with small letters, any quotes, and no point at the end
const enN=s=>String(s).toLowerCase().replace(/[’‘`´]/g,"'").replace(/[.!?]+\s*$/,'').replace(/\s+/g,' ').trim(),
enP=c=>c.u.map((u,i)=>u.l.some((_,j)=>VOC[(i+1)+'-'+(j+1)])?`<h2>${u.n}</h2>`+u.l.map((l,j)=>{const v=VOC[(i+1)+'-'+(j+1)];return `<div class="pdw"><h3>${l}</h3><table>${v.map(w=>`<tr><td><b>${w[0]}</b></td><td>${enW(w[3])}</td><td lang="ar" dir="rtl">${w[1]}</td></tr>`).join('')}</table></div>`}).join(''):'').join('');
