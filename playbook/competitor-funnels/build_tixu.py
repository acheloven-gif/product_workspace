# Сборка HTML: воронки Tixu (конкурент Advela), 21.12.2026. Скрины — из walk.js, креативы и цифры — из Tyver.
import base64,io,json,re,glob,os,sys,html
from PIL import Image
S=sys.argv[1]; OUT=sys.argv[2]
def b64(p,w=300,q=70):
    im=Image.open(p).convert('RGB'); im=im.resize((w,int(im.size[1]*w/im.size[0])))
    bio=io.BytesIO(); im.save(bio,'JPEG',quality=q); return base64.b64encode(bio.getvalue()).decode()
def screens(k):
    log=open(f'{S}/tx/{k}.log').read().splitlines(); out=[]
    for l in log:
        m=re.match(r'^(\d+) \| (.*?) \| (.*)$',l)
        if not m: continue
        n,url,txt=m.groups()
        if re.search(r'/(terms|privacy|subscription-terms)',url): continue
        cap=re.sub(r'^\d+/\d+ ','',txt)[:70]
        if out and out[-1][2][:40]==cap[:40]: continue
        out.append((f'{S}/tx/{k}/{int(n):02d}.png',n,cap))
    return out
nf=lambda x: f"{x:,}".replace(',',' ')
A=lambda u,t: f'<a href="{u}" target="_blank" rel="noopener">{html.escape(t)}</a>'
tag=lambda t,c='': f'<span class="tag {c}">{html.escape(t)}</span>'
meta=json.load(open(f'{S}/tixu/ads/meta.json'))
F=[ # key, folder, title, url, ads, imp, since, tags, note
 ('mk','mk','Marketing — «продавай больше с Claude»','https://tixu.ai/onboarding/a/adaptive_claude_marketing','marketing',1,2479,'11.12',
  ['ближе всего к Advela','малый бизнес и реклама','39 шагов','колесо скидки','$6.93 / $19.99 / $39.99'],
  'Квиз про бизнес: кто вы, размер компании, что продаёте, где (Shopify, Instagram, Etsy, TikTok), отрасль, где искать клиентов, бюджет на маркетинг, сколько времени уходит на соцсети. Отзывы клиентов. Итог — «Personal Claude Marketing Program», колесо скидки, пейвол «маркетинг вручную → на автопилоте». Реклама пока одна, тест.'),
 ('en','en','EN — «AI-сертификат за 28 дней»','https://tixu.ai/onboarding/adaptive_learning','t',123,654032,'19.11',
  ['главный бюджет','31 шаг','пол на первом экране','сертификат в подарок','таймер 10 мин'],
  'Первый экран — «28-day AI certificate program, 15 минут в день», выбор пола. Квиз про страх отстать от ИИ, опыт, часы работы, большая цель. Пейвол: 1 нед. $13.86 → $6.93, 4 нед. $39.99 → $19.99 (most popular), 12 нед. $79.99 → $39.99, скидка 50%, таймер 10 мин, «AI Certificate Included». Оплата Apple Pay, PayPal, карты.'),
 ('it','it','IT — «освой Claude и получи сертификат»','https://tixu.ai/onboarding/a/adaptive_claude_3_5_it','it',49,291431,'26.11',
  ['перевод ES','34 шага','колесо скидки'],
  'Та же схема, что ES (adaptive_claude_3_5): первый экран «Вы уже пользовались Claude? Да/Нет», затем «хочу освоить Claude, чтобы…». Перед пейволом колесо скидки. Второй вариант на той же ссылке — adaptive_claude_3_4_it (не проходили).'),
 ('es','es','ES — «стань сертифицированным мастером Claude»','https://tixu.ai/onboarding/a/adaptive_claude_3_5_es','es',54,284011,'21.11',
  ['34 шага','Claude на первом экране','колесо скидки','ошибка {{professions}}'],
  'Первый экран — «Вы уже пользовались Claude?». Вопрос о возрасте — 4-й экран. На экране 8 видна незаполненная переменная «{{professions}}». Перед пейволом «Gira y ahorra» — колесо скидки. Колумбийская версия (adaptive_claude_3_2_1_es_co) — копия, отличий в экранах не нашли; цены не сняты.'),
 ('pt','pt','PT — Бразилия','https://t.tixu.ai/onboarding/a/learning_claude_7_pt_e','pt',22,246885,'15.12',
  ['новая, с 15.12','отдельный поддомен t.tixu.ai','соцдоказательство 500 000+'],
  'Схема ES плюс экран «500 000+ человек начали с Tixu» после пола и два экрана перед пейволом: «Делаем ИИ простым» и «Сообщество 500 000+, 240 000+ сертификатов». Колеса скидки нет.'),
 ('fr','fr','FR','https://tixu.ai/onboarding/a/adaptive_claude_3_3_fr','fr',28,132311,'03.12',
  ['вставки-поддержки','профиль «уровень ИИ»','до почты'],
  'Версия 3_3: после ответа сразу экран поддержки («вы уже впереди», «вы не один — по данным Ipsos…», «хорошая новость: код не нужен»), экран «ваш профиль владения ИИ» со шкалой. Пройдена до почты.'),
 ('pl','pl','PL','https://tixu.ai/onboarding/a/adaptive_claude_3_2_pl','pl',17,62296,'16.12',
  ['вставки-поддержки','до почты'],
  'Версия 3_2: как FR, вставка «у вас уже преимущество над 83% людей». Пройдена до почты.'),
]
rows=''.join(f'<tr><td>{i+1}</td><td><a href="#{f[0]}">{html.escape(f[2])}</a></td><td>{f[5]}</td><td>{nf(f[6])}</td><td>{f[7]}</td><td>{"".join(tag(t) for t in f[8][:3])}</td></tr>' for i,f in enumerate(F))
secs=''
KEEP={'it':[],'pt':['500','Tornamos','comunidade'],'fr':["longueur d","cas isolé",'Bonne nouvelle','profil de maîtrise','{{professions}} Vous'],'pl':['przewag']}
for k,d,title,url,ak,nads,imp,since,tags,note in F:
    sc=screens(d); full=len(sc)
    if d in KEEP: sc=[x for i,x in enumerate(sc) if i==0 or any(w in x[2] for w in KEEP[d])]
    strip=''.join(f'<figure><img loading="lazy" src="data:image/jpeg;base64,{b64(p)}"><figcaption><b>{html.escape(n)}</b> {html.escape(c)}</figcaption></figure>' for p,n,c in sc if os.path.exists(p))
    ads=''.join(f'<figure class="ad"><img loading="lazy" src="data:image/jpeg;base64,{b64(S+"/tixu/"+m["f"],240)}"><figcaption>{"видео · " if m["video"] else ""}{nf(m["imp"])} показов · с {m["since"][8:10]}.{m["since"][5:7]}<br>{html.escape(m["body"] or "без текста")}</figcaption></figure>' for m in meta if m['k']==ak)
    secs+=f'''<section id="{k}"><h2>{html.escape(title)} <a class="up" href="#top">↑</a></h2>
<p class="tags">{"".join(tag(t,"hl" if j==0 else "") for j,t in enumerate(tags))}</p>
<p class="sub">{A(url,url.replace("https://",""))} · {nads} объявл. · {nf(imp)} показов (минимум) · реклама с {since}</p>
<p class="note">{html.escape(note)}</p>
<h3>{'Экраны ('+str(full)+')' if d not in KEEP else 'Только отличия от ES ('+str(len(sc))+' из '+str(full)+')'}</h3><div class="strip">{strip}</div>
<h3>Реклама</h3><div class="strip ads">{ads or "<p class=sub>нет данных</p>"}</div></section>'''
page=f'''<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Tixu: воронки конкурента Advela</title>
<style>
:root{{--bg:#f7f7f5;--card:#fff;--tx:#1d1d1f;--mut:#6b6b70;--ln:#e4e4e0;--ac:#2563eb;--hl:#fde68a;--tg:#eef2ff}}
@media (prefers-color-scheme:dark){{:root{{--bg:#141416;--card:#1e1e22;--tx:#ececee;--mut:#9a9aa2;--ln:#2e2e34;--ac:#7aa2ff;--hl:#6b5a12;--tg:#25273a}}}}
body{{margin:0;background:var(--bg);color:var(--tx);font:15px/1.45 system-ui,-apple-system,Segoe UI,Roboto,sans-serif}}
main{{max-width:1180px;margin:0 auto;padding:24px 16px 60px}}h1{{font-size:24px;margin:0 0 4px}}h2{{font-size:19px;margin:0 0 6px}}h3{{font-size:14px;margin:16px 0 6px;color:var(--mut);text-transform:uppercase;letter-spacing:.04em}}
.sub{{color:var(--mut);font-size:13px;margin:2px 0}}a{{color:var(--ac)}}.up{{font-size:14px;text-decoration:none;margin-left:6px}}
section,.box{{background:var(--card);border:1px solid var(--ln);border-radius:12px;padding:16px;margin:16px 0}}
table{{width:100%;border-collapse:collapse;font-size:14px}}td,th{{padding:7px 6px;border-bottom:1px solid var(--ln);text-align:left;vertical-align:top}}th{{color:var(--mut);font-weight:600}}
.tbl{{overflow-x:auto}}.tag{{display:inline-block;background:var(--tg);border-radius:999px;padding:2px 9px;margin:2px 4px 2px 0;font-size:12px}}.tag.hl{{background:var(--hl)}}
.note{{margin:8px 0}}.strip{{display:flex;gap:10px;overflow-x:auto;padding-bottom:8px}}figure{{margin:0;flex:0 0 160px}}figure img{{width:160px;border:1px solid var(--ln);border-radius:8px;display:block}}
figcaption{{font-size:11px;color:var(--mut);margin-top:4px}}.ad{{flex-basis:150px}}.ad img{{width:150px}}
</style></head><body><main id="top">
<h1>Tixu — воронки конкурента Advela</h1>
<p class="sub">21.12.2026 · реклама: Tyver, первый показ 01–21.12, 300 из 27 149 объявлений с наибольшим числом показов, реклама в основном в ЕС · проход: эмулятор iPhone, тестовая почта, без оплаты · наша воронка: {A("https://f.advela.app","f.advela.app")} — экран за экраном не сравнивали</p>
<div class="box"><h2>Главное</h2><p class="tags">{tag("вся реклама → A/B-переадресация tixu.ai/api/experiment/<язык>","hl")}{tag("креатив: «Claude certification for [профессия]»")}{tag("цены везде в $, со скидкой 50%")}{tag("колесо скидки перед пейволом (ES, IT, Marketing)")}{tag("новая воронка Marketing — про продажи малого бизнеса, ближе всего к Advela","hl")}{tag("PT (Бразилия) — с 15.12, самый быстрый рост")}</p><p class="note"><b>Каркас один:</b> заход → пол → возраст → «согласны с фразой?» → опыт и инструменты ИИ → где использовать → часы работы → готовность и фокус → время в день → большая цель → загрузка → почта → имя → рассылка → «план готов» → (колесо скидки) → пейвол. ES, IT, PT, FR, PL — один шаблон на разных языках, отличаются парой экранов: PT — соцдоказательство «500 000+», FR и PL — вставки-поддержки и «профиль уровня ИИ», ES и IT — колесо скидки. EN начинается иначе (пол на первом экране, без «пользовались Claude?»). Marketing — другая середина: вопросы про бизнес, продажи и бюджет.</p></div>
<div class="box"><h2>Воронки</h2><div class="tbl"><table><tr><th>#</th><th>Воронка</th><th>Объявл.</th><th>Показов</th><th>С</th><th>Теги</th></tr>{rows}</table></div>
<p class="sub">Показы — нижняя граница. Варианты внутри переадресации взяты по 4 переходам на язык, их может быть больше. Прибыль конкурента не видна — объём рекламы лишь намёк.</p></div>
{secs}</main></body></html>'''
open(OUT,'w').write(page); print(len(page))
