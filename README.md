# 🎯 AI Screen Grid — Click-Through Coordinate Overlay for Windows

[🇬🇧 English](#-english-version) | [🇷🇺 Русский](#-русская-версия)

> **📸 Screenshot / Демонстрация:** *(Вставьте сюда ваш сравнительный скриншот через Ctrl+V)*

---

## 🇬🇧 English Version

**AI Screen Grid** is a lightweight, zero-dependency Python overlay that draws a transparent, click-through coordinate grid (`Column.Row.Sector`, e.g., `5.2.3`) over any Windows application, game, or browser.

Designed specifically for **Vibe Coding** and **AI Visual Prompting** (Gemini, ChatGPT, Claude): take a screenshot with the grid active so your AI assistant can tell you the exact coordinate to click, or point the AI to a specific button without drawing manual red boxes.

### ✨ Key Features
* **🖱️ 100% Click-Through (`WS_EX_TRANSPARENT`):** Interact with any window underneath the grid without blocking mouse clicks.
* **🔢 Hierarchical Matrix (`Col.Row.Sector`):** Large readable cells subdivided into 6 sectors (`1–6`) for pinpoint accuracy without visual clutter.
* **⚡ Smart Auto-Hide Modes:**
  * **Move (`⚡ Движ`):** Grid appears when moving the mouse and auto-hides after 0.5s of idle time.
  * **Stop (`🎯 Стоп`):** Grid stays hidden while moving and pops up the moment you stop on a UI element.
  * **Always On (`👁 Сетка`):** Static grid overlay with auto-fading crosshair.
  * **Off (`🚫 Выкл`):** Instant pause from the floating mini-bar near the system tray.
* **🪶 Zero Dependencies:** Pure Python (`tkinter` + `ctypes`), single `.pyw` file (~8 KB), no console window.

### 🚀 Quick Start
1. Install **Python 3.x** for Windows from [python.org](https://python.org) (check **"Add python.exe to PATH"**).
2. Download **`ai_screen_grid.pyw`** from this repository.
3. Double-click **`ai_screen_grid.pyw`** to launch (if a console window appears, right-click the file → *Open with* → select `pythonw.exe`).
4. Use the floating control bar above the taskbar clock (drag with **Right Mouse Button** to move).

### 🤖 Ready-to-Use AI Prompt
Copy and paste this instruction into your AI chat when sharing screenshots:
> *"There is a coordinate grid overlay on my screenshot in the format `Column.Row.Sector` (blue numbers at the top = columns, green numbers on the left = rows, sectors inside each cell are numbered `1–3` on top and `4–6` on bottom). When telling me where to click or look, always specify the exact coordinate (e.g., `6.4.2`) first."*

---

## 🇷🇺 Русская версия

**AI Screen Grid** — лёгкий прозрачный оверлей поверх любых программ Windows (браузеры, Excel, нейросети, системные окна), который пропускает клики мыши насквозь и не требует установки сторонних библиотек.

### ✨ Основные возможности
* **🖱️ 100% кликабельность насквозь (`WS_EX_TRANSPARENT`):** свободно нажимайте на любые кнопки и меню под сеткой.
* **🔢 Удобная матрица (`Столбец.Строка.Сектор`):** крупные клетки разбиты на 6 секторов (`1–6`) для точного наведения без перегрузки экрана.
* **⚡ Умные режимы работы:**
  * **`⚡ Движ`:** сетка появляется при движении мыши и сама исчезает через 0.5 сек после остановки.
  * **`🎯 Стоп`:** сетка скрыта при движении и проявляется ровно в момент остановки курсора на нужном элементе.
  * **`👁 Сетка`:** постоянное отображение сетки поверх экрана.
  * **`🚫 Выкл`:** быстрая пауза с панели над часами.
* **🪶 Без установки библиотек:** один файл **`ai_screen_grid.pyw`** (~8 КБ) на чистом Python без чёрного окна консоли.

### 🚀 Быстрый запуск
1. Установите **Python 3.x** с сайта [python.org](https://python.org) (поставьте галочку **"Add python.exe to PATH"**).
2. Скачайте файл **`ai_screen_grid.pyw`** из этого репозитория.
3. Запустите **`ai_screen_grid.pyw`** двойным кликом *(если открылось чёрное окно, нажмите по файлу ПКМ → «Открыть с помощью» → выберите `pythonw.exe`)*.
4. Управляйте режимами через мини-панель над часами (перетаскивается **правой кнопкой мыши**).

### 🤖 Готовый промпт для нейросети
Вставьте эту инструкцию в чат с ИИ (Gemini, ChatGPT, Claude) при отправке скриншота:
> *«На моём скриншоте наложена сетка координат в формате `Столбец.Строка.Сектор` (синие цифры сверху — столбцы, зелёные слева — строки, сектора внутри клетки нумеруются `1–3` в верхнем ряду и `4–6` в нижнем). Когда объясняешь, куда нажать или посмотреть, всегда сначала пиши точную координату (например, `6.4.2`).»*

---

## 🔄 Alternatives & Similar Tools / Аналоги и поиск по запросам

If you are looking for a lightweight alternative to **Microsoft PowerToys Screen Ruler**, **OmniParser**, **Set-of-Mark (SoM)**, **ZoomIt**, **PixelSnap**, or browser-only tools like **Vimium / Tridactyl**, this tool brings visual coordinate targeting to any desktop Windows app without heavy dependencies.

*Поисковые запросы / Keywords:* `screen grid overlay`, `transparent crosshair windows`, `ai visual prompting`, `coordinate grid screenshot`, `set-of-mark prompting`, `vibe coding tools`, `экранная сетка координат`, `прицел поверх всех окон windows`, `сетка для скриншотов нейросети`, `аналог powertoys screen ruler`, `разметка экрана для ии`.
