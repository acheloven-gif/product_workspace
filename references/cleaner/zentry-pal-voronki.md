# Воронки клинера из Figma Кати — описание по экранам

Источник: дубликаты файлов Кати в Figma — «Воронки для Zentry Pal (Copy)» и «Воронки (Copy)». Снято 01.12.2026.
Это онбординг внутри iOS-приложения (не веб-воронка). Тексты экранов — как в макетах, на английском.

## Файл 1. «Воронки для Zentry Pal»

### 1. Белая воронка (базовая)
1. **Приветствие.** «Welcome to Zentry Pal — Smart Cleaner & Security Assistant». Шкала памяти: занято 126,2 из 128 ГБ. Кнопка «Start Diagnostic».
2. **Системный запрос доступа к медиатеке** (Allow Access / Don't Allow).
3. **Есть доступ:** «Diagnostic in Progress…» с процентом → «You can free up space! You can clean up to 10 GB and increase your free space by 12%» → «Clean Now».
   **Нет доступа:** «10 GB — that's what users usually free up!» → «Get Premium & Clean 10 GB».
4. **Пейволл.** «Unlock All Premium Features»: Smart Cleaner, Secret Folder, AI Security Assistant, Security Scanner, Email Breach Check, Password Security Check, Proactive Cleaner, Swipe. Тарифы: неделя $8.99 с триалом 7 дней; год $49.99 («Save 88% compared to weekly»).

### 2. Белая воронка, доработки
Перед сканированием добавлены экраны-презентации функций:
1. **Smart Cleaner:** похожие фото, скриншоты, дубли событий календаря; «126,2 GB of 128 GB used — Free up to 80% of your storage». Есть вариант с меньшими цифрами (67,3 ГБ).
2. **AI-security assistant:** пример диалога («How can I secure my WhatsApp chats?»).
3. **Extra Tools:** проверка почты на утечки («Email Compromised»), Secret Folder, генератор паролей.
4. **Security Scanner:** «Instantly scan your phone for security risks and weak spots».
5. **«Scan your device — free your space»** → «Start Scan» → запрос доступа к медиатеке.
6. **Есть доступ:** «Scanning your device…» → «You can free up space! до 10 ГБ» → Continue. **Нет доступа:** «10 GB — that's what users usually free up» → «Get Premium & Clean 10 GB».
7. **Пейволл «Clean your Storage»:** счётчики 987+ / 782+, «98 from 100% Used», список функций; «Free for 3 days, then $8.99/week» (Due today $0.00); вариант с годом $49.99 («save 89%»).
8. **Анимация пейволла** (20 кадров): «Unlock All Premium Features», счётчики и заполненность памяти уменьшаются от 98% до 36%, триал 7 дней, затем $8.99/неделя.

В разделе «дизайн» — варианты приветствия (шкала памяти, разбивка Files / Photo / iCloud) и экранов Smart Cleaner / Extra Tools.

### 3. Серая воронка 4.1
По пояснениям в макете:
- **Клоака.** Модератору App Store показывается чистый клинер без пейволлов; обычному пользователю (по данным из «нашей системы») — серая воронка.
- **Шаг 1 «Protection Center».** «Found on your phone: N viruses, M vulnerabilities, threats, corrupted files», «Your phone system is in danger! Alert from the Defense Center!», «If you don't remove viruses: battery will overheat, contacts / photos may be lost, SIM-card may be damaged», «If you ignore…, Apple will not be held responsible». Кнопка «Protect now». Числа генерируются случайно: вирусы 2–3, уязвимости 2–12, повреждённые файлы 2–5.
- **Шаг 2.** Имитация сканирования с логом («Malware detected: Trojan.Spy.Cookie.Gen», «Found: Adware…»).
- **Шаг 3.** Алерт «Critical Security Alert: 3 Trojans, 2 Viruses, 1 Rootkit» → «Activate Premium Protection» (открывает оплату). Экран в ротации, 4 варианта: «нужен Premium»; «удалено 3 угрозы из 31, остальное — в Premium»; «Device Protected!»; «20 антивирусов (Norton и др.) нашли угрозы».
- **4.1 Оплата не прошла.** Главный экран «Protection off! You're not Protected», статусы Inactive / Unprotect, любой тумблер открывает пейволл. При повторном входе без оплаты — снова экран «Protection Center» с вирусами.
- **4.2 Оплата прошла.** «Protection on! You are Protected». Deep Scan ничего не находит. Статистика «Trojans eliminated 2, Viruses removed 3, Rootkits neutralized 2, Suspicious processes stopped 8, System files restored 5» — числа из шагов 1 и 3, каждые 4 дня «авто-защита» добавляет +1.
- **Чек-лист защиты** на главном экране: пункты ведут в системные настройки iPhone (конфиденциальность, хранилище, пароли); после возврата пункт отмечен, круг заполняется.
- **Ранняя схема («Схема 3»):** лог «Detected 20 Issues» (процессы com.apple.*: «TROJAN FOUND», «RANSOMWARE DETECTED») → экран «AppleCare Protection Plan — You are not Protected, Your IP…, YOUR PHONE HAS BEEN COMPROMISED» → уведомление «от Apple» → «Malware Detected: 39 viruses» → «Remove viruses» → «Confirm removal: enter password or Touch ID» → оплата. Пейволл в схеме — VPN: «Exclusive one-time offer, 3-days free trial, then $9.99/week».

### 4. Серая воронка, новая версия
Экраны оформлены как системный экран «Хранилище iPhone» (Настройки → Основные).
- **Вариант A:** «Calculating Storage» → «Warning! Only 1,8 GB of free storage left» / «Critical Storage Alert» / «Risk of Data Loss» (126,2 из 128 ГБ) → «Storage optimization» → «Storage optimized», 75,6 ГБ → «Open app».
- **Вариант B (черновик):** «Результаты сканирования: под угрозой удаления фото, видео, контакты, заметки, почта» → «Результаты очистки: все данные сохранены».
- **Вариант C:** «Scanning for issues…» → «File Upload or Sync Error» → «Scan Device» → «System Diagnostic Log: App Photos — error…» → «Media Check Center: Photos at risk 124, Videos corrupted 42, Contacts unstable 67, Email sync errors 18» → лог «All files are healthy» → «Done! Media Optimized, Contacts Secured» → «Open app».
- Ниже — экраны «Protection Center» и лог сканирования из версии 4.1.

## Файл 2. «Воронки»
Четыре сценария, у каждого два варианта дизайна:
1. **Scanning System:** «iPhone Privacy & Security — Optimizing System Protection» → Checking Settings → Verifying Apps → Scanning System Files → «11 Suspicious Configurations Found» → «High Risk Threats Found: Unverified apps detected. Remote access possible. Your personal data, including banking info, is at risk» → «Activate Full Security» → «Removing malicious files 26%» → «Your device is now secure».
2. **Scanning Networks:** «Scanning 12 nearby networks» → «Unprotected Wi-Fi Detected: 1 unsecured, 2 suspiciously configured» → «Shield My Network» → «Removing unsafe networks» → «Your network is now secure».
3. **Apple ID security scan:** «Security Alert: Your Apple ID was accessed from Shenzhen, China» → «Alert Detail: iPhone X, 3:04 AM… A malicious program has been found on this device» → «Secure My Account» → пейволл «Security Monitoring Pro»: месяц $7.99, год $49.99 → «Your Apple ID is now protected».
4. **Главный экран:** «You are Protected, Last scan», Spam & Scam Protection, Real-time Protection; меню: Anti-Spam Shield, Scanning System, Scanning Networks, Apple ID security scan.
