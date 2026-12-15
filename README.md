# 🎯 AI Screen Grid — Click-Through Coordinate Overlay for Windows

**AI Screen Grid** is a lightweight, zero-dependency Python overlay that draws a transparent, click-through coordinate grid (`Column.Row.Sector`, e.g., `5.2.3`) over any Windows application or browser. 

Designed specifically for **Vibe Coding** and **AI Visual Prompting** (Gemini, ChatGPT, Claude): take a screenshot with the grid active so your AI assistant can tell you the exact coordinate to click, or point the AI to a specific button without manual red boxes.

---

## ✨ Key Features / Основные возможности

* **🖱️ 100% Click-Through (`WS_EX_TRANSPARENT`):** Interact with any window underneath the grid without blocking mouse clicks.
* **🔢 Hierarchical Matrix (`Col.Row.Sector`):** Large readable cells subdivided into 6 sectors (`1–6`) for pinpoint accuracy without screen clutter.
* **⚡ Smart Auto-Hide Modes:**
  * **Move (`⚡ Движ`):** Grid appears when moving the mouse and auto-hides after 0.5s of idle time.
  * **Stop (`🎯 Стоп`):** Grid stays hidden while moving and pops up the moment you stop on a UI element.
  * **Always On (`👁 Сетка`):** Static grid overlay with auto-fading crosshair.
  * **Off (`🚫 Выкл`):** Instant pause from the floating mini-bar near the system tray.
* **🪶 Zero Dependencies:** Pure Python (`tkinter` + `ctypes`), single `.pyw` file (~8 KB), no console window.

---

## 🚀 Quick Start / Быстрый запуск

1. Install **Python 3.x** for Windows from [python.org](https://python.org) (check **"Add python.exe to PATH"**).
2. Download `grid_crosshair.pyw` from this repository.
3. Double-click `grid_crosshair.pyw` to launch (if a console window appears, right-click the file → *Open with* → select `pythonw.exe`).
4. Use the floating control bar in the bottom-right corner above the taskbar clock (drag with **Right Mouse Button** to move).

---

## 🤖 Ready-to-Use AI Prompt / Готовый промпт для нейросети

Copy and paste this instruction into your AI chat (Gemini / ChatGPT / Claude) when sharing screenshots:

> **Prompt:**  
> *"There is a coordinate grid overlay on my screenshot in the format `Column.Row.Sector` (blue numbers at the top = columns, green numbers on the left = rows, sectors inside each cell are numbered `1–3` on top and `4–6` on bottom). When telling me where to click or look, always specify the exact coordinate (e.g., `6.4.2`) first."*

---

## 🇷🇺 Описание на русском (Экранная сетка координат для работы с ИИ)

Лёгкий прозрачный оверлей поверх любых программ Windows (браузеры, Excel, нейросети, системные окна), который пропускает клики мыши насквозь и не требует установки сторонних библиотек.

**Зачем это нужно:**
* **Общение с ИИ по скриншотам:** больше не нужно вручную рисовать красные стрелки и рамки в скриншотере. Наведите курсор, нажмите `PrintScreen` / `Win + PrintScreen` — нейросеть сама назовёт точный квадрат (`столбец.строка.сектор`), куда нужно нажать.
* **Умные режимы отображения:** сетка не мозолит глаза при обычной работе — в режиме **«Движ»** она появляется только при движении мыши, а в режиме **«Стоп»** проявляется ровно в тот момент, когда вы остановили курсор на нужной кнопке.
* **Простая настройка под себя:** откройте файл `grid_crosshair.pyw` в любом текстовом редакторе — в самом верху в блоке `⚙️ НАСТРОЙКИ` можно за секунду изменить время задержки (`QUICK_HIDE_SEC`), размер клеток (`COLS`) и цвета.

---

## 🔍 Keywords / Ключевые слова
`screen grid overlay` `transparent crosshair windows` `ai visual prompting` `coordinate grid screenshot` `python tkinter overlay` `vibe coding tools` `экранная сетка координат` `прицел поверх всех окон windows` `сетка для скриншотов нейросети`
