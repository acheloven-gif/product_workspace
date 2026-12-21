# Сборка отчёта: ресёрч веб-воронок конкурентов Rememblo (ниша памяти), 21.12.2026
# Запуск из корня репозитория: python3 memoryos/build-competitors-2026-12.py
import base64, glob, io, os, re
from PIL import Image

D = 'references/memoryos/competitors-2026-12/'
OLD = 'references/memoryos/analogs/'
OUT = 'reports/rememblo-competitor-funnels-2026-12-21.html'

def b64(path, w=390):
    im = Image.open(path).convert('RGB')
    im = im.resize((w, int(im.size[1] * w / im.size[0])))
    bio = io.BytesIO(); im.save(bio, 'JPEG', quality=70)
    return base64.b64encode(bio.getvalue()).decode()

def files(pat):
    return sorted(f for f in glob.glob(pat) if re.search(r'-\d+\.jpg$', f))

def strip(fs, cap=None):
    if not fs: return ''
    out = ''
    for i, f in enumerate(fs, 1):
        c = cap(f, i) if cap else str(i)
        out += f'<figure><img loading="lazy" src="data:image/jpeg;base64,{b64(f)}" alt="{c}"><figcaption>{c}</figcaption></figure>'
    return f'<div class="strip">{out}</div>'

def ads(key, caps):
    fs = sorted(glob.glob(D + 'ad-' + key + '_*.jpg'))
    if not fs: return ''
    out = ''
    for f, c in zip(fs, caps):
        out += f'<figure style="flex:0 0 240px"><img loading="lazy" style="width:240px" src="data:image/jpeg;base64,{b64(f, 432)}" alt="{c}"><figcaption>{c}</figcaption></figure>'
    return f'<h3>Креативы</h3><p class="sub">Tyver, самые крупные по показам за 30 дней.</p><div class="strip">{out}</div>'

A = lambda u, t=None: f'<a href="{u}" target="_blank" rel="noopener">{t or u.replace("https://", "")}</a>'
T = lambda t, c='': f'<span class="tag {c}">{t}</span>'

def fx(prefix):
    return sorted(f for f in glob.glob(prefix + '-*.jpg') if re.fullmatch(re.escape(prefix) + r'-\d+\.jpg', f))

def funnel(title, u, cap, fs):
    return f'<h3>{title} · {A(u)}</h3><p class="sub">{cap} · экранов: {len(fs)}</p>' + strip(fs)

# ---------- memoryOS ----------
MOS = ('<section id="memoryos"><h2>1. memoryOS</h2><p>' + T('наш образец', 'n') + T('начинают не с возраста', 'g')
  + T('есть испанские версии', 'n') + T('пожизненный доступ в акции', 'g') + T('много объявлений, мало показов', 'u') + T('сплит внутри воронки', 'g') + '</p>'
  '<p><b>Реклама (Tyver):</b> 2 295 объявлений за 30 дней, 0,14 млн показов в ЕС, самое долгое — 15 дней. Английский 83%, французский 9%; '
  'у new-h2, hp и new-s есть испанские версии (mos_cfg=spanish). Колумбии в таргете крупнейших объявлений нет. Подробно по воронкам за декабрь — reports/memoryos-voronki-tyver-2026-12-21.md.</p>'
  '<p><b>Отличие от нашей воронки:</b> new-h2 и new-s начинаются не с возраста, а с экрана-боли и загрузки «готовим анализ памяти»: '
  'new-h2 — «Забываете имена и детали, хотя способны?», new-s — «Научитесь тренировать память после 50: память не слабеет с возрастом, её просто перестают тренировать». '
  'Возраст — только на втором экране, дальше квиз почти одинаковый (29–30 экранов). На пейволе по умолчанию 12 недель: new-h2 — $36,99, потом $99,99; '
  'new-s — $40,69, потом $109,98 (на 10% дороже). Испанские версии — те же экраны на испанском, цены в долларах.</p>'
  + '<p><b>Сплит внутри воронок:</b> memoryOS делит трафик на одной и той же ссылке — при разных открытиях показываются разные экраны. '
  'Пример — new-s: в одном открытии экран «Что больше всего раздражает в забывании?» (имена, даты, числа и пароли, дела, знания, слова), в другом — «Вы легко будете запоминать имена» со слоном. '
  'Сплит есть не только в new-s (проверила Наташа вручную, 21.12). Значит, один проход воронки показывает лишь один из вариантов, а скрины ниже — не вся воронка.</p>'
  + strip([D + 'memoryos-new-s-split-a.png', D + 'memoryos-new-s-split-b.png'], lambda f, i: 'new-s, открытие ' + str(i))
  + funnel('new-h2 — главная (на неё основной бюджет)', 'https://start.memoryos.com/new-h2?thm=light', 'пройдено до оплаты', fx(D + 'memoryos-new-h2'))
  + funnel('new-s — «память после 50»', 'https://start.memoryos.com/new-s', 'пройдено до оплаты', fx(D + 'memoryos-new-s'))
  + funnel('new-h2 на испанском', 'https://start.memoryos.com/new-h2?mos_cfg=spanish', 'пройдено до оплаты', fx(D + 'memoryos-new-h2-es'))
  + funnel('new-s на испанском', 'https://start.memoryos.com/new-s?mos_cfg=spanish', 'пройдено до оплаты', fx(D + 'memoryos-new-s-es'))
  + ads('start_memoryos_com', ['EN · с 17.11 · реклама пожизненного доступа', 'EN · с 17.11', 'EN · с 17.11'])
  + '<h3>Другие воронки</h3><ul><li><b>hp — праздничная акция «пожизненный доступ»</b> · ' + A('https://start.memoryos.com/hp')
  + '<br><span class="sub">Тот же квиз, что в new-h2, но после плана вместо подписки «лист ожидания»: возвратный депозит $9 сейчас, 1 января ещё $290 («экономия $651», 1000 мест). На неё ведёт реклама-письмо от основателя.</span>'
  + strip(fx(D + 'memoryos-hp')[-6:]) + '</li></ul></section>')

# ---------- IQ-тесты на время ----------
IQ_ROWS = [
 ('MyIQ', 'https://myiq.com/es', '9 033', '25,4 млн', '12 дн', 'en 50%, fr 30%, es 13%', '0 из 100', 'триал $0,99 (02.11)', '40 заданий, в т.ч. на память; тест закрыт защитой от ботов — дальше первого экрана не прошли'),
 ('Testora', 'https://quiz.testora-app.com/es/start-1?cohort=testora_fl_iq_lp1', '4 910', '2,1 млн', '7 дн', 'es 49%, de, it, tr', '70 из 100', '4 нед $19,99 → $39,98; 12 нед $39,99 → $79,98; 24 нед $59,99 → $119,98, без триала', '40 вопросов на испанском, пройдено до пейвола'),
 ('Brainsmate', 'https://brainsmate.com/iq-test-7d-subscription/gender', '544', '0,87 млн', '13 дн', 'en 91%', '0', '$1 за 7 дн → $39,99 / 4 нед', '34 вопроса, таймер 25 минут, пройдено до пейвола'),
 ('IQBrainUp', 'https://test.iqbrainup.com/iqbrainup-iq-quiz', '1 015', '0,65 млн', '13 дн', 'en 82%, es 12%', '6 из 100', '$0,99 за 3 дн → $34,99 / мес', '20 заданий, пройдено до почты; цена с первого экрана'),
]
iqt = '<div style="overflow-x:auto"><table><tr><th>Приложение</th><th>Объявлений</th><th>Показы ЕС</th><th>Самое долгое</th><th>Языки</th><th>Колумбия</th><th>Вход → продление</th><th>Воронка</th></tr>'
for n, u, a, s, l, lg, co, pr, f in IQ_ROWS:
    iqt += f'<tr><td>{A(u, n)}</td><td>{a}</td><td>{s}</td><td>{l}</td><td>{lg}</td><td>{co}</td><td>{pr}</td><td>{f}</td></tr>'
iqt += '</table></div>'
pw = [D + 'brainsmate-paywall.jpg', fx(D + 'testora')[-1], fx(D + 'iqbrainup')[-2]]
IQ = ('<section id="iq"><h2>2. IQ-тесты на время — MyIQ, Testora, Brainsmate, IQBrainUp</h2><p>' + T('лидеры по объёму', 'g') + T('одна схема у всех')
  + T('испанский — Testora и MyIQ', 'n') + T('Колумбия — Testora', 'g') + T('триал $0,99–1, кроме Testora', 'n') + '</p>'
  '<p><b>Схема одна:</b> пол → 20–40 заданий на логику, числа и фигуры с таймером, вперемешку «согласен / не согласен» о себе → возраст, образование → «результат готов» → почта → пейвол с закрытым результатом. '
  'Про тренировку памяти в воронках почти ничего (у MyIQ есть задания на память). Реклама — «тесты» на IQ, СДВГ, аутизм, Альцгеймер, «тест NASA».</p>'
  '<p><b>Отличие от нашей воронки:</b> продают не план тренировок, а результат теста. У нас квиз о проблемах с памятью и план.</p>'
  + iqt + funnel('Пример целиком — Testora на испанском', 'https://quiz.testora-app.com/es/start-1?cohort=testora_fl_iq_lp1', 'на неё идёт основная реклама Testora, 70 из 100 объявлений с Колумбией. Пройдено до пейвола', fx(D + 'testora'))
  + '<h3>Пейволы остальных</h3>' + strip(pw, lambda f, i: ['Brainsmate', 'Testora', 'IQBrainUp — почта (пейвол не открылся)'][i - 1])
  + '<h3>Креативы</h3><p class="sub">Tyver, самые крупные по показам за 30 дней.</p><div class="strip">'
  + ''.join(f'<figure style="flex:0 0 220px"><img loading="lazy" style="width:220px" src="data:image/jpeg;base64,{b64(f, 432)}" alt="{c}"><figcaption>{c}</figcaption></figure>'
            for f, c in [(D + 'ad-myiq_com_1.jpg', 'MyIQ · ES · 0,45 млн'), (D + 'ad-myiq_com_2.jpg', 'MyIQ · ES · 0,39 млн'),
                         (D + 'ad-quiz_testora-app_com_0.jpg', 'Testora · ES · 0,21 млн'), (D + 'ad-quiz_testora-app_com_1.jpg', 'Testora · ES · 0,16 млн'),
                         (D + 'ad-brainsmate_com_1.jpg', 'Brainsmate · EN · 54 тыс.'), (D + 'ad-test_iqbrainup_com_0.jpg', 'IQBrainUp · EN · 63 тыс.')])
  + '</div><h3>Остальные воронки</h3>'
  + funnel('Brainsmate', 'https://brainsmate.com/iq-test-7d-subscription/gender', 'пройдено до пейвола', fx(D + 'brainsmate'))
  + funnel('IQBrainUp', 'https://test.iqbrainup.com/iqbrainup-iq-quiz', 'пройдено до почты; картинки в заданиях не загрузились', fx(D + 'iqbrainup'))
  + funnel('MyIQ', 'https://myiq.com/es', 'первый экран испанской версии сегодня и экраны английской из разбора 02.11', [D + 'myiq-es-01.jpg'] + files(OLD + 'myiq-*.jpg'))
  + '</section>')

# ---------- CognitiveGrowth и Selfery ----------
CG = ('<section id="cognitivegrowth"><h2>3. CognitiveGrowth</h2><p>' + T('Колумбия в таргете', 'g') + T('заход «деменция»') + T('триал $0,99 на 3 дня', 'n') + '</p>'
  '<p><b>Реклама (Tyver):</b> 221 объявление за 30 дней, 0,12 млн показов в ЕС, самое долгое — 16 дней. Английский 97%. 32 из 100 крупнейших объявлений называют Колумбию.</p>'
  '<p><b>Отличие от нашей воронки:</b> тест памяти без почты, заход через страх деменции («55 млн человек живут с деменцией»). Оплата по разбору 02.11: $0,99 за 3 дня, потом $12,99 в неделю.</p>'
  + funnel('Воронка', 'https://quiz.cognitivegrowth.net/brain-iq-start/', 'экраны из разбора 02.11', files(OLD + 'cognitivegrowth-*.jpg') + sorted(glob.glob(OLD + 'cognitivegrowth-paywall-*.jpg')))
  + ads('quiz_cognitivegrowth_net', ['EN · с 20.11 · 20 тыс. показов', 'EN · с 20.11 · 16 тыс.', 'EN · с 14.12 · 14 тыс.']) + '</section>')
SF = ('<section id="selfery"><h2>4. Selfery</h2><p>' + T('ушли от памяти', 'u') + T('тест профориентации') + T('объявления весь период') + '</p>'
  '<p><b>Реклама (Tyver):</b> 2 110 объявлений за 30 дней, 0,16 млн показов в ЕС, самое долгое — 32 дня. Английский 98%. Колумбии в таргете нет.</p>'
  '<p><b>Отличие от нашей воронки:</b> в ноябре был IQ-тест с заданиями на память, сейчас вся реклама про тест профориентации. Без рекламной ссылки воронка уводит на главный сайт. Цены по разбору 02.11: 7 дней $4,99, потом $49,99 в месяц.</p>'
  + funnel('Воронка', 'https://quiz.selferyapp.com/', 'экраны из разбора 02.11', files(OLD + 'selfery-*.jpg'))
  + ads('quiz_selferyapp_com', ['EN · с 19.11 · 49 тыс. показов', 'EN · с 24.11 · 7 тыс.', 'EN · с 19.11 · 6 тыс.']) + '</section>')

RANK = [  # id, имя, объявлений, показы ЕС, самое долгое, языки, Колумбия, цена, теги
 ('memoryos', 'memoryOS · new-h2, new-s', '2 295', '0,14 млн', '15 дн', 'en, fr, es', '0', '12 нед $36,99 → $99,99 (new-h2); $40,69 → $109,98 (new-s)',
  T('наш образец', 'n') + T('начинают не с возраста', 'g') + T('пожизненный доступ в акции', 'g')),
 ('iq', 'IQ-тесты на время: MyIQ, Testora, Brainsmate, IQBrainUp', '15 502', '29,0 млн', '7–13 дн', 'en, fr, es, de, it', 'Testora 70 из 100', 'триал $0,99–1; Testora — 4 нед $19,99',
  T('лидеры по объёму', 'g') + T('одна схема у всех') + T('продают результат теста, не план')),
 ('cognitivegrowth', 'CognitiveGrowth', '221', '0,12 млн', '16 дн', 'en', '32 из 100', '$0,99 за 3 дн → $12,99 / нед (02.11)', T('Колумбия в таргете', 'g') + T('заход «деменция»')),
 ('selfery', 'Selfery', '2 110', '0,16 млн', '32 дн', 'en', '0', '$4,99 за 7 дн → $49,99 / мес (02.11)', T('ушли в профориентацию', 'u')),
]
rank = '<section id="rank"><h2>Конкуренты и объём рекламы</h2><p class="sub">Tyver (данные Meta), 21.11–21.12.2026. Показы — сумма по 100 крупнейшим объявлениям каждого приложения; Tyver видит показы только в ЕС, Колумбию и США — нет. «Колумбия» — сколько из 100 крупнейших объявлений называют её в списке стран. memoryOS — первым как наш образец; IQ-тесты сведены в одну строку, у них одна схема воронки.</p><div style="overflow-x:auto"><table><tr><th>#</th><th>Приложение</th><th>Объявлений</th><th>Показы ЕС</th><th>Самое долгое</th><th>Языки</th><th>Колумбия</th><th>Вход → продление</th><th>Теги</th></tr>'
for i, (k, n, a, s, l, lg, co, pr, tg) in enumerate(RANK, 1):
    rank += f'<tr><td>{i}</td><td><a href="#{k}">{n}</a></td><td>{a}</td><td>{s}</td><td>{l}</td><td>{lg}</td><td>{co}</td><td>{pr}</td><td>{tg}</td></tr>'
rank += '</table></div>'
rank += ('<h3>Выводы</h3><p>' + T('memoryOS начинает с боли, возраст — вторым экраном', 'g') + T('больше всего рекламы у IQ-тестов', 'g')
         + T('испанский — memoryOS, Testora, MyIQ', 'n') + T('Колумбию таргетируют Testora и CognitiveGrowth', 'n') + T('у большинства триал $0,99–1', 'n')
         + T('memoryOS продаёт пожизненный доступ', 'g') + T('прибыль конкурентов не видна — оценка по объёму рекламы', 'u') + '</p>')
rank += ('<h3>Соседние ниши и без рекламы</h3><div style="overflow-x:auto"><table><tr><th>Приложение</th><th>Что это</th><th>Реклама за 30 дней</th></tr>'
         '<tr><td>Newmindstart (Neuro Games Kids)</td><td>курсы: игры для мозга детей, «тело», вход $1</td><td>1 373 объявления, 1,6 млн показов, самое долгое — 197 дней</td></tr>'
         '<tr><td>Nibble</td><td>микрообучение, тест «где и когда тебе место»</td><td>3 объявления, показов нет</td></tr>'
         '<tr><td>Kwik Brain, Mental Impulse, Inflow</td><td>из разбора 02.11</td><td>на свои домены воронок рекламы нет</td></tr></table></div></section>')

our = ('<section id="our"><h2>Наша воронка — Rememblo</h2><p>' + A('https://f.rememblo.com/memory-plan') +
       ' · копия воронки memoryOS: квиз про память → план → пейвол; возраст — на втором экране, на нём уходит почти половина (разбор 20.12). Триальные версии — $1 за 7 дней, потом $49,99 за 4 недели. Основной трафик — Колумбия (es-CO).</p></section>')

sec = MOS + IQ + CG + SF

CSS = '''
:root{color-scheme:light;--bg:#f7f7f5;--surface:#fff;--text:#191919;--text-2:#5f5f5f;--line:#e4e4e0;--accent:#257de0}
@media (prefers-color-scheme:dark){:root{color-scheme:dark;--bg:#121212;--surface:#1b1b1b;--text:#efefef;--text-2:#a2a2a2;--line:#2f2f2f;--accent:#5aa2f0}}
html{scroll-behavior:smooth} section{scroll-margin-top:12px} *{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--text);font:15px/1.5 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Arial,sans-serif}
main{max-width:1200px;margin:0 auto;padding:28px 16px 48px} h1{font-size:24px;margin:0 0 6px} .meta{color:var(--text-2);font-size:13px;margin:0 0 8px}
a{color:var(--accent);overflow-wrap:anywhere}
section{background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:16px;margin:16px 0}
h2{font-size:20px;margin:0 0 4px} h3{font-size:15px;margin:18px 0 2px} .sub{color:var(--text-2);font-size:13px;margin:0 0 10px}
.strip{display:flex;gap:12px;overflow-x:auto;padding-bottom:8px}
figure{margin:0;flex:0 0 200px} figure img{width:200px;display:block;border-radius:10px;border:1px solid var(--line)}
figcaption{font-size:12px;color:var(--text-2);text-align:center;margin-top:4px}
table{border-collapse:collapse;font-size:14px;min-width:720px} th,td{border-bottom:1px solid var(--line);padding:6px 8px;text-align:left;vertical-align:top} th{color:var(--text-2);font-weight:600}
.top{position:fixed;right:16px;bottom:16px;width:48px;height:48px;border-radius:50%;background:var(--accent);color:#fff;display:flex;align-items:center;justify-content:center;font-size:24px;text-decoration:none;box-shadow:0 2px 8px rgba(0,0,0,.25)}
.tag{display:inline-block;font-size:12px;line-height:1.4;padding:2px 8px;border-radius:999px;margin:2px 4px 2px 0;background:var(--line);white-space:nowrap}
.tag.g{background:#dff3e4;color:#1b5e2b} .tag.n{background:#e3edfb;color:#1d4f91} .tag.u{background:#eeeeea;color:#6b6b6b}
@media (prefers-color-scheme:dark){.tag.g{background:#1f3a27;color:#9fd9ae} .tag.n{background:#1d2c44;color:#9cc0f0} .tag.u{background:#2a2a2a;color:#a2a2a2}}
'''
html = f'''<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Rememblo: воронки конкурентов в нише памяти</title><style>{CSS}</style></head><body><main>
<h1>Rememblo: веб-воронки конкурентов в нише памяти</h1>
<p class="meta">Реклама — Tyver за 21.11–21.12.2026. Воронки пройдены 21.12 автоматически: мобильный профиль iPhone, ответы — первые подходящие варианты, почта тестовая, без оплаты. Где сегодня пройти не удалось — экраны из разбора 02.11, это подписано. Ленты листаются вбок.</p>
{rank}{our}{sec}<a class="top" href="#rank" aria-label="Наверх к таблице" title="Наверх к таблице">↑</a></main></body></html>'''
open(OUT, 'w').write(html)
print(OUT, len(html) // 1024, 'KB')
