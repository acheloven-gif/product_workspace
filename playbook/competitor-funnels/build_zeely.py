# Блок Zeely для вкладки Advela (21.12.2026): скрины из walk (zx/*.log), креативы и цифры из Tyver.
import base64,io,json,re,os,sys,html
from PIL import Image
S=sys.argv[1]; OUT=sys.argv[2]
def b64(p,w=300):
    im=Image.open(p).convert('RGB'); im=im.resize((w,int(im.size[1]*w/im.size[0]))); bio=io.BytesIO(); im.save(bio,'JPEG',quality=70); return base64.b64encode(bio.getvalue()).decode()
nf=lambda x: f"{x:,}".replace(',',' ')
tag=lambda t,c='': f'<span class="tag {c}">{html.escape(t)}</span>'
A=lambda u,t: f'<a href="{u}" target="_blank" rel="noopener">{html.escape(t)}</a>'
def screens(k):
    out=[]
    for l in open(f'{S}/zx/{k}.log').read().splitlines():
        m=re.match(r'^(\d+) \| (.*?) \| (.*)$',l)
        if not m: continue
        n,url,txt=m.groups(); step=url.rstrip('/').split('/')[-1]; cap=txt[:70]
        if out and (out[-1][3]==step and step in('loading','web_loading','signup')): continue
        out.append((f'{S}/zx/{k}/{int(n):02d}.png',n,cap,step))
    return out
meta=json.load(open(f'{S}/zeely/ads/meta.json'))
P='2 нед $39.95 → $19.95 · 4 нед $79.95 → $29.95 · 8 нед $159.95 → $49.95'
F=[('z-avatar','avatar','avatar-ai','https://zeely.ai/start/avatar-ai/',82,311575,'27.11',['главный бюджет Zeely','AI-аватары для продаж','почта перед пейволом','промокод −70%'],
    'Первый экран «Готовы продавать с AI-аватарами?». Квиз про бизнес и роль, загрузка «анализируем нишу», регистрация с подтверждением почты, сравнение «без Zeely / с Zeely», экран «вы открыли приветственное предложение», пейвол. '+P+'.'),
   ('z-orgrow','orgrow','orgrow-1','https://zeely.ai/start/orgrow-1/',53,203058,'27.11',['второй по бюджету','рост продаж в соцсетях','почта перед пейволом','промокод −70%'],
    'Та же схема, что avatar-ai, заход «Готовы растить продажи в соцсетях?». На пейволе 2 и 4 недели, 1250 кредитов, 800+ шаблонов видео. '+P.rsplit(' · ',1)[0]+'.'),
   ('z-studio','studio','studio','https://zeely.ai/start/studio/',59,125416,'09.12',['все модели в одной подписке','Kling 4.0','стирающийся купон'],
    'Первый экран «Kling 4.0 now on Zeely» с загрузкой, экран «одна подписка — все топ-модели», купон «сотри и сэкономь». '+P+'. Дальше оплата картой: 1 месяц $79.95, скидка $50, сегодня $29.95.'),
   ('z-viral','viral','viral-maker','https://zeely.ai/start/viral-maker/',13,26639,'08.12',['вирусный контент','почта перед пейволом'],
    'Схема avatar-ai без первого экрана-вопроса: сразу «кто вы». Пейвол как у orgrow-1.')]
rows=''.join(f'<tr><td>{i+1}</td><td><a href="#{f[0]}">{f[2]}</a></td><td>{f[4]}</td><td>{nf(f[5])}</td><td>{f[6]}</td><td>{"".join(tag(t) for t in f[7][:2])}</td></tr>' for i,f in enumerate(F))
body=f'''<h1 style="margin-top:32px">Zeely — новые воронки</h1>
<p class="sub">21.12.2026 · реклама: Tyver, 01–21.12, 300 из 6 590 объявлений с наибольшим числом показов, в основном ЕС · проход до пейвола, без оплаты · наша основа {A("https://zeely.ai/start/ai-admaker-2/","ai-admaker-2")} — 13 объявлений из 300</p>
<div class="box"><h2>Главное</h2><p class="tags">{tag("бюджет ушёл с ai-admaker-2 на avatar-ai и orgrow-1","hl")}{tag("почта и подтверждение почты до пейвола")}{tag("промокод −70% и таймер 10 мин")}{tag("цены одинаковые во всех воронках")}{tag("вебинар и курс «AI Creative Factory» — отдельно, не подписка")}</p>
<p class="note"><b>Каркас один:</b> вопрос-заход → кто вы → что продаёте → отрасль → размер компании → каналы → <b>тематический блок (15–30 экранов, единственное отличие)</b> → итог профиля → загрузка → почта → имя → прогноз → что в плане → «без Zeely / с Zeely» → приветственное предложение → пейвол. Отличаются заход и середина: avatar-ai — про AI-аватары и съёмку себя, orgrow-1 — про соцсети и стратегию, viral-maker — про тренды и вирусный контент (без экрана-захода), studio — про AI-модели. Studio заканчивается иначе: «все модели в одной подписке», купон «сотри и сэкономь», оплата 1 месяц $79.95 − $50.</p><div class="tbl"><table><tr><th>#</th><th>Воронка</th><th>Объявл.</th><th>Показов</th><th>С</th><th>Теги</th></tr>{rows}</table></div>
<p class="sub">Ещё: {A("https://zeely.ai/start/avatar-ai-ww/","avatar-ai-ww")} (21 объявл.), {A("https://zeely.ai/start/ads-1/","ads-1")} (18), {A("https://zeely.ai/start/ai-admaker-looking/","ai-admaker-looking")} (9), вебинар {A("https://zeely.ai/start/webinar/aicf-quiz/17.12/","aicf-quiz")} (14) — не проходили.</p></div>'''
base=set(x[3] for x in screens('avatar'))|{'avatar-ai','orgrow-1','studio','viral-maker'}
for sid,d,name,url,na,imp,since,tags,note in F:
    sc=screens(d)
    full=len(sc)
    if d!='avatar': sc=[x for i,x in enumerate(sc) if i==0 or x[3] not in base]
    strip=''.join(f'<figure><img loading="lazy" src="data:image/jpeg;base64,{b64(p)}"><figcaption><b>{n}</b> {html.escape(c)}</figcaption></figure>' for p,n,c,_ in sc if os.path.exists(p))
    ads=''.join(f'<figure class="ad"><img loading="lazy" src="data:image/jpeg;base64,{b64(S+"/zeely/"+m["f"],240)}"><figcaption>{"видео · " if m["video"] else ""}{nf(m["imp"])} показов · с {m["since"][8:10]}.{m["since"][5:7]}<br>{html.escape(m["body"] or "без текста")}</figcaption></figure>' for m in meta if m['k']==name)
    body+=f'''<section id="{sid}"><h2>Zeely · {name} <a class="up" href="#tabs">↑</a></h2><p class="tags">{"".join(tag(t,"hl" if j==0 else "") for j,t in enumerate(tags))}</p>
<p class="sub">{A(url,url.replace("https://",""))} · {na} объявл. · {nf(imp)} показов (минимум) · с {since}</p><p class="note">{html.escape(note)}</p>
<h3>{'Экраны ('+str(full)+')' if d=='avatar' else 'Только отличия от avatar-ai ('+str(len(sc))+' из '+str(full)+')'}</h3><div class="strip">{strip}</div><h3>Реклама</h3><div class="strip ads">{ads or "<p class=sub>нет данных</p>"}</div></section>'''
open(OUT,'w').write(body); print(len(body)//1024,'KB')
