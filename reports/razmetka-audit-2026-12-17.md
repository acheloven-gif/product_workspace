# Аудит разметки PostHog: Advela, Charisly, Rememblo, FoxIQ

17.12.2026. Поручение Кати (личка, 17.12). Задача: https://app.clickup.com/t/1249d35ynhe

**Как смотрели.** PostHog, проект Azora, фильтр по `properties.project`. Период — последние 60 дней (≈18.10–17.12.2026, UTC). Смотрели, какие события и свойства приходят, а также адреса страниц (`$pageview`), чтобы понять, какие разделы есть в приложении. Цифры ниже — сырые, **тестовые пользователи не исключены**: они показывают, что событие существует, а не метрики продукта.

**Главный вывод.** Во всех четырёх приложениях хорошо размечены вход, подписка и отмена. Хуже всего размечено ключевое действие продукта, ради которого человек платит:
- Advela — генерация видео и картинки;
- Charisly — AI Coach и Quick Tour;
- Rememblo — чеклист «Начало» и монеты.

Пока этих событий нет, нельзя посчитать долю людей, которые дошли до первой ценности, и нельзя проверять гипотезы наград за онбординг.

---

## 1. Advela (`advela`), разработка — Коля

**Есть:**
- онбординг: `onboarding_open`, `onboarding_start`, `onboarding_answer` (`key`, `value`), `onboarding_complete_pending_auth`;
- вход: `login`, `magic_link_requested`;
- открытия разделов: `home_open`, `library_open`, `images_open`, `videos_open`, `brand_open`, `brand_style_open`;
- бренды и товары: `brand_create`, `brand_delete`, `home_product_add`, `product_url_import_start` / `product_url_import_fail`;
- `create_idea_select`, `tap_and_go`, `insufficient_tokens_open`, `pack_checkout_click`;
- оплаты: `primer_payment` (есть `payment_kind`, `product`, `amount_usd`);
- подписка: `subscription_started`, `subscription_cancel_click`, `subscription_cancel_confirm`, `subscription_cancelled`, `subscription_manage_open`, `cancellation_survey_completed`.

**Нет (видно в данных):**

| Чего не хватает | Зачем | Предлагаемые события и свойства |
|---|---|---|
| Создание видео и картинки | главное действие продукта; доля дошедших до первого ролика | `generation_requested`, `generation_succeeded`, `generation_failed`; свойства `type` (video / image), `model`, `tokens_spent`, `duration_ms`, `error`, `is_first` |
| Шаги чеклиста | гипотеза наград за онбординг | `checklist_step_completed` (`step`, `step_index`), `checklist_completed` |
| Движение токенов | себестоимость и награды; проблема «токены не начислились» | `tokens_credited` (`amount`, `source`: subscription / pack / upsell / reward), `tokens_spent` (`amount`, `generation_type`) |
| Успешная покупка пакета и апсейла в приложении | сейчас есть только клик `pack_checkout_click` | `pack_purchase_success` (`pack`, `tokens`, `price_usd`), `upsell_purchase_success` |
| Пейвол | конверсия из пейвола | `paywall_shown`, `paywall_closed`, `paywall_plan_selected` (`placement`) |
| Конец онбординга после входа | сейчас есть только `onboarding_complete_pending_auth` (до входа) | `onboarding_completed` |
| Импорт товара: успех | есть только старт и ошибка | `product_url_import_success` |
| Скачивание и экспорт результата | признак того, что ролик пригодился | `asset_downloaded` (`type`) |

Отдельно: раздел `/chat` есть в адресах страниц, но своих событий у него нет.

## 2. Charisly (`charisly`), разработка — Коля; Quick Tour менял Корюн 12.12

**Есть:**
- онбординг: `onboarding_started`, `onboarding_step` (`step`, `phase`), `onboarding_completed`;
- уроки: `lesson_started`, `lesson_completed` (`theme`, `slug`, `xp`);
- речь: `speech_started`, `speech_completed`, `speech_failed`, `speech_skipped`, `speech_baseline_banner_click`;
- `tab_home`, `unlock_click`;
- пейвол: `paywall_shown` / `paywall_view`, `paywall_closed` / `paywall_dismiss`;
- покупки: `in_app_purchase_click`, `in_app_purchase_success`, `upsell_purchase_success`;
- подписка: `subscription_*` и `cancellation_survey_completed`;
- `funnel_profile_wait`, `handoff`.

**Нет:**

| Чего не хватает | Зачем | Предлагаемые события и свойства |
|---|---|---|
| **Quick Tour** — событий нет совсем | понять, смотрят ли тур, где бросают и как повлияла смена момента показа 12.12 | `quick_tour_shown` (`trigger`: где и когда показан), `quick_tour_step` (`step`, `step_index`), `quick_tour_completed`, `quick_tour_skipped` (`step`) |
| AI Coach | страница `/coach` есть (17 просмотров), событий нет; основа для гипотезы награды | `coach_opened`, `coach_message_sent`, `coach_session_completed` |
| Разделы План, Прогресс, Explore | страницы `/plan`, `/progress`, `/explore` есть, событий нет | `plan_open`, `progress_open`, `explore_theme_open` (`theme`) |

Ещё: дубли названий (`paywall_shown` и `paywall_view`, `paywall_closed` и `paywall_dismiss`) — нужно выбрать одно название, иначе цифры будут расходиться.

## 3. Rememblo (`rememblo`), разработчик — [?]

**Есть:**
- онбординг: `onboarding_start`, `onboarding_step`, `onboarding_answer`, `onboarding_reminder`, `onboarding_finish`, `onboarding_complete`;
- уроки: `lesson_start`, `lesson_complete`, `lesson_exit`, `lesson_mode`;
- комнаты: `room_start`, `room_complete`, `room_peek`, `room_unlock`;
- повторения: `review_start`, `review_complete`;
- открытия экранов `*_screen_open`;
- магазин: `shop_pack_tap`;
- пейвол: `paywall_open`, `paywall_cta`, `paywall_plan_select`, `paywall_close`;
- покупки и подписка: `in_app_purchase_*`, `subscription_*`;
- `app_open`, `email_sent`.

**Нет:**

| Чего не хватает | Зачем | Предлагаемые события и свойства |
|---|---|---|
| Чеклист «Начало» (+100 монет по ТЗ) | событий нет. Не знаем, реализован ли чеклист в приложении: проверить руками | `checklist_step_completed` (`step`), `checklist_completed` |
| Монеты | нельзя посчитать награды и траты | `coins_credited` (`amount`, `source`), `coins_spent` (`amount`, `item`) |
| Покупка в магазине | есть только `shop_pack_tap` | `shop_purchase_success` (`pack`, `coins`, `price_usd`) |

Не знаем: события онбординга в последний раз были 27.11, уроков — 01.12. С 13.12 трафика нет, поэтому по данным не понять, сломалась ли отправка событий или просто нет людей. Проверить тестовым проходом.

## 4. FoxIQ (`foxiq`), разработка — Корюн

Размечен лучше всех:
- игры и уроки: `game_*`, `lesson_*`;
- тесты: `test_started` и `test_completed` (`test_id`, `category`), `iq_*`;
- сертификат: `certificate_*`;
- дворец памяти: `palace_room_completed`;
- `streak_day`, план дня;
- пейвол, подписка и воронка отмены;
- метки вариантов тестов: `t1_variant`, `t3_variant`, `home_variant`, `memory_onb_variant`.

**Важное по тестам:**
- **Тест онбординга памяти** включён на проде 15.12 16:05 МСК (комментарий Корюна в [задаче](https://app.clickup.com/t/1249d35xv7u)). Разметка по его описанию: `memory_onb_variant` (A/B) у пользователя и всех событий; `first_run_step` со `step` = plan / room / lesson и `flow = memory_onb`; пропуск — `first_run_skip_click` (`step`); конец — `first_run_completed` (`flow = memory_onb`). В данных с 15.12 был один человек, вариант A: с 11.12 нет трафика на IQ-воронку, новых покупателей нет. Живых событий варианта B пока нет, проверить их можно будет на первых покупателях после возврата трафика.
- **Сертификаты по другим тестам** (гипотеза Кати). Тесты характера, СДВГ, языков любви и детских сценариев пишутся в `test_completed` с `test_id`. За 60 дней 82 прохождения у 76 человек, вместе с тестовыми, что совпадает с оценкой Кати «около сотни». Но у событий `certificate_click`, `certificate_name_submitted`, `certificate_downloaded`, `certificate_shared` **нет `test_id`**, только `iq_score`. Если выдавать сертификаты по другим тестам, туда нужно добавить `test_id`, иначе их будет не отличить от IQ.
- **Награды за онбординг.** Когда награда войдёт в вариант B, нужны события `reward_unlocked` (`reward`, `trigger`, `day_n`) и `memory_section_unlocked`.

`onboarding_step` в последний раз приходил 03.12: это онбординг для пришедших с воронки памяти, новый онбординг пишется в `first_run_*` (см. выше).

---

## Что предлагаю дальше

1. **Advela (Коля)** — в первую очередь генерации, токены и чеклист. Без них не посчитать ни себестоимость награды, ни долю дошедших до ролика (вопросы Кати по гипотезе Advela).
2. **Charisly (Коля)** — Quick Tour и AI Coach.
3. **FoxIQ (Корюн)** — `test_id` в событиях сертификатов и события наград.
4. **Rememblo** — проверить руками чеклист «Начало», затем разметить чеклист и монеты. Исполнитель — [?].

Общее правило для новых событий: одинаковые названия во всех приложениях (`onboarding_started` / `onboarding_completed`, `paywall_shown` / `paywall_closed`). Сейчас у каждого приложения свои варианты (`onboarding_start` и `onboarding_started`, `paywall_open` и `paywall_shown`), из-за этого приложения трудно сравнивать.
