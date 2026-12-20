# PostHog для Claude — подключение и правила (для продакта)

> **Как пользоваться:** закинь этот файл в Claude и напиши: «Подключи PostHog по части 1, а части 2–4 сохрани себе как постоянные правила (CLAUDE.md)».

---

## Часть 1. Подключение

PostHog у нас свой (self-hosted, не облако): https://ph.app-inkfolio-reader.pro. Инвайт в PostHog уже пришёл на почту — сначала прими его и зайди.

1. **Создай личный API-ключ:** в PostHog → аватар справа вверху → **Settings → Personal API keys → Create personal API key**.
   - Название: например, `claude-natasha`.
   - Доступ: проект **Azora** (он один на все приложения, см. часть 2).
   - Права: **Read** на всё + **Write** для:
     - Cohort
     - Alert
     - Dashboard
     - Insight
     - Insight variable

     Этого хватает, чтобы Claude читал данные и сам собирал дашборды, графики, когорты и алерты. Удалять и менять чужое он не сможет.
   - Ключ начинается на `phx_`. Скопируй сразу: PostHog покажет его один раз.
2. **Подключи к Claude Code** одной командой в терминале:
   ```
   claude mcp add posthog -- npx -y mcp-remote https://mcp.app-inkfolio-reader.pro/mcp --header "Authorization:Bearer phx_ТВОЙ_КЛЮЧ"
   ```
   В `Authorization:Bearer` **нет пробела после двоеточия**, иначе команда сломается.

   Или вручную в конфиг MCP:
   ```json
   {
     "mcpServers": {
       "posthog": {
         "command": "npx",
         "args": ["-y", "mcp-remote", "https://mcp.app-inkfolio-reader.pro/mcp", "--header", "Authorization:Bearer phx_ТВОЙ_КЛЮЧ"]
       }
     }
   }
   ```
3. **Перезапусти Claude** и проверь, что появились инструменты posthog. Пробный вопрос: «Сколько событий за вчера по каждому project?» — должна прийти таблица с web, foxiq, ridwan, nalumi и т.д.

Ключ личный. Никому не пересылать, не вставлять в общие чаты и задачи. Если ключ засветился — удали его в Personal API keys и создай новый.

---

## Часть 2. Как устроены данные

### Один проект на все приложения
- В PostHog **один проект на все приложения**. Приложения различаются только свойством события **`project`** (`properties.project`). **В любом запросе первым делом фильтр по `project`**, иначе данные приложений смешаются.
- Значения `project` (на 23.10.2026):

  | project | что это |
  |---|---|
  | `web`, `ios` | Azora: веб-приложение и iOS |
  | `foxiq` | FoxIQ (IQ / тренировка мозга), приложение |
  | `robella` | Robella (стилист), приложение |
  | `ridwan` | Ridwan (ислам), приложение |
  | `nalumi` | Nalumi (косметолог), приложение |
  | `charisly` | Charisly (личностное развитие), приложение — только начали слать события |
  | `lunavel` | Lunavel (форк Azora), приложение |
  | `azora_ff`, `foxiq_ff`, `robella_ff`, `brainza_ff` | **воронки FunnelFox** этих продуктов |
  | `azora_landing`, `foxiq_landing`, `robella_landing`, `nalumi_landing`, `charisly_landing`, `ridwan_landing` | **лендинги** (сайты продуктов), с 03.11.2026 — см. раздел «Лендинги» ниже (добавлено 06.11.2026) |

  Мусорные значения `iq`, `funnel` — старые тесты, не брать. Около 12 тыс. событий в месяц приходят **без `project`** — их нельзя отнести ни к одному приложению, в анализ не брать.
  Появилось новое приложение — сначала посмотреть актуальный список значений `project`.
- **Веб и iOS — разные пользователи**, сквозной связки нет.
- **Время в проекте — UTC.** День по Москве = с 21:00 UTC предыдущего дня до 21:00 UTC. В ответах явно писать, по какому времени считали.
- Данные приходят в реальном времени, задержка около секунды.

### Воронки FunnelFox (`*_ff`)
- События воронки: `funnel_start` → `funnel_screen_open` (свойства `screen_id`, `screen_index`) → `funnel_email_submit` → `funnel_checkout_open` → `funnel_purchase_start` → `funnel_purchase_success` / `funnel_purchase_fail` → `funnel_complete`.
  Apple Pay отдельно: `funnel_applepay_open`, `funnel_applepay_authorized`, `funnel_applepay_cancel`.
- **UTM:** `utm_source`, `utm_medium`, `utm_campaign`, `utm_content`, `utm_term` — отдельные свойства. Остальные параметры ссылки (`adgroup_id`, `network`, `gclid` и т.п.) лежат только внутри `$current_url`.
- PostHog видит тех, у кого **загрузилась воронка**, а не клики по рекламе. Кликов в рекламном кабинете всегда больше.
- Воронка и приложение — **разные персоны** в PostHog. Связывать человека между воронкой и приложением — по email (`person.properties.email`).
- **Ловушка: воронки Azora Black Friday пишут как `charisly_ff`** (найдено 26.11.2026). С 25.11 ~16:25 МСК воронки `f.azora-astro.com/palm-reading-black-friday-2` и `/palm-black-friday` шлют события с `project = charisly_ff`. В анализах Charisly брать `charisly_ff` только с `$host` = `f.charisly.app` или `app.funnelfox.com` (превью Charisly), остальное исключать.
- **Ловушка: чужая метка `project` у скопированной воронки** (найдено 24.11.2026). Воронка Rememblo (`f.rememblo.com`) до 24.11 писала события как `foxiq_ff` (142 события, 18–20.11) и `minutka_ff` (30 событий, 13–19.11): при копировании в FunnelFox остался чужой код аналитики. 24.11 Даша поставила `rememblo_ff`. Задним числом метки в PostHog не меняются. Поэтому в анализах `foxiq_ff` и `minutka_ff` исключать `properties.$host = 'f.rememblo.com'`, а воронку Rememblo до 24.11 брать по `$host`, а не по `project`.
- **Ловушка: страна по `$geoip` на f.rememblo.com** (найдено 04.12.2026). Заходы из Колумбии (кампания es-CO, `ff_locale = es-CO`) определяются как США (Майами, Атланта); Япония определяется верно. У `foxiq_ff` в топе городов тоже Майами и Атланта. Страну в воронках FunnelFox брать по `ff_locale` / кампании, а не по `$geoip_country_code`.
  - **Подтверждено 07.12.2026 на `foxiq_ff`, испанские воронки памяти** (`/memory-plan-trial`, `/memory-plan-split`, `ff_locale = es-CO`, 25.11–04.12 UTC, 1 138 человек): `$geoip_country_code = US` у 1 073 (Майами 664, Атланта 312), но `ff_country = CO` у всех, `$timezone = America/Bogota` у 1 133, касса в `COP`. Страну брать по `ff_country` (FunnelFox) или `$timezone`, не по `$geoip`.
  - **Причина (найдено 07.12.2026):** PostHog записывает в `$ip` адрес сервера Cloudflare, а не посетителя (диапазоны 104.16–31.x, 172.64–71.x, 108.162.x). За 7 дней так у 93–100% событий всех `project`. Гео по IP — это город узла Cloudflare: для Колумбии Майами/Атланта, для Японии совпадает случайно. `$geoip_*` не использовать ни в одном приложении, пока PostHog не настроят брать реальный IP (заголовок CF-Connecting-IP / X-Forwarded-For). Схема (проверено 07.12): браузер и SDK шлют события напрямую на ph.app-inkfolio-reader.pro → Cloudflare (`Server: cloudflare`) → Caddy (`Via: 1.1 Caddy`) → PostHog; Caddy не доверяет заголовкам Cloudflare и передаёт PostHog адрес Cloudflare. Чинится на сервере: в Caddy `trusted_proxies` с диапазонами Cloudflare и `client_ip_headers CF-Connecting-IP`. Старые события не исправятся: гео записывается при приёме.
- **Ловушка: апсейлы в `funnel_purchase_success`** (найдено 04.12.2026). У Azora после оплаты идут апсейлы, их оплаты и отказы приходят теми же событиями `funnel_purchase_success` / `funnel_purchase_fail` с `purchase_type = upsell` (экраны `upsell_1`, `upsell_2`, `failed_upsell_*_checkout`). Конверсию в оплату и «спасённых после отказа» считать только по основной оплате: `purchase_type != 'upsell'`. Иначе отказ апсейла и последующая покупка апсейла засчитываются как «спасённый».
- **Проверка меток перед трафиком.** Ошибочную метку не найти фильтром по метке: сначала фильтр по месту (`$host` / Current URL), потом смотреть `project`. У каждого домена должна быть одна своя метка:
  ```sql
  select properties.$host as host, properties.project as project, count() as events, max(timestamp) as last_seen
  from events
  where timestamp > now() - interval 14 day and properties.$host != ''
  group by host, project
  order by host, events desc
  ```

### Лендинги (`*_landing`, проверено 06.11.2026)
- Все шесть появились одновременно 03.11.2026 ~14:00 UTC. Источник — браузерный SDK (`$lib = 'web'`), свойства `environment` нет.
- Домены (`$host`):

  | project | домен |
  |---|---|
  | `azora_landing` | `azora-astro.com` и `www.azora-astro.com` (иногда `azora-astro.com.` с точкой — тот же сайт) |
  | `foxiq_landing` | `foxiq.app` |
  | `robella_landing` | `robella.app` |
  | `nalumi_landing` | `nalumi.app` |
  | `charisly_landing` | `charisly.app` |
  | `ridwan_landing` | `ridwan.app` |

- События: `$pageview`, `$web_vitals`, `landing_billing_block_view` (показан блок про оплату и списания), `landing_billing_block_click`. Других событий нет.
- Свойства `landing_billing_block_*`: `landing` (домен), `device` (`mobile` / `desktop`), `lang` (язык страницы: у Azora `es`, `ja`, `en`, `it`, `pt`, `ru`, `de`; у остальных пока только `en`). У клика — `action`: `cancel`, `refund`, `support`, `what_is_charge`; у Azora ещё `ios_cancel`, `ios_refund`.
- У Azora есть страница отмены `/cancel.html`. Переход на неё с блока биллинга помечен `utm_source=landing`, `utm_medium=billing_block`, `utm_campaign=cancel` — это внутренний переход, а не внешний источник трафика. Рекламных UTM на лендингах на 06.11 нет: заходы прямые и из поиска (Google, Yahoo Japan, Bing).
- Лендинг — отдельные персоны, в основном анонимные. Связка с воронкой и приложением не проверялась.
- **Тестовые проходы — исключать:** при запуске 03.11 с 14:00 до 14:10 UTC на каждом лендинге один человек (IP Швеция) прокликал все кнопки блока биллинга (8–12 кликов). Часть таких персон с почтой `eevakenn+…` (ловится фильтром по `+` / `eevakenn`), часть анонимные — их отсекать по времени первого события 03.11 14:00–14:10 UTC. На `azora_landing` ещё тестировщик 03.11 14:46–14:56 UTC (`eevakenn+…`, IP США).
- `ridwan_landing` на 06.11 — только тестовый проход, реальных посетителей нет. Объём остальных (03.11–06.11 UTC, люди, без тестов): `azora_landing` 46 (из них 26 кликнули в блок биллинга), `robella_landing` 5, `foxiq_landing` 3, `nalumi_landing` 3, `charisly_landing` 2; на лендингах, кроме Azora, реальных кликов в блок биллинга нет.

### Приложения
- Общие события у веб-приложений: `login`, `magic_link_requested`, `onboarding_started` / `onboarding_step` / `onboarding_completed`, `first_run_*`, `paywall_shown` / `paywall_closed` / `paywall_plan_selected`, `subscription_started` / `subscription_cancelled` / `subscription_renewed`, `subscription_cancel_click` / `subscription_cancel_confirm`, `in_app_purchase_click` / `in_app_purchase_success`, `settings_open`. Плюс у каждого свои (FoxIQ — `game_*`, `test_*`, `iq_result_shown`, `certificate_*`; Ridwan — `lesson_*`, `quiz_*`, `audio_*`; Nalumi — `scan_*`, `routine_*`, `guide_*`; Robella — `report_opened`, `capsule_*`, `tryon_*`).
  Названия у приложений разные — **сначала посмотреть, какие события есть у нужного `project`**, не угадывать.
- **Ловушка «новые пользователи»:** сервер сам создаёт персону (событие `$set` с библиотекой `posthog-php`), когда человек оставляет email в воронке — даже если он ни разу не открыл приложение. Пример FoxIQ, 22.10: 65 новых персон, из них в приложение зашли только 12. **«Новый пользователь приложения» = у персоны есть события из браузера (`properties.$lib = 'web'`)**, а не просто первая запись.
- Без оплаты человек тоже может попасть в приложение (в FoxIQ видно: смотрят IQ-результат, пейволл). Платящих определять по `subscription_started` / данным оплат, а не по факту входа.

### Тестовые пользователи — исключать
- **Dev-окружение:** у Ridwan, Nalumi, Charisly события с dev приходят с `environment = 'dev'` — исключать.
- **FoxIQ (полный список, проверено 30.10.2026):** email с `+` (`%+%@%`), `%@gox-media.com`, `%@yandex.ru`, `%test%`, `%@example.com` (QA: `qa-preview-*`, `test@example.com`), `%@mailinator.com` (проверка воронки: `funnel.review.*`), а также содержащие `k.k.tarasova`, `nikitos.gura`, `dariaivanova`, `eevakenn`, `nedvedyea`, и адреса `kkk@gmail.com`, `myskillhouse2020@gmail.com`, `ekaasrirahmawati403@gmail.com` (аккаунт Наташи, найден 30.10: вход по magic-link и онбординг). Флаг `is_test` в FoxIQ есть, но всегда `false` — на него не опираться. Данные FoxIQ до ~12.10.2026 — только тесты.
  **Подтверждено Наташей 30.10:** тестовые также `themaximusversus+*@gmail.com`, `neevedyea+*`, `medvedyea+*`, `nedvedyed+*` (опечатки в адресах тестировщиков, ловятся правилом «+»), `krippsi@yandex.ru`, `gshtest@gmail.com`, `kkk@gmail.com`. `myskillhouse2020@gmail.com` — тоже тестовый (подтвердила Катя 02.11), исключаем. Поимённый список — `reports/foxiq-test-users-list-2026-10-30.csv`.
  Покупатель из Армении 28.10 (покупка с Mac по ссылке без UTM, отмена через 9 минут) — свой аккаунт, вероятно Корюн; исключаем (решение Наташи 03.11). Адрес — в задаче ClickUp «Получить полный список исключённых тестовых пользователей…».
  Анонимные персоны без почты фильтром по адресу не отсекаются; по IP искать бесполезно (прокси Cloudflare).
  Готовый фильтр HogQL для FoxIQ (вставлять в `WHERE`):
  ```
  AND match(lower(coalesce(toString(person.properties.email),'')),
    '\\+.*@|gox-media\\.com|@yandex\\.ru|test|@example\\.com|mailinator|k\\.k\\.tarasova|nikitos\\.gura|dariaivanova|eevakenn|nedvedyea|^kkk@gmail\\.com$|^myskillhouse2020@gmail\\.com$|^ekaasrirahmawati403@gmail\\.com$') = 0
  AND coalesce(toString(properties.utm_campaign),'') NOT IN ('88888888','{campaignid}')
  ```
- Тестовые проходы воронок с «пустышками» в метках (`utm_campaign=88888888`) и незаполненными шаблонами (`{campaignid}`).
- **FoxIQ (найдено 29.10):** события воронки `foxiq_ff` приходят в PostHog только с 16.10.2026 — источник покупателей до этой даты не виден. `utm_source` = `4`, `19`, `22` — реклама Meta (в ссылке `fbclid`), `google` — Google Ads. В `subscription_started` свойство `platform` (`ios`/`web`) — похоже, устройство при покупке: все такие покупатели пользуются веб-приложением. `subscription_expired` с `reason = payment_failed` приходит и после отмены пользователем — «отказ банка» считать только без предшествующей `subscription_cancelled`. `first_run_started` срабатывает автоматически на экране результата — не метрика старта тренировки (для этого `game_started`). В `iq_result_shown` есть `iq_score`, `is_test`, `environment`.
- **FoxIQ (найдено 30.10):**
  - **Отказ банка пишется как отмена.** При неудачном списании `subscription_cancelled` (`reason = user_initiated`) и `subscription_expired` (`reason = payment_failed`) приходят в одну секунду. Самостоятельная отмена — только `subscription_cancelled` больше чем за ~2 минуты до `subscription_expired`.
  - **Две персоны на покупателя.** У части покупателей заход по `/auto-login` записан на безымянную персону. Склеивать по параметру `session_id` в `$current_url` автологина.
  - **С ошибкой оплаты в воронке тоже попадают в приложение** по автологину (видят результат и пейволл `placement = iq_certificate`). Покупателей считать только по `subscription_started`.
  - **Дашборд «FoxIQ — базовый пульс», график «Новые пользователи по дням»** считает все новые персоны, около 80% из них — серверные персоны из воронки. Пользователей приложения считать по `$lib = 'web'`.
  - Записи сессий FoxIQ есть (таблица `raw_session_replay_events`, снимки — API `session_recordings/{id}/snapshots`). Событий `$rageclick` и `$exception` нет.
- **FoxIQ (найдено 03.11):**
  - `iq_result_shown.iq_score` всегда `137` (все 171 человек с 24.09) — балл не зависит от ответов квиза; как метрику не использовать.
  - События приложения (`$lib = 'web'`) есть только с 13.10 17:00 UTC; события `foxiq_ff` — с 16.10.
  - Воронка отмены FoxIQ есть (FunnelFox: «Are you sure?» → причина из 5 вариантов → скидка 50% на год $39.99 → письмо-подтверждение; проверено Наташей вручную 03.11), но её события в PostHog не приходят — только `subscription_cancel_click` / `subscription_cancel_confirm` из приложения. Причины отмен и принятие скидки по PostHog не посчитать. Проверено тестовой отменой 03.11 (pn@gox-media.com): экраны воронки отмены в PostHog не пришли; `subscription_cancelled` приходит в момент, когда человек дошёл воронку до конца, — разрыв между `subscription_cancel_confirm` и `subscription_cancelled` = время в воронке отмены; нет `subscription_cancelled` после confirm = остался или взял скидку.
  - Новый project `foxiq_landing` (лендинг foxiq.app, события `landing_billing_block_*`) — появился к 03.11.
  - Вход по ссылке из письма (`/magic-link-login`) пишется на анонимную персону; автовход склеивать по `session_id` = `ff_session_id` в метаданных Primer.
  - Выгрузка Primer (payments-29.csv) — время в UTC, а не UTC+3: совпадает с `subscription_started` до минут.
  - Сбой сервера PostHog: с 11.10 ~01:00 до 13.10 ~07:00 UTC событий почти нет по всем проектам, но записи сессий сохранились — путь пользователей за эти дни восстанавливать по записям (`session_replay_events`, снимки). У FoxIQ отмены в приложении за эти дни видны только в записях.
  - Нижнее меню приложения с 27.10 08:12 до 02.11 16:07 UTC было без Track/Explore — учитывать при сравнении периодов.
- **FoxIQ — воронка отмены (найдено 20.11, после ошибки в базе T2):** с 09.11 события воронки отмены приходят в PostHog как `cancellation_survey_completed` (`project = foxiq`; свойства `outcome`, `offer`, `offer_accepted`, `reason`, `funnel` = `cancellation-flow` (A) / `cancellation-flow-b` (B); свойство `variant` пустое — вариант брать по `funnel`).
  - **`outcome = kept` ≠ удержан.** `kept` пишется и тогда, когда человек просто закрыл воронку, не дойдя до конца. В базе T2 так получилось «остались 20% (5 из 25)», хотя реально удержанных было 0 (Катя, 20.11).
  - **Удержан** = `offer_accepted = true` **и** после входа в воронку нет `subscription_cancelled`. Всегда проверять, что было с человеком дальше: закрывшие окно позже отменяют из приложения или из письма.
  - Подарки `gift_period_granted` / `funnel_cancel_gift_*` с `project = web` / `azora_ff` — это Azora, не FoxIQ.
- **Robella (найдено 20.11):** правило FoxIQ «отмена + payment_failed в одну секунду = отказ банка» к Robella не переносить без проверки. У Robella так выглядит конец оплаченного периода после своей отмены: через 28 дней после `subscription_cancel_confirm` сервер пишет повторный `subscription_cancelled user_initiated` и `subscription_expired payment_failed`, а попытки списания в Primer нет. Сначала смотреть `subscription_cancel_click` / `confirm` и Primer.
- **Исправлено 24.11.2026 (Даня, задача https://app.clickup.com/t/1249d35tfpv):** во всех приложениях (Robella, Azora, FoxIQ, Charisly, Minutka, Nalumi, Ridwan) `subscription_cancelled` теперь приходит один раз на подписку; `subscription_expired` после отмены человеком — `reason = cancelled`, иначе `payment_failed`. Данные до выкатки 24.11 — по старой логике (повторный `subscription_cancelled` и `payment_failed` после своей отмены), после — по новой. Сравнивая периоды через 24.11, учитывать смену разметки.
- **Лендинги `*_landing` (найдено 06.11):** тестовые проходы при запуске 03.11 14:00–14:10 UTC на всех шести лендингах и тестировщик на `azora_landing` 03.11 14:46–14:56 UTC — исключать; подробности и фильтр — в разделе «Лендинги».
- Для остальных приложений полных списков пока нет. Если цифры странные — сначала проверить, нет ли внутренних аккаунтов, и дописать их сюда.

---

## Часть 3. Как считать и отвечать

### Как считать
- **Всегда писать, что посчитано: люди или события.** Конверсии, воронки, «сколько человек дошли / купили» — уникальные люди (`person_id`). Объём действий («сколько игр сыграно») — события. Если из вопроса непонятно — показать оба числа.
- Под каждым выводом — **период, часовой пояс и размер выборки**.
- Для воронок различать строгий порядок шагов и любой порядок.
- Аномалии сравнивать с прошлой неделей или месяцем, а не смотреть абсолют.
- **Деньги не считать по PostHog.** Выручка, возвраты, чарджбеки — в FunnelFox / Primer / Stripe / Adyen. PostHog — только поведение.
- Ловушки HogQL: `LEFT JOIN` возвращает `0` / `''` / `1970-01-01` вместо `NULL` (`IS NULL` врёт) — использовать флаги вида `1 AS has_x`. Коррелированные подзапросы выполняются некоррелированно — заменять на JOIN.

### Как отвечать
- Разделять: **видно в данных** / **предположение (почему)** / **не знаем (откуда взять)**. Не выдавать догадку за факт.
- По просьбе показывать запрос.
- Если событие или свойство не нашлось — сказать об этом, а не подставлять похожее.

---

## Часть 4. Как этим пользоваться

### Хороший вопрос = приложение + период + что считаем
- «FoxIQ, вчера по Москве: сколько новых пользователей зашли в приложение, их почты и что они делали».
- «Ridwan, 14–20 окт: сколько уникальных дошли от `login` до `lesson_completed`, по шагам онбординга».
- «Nalumi, последние 7 дней: где уходят на скане — по шагам `scan_*`, люди».
- «foxiq_ff, 16–22 окт: воронка от `funnel_start` до `funnel_purchase_success` по `utm_source`».
- «Какие события вообще есть у charisly?» — полезно перед ТЗ на аналитику нового приложения.

### Для продуктовой работы
- **Перед ТЗ на доработку** — спроси Claude, где реально отваливаются люди и какими фичами пользуются. Цифры клади в ТЗ с периодом и выборкой.
- **После релиза** — сравни ту же метрику до / после, с одинаковыми по длине периодами.
- **Новое приложение** — проверь, что события приходят с правильным `project` и без `environment = 'dev'` на проде, до запуска трафика.

### Готовые дашборды
- **FoxIQ — трафик по UTM:** https://ph.app-inkfolio-reader.pro/project/1/dashboard/10 — заходы, 3-й экран, email и оплаты по источникам.
- **FoxIQ — базовый пульс:** https://ph.app-inkfolio-reader.pro/project/1/dashboard/9 — заходы и логины, новые, шаги воронки, стык воронка → приложение, возвраты.

### Проверять за Claude
Claude может ошибиться: перепутать приложение, посчитать события вместо людей, взять не тот часовой пояс. Ключевые цифры перепроверяй в интерфейсе PostHog или спрашивай «откуда это?». Нашла новое правило (тестовый аккаунт, ловушку в данных) — допиши в этот файл, чтобы Claude учитывал его дальше.

- **Charisly (найдено 25.11.2026):** воронки f.charisly.app (charisma-challenge, cancellation-flow) событий в PostHog не шлют (задача Даше). В приложении события до входа (`$pageview`, `login` на /auto-login) и часть событий в сессии приходят с `is_test = false` даже у тестировщика — тестовых исключать по человеку (почта, `person.properties`), а не по `is_test` события. `subscription_started` / `subscription_cancelled` после тестовой оплаты и отмены 25.11 не пришли (задача Коле).
- **Robella (найдено 26.11.2026):** `kaiwarikiraku@gmail.com` — аккаунт Наташи (вход в приложение Robella 18.11, `is_test = false`), исключать из всех метрик. В событиях воронок FunnelFox есть `sec_on_prev` (секунды на предыдущем экране), `prev_screen_id`, `$viewport_height` / `$viewport_width`, `ff_locale`, `ff_country` — по ним можно резать уход с конкретного экрана по размеру окна и времени. Ответы на вопросы квиза в PostHog не приходят. В воронке Robella запись сессий выключена (`$recording_status = disabled`).
- **Ловушка: воронки Azora «Чёрная пятница» пишутся как `charisly_ff` (найдено 26.11.2026).** `f.azora-astro.com/palm-black-friday` и `/palm-reading-black-friday-2`, а также их превью `app.funnelfox.com/preview/01M871ME5MFMP10FYBRE44F3DB/…` шлют события с `project = charisly_ff` (25–26.11). Вероятно, при копировании в FunnelFox остался код аналитики Charisly, как с Rememblo 24.11. В анализах Charisly брать `charisly_ff` только с `$host = 'f.charisly.app'` (превью Charisly — `01M4X1TJZ1XXX680Q8XNPW55MB`). Воронки f.charisly.app с 25.11 шлют события (charisma-challenge, cancellation-flow).

- **Воронки Advela и Charisly — свои проходы с `sandbox = false` (найдено 20.12.2026):** проверки реальной оплаты командой приходят в `*_ff` как боевые (`sandbox = false`), например `nataly+…@web2public.com`, `serokrylovapolina+…@gmail.com`. Тесты исключать по почте: `%@web2public.com`, `%+%@%`, `serokrylovapolina`, `nedvedyea`, `eevakenn`, а не по флагу `sandbox`.
- **Гео в воронках FunnelFox — брать `ff_country` и `$timezone`, не `$geoip_country_code` (найдено 20.12.2026):** в `rememblo_ff` `$geoip_*` по IP показывает США (Майами, Атланта — прокси или встроенный браузер рекламы), а `ff_country = CO` и `$timezone = America/Bogota` — люди на самом деле из Колумбии. В `charisly_ff` оба поля совпадают (США).
- **Rememblo, воронка `rememblo_ff` (найдено 20.12.2026):** на экранах `plan_ready` и `paywall` почти у каждого посетителя `$exception` «r?.toUpperCase is not a function» из FunnelFox SDK (с 25.11). Checkout при этом открывается и оплаты проходят, так что ошибка сама по себе не значит «оплата сломана».
- **Записи сессий (сверено 20.12.2026):** в воронках FunnelFox записей нет — так всегда (исключения: часть воронок Azora с 09.12, FoxIQ 09–16.12). Поведение в воронке смотреть по событиям (`screen_id`, `sec_on_prev`, браузер, гео). Записи есть только в приложениях (`project` = `rememblo`, `charisly`, `advela` и др., пишется часть сессий).
- **Advela, тестовые оплаты (сверено 20.12.2026):** `funnel_purchase_success` с `sandbox = true` до 11.12 давали `subscription_started` в `project = advela`, с 14.12 — нет (14.12, 15.12, 20.12). Боевые (`sandbox = false`, 14–15.12) — дают. Проверяя доставку подписки, сначала смотреть `sandbox`. В Charisly тестовые оплаты подписку дают.
