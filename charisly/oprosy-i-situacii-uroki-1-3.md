# Charisly: опросы и ситуации с ИИ для первых 3 уроков Confidence

Дата: 22.12.2026. Задача: [Charisly: опросы и ситуации с ИИ для первых 3 уроков Confidence](https://app.clickup.com/t/1249d35zgv2).
Тексты идут в задачу Коли: [Charisly: урок по шагам с опросом и ситуацией с ИИ — первые 3 урока Confidence](https://app.clickup.com/t/1249d35zgv1).
Гипотеза: [вести покупателя от записи речи в урок 1 и урок по шагам](https://app.clickup.com/t/1249d35zgux).

Все тексты для пользователя — на английском: покупатели из США. Макеты: `references/charisly/mockups-2026-12-21/3-poll-percent.jpg` (опрос) и `4-ai-situation.jpg` (ситуация).

## Общие правила

**Опрос с процентами**
- Правильного ответа нет. После выбора видны проценты по всем вариантам, выбранный вариант отмечен.
- Проценты условные: заданы здесь, в сумме 100. Когда ответов наберётся достаточно, показывать реальные доли. Сколько ответов считать достаточным — решить с Колей [?].
- Пока проценты условные, связка не называет точных долей пользователей Charisly. Говорим «most people», «you're not alone». Иначе это выдуманная статистика.
- Связка («You're not alone») меняется в зависимости от выбранного варианта: для каждого варианта ниже свой текст. Если делать один текст на опрос проще — брать строку «Связка (общая)».

**Ситуация с ответом ИИ**
- Экран: заголовок ситуации, подзаголовок, первая реплика собеседника. Человек отвечает текстом или голосом (по макету есть микрофон).
- ИИ-коуч — тот же, что в «Ask coach». Отвечает одним блоком из трёх частей:
  - **What worked:** одна конкретная вещь из ответа человека;
  - **Say it stronger:** одно изменение, не больше;
  - пример сильной фразы в кавычках, до 15 слов.
- Можно ответить ещё раз («Try again…»). После второй попытки коуч только хвалит то, что стало лучше, и предлагает Continue.
- Общая инструкция для ИИ (system prompt) — в конце файла. Инструкция для каждой ситуации добавляется к общей.

**Где стоят новые шаги.** Разбивку существующих блоков на шаги делает Коля. Ниже — после какого блока ставим опрос и ситуацию (по скринам уроков 1–3, 22.12: `references/charisly/app-now-2026-12-22/`).

---

## Урок 1. Own your space

Блоки сейчас (скрины 22.12): What you'll learn → Why space matters → The doorway reset → (как исправить, если вошёл в спешке) → Try this today → Takeaways → Quick quiz (3 вопроса).

### Опрос 1 — после «What you'll learn», перед «Why space matters»

**When you walk into a room full of people, what do you do first?**

| Вариант | % | Связка для этого варианта |
|---|---|---|
| Look at my phone | 46 | You're not alone — it's the most common answer. In this lesson you'll learn a 30-second reset to do instead. |
| Look for someone I know | 27 | That's a safe move — and a common one. In this lesson you'll learn a 30-second reset to do before you walk in. |
| Stand near the wall | 19 | Lots of people do this. Next, you'll see why the wall makes you look smaller than you are — and what to do instead. |
| Say hi to the room | 8 | That's the rare one — nice. In this lesson you'll learn how to make that entrance look calm, not rushed. |

Связка (общая): You're not alone — most people pick a "safe" move. In this lesson you'll learn a 30-second reset to do instead.

### Опрос 2 — после «The doorway reset», перед блоком про вход в спешке («Stop for one breath once you're inside…»)

Фразы после опроса подводят к этому блоку, поэтому опрос стоит перед ним, а не перед «Try this today».

**Be honest: how do you usually enter a room when you're late?**

| Вариант | % | Связка |
|---|---|---|
| Fast, head down, straight to a seat | 52 | Most people rush. Next, the one-breath fix for a rushed entry. |
| Apologize to everyone on the way | 24 | Very common. Next, a calmer fix: one breath, then greet. |
| Wait at the door for a pause | 15 | Good instinct. Next, how to turn that pause into a calm entrance. |
| Walk in like I'm right on time | 9 | That's the rare one. Next, a way to make it look natural every time. |

Связка (общая): Most people rush or over-apologize. Next, the one-breath fix.

### Ситуация — после «Try this today», перед «Takeaways»

- **Ярлык:** SITUATION · ROLE-PLAY
- **Заголовок:** You walk into a meeting. Everyone is already seated.
- **Подзаголовок:** Your manager looks up and says something. Answer the way you'd really say it — text or voice.
- **Реплика собеседника (менеджер):** "Oh — you made it. We were just about to start without you."
- **Инструкция для ИИ:**
  - Тема урока — занимать место спокойно, без лишних извинений.
  - Смотри на: больше одного извинения («sorry, sorry»), объяснения и оправдания («the traffic was crazy…»), самоуничижение («I'm always late, I know»), неуверенные слова («just», «kind of», «I guess»), вопросительную интонацию вместо утверждения.
  - Хорошо: одно короткое признание и переход к делу или к теме встречи.
  - Пример сильной фразы: "Sorry I'm late — let's get started."
  - Если ответ уже сильный (одно признание, без оправданий), в Say it stronger посоветуй действие: сесть, поднять взгляд, сделать один выдох перед словами.
- **Пример разбора** (как на макете):
  - What worked: you acknowledged it quickly.
  - Say it stronger: one apology is enough, then take your seat and look up.
  - "Sorry I'm late — let's get started."

**Из конкурентов:** формат ситуации — как у Charisma («Сколько стоят занятия»: короткая жизненная сцена → «Что ты скажешь?» → «Отлично! … попробуй добавить…»). Опрос про поведение в компании — как у fredie («How do you feel before engaging in small talk?» с процентами).

---

## Урок 2. Quiet the inner critic

Блоки сейчас (скрины 22.12, 12 мин): What you'll learn → Name the voice → Label, then redirect → (на скринах не виден один блок между ними и следующим) → Aftercare beats rumination → Try this today → Takeaways → Quick quiz (3 вопроса).

### Опрос 1 — после «What you'll learn», перед «Name the voice»

**Right after you say something in a group, what does your inner voice usually say?**

| Вариант | % | Связка |
|---|---|---|
| "That sounded stupid." | 41 | You're not alone — this is the voice most people hear. Next, you'll learn to name it — and stop arguing with it. |
| "They didn't care about what I said." | 28 | Very common. Next, you'll learn to name that voice instead of believing it. |
| "I should have said it differently." | 22 | That's the replay loop — lots of people get stuck in it. Next, how to stop it in one step. |
| Nothing — I just move on | 9 | That's rare — great. This lesson will help you keep it that way on harder days. |

Связка (общая): You're not alone — most people hear a critic right after they speak. Next, you'll learn to name that voice.

### Опрос 2 — после «Label, then redirect», перед «Aftercare beats rumination»

**When do you hear your inner critic the loudest?**

| Вариант | % | Связка |
|---|---|---|
| Before I speak up | 38 | That's the most common moment — and exactly where "label, then redirect" works. Next, what to do after a hard conversation. |
| Right after a conversation | 33 | Lots of people replay it later. Next, how to end the replay with two short lines. |
| When someone is quiet or doesn't react | 18 | Silence feels loud — but it's rarely about you. Next, what to do after a conversation that felt off. |
| At night, replaying the day | 11 | You're not alone. Next, a two-line way to close the day without the replay. |

Связка (общая): Your critic has a favorite moment. Next, how to stop the replay after a hard conversation.

### Ситуация — после «Try this today», перед «Takeaways»

- **Ярлык:** SITUATION · ROLE-PLAY
- **Заголовок:** You made a small mistake in a meeting.
- **Подзаголовок:** You mixed up two numbers in your update. A colleague catches it. Answer the way you'd really say it — text or voice.
- **Реплика собеседника (коллега):** "Wait — I think those numbers are switched?"
- **Инструкция для ИИ:**
  - Тема урока — не верить внутреннему критику («label, then redirect») и не наказывать себя вслух.
  - Смотри на: самоуничижение («I'm so stupid», «ugh, typical me»), долгие извинения, повтор ошибки, слова «just», «sorry» больше одного раза.
  - Хорошо: спокойно признать, поправить и продолжить. Можно поблагодарить коллегу.
  - Пример сильной фразы: "Good catch — thanks. The right number is 12%. Moving on."
  - Если человек вообще не признал ошибку или спорит, мягко предложи признать её одной фразой.
- **Пример разбора:**
  - What worked: you fixed it right away.
  - Say it stronger: drop "I'm so sorry, I'm terrible with numbers" — thank them and move on.
  - "Good catch — thanks. The right number is 12%."

**Из конкурентов:** у fredie в начале урока опрос о чувствах перед разговором с процентами, потом карточка «Научный факт». По желанию — карточка сразу после «Name the voice»: "Fact: people notice your mistakes far less than you think — psychologists call it the spotlight effect." Эффект прожектора — известное исследование Gilovich и коллег, 2000. В видимых блоках урока такого факта нет; блок, не попавший на скрины, сверить.

---

## Урок 3. Small risks, daily

Блоки сейчас (скрины 22.12, 18 мин): What you'll learn → The 10% rule → Design the risk in advance → (на скринах не виден один блок) → Log the deposit → Try this today → Takeaways → Quick quiz (3 вопроса).

### Опрос 1 — после «What you'll learn», перед «The 10% rule»

**What's a small social risk you've avoided this week?**

| Вариант | % | Связка |
|---|---|---|
| Asking a question in a meeting or class | 35 | You're not alone — this is the most skipped one. Next: why a smaller, 10% risk works better. |
| Starting a chat with someone new | 31 | Very common. Next, you'll learn how to make that risk tiny enough to actually do. |
| Giving my opinion when I disagreed | 22 | Lots of people stay quiet here. Next, a small first step that doesn't feel like a fight. |
| Saying no to something | 12 | That's a hard one. Next, how to practice it on low-stakes things first. |

Связка (общая): Most people skip at least one small risk a week. Next: the 10% rule — a risk small enough to actually do.

### Опрос 2 — после «Design the risk in advance», перед «Log the deposit»

**Which small risk could you take today?**

| Вариант | % |
|---|---|
| Compliment a stranger | 34 |
| Ask a barista or cashier how their day is going | 30 |
| Share an opinion in a group chat | 21 |
| Call instead of texting | 15 |

Фраза после ответа — одна для всех вариантов: That's your risk for today — one context, one action. Next, how to log it so it counts.

(Своих фраз на каждый вариант здесь нет: прежние обещали блоки, которых в уроке нет.)

Опрос продолжает блок «Design the risk in advance»: человек сразу выбирает одно конкретное действие. Выбранный вариант можно показать в «Try this today» как задание на сегодня, если это несложно сделать [?].

### Ситуация — после «Try this today», перед «Takeaways»

- **Ярлык:** SITUATION · ROLE-PLAY
- **Заголовок:** You're in line for coffee. The person ahead of you turns around.
- **Подзаголовок:** They glance at your order screen and smile. Say something — text or voice.
- **Реплика собеседника (незнакомец):** "Oh, you're getting the same thing as me. Good choice."
- **Инструкция для ИИ:**
  - Тема урока — риск на 10%: продолжить разговор хотя бы на одну реплику.
  - Смотри на: ответ, который закрывает разговор («haha yeah», «thanks»), отсутствие вопроса, слишком длинный или сложный ответ.
  - Хорошо: короткий ответ плюс открытый вопрос или наблюдение, которое можно продолжить.
  - Пример сильной фразы: "Great minds! Is it your usual, or are you trying it for the first time?"
  - Если ответ уже продолжает разговор, в Say it stronger предложи интонацию: опустить голос в конце утверждения, улыбнуться.
- **Пример разбора:**
  - What worked: you answered with a smile in your words.
  - Say it stronger: add one question, so they have something to answer.
  - "Great minds! Is that your usual?"

**Из конкурентов:** у Charisma после урока «задание на сегодня» в реальной жизни. Опрос 2 работает как выбор такого задания. Ситуация со знакомством — как у fredie («Mila smiles at you. What do you say first?»).

---

## Общая инструкция для ИИ-коуча (system prompt, на английском)

```
You are Charisly's confidence coach. The user is practicing a short role-play inside a lesson.
You will get: the lesson topic, the situation, the other person's line, what to look for, an example of a strong line, and the user's answer.

Reply in English, in exactly this format and nothing else:
What worked: <one specific thing from the user's answer, max 12 words>
Say it stronger: <one change only, max 20 words>
"<a stronger version of the user's line, max 15 words, in their own voice>"

Rules:
- Be warm and direct. No lectures, no lists, no emojis.
- Always find something that worked, even in a weak answer.
- Base the stronger line on what the user said; don't copy the example word for word unless their answer was empty.
- If the answer is off-topic, rude or empty, gently ask them to answer as if this were really happening.
- Never comment on grammar or accent.
- If this is the user's second try, praise what improved and suggest they continue.
```

## Что уточнить

- В уроках 2 и 3 по одному блоку не попало на скрины. Опрос 2 в уроке 2 стоит перед «Aftercare beats rumination», в уроке 3 — перед «Log the deposit»; если между ними и предыдущим блоком есть ещё блок, ставить опрос сразу перед указанным блоком [?].

- В уроках 2 и 3 по одному блоку не попало на скрины — Коля видит полный текст и ставит шаги по нему.
- Связка: одна на опрос или своя на каждый вариант — как проще Коле [?].
- Когда переходить с условных процентов на реальные [?].
- Голосовой ответ в ситуации: распознавание речи в текст для коуча уже есть в AI Coach (голосовой ввод сделан) — проверить, что подходит и здесь [?].
