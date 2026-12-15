r"""
====================================================================
Ver.30 | ЭКРАННАЯ СЕТКА КООРДИНАТ И ПРИЦЕЛ ДЛЯ РАБОТЫ С ИИ
====================================================================
ВАЖНО: Расширение файла должно быть .pyw (тогда не будет чёрного окна).

УПРАВЛЕНИЕ (4 вкладки над часами):
- [⚡ Движ]  — сетка появляется при движении мыши, исчезает при остановке.
- [🎯 Стоп]  — сетка прячется при движении мыши, появляется при остановке.
- [👁 Сетка] — постоянная сетка (прицел гаснет через 2 сек покоя).
- [🚫 Выкл]  — полностью скрыть сетку.
- [✕]        — закрыть программу (панель двигается правой кнопкой мыши).

Чтобы чёрное окно не выскакивало, нажмите на файл ПКМ -> "Открыть с помощью"
и выберите pythonw.exe (обычно лежит по пути:
C:\Users\<Имя>\AppData\Local\Python\pythoncore-3.15-64\pythonw.exe)
====================================================================
"""

# ⚙️ ==================== НАСТРОЙКИ СКРИПТА ==================== ⚙️
DEFAULT_MODE = "move"     # 🚀 СТАРТОВЫЙ РЕЖИМ: "move" (движ), "stop" (стоп), "on" (сетка), "off" (выкл)
COLS = 9                  # 📐 СТОЛБЦЫ: количество крупных клеток по горизонтали
QUICK_HIDE_SEC = 0.5      # ⏱️ ВРЕМЯ: задержка для режимов Движ/Стоп в сек (0.5, 1.0, 2.0)
AIM_HIDE_SEC = 2.0        # 🎯 ПРИЦЕЛ: через сколько сек гасить рамку в режиме "Сетка"

COLOR_H, COLOR_V = "#3D85C6", "#6AA84F"          # 🔵 Столбцы и 🟢 Строки
SUB_LINE_COLOR, CROSS_CELL_COLOR = "#888888", "#FF3333"
SUB_CELL_COLOR, BG_TRANS = "#FF9900", "#010101"
# ⚙️ =========================================================== ⚙️

import tkinter as tk
from tkinter import messagebox
import ctypes
from ctypes import wintypes
import time

# Скрываем чёрное окно консоли, если файл запущен через python.exe
cwnd = ctypes.windll.kernel32.GetConsoleWindow()
if cwnd:
    ctypes.windll.user32.ShowWindow(cwnd, 0)

try:
    ctypes.windll.shcore.SetProcessDpiAwareness(1)
except Exception:
    pass

u32 = ctypes.windll.user32

def run_app():
    root = tk.Tk()
    root.overrideredirect(True)
    root.attributes("-topmost", True, "-transparentcolor", BG_TRANS)
    root.configure(bg=BG_TRANS)

    sw, sh = root.winfo_screenwidth(), root.winfo_screenheight()
    root.geometry(f"{sw}x{sh}+0+0")
    cv = tk.Canvas(root, width=sw, height=sh, bg=BG_TRANS, highlightthickness=0)
    cv.pack()

    cw = sw / COLS
    rows = max(1, round(sh / cw))
    ch = sh / rows

    for r in range(rows):
        cv.create_line(0, r * ch, sw, r * ch, fill=COLOR_V)
        cv.create_text(6, r * ch + (22 if r == 0 else 4), text=str(r + 1), anchor="nw", fill=COLOR_V, font=("Consolas", 11, "bold"))
    for c in range(COLS):
        cv.create_line(c * cw, 0, c * cw, sh, fill=COLOR_H)
        cv.create_text(c * cw + 6, 4, text=str(c + 1), anchor="nw", fill=COLOR_H, font=("Consolas", 11, "bold"))

    g_l = cv.create_line(0, 0, 0, sh, fill=COLOR_H, width=2, tags="aim")
    g_r = cv.create_line(0, 0, 0, sh, fill=COLOR_H, width=2, tags="aim")
    g_t = cv.create_line(0, 0, sw, 0, fill=COLOR_V, width=2, tags="aim")
    g_b = cv.create_line(0, 0, sw, 0, fill=COLOR_V, width=2, tags="aim")
    c_rect = cv.create_rectangle(0, 0, 0, 0, outline=CROSS_CELL_COLOR, width=2, tags="aim")

    sv1 = cv.create_line(0, 0, 0, 0, fill=SUB_LINE_COLOR, dash=(3, 3), tags="aim")
    sv2 = cv.create_line(0, 0, 0, 0, fill=SUB_LINE_COLOR, dash=(3, 3), tags="aim")
    sh1 = cv.create_line(0, 0, 0, 0, fill=SUB_LINE_COLOR, dash=(3, 3), tags="aim")
    s_nums = [cv.create_text(-50, -50, text=str(i + 1), fill=SUB_LINE_COLOR, font=("Consolas", 9, "bold"), tags="aim") for i in range(6)]
    s_rect = cv.create_rectangle(0, 0, 0, 0, outline=SUB_CELL_COLOR, width=2, tags="aim")
    ah = cv.create_line(0, 0, 0, 0, fill=SUB_CELL_COLOR, width=1, tags="aim")
    av = cv.create_line(0, 0, 0, 0, fill=SUB_CELL_COLOR, width=1, tags="aim")

    root.update_idletasks()
    hwnd = u32.GetParent(root.winfo_id())
    u32.SetWindowLongW(hwnd, -20, u32.GetWindowLongW(hwnd, -20) | 0x80000 | 0x20)

    hud = tk.Toplevel(root)
    hud.overrideredirect(True)
    hud.attributes("-topmost", True)
    hud.configure(bg="#111111")
    hud.geometry("+-300+-300")
    lbl = tk.Label(hud, text="1.1.1", bg="#111111", fg="#FFFFFF", font=("Consolas", 10, "bold"), padx=6, pady=2)
    lbl.pack()
    hud.update_idletasks()
    hhwnd = u32.GetParent(hud.winfo_id())
    u32.SetWindowLongW(hhwnd, -20, u32.GetWindowLongW(hhwnd, -20) | 0x80000 | 0x20)

    ctrl = tk.Toplevel(root)
    ctrl.overrideredirect(True)
    ctrl.attributes("-topmost", True)
    ctrl.configure(bg="#1E1E1E")

    st = {"mode": DEFAULT_MODE, "shown": True, "aim_off": False}

    def show_all():
        if not st["shown"]:
            root.deiconify(); root.attributes("-alpha", 1.0)
            hud.deiconify(); hud.attributes("-alpha", 1.0)
            ctrl.lift()
            st["shown"] = True

    def hide_all():
        if st["shown"]:
            root.attributes("-alpha", 0.0); root.withdraw()
            hud.attributes("-alpha", 0.0); hud.withdraw()
            ctrl.lift()
            st["shown"] = False

    def set_mode(m):
        st["mode"] = m
        b_move.config(bg="#D97706" if m == "move" else "#333333", fg="#FFF" if m == "move" else "#BBB")
        b_stop.config(bg="#7E22CE" if m == "stop" else "#333333", fg="#FFF" if m == "stop" else "#BBB")
        b_on.config(bg="#2E5B88" if m == "on" else "#333333", fg="#FFF" if m == "on" else "#BBB")
        b_off.config(bg="#555555" if m == "off" else "#333333", fg="#FFF" if m == "off" else "#BBB")

        if m in ("on", "stop"):
            show_all()
            cv.itemconfigure("aim", state="normal")
            st["aim_off"] = False
        else:
            hide_all()

    b_move = tk.Button(ctrl, text="⚡ Движ", command=lambda: set_mode("move"), font=("Segoe UI", 9, "bold"), relief="flat", padx=6, pady=2, cursor="hand2")
    b_stop = tk.Button(ctrl, text="🎯 Стоп", command=lambda: set_mode("stop"), font=("Segoe UI", 9, "bold"), relief="flat", padx=6, pady=2, cursor="hand2")
    b_on = tk.Button(ctrl, text="👁 Сетка", command=lambda: set_mode("on"), font=("Segoe UI", 9, "bold"), relief="flat", padx=6, pady=2, cursor="hand2")
    b_off = tk.Button(ctrl, text="🚫 Выкл", command=lambda: set_mode("off"), font=("Segoe UI", 9, "bold"), relief="flat", padx=6, pady=2, cursor="hand2")
    b_cls = tk.Button(ctrl, text="✕", command=root.destroy, bg="#A61C1C", fg="white", font=("Segoe UI", 9, "bold"), relief="flat", padx=7, pady=2, cursor="hand2")

    for b in (b_move, b_stop, b_on, b_off):
        b.pack(side="left", padx=1, pady=2)
    b_cls.pack(side="left", padx=(1, 2), pady=2)

    set_mode(DEFAULT_MODE)
    ctrl.update_idletasks()
    ctrl.geometry(f"+{sw - ctrl.winfo_reqwidth() - 12}+{sh - ctrl.winfo_reqheight() - 48}")
    ctrl.bind("<Button-3>", lambda e: setattr(ctrl, "_d", (e.x, e.y)))
    ctrl.bind("<B3-Motion>", lambda e: ctrl.geometry(f"+{ctrl.winfo_x() + e.x - ctrl._d[0]}+{ctrl.winfo_y() + e.y - ctrl._d[1]}"))

    pt = wintypes.POINT()
    u32.GetCursorPos(ctypes.byref(pt))
    last_p, last_t = (pt.x, pt.y), time.time()

    def draw_aim(mx, my):
        c = max(0, min(COLS - 1, int(mx // cw)))
        r = max(0, min(rows - 1, int(my // ch)))
        x1, y1, x2, y2 = c * cw, r * ch, (c + 1) * cw, (r + 1) * ch
        sub_w, sub_h = cw / 3, ch / 2
        sc = max(0, min(2, int((mx - x1) // sub_w)))
        sr = max(0, min(1, int((my - y1) // sub_h)))
        sec = sr * 3 + sc + 1

        cv.coords(g_l, x1, 0, x1, sh); cv.coords(g_r, x2, 0, x2, sh)
        cv.coords(g_t, 0, y1, sw, y1); cv.coords(g_b, 0, y2, sw, y2)
        cv.coords(c_rect, x1, y1, x2, y2)
        cv.coords(sv1, x1 + sub_w, y1, x1 + sub_w, y2)
        cv.coords(sv2, x1 + 2 * sub_w, y1, x1 + 2 * sub_w, y2)
        cv.coords(sh1, x1, y1 + sub_h, x2, y1 + sub_h)
        for i in range(6):
            cv.coords(s_nums[i], x1 + (i % 3) * sub_w + sub_w / 2, y1 + (i // 3) * sub_h + sub_h / 2)
            cv.itemconfig(s_nums[i], fill=SUB_CELL_COLOR if (i + 1) == sec else SUB_LINE_COLOR)
        cv.coords(s_rect, x1 + sc * sub_w, y1 + sr * sub_h, x1 + (sc + 1) * sub_w, y1 + (sr + 1) * sub_h)
        cv.coords(ah, mx - 12, my, mx + 12, my); cv.coords(av, mx, my - 12, mx, my + 12)
        lbl.config(text=f"{c + 1}.{r + 1}.{sec}")
        hud.geometry(f"+{mx + 16 if mx < sw - 85 else mx - 75}+{my + 16 if my < sh - 45 else my - 35}")

    def update():
        nonlocal last_p, last_t
        u32.GetCursorPos(ctypes.byref(pt))
        mx, my, now = pt.x, pt.y, time.time()
        m = st["mode"]

        if m == "off":
            root.after(40, update)
            return

        moved = (mx, my) != last_p
        if moved:
            last_p, last_t = (mx, my), now

        idle = now - last_t

        if m == "move":
            if moved:
                show_all()
            elif st["shown"] and idle >= QUICK_HIDE_SEC:
                hide_all()
        elif m == "stop":
            if moved:
                hide_all()
            elif not st["shown"] and idle >= QUICK_HIDE_SEC:
                show_all()
                cv.itemconfigure("aim", state="normal")
                st["aim_off"] = False
                draw_aim(mx, my)
        elif m == "on":
            if moved and st["aim_off"]:
                cv.itemconfigure("aim", state="normal")
                hud.deiconify()
                st["aim_off"] = False
            elif not moved and not st["aim_off"] and idle >= AIM_HIDE_SEC:
                cv.itemconfigure("aim", state="hidden")
                hud.withdraw()
                st["aim_off"] = True

        if st["shown"] and not st["aim_off"]:
            draw_aim(mx, my)

        root.after(20, update)

    root.after(20, update)
    root.mainloop()

if __name__ == "__main__":
    try:
        run_app()
    except Exception as e:
        r = tk.Tk(); r.withdraw()
        messagebox.showerror("Ошибка Ver.30", str(e))
