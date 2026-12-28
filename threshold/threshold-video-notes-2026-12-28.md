# Threshold — разбор записи экрана (iOS, 28.12)

Источник: запись экрана Корюна, 28.12, 4 мин 43 с, iPhone, первый запуск приложения «Threshold: AI App Blocker» (App Store id6825605820, 16+).
Кадры — `references/threshold/` (номер в имени файла = порядок в разборе). Кадры с почтами и кодами подтверждения не сохранены.

Чего на записи нет: настоящий Check In с ИИ после исчерпания лимита (лимит на записи не успел кончиться), экстренный пропуск, раздел Friends, повторные заходы. Это остаётся гипотезой или уточняется отдельно.

## Онбординг (0:00–1:15) — в формате переписки

Онбординг идёт как чат: сообщения от «Threshold», потом от «Robin». Прогресс-бар сверху. Тёмно-зелёная гамма, шрифт с засечками в заголовках.

1. Сплэш с логотипом (круг, разделённый вертикальной чертой).
2. «Welcome to Threshold! Let's make more room for the things you love. What should we call you?» — поле имени. Ссылка «Already have an account?».
3. «Great to meet you, {имя}! What brings you here?» — до 3 вариантов: Reduce screen time, Better sleep, Deeper focus, Time with people, Less doomscrolling, A calmer head, Just curious. (`01-goals`)
4. «About how much time do you spend on your phone each day?» — барабан по часам (3–7 ч, по умолчанию 5 ч), кнопка «Not sure». Это **самооценка**, а не реальные данные. (`02-phone-time`)
5. Расчёт: «1 tile = 1 day · About 21% of the year. Threshold can help you get some of that time back». Кнопка «Start saving time».
6. «Connect Screen Time so Threshold can pause the apps you choose» → системный запрос Apple «Allow Access to Screen Time» (Face ID).
7. «Let's set up your first Threshold! Choose a daily limit or set aside some phone-free time»: две карточки с примерами — **Set up a Limit** (дневной лимит, пример «20 / 60 min used») и **Set up a Schedule** (защищённые часы, пример 09–17 по будням). Можно «Skip for now» — Корюн пропустил. (`03-first-threshold`)
8. «MEET YOUR GATEKEEPER — Robin. Who you'll need to convince when you want more time.» Кнопки «Continue with Robin» / «Edit name». (`04-gatekeeper-robin`)
9. Демо Check In (пометка «Fictional example», есть «See it step by step»), переключатель **Pass / Hold**:
   - тянешься к Instagram → «Instagram is past its Threshold. 60 of 60 minutes used today» → «Tell Robin what you need it for» → чат «Robin · Check In · Instagram, Threshold reached 8:12 PM»;
   - Pass — Робин пускает, Hold — «Your Threshold pauses it for a moment». (`05-checkin-pass`, `06-checkin-hold`)
10. «A little encouragement goes a long way»: Weekly recap, Session alerts (конец фокус-сессии или Pomodoro), Reminders & milestones (Check In, фокус, серии) → системный запрос на уведомления. (`07-notifications`)
11. «You've made a great start! Here's your setup» — сводка: имя, цели, время в телефоне, «No Threshold yet», Robin, уведомления. Кнопки Edit / «Looks good». (`08-setup-summary`)
12. «Create your account»: Sign in with Apple, Google, почта. Обязательная галочка «I agree to the Terms of Service and AI processing» с пояснением: сообщения Check In, цели, настройки и память уходят сторонним ИИ-сервисам; сырые отчёты Screen Time и токены выбранных приложений остаются на iPhone; память можно посмотреть и удалить. (`09-account-ai-consent`)
13. Регистрация по почте: пароль (минимум 8 символов), код из письма (8 цифр).

## Пейвол (2:40–3:15)

«Your first week is on us. 7 days free» — таймлайн: Today (полный доступ), Day 5 (напоминание, если включены уведомления), Day 7 (начинается подписка). Пометка «Threshold requires a subscription» — бесплатного режима нет. (`10-paywall-trial`)

- Quarterly — $12.49 за 3 месяца, «Save 17%», выбран по умолчанию.
- Monthly — $5.00 в месяц.
- Кнопка «Start 7-day free trial», ссылки Restore purchases, Terms, Privacy, Support.
- Оплата — Apple In-App Purchase, триал 1 неделя.

После оплаты: «You're all set, {имя}! Let's make a little more room for life.»

## Приложение (3:15–4:43)

Нижнее меню: **Today · Thresholds · Insights · Gatekeeper** и отдельная круглая кнопка таймера (Session).

- **Today** — дата, кольцо, «Total 4h 20m» (реальное экранное время за сегодня из Screen Time), «Make room for today. Set a daily threshold to start your meter», карточка «What would you like more room for?», серия «0-day streak» по дням недели, блок Friends (приглашение друзей). (`11-today`)
- **Thresholds** — пусто: «Nothing here yet», «Create a Threshold». Новый Threshold: **Limit** (ограничить приложения после N минут в день, пример 45 мин) или **Schedule** (ограничить в заданные часы, пример 9:00–17:00 по будням). (`12-new-threshold`)
- **Limit**: имя (необязательно), дневной лимит барабаном (по умолчанию 45 мин), дни повтора (по умолчанию будни), приложения через системный выбор Apple (категории и отдельные приложения). Подсказка: «After 45m in a day, opening these apps starts a Check In». Переключатель **Shared allowance**: один общий лимит на все выбранные приложения или отдельный лимит на каждое. Просят выбирать отдельные приложения, а не категории и сайты. (`13-choose-apps`, `14-limit-settings`, `15-shared-allowance`)
- **Insights** — Week / Month / Year / All, экранное время по дням (столбики, среднее в день), счётчики Check Ins, Passes, Holds, Sessions, серия «Respect your boundaries to keep your streak going». (`16-insights`)
- **Gatekeeper** — имя (Robin, можно переименовать); Personality: Gentle (основной), Blunt, Playful, Witty, Encouraging, Reflective, Sceptical, Concise; **Strictness** — 5 делений, по умолчанию «3 of 5 · Balanced» (от Lenient до Firm); Custom instructions («Voice preferences for your Gatekeeper»); Memory — «3 things remembered», можно посмотреть и отредактировать; переключатель «Allow occasional swearing»; кнопка «Chat now». (`17-gatekeeper-settings`)
- **Session** (таймер фокуса) — Regular / Pomodoro, длина барабаном, пресеты Deep Work (1ч30), Quick Focus (25 мин), Wind Down (45 мин), Dinner (1ч), Workout, Digital Detox (1ч), Study (4×25), «New preset». Запуск: подтвердить приложения → «Hold to start» (удержание кнопки). Экран таймера с пейзажем, «59:58 left · ends 19:20», пауза, «End early». (`18-session-presets`, `19-detox-timer`)

## Что это значит для нашего ТЗ

- Выбор приложений и лимит — как у Наташи (п. 2). Стартовое «сколько часов в телефоне» у Threshold — самооценка; реальное время они показывают уже внутри (Today, Insights) через Screen Time.
- ИИ-привратник с именем, характером, строгостью, памятью и собственными инструкциями — ядро продукта (п. 3 у Наташи). Исходы Check In: Pass или Hold.
- Отдельный экстренный режим (п. 4) на записи не виден — у нас это может быть отличием.
- Кроме лимитов есть расписания (Schedule) и фокус-сессии с пресетами — в ТЗ первой версии стоит решить, берём ли.
- Монетизация: только подписка через App Store, триал 7 дней, $5/мес или $12.49/3 мес, бесплатного режима нет.
- Согласие на обработку ИИ — отдельная обязательная галочка при регистрации.
