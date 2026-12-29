"""Builds the home page and the practice page from guide/. Run from the repo root after build.py."""
import re,json,glob,html
t=open('assets/template.html',encoding='utf8').read()
faces=''.join(re.findall(r'@font-face\{[^}]*\}\n?',t)); assert faces.count('@font-face')==2
icon=re.search(r'<link rel="icon"[^>]*>',t)[0]
C=json.load(open('guide/course.json',encoding='utf8')); D={}
for f in glob.glob('guide/lessons/*.json'): d=json.load(open(f,encoding='utf8')); D[f.split('/')[-1][:-5]]=d
order=[(m,l) for m in C['modules'] for l in m['lessons']]
ready=[(m,l) for m,l in order if l['id'] in D]; NL,NS=len(ready),sum(len(D[l['id']]['steps']) for _,l in ready)
Q=[dict(q=a['q'],a=a['a'],l=l['id'],t=l['title'],p=m['part'],m=m['title'].split('. ',1)[1]) for m,l in ready for a in D[l['id']].get('ask',[])]
K=dict(sand='#ffe066',blue='#9fd0ff',violet='#cdbdff',green='#a5e8b4',teal='#8fe3da',orange='#ffc089',rose='#ffb3d4',red='#ff9d9d')
def head(title,desc,up,css): return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#e6eefb" media="(prefers-color-scheme:light)"><meta name="theme-color" content="#0f1633" media="(prefers-color-scheme:dark)">
<meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="AI Interview">
<link rel="apple-touch-icon" href="{up}apple-touch-icon.png"><link rel="manifest" href="{up}site.webmanifest"><title>{title}</title>
<meta name="description" content="{desc}"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website">{icon}
<style>{faces}:root{{color-scheme:light dark;--bg:#e6eefb;--card:#fdfeff;--ink:#1b2559;--muted:#55618c;--on:#1b2559;--hi:#ffe066;--line:#c5d2ee}}
@media(prefers-color-scheme:dark){{:root{{--bg:#0f1633;--card:#182148;--ink:#f3f5ff;--muted:#aab4dc;--line:#35427a}}}}
*{{box-sizing:border-box;min-width:0}}html{{-webkit-text-size-adjust:100%;text-size-adjust:100%}}a,button{{touch-action:manipulation;-webkit-tap-highlight-color:transparent}}
body{{margin:0;background:var(--bg);color:var(--ink);font:18px/1.5 "Kalam","Segoe Print","Comic Sans MS",cursive}}
main{{max-width:1120px;margin:auto;padding:calc(44px + env(safe-area-inset-top)) calc(20px + env(safe-area-inset-right)) calc(64px + env(safe-area-inset-bottom)) calc(20px + env(safe-area-inset-left))}}
h1{{font-size:clamp(34px,6vw,58px);line-height:1.08;margin:0 0 12px}}
.go{{display:inline-block;background:var(--hi);color:var(--on);font:inherit;font-weight:700;padding:11px 20px;border:2px solid #1b2559;border-radius:12px;box-shadow:3px 3px 0 #1b2559;text-decoration:none;cursor:pointer;margin:0 10px 12px 0}}
.go.w{{background:var(--card);color:var(--ink)}}.go:active{{transform:translate(2px,2px);box-shadow:none}}:focus-visible{{outline:3px solid #2f6bff;outline-offset:3px}}
footer{{margin-top:44px;color:var(--muted);max-width:70ch}}footer a{{color:inherit;display:inline-block;padding:10px 0}}{css}</style></head><body><main>'''
P={'1':('Foundations','How a model works, and a RAG system from empty page to cited answer.'),'2':('Production RAG','Tables, images, duplicates, permissions, latency, evaluation and SQL.'),
'3':('Agents','Tools, MCP, runtime against framework, multi-agent, safety.'),'4':('Models and Azure','Gateways, fallback, fine-tuning, Foundry, microservices, AKS.'),'5':('System design interview','Two full cases drawn box by box, with the words to say.')}
parts=''
for k,(t1,d) in P.items():
    ms=[m for m in C['modules'] if m['part']==k]
    parts+=f'<section class="part" style="--k:{K[ms[-1]["color"]]}"><div class="ph"><h2>Part {k}. {t1}</h2><p>{d}</p></div><div class="ls">'
    for m in ms:
        parts+=f'<div><h3>{html.escape(m["title"].split(". ",1)[1])}</h3><ol>'+''.join(f'<li><a href="guide/index.html#/{l["id"]}/1">{html.escape(l["title"])}</a></li>' if l['id'] in D else f'<li class="soon">{html.escape(l["title"])} <small>soon</small></li>' for l in m['lessons'])+'</ol></div>'
    parts+='</div></section>'
css='''.top{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,6fr);gap:36px;align-items:center;margin-bottom:52px}.top p{max-width:36ch;margin:0 0 22px;font-size:20px}
.top img{width:100%;height:auto;display:block;border:2px solid #1b2559;border-radius:14px;box-shadow:6px 6px 0 #1b2559}
.part{border:2px solid #1b2559;border-radius:14px;overflow:hidden;background:var(--card);margin-bottom:22px}.ph{background:var(--k);color:var(--on);padding:16px 22px}.ph h2{margin:0;font-size:27px;line-height:1.2}.ph p{margin:4px 0 0}
.ls{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,250px),1fr));gap:6px 28px;padding:14px 22px 20px}h3{margin:8px 0 2px;font-size:19px}ol{margin:0;padding-left:24px}li a{color:inherit;display:inline-block;padding:5px 0;text-underline-offset:4px;text-decoration-color:var(--line)}li a:hover{text-decoration-color:currentColor}.soon{color:var(--muted);padding:5px 0}
@media(max-width:760px){.top{grid-template-columns:minmax(0,1fr)}main{padding-top:calc(26px + env(safe-area-inset-top))}}'''
desc=f'{NL} interactive lessons on RAG, agents, Azure and system design, with {len(Q)} interview questions and answers.'
open('index.html','w',encoding='utf8').write(head('Senior AI Engineer Interview Guide',desc,'',css)+f'''<div class="top"><div><h1>Senior AI Engineer Interview Guide</h1>
<p>Press Next, the diagram changes, one new idea appears. At the end you can draw a full system on the board and explain it.</p>
<a class="go" href="guide/index.html">Start reading</a><a class="go w" href="practice/index.html">{len(Q)} practice questions</a></div>
<img src="docs/light.png" width="1440" height="860" alt="A lesson with a system diagram, the explanation and code beside it"></div>{parts}
<footer><p>Companies, sizes and timings in the examples are invented for teaching. Cloud limits and prices change, so check the official docs before a real decision.</p>
<p><a href="https://github.com/data-vishwa/learn-aks/tree/main/ai-engineer-interview">Source code on GitHub</a></p></footer></main></body></html>''')
pcss='''main{max-width:760px}.bar{display:flex;flex-wrap:wrap;gap:10px;margin:18px 0}select{font:inherit;padding:9px 12px;border:2px solid #1b2559;border-radius:10px;background:var(--card);color:var(--ink);max-width:100%;min-height:46px}
#c{background:var(--card);border:2px solid #1b2559;border-radius:14px;box-shadow:5px 5px 0 #1b2559;padding:24px;margin-bottom:24px}#c h2{margin:6px 0 16px;font-size:26px;line-height:1.3}#c small{color:var(--muted)}#a{border-top:2px solid var(--line);padding-top:14px;margin-bottom:16px;font-size:19px}#a a{color:inherit}.back{color:inherit;display:inline-block;padding:8px 0}'''
js='''const Q=__Q__,$=i=>document.getElementById(i);let known={};try{known=JSON.parse(localStorage.getItem('aiig-known')||'{}')}catch{}
let list=[],i=0,open=false;const save=()=>{try{localStorage.setItem('aiig-known',JSON.stringify(known))}catch{}};
const parts=[...new Set(Q.map(q=>q.p+'|'+q.m))];$('m').innerHTML='<option value="">All topics</option>'+parts.map(p=>`<option value="${p}">Part ${p.replace('|',': ')}</option>`).join('');
function load(){const m=$('m').value,o=$('o').value;list=Q.filter(q=>(!m||q.p+'|'+q.m===m)&&(o!=='new'||!known[q.q]));if(o!=='order')for(let k=list.length-1;k>0;k--){const r=Math.floor(Math.random()*(k+1));[list[k],list[r]]=[list[r],list[k]]}i=0;open=false;draw()}
function draw(){const q=list[i],n=Q.filter(q=>known[q.q]).length;$('n').textContent=n+' of '+Q.length+' marked as known';const c=$('c');c.replaceChildren();const el=(t,x,p=c)=>{const e=document.createElement(t);if(x)e.textContent=x;p.append(e);return e},btn=(x,f,w)=>{const b=el('button',x);b.className='go'+(w?' w':'');b.onclick=f;return b};
if(!q){el('h2','Nothing left here. Pick another topic.');return}el('small',(i+1)+' of '+list.length+', '+q.m+(known[q.q]?', known':''));el('h2',q.q);
if(!open){btn('Show answer',()=>{open=true;draw()}).focus({preventScroll:true});btn('Skip',next,1);return}
const a=el('div');a.id='a';el('p',q.a,a);const l=el('a','Read the lesson: '+q.t,a);l.href='../guide/index.html#/'+q.l+'/1';btn('I knew it',()=>{known[q.q]=1;save();next()});btn('Ask me again',()=>{delete known[q.q];save();next()},1)}
function next(){i=(i+1)%Math.max(1,list.length);open=false;draw()}$('m').onchange=$('o').onchange=load;load();'''
data=json.dumps(Q,ensure_ascii=False).replace('<','\\u003c')
open('practice/index.html','w',encoding='utf8').write(head('Practice questions',f'{len(Q)} senior AI engineer interview questions with short model answers.','../',pcss)+f'''<a class="back" href="../index.html">← Home</a><h1>Practice questions</h1><p>Say your answer aloud first. Then open ours and compare.</p>
<div class="bar"><select id="m" aria-label="Topic"></select><select id="o" aria-label="Order"><option value="mix">Mixed</option><option value="new">Only not known</option><option value="order">In guide order</option></select></div>
<div id="c" aria-live="polite"></div><p id="n"></p></main><script>{js.replace('__Q__',data)}</script></body></html>''')
print(NL,'lessons',NS,'steps',len(Q),'questions')
