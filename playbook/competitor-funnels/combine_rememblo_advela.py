# Один HTML с двумя вкладками: конкуренты Rememblo и Advela (Tixu). Запуск из корня репозитория.
import re
R='reports/rememblo-competitor-funnels-2026-12-21.html'; A='reports/advela-konkurent-tixu-voronki-2026-12-21.html'
OUT='reports/konkurenty-rememblo-advela-2026-12-21.html'
def part(f):
    t=open(f).read(); st=re.search(r'<style>(.*?)</style>',t,re.S).group(1)
    m=re.search(r'<main[^>]*>(.*)</main>',t,re.S); return st,m.group(1)
rs,rb=part(R); _,ab=part(A)
ab=ab+open('references/zeely/zeely-voronki-fragment-2026-12-21.html').read()
rb=re.sub(r'<a class="top"[^>]*>.*?</a>','',rb,flags=re.S)
ab=ab.replace('href="#top"','href="#tabs"')
css=rs+"""
.box{background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:16px;margin:16px 0}
.note{margin:8px 0}.tbl{overflow-x:auto}.up{font-size:14px;text-decoration:none;margin-left:6px}
.tag.hl{background:#fde68a;color:#5a4500}@media (prefers-color-scheme:dark){.tag.hl{background:#5a4a10;color:#f5dc8a}}
.ad{flex-basis:150px}.ad img{width:150px}
#advela figure{flex-basis:160px}#advela figure img{width:160px}
.tabs{position:sticky;top:0;z-index:5;background:var(--bg);display:flex;gap:8px;padding:12px 0;border-bottom:1px solid var(--line)}
.tabs a{padding:8px 16px;border-radius:999px;border:1px solid var(--line);background:var(--surface);color:var(--text);text-decoration:none;font-weight:600}
.tabs a.on{background:var(--accent);border-color:var(--accent);color:#fff}
.pane{display:none}.pane.on{display:block}
"""
html=f'''<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Конкуренты: Rememblo и Advela</title><style>{css}</style></head><body><main>
<nav class="tabs" id="tabs"><a href="#rememblo" data-p="rememblo">1. Rememblo</a><a href="#advela" data-p="advela">2. Advela</a></nav>
<div class="pane" id="rememblo">{rb}</div>
<div class="pane" id="advela">{ab}</div>
</main><script>
function show(p){{document.querySelectorAll('.pane').forEach(e=>e.classList.toggle('on',e.id===p));document.querySelectorAll('.tabs a').forEach(e=>e.classList.toggle('on',e.dataset.p===p));}}
document.querySelectorAll('.tabs a').forEach(a=>a.onclick=e=>{{e.preventDefault();show(a.dataset.p);history.replaceState(null,'','#'+a.dataset.p);window.scrollTo(0,0);}});
function fromHash(){{const h=location.hash.slice(1);if(h==='advela'||h==='rememblo')return h;const el=h&&document.getElementById(h);if(el){{const p=el.closest('.pane');if(p)return p.id;}}return 'rememblo';}}
show(fromHash());window.addEventListener('hashchange',()=>{{const h=location.hash.slice(1);const p=fromHash();show(p);const el=document.getElementById(h);if(el&&h!==p)el.scrollIntoView();}});
</script></body></html>'''
open(OUT,'w').write(html); print(OUT,len(html)//1024,'KB')
