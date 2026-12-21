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

# id, имя, теги, строка Tyver, отличия от нашей воронки, (ссылка, подпись, файлы экранов), креативы(ключ, подписи), доп. html
APPS = [
 ('myiq', 'MyIQ',
  T('лидер по объёму', 'g') + T('IQ-тест с заданиями на память') + T('есть испанская версия', 'n') + T('триал $0,99', 'n'),
  '9 033 объявления за 30 дней, 25,4 млн показов в ЕС (100 крупнейших объявлений), самое долгое — 12 дней. Языки: английский 50%, французский 30%, испанский 13%. '
  'Испанская воронка myiq.com/es — 3,3 млн показов. Колумбии в таргете крупнейших объявлений нет.',
  'Не план тренировок, а IQ-тест на 40 заданий с таймером (паттерны, числа, логика и память). Результат закрыт до оплаты. Реклама — «тесты» на СДВГ, Альцгеймер, «спектр интеллекта» (креативы ниже).',
  ('https://myiq.com/es', 'испанская версия. Тест закрыт защитой от ботов («Verificación de seguridad»), поэтому дальше первого экрана не прошли. Ниже — первый экран сегодня и экраны английской версии из разбора 02.11',
   [D + 'myiq-es-01.jpg'] + files(OLD + 'myiq-*.jpg')),
  ('myiq_com', ['FR · с 18.11 · 0,50 млн показов', 'ES · с 07.12 · 0,45 млн', 'ES · с 18.11 · 0,39 млн']), ''),
 ('testora', 'Testora',
  T('главный в испанском', 'g') + T('Колумбия в таргете', 'g') + T('IQ-тест') + T('быстро меняют креативы'),
  '4 910 объявлений за 30 дней, 2,1 млн показов в ЕС, самое долгое — 7 дней. Языки: испанский 49%, немецкий 15%, итальянский 11%, турецкий 10%. '
  'Испанская воронка es/start-1 — 1,3 млн показов. 70 из 100 крупнейших объявлений называют Колумбию в списке стран.',
  'IQ-тест на 40 вопросов с таймером на испанском: задачи на логику и числа вперемешку с вопросами о себе, в конце образование и почта. Про память в воронке ничего нет. Оплата — пакеты, как у нас, без триала: 4 недели $19,99, потом $39,98; 12 недель $39,99, потом $79,98; 24 недели $59,99, потом $119,98 — со «скидкой 50%» и таймером 10 минут. Цены в долларах при испанском языке; что видят в Колумбии, не знаем: заходили не оттуда. Реклама — «твой IQ ниже, чем думаешь», «тест NASA», «тест на аутизм».',
  ('https://quiz.testora-app.com/es/start-1?cohort=testora_fl_iq_lp1', 'испанская, на неё идёт основная реклама. Пройдено до пейвола', files(D + 'testora-*.jpg')),
  ('quiz_testora-app_com', ['ES · с 12.12 · 0,21 млн показов', 'ES · с 18.12 · 0,16 млн', 'IT · с 11.12 · 0,12 млн']), ''),
 ('brainsmate', 'Brainsmate',
  T('растёт', 'g') + T('IQ-тест') + T('триал $1 на 7 дней', 'n'),
  '544 объявления за 30 дней, 0,87 млн показов в ЕС, самое долгое — 13 дней. Английский 91%. Колумбии в таргете нет.',
  'IQ-тест на 34 вопроса с таймером 25 минут, потом возраст, образование, имя «для сертификата» и почта. Оплата: $1 за 7 дней, потом $39,99 каждые 4 недели. У нас в триальной версии $1 за 7 дней, потом $49,99 за 4 недели.',
  ('https://brainsmate.com/iq-test-7d-subscription/gender', 'пройдено до пейвола', files(D + 'brainsmate-*.jpg') + [D + 'brainsmate-paywall.jpg']),
  ('brainsmate_com', ['EN · с 18.11 · 84 тыс. показов', 'EN · с 20.11 · 54 тыс.', 'EN · с 20.11 · 46 тыс.']), ''),
 ('iqbrainup', 'IQBrainUp',
  T('IQ-тест') + T('немного испанского', 'n') + T('триал $0,99 на 3 дня', 'n'),
  '1 015 объявлений за 30 дней, 0,65 млн показов в ЕС, самое долгое — 13 дней. Английский 82%, испанский 12%. Колумбия — в 6 из 100 крупнейших объявлений.',
  'IQ-тест на 20 заданий, затем вопросы о себе, возраст, образование, «профиль готов» и почта. Цена написана на первом экране: $0,99 за 3 дня, потом $34,99 в месяц. Реклама — «тест на аутизм» и «тест на СДВГ», не память.',
  ('https://test.iqbrainup.com/iqbrainup-iq-quiz', 'пройдено до подтверждения почты, пейвол не открылся. Картинки в заданиях не загрузились', files(D + 'iqbrainup-*.jpg')),
  ('test_iqbrainup_com', ['EN · с 23.11 · 63 тыс. показов', 'EN · с 23.11 · 27 тыс.', 'AR · с 20.11 · 12 тыс.']), ''),
 ('selfery', 'Selfery',
  T('ушли от памяти', 'u') + T('тест профориентации') + T('стабильно: объявления весь период'),
  '2 110 объявлений за 30 дней, 0,16 млн показов в ЕС, самое долгое — 32 дня (весь период). Английский 98%. Колумбии в таргете нет.',
  'В ноябре это был IQ-тест с заданиями на память, сейчас вся реклама про тест профориентации («ты в той ли профессии?»). Без рекламной ссылки quiz.selferyapp.com уводит на главный сайт. Цены по разбору 02.11: 7 дней $4,99, потом $49,99 в месяц.',
  ('https://quiz.selferyapp.com/', 'экраны из разбора 02.11, сегодня без рекламной ссылки воронка не открывается', files(OLD + 'selfery-*.jpg')),
  ('quiz_selferyapp_com', ['EN · с 19.11 · 49 тыс. показов', 'EN · с 24.11 · 7 тыс.', 'EN · с 19.11 · 6 тыс.']), ''),
 ('memoryos', 'memoryOS',
  T('наш образец', 'n') + T('пожизненный доступ', 'g') + T('есть испанские версии', 'n') + T('много объявлений, мало показов', 'u'),
  '2 295 объявлений за 30 дней, 0,14 млн показов в ЕС, самое долгое — 15 дней. Английский 83%, французский 9%. Колумбии в таргете нет. '
  'Воронки: new-h2 (88 тыс. показов), hp (39 тыс.), hp-3, new-s. У new-h2, hp и new-s есть испанские версии (mos_cfg=spanish) — подробно по воронкам за декабрь в reports/memoryos-voronki-tyver-2026-12-21.md.',
  'Квиз тот же, что у нас. Новое — праздничная акция: после плана вместо подписки «лист ожидания» на пожизненный доступ. Сейчас возвратный депозит $9, 1 января ещё $290 («экономия $651», 1000 мест). '
  'Реклама — письмо от основателя: «пожизненный доступ одним платежом, только 1000 мест».',
  ('https://start.memoryos.com/hp', 'пройдено до оплаты депозита', files(D + 'memoryos-*.jpg')),
  ('start_memoryos_com', ['EN · с 17.11 · реклама пожизненного доступа', 'EN · с 17.11', 'EN · с 17.11']), ''),
 ('cognitivegrowth', 'CognitiveGrowth',
  T('Колумбия в таргете', 'g') + T('заход «деменция»') + T('триал $0,99 на 3 дня', 'n'),
  '221 объявление за 30 дней, 0,12 млн показов в ЕС, самое долгое — 16 дней. Английский 97%. 32 из 100 крупнейших объявлений называют Колумбию.',
  'Тест памяти без почты, заход через страх деменции («55 млн человек живут с деменцией»). Оплата по разбору 02.11: $0,99 за 3 дня, потом $12,99 в неделю.',
  ('https://quiz.cognitivegrowth.net/brain-iq-start/', 'экраны из разбора 02.11', files(OLD + 'cognitivegrowth-*.jpg') + sorted(glob.glob(OLD + 'cognitivegrowth-paywall-*.jpg'))),
  ('quiz_cognitivegrowth_net', ['EN · с 20.11 · 20 тыс. показов', 'EN · с 20.11 · 16 тыс.', 'EN · с 14.12 · 14 тыс.']), ''),
]

RANK = [  # id, имя, объявлений, показы ЕС, самое долгое, языки, Колумбия, цена
 ('myiq', 'MyIQ', '9 033', '25,4 млн', '12 дн', 'en, fr, es', '0 из 100', 'триал $0,99 (02.11)'),
 ('testora', 'Testora', '4 910', '2,1 млн', '7 дн', 'es, de, it, tr', '70 из 100', 'PRICE_TESTORA'),
 ('brainsmate', 'Brainsmate', '544', '0,87 млн', '13 дн', 'en', '0', '$1 за 7 дн → $39,99 / 4 нед'),
 ('iqbrainup', 'IQBrainUp', '1 015', '0,65 млн', '13 дн', 'en, es', '6 из 100', '$0,99 за 3 дн → $34,99 / мес'),
 ('selfery', 'Selfery', '2 110', '0,16 млн', '32 дн', 'en', '0', '$4,99 за 7 дн → $49,99 / мес (02.11)'),
 ('memoryos', 'memoryOS', '2 295', '0,14 млн', '15 дн', 'en, fr, es', '0', 'депозит $9 + $290 — пожизненно'),
 ('cognitivegrowth', 'CognitiveGrowth', '221', '0,12 млн', '16 дн', 'en', '32 из 100', '$0,99 за 3 дн → $12,99 / нед (02.11)'),
]
PRICE_TESTORA = '4 нед $19,99 → $39,98, без триала'
TAGS = {a[0]: a[2] for a in APPS}

rank = '<section id="rank"><h2>Рейтинг по объёму рекламы</h2><p class="sub">Tyver (данные Meta), 21.11–21.12.2026. Показы — сумма по 100 крупнейшим объявлениям; Tyver видит показы только в ЕС, Колумбию и США — нет. «Колумбия» — сколько из 100 крупнейших объявлений называют её в списке стран.</p><div style="overflow-x:auto"><table><tr><th>#</th><th>Приложение</th><th>Объявлений</th><th>Показы ЕС</th><th>Самое долгое</th><th>Языки</th><th>Колумбия</th><th>Вход → продление</th><th>Теги</th></tr>'
for i, (k, n, a, s, l, lg, co, pr) in enumerate(RANK, 1):
    pr = PRICE_TESTORA if pr == 'PRICE_TESTORA' else pr
    rank += f'<tr><td>{i}</td><td><a href="#{k}">{n}</a></td><td>{a}</td><td>{s}</td><td>{l}</td><td>{lg}</td><td>{co}</td><td>{pr}</td><td>{TAGS[k]}</td></tr>'
rank += '</table></div>'
rank += ('<h3>Выводы</h3><p>' + T('ниша «память» на вебе — это IQ-тесты', 'g') + T('испанский — Testora, MyIQ, немного memoryOS и IQBrainUp', 'n')
         + T('Колумбию таргетируют Testora и CognitiveGrowth', 'n') + T('у большинства триал $0,99–1', 'n') + T('memoryOS продаёт пожизненный доступ', 'g')
         + T('Selfery ушёл в профориентацию', 'u') + T('прибыль конкурентов не видна — оценка по объёму рекламы', 'u') + '</p>')
rank += ('<h3>Соседние ниши и без рекламы</h3><div style="overflow-x:auto"><table><tr><th>Приложение</th><th>Что это</th><th>Реклама за 30 дней</th></tr>'
         '<tr><td>Newmindstart (Neuro Games Kids)</td><td>курсы: игры для мозга детей, «тело», вход $1</td><td>1 373 объявления, 1,6 млн показов, самое долгое — 197 дней</td></tr>'
         '<tr><td>Nibble</td><td>микрообучение, тест «где и когда тебе место»</td><td>3 объявления, показов нет</td></tr>'
         '<tr><td>Kwik Brain, Mental Impulse, Inflow</td><td>из разбора 02.11</td><td>на свои домены воронок рекламы нет</td></tr></table></div></section>')

our = ('<section id="our"><h2>Наша воронка — Rememblo</h2><p>' + A('https://f.rememblo.com/memory-plan') +
       ' · копия воронки memoryOS: квиз про память → план → пейвол; триальные версии — $1 за 7 дней, потом $49,99 за 4 недели. Основной трафик — Колумбия (es-CO).</p></section>')

sec = ''
for n, (k, name, tags, ty, diff, (u, cap, fs), (ak, acaps), extra) in enumerate(APPS, 1):
    sec += (f'<section id="{k}"><h2>{n}. {name}</h2><p>{tags}</p>'
            f'<p><b>Реклама (Tyver):</b> {ty}</p><p><b>Отличие от нашей воронки:</b> {diff}</p>'
            f'<h3>Воронка · {A(u)}</h3><p class="sub">{cap} · экранов: {len(fs)}</p>' + strip(fs) + ads(ak, acaps) + extra + '</section>')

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
