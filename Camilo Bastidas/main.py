import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import tkinter as tk
from tkinter import ttk, messagebox, font
from datetime import datetime
from loan_engine import LoanEngine

# Paleta banco formal
BG_ROOT    = "#f0f2f5"
BG_SIDEBAR = "#1a2744"
BG_CARD    = "#ffffff"
BG_HEADER  = "#0d1b3e"
BG_INPUT   = "#f7f8fa"
BG_ROW     = "#f9fafb"
BG_ROW_ALT = "#eef1f6"

NAVY       = "#0d1b3e"
BLUE       = "#1a56db"
BLUE_LIGHT = "#3b82f6"
BLUE_PALE  = "#dbeafe"
SILVER     = "#6b7280"
SILVER_LT  = "#9ca3af"
BORDER     = "#d1d5db"
BORDER_DK  = "#9ca3af"

GREEN      = "#059669"
GREEN_BG   = "#ecfdf5"
RED        = "#dc2626"
RED_BG     = "#fef2f2"
AMBER      = "#d97706"
AMBER_BG   = "#fffbeb"
WHITE      = "#ffffff"
TEXT       = "#111827"
TEXT_MED   = "#374151"
TEXT_LIGHT = "#6b7280"

FONT_TITLE  = ("Georgia", 13, "bold")
FONT_HEAD   = ("Arial", 10, "bold")
FONT_BODY   = ("Arial", 10)
FONT_SMALL  = ("Arial", 9)
FONT_MONO   = ("Courier", 10)
FONT_MONO_S = ("Courier", 9)
FONT_LOGO   = ("Georgia", 16, "bold")

CLIENT_OPTIONS = [
    "CLI-001 — Maria Gomez",
    "CLI-002 — Carlos Perez",
    "CLI-003 — Ana Rodriguez",
    "CLI-004 — Luis Martinez",
]
LOAN_TYPES = ["HIPOTECARIO", "PERSONAL", "VEHICULO", "EDUCATIVO"]


def card(parent, side="top", fill="both", expand=False, pady=(0, 10), padx=0):
    outer = tk.Frame(parent, bg=BG_ROOT)
    outer.pack(side=side, fill=fill, expand=expand, pady=pady, padx=padx)
    inner = tk.Frame(outer, bg=BG_CARD, highlightthickness=1,
                     highlightbackground=BORDER)
    inner.pack(fill="both", expand=True)
    return inner


def card_header(parent, title, subtitle="", right_text=""):
    bar = tk.Frame(parent, bg=BG_HEADER)
    bar.pack(fill="x")
    left = tk.Frame(bar, bg=BG_HEADER)
    left.pack(side="left", padx=14, pady=10)
    tk.Label(left, text=title, font=FONT_HEAD, bg=BG_HEADER, fg=WHITE).pack(anchor="w")
    if subtitle:
        tk.Label(left, text=subtitle, font=FONT_SMALL, bg=BG_HEADER,
                 fg="#93c5fd").pack(anchor="w")
    if right_text:
        badge_var = tk.StringVar(value=right_text)
        lbl = tk.Label(bar, textvariable=badge_var, font=FONT_SMALL,
                       bg=BLUE, fg=WHITE, padx=10, pady=3)
        lbl.pack(side="right", padx=14, pady=10)
        return lbl
    return None


def sep(parent, color=BORDER):
    tk.Frame(parent, bg=color, height=1).pack(fill="x")


def field_label(parent, text):
    tk.Label(parent, text=text, font=("Arial", 8, "bold"),
             bg=BG_CARD, fg=TEXT_LIGHT).pack(anchor="w", pady=(10, 2))


def styled_entry(parent):
    e = tk.Entry(parent, font=FONT_BODY, bg=BG_INPUT, fg=TEXT,
                 relief="flat", highlightthickness=1,
                 highlightbackground=BORDER, highlightcolor=BLUE,
                 insertbackground=BLUE)
    e.pack(fill="x", ipady=6)
    return e


def styled_combo(parent, values, width=None):
    style = ttk.Style()
    style.theme_use("clam")
    style.configure("Bank.TCombobox",
                    fieldbackground=BG_INPUT, background=BG_INPUT,
                    foreground=TEXT, selectbackground=BG_INPUT,
                    selectforeground=TEXT, bordercolor=BORDER,
                    arrowcolor=BLUE, lightcolor=BORDER, darkcolor=BORDER)
    kw = {"font": FONT_BODY, "state": "readonly",
          "values": values, "style": "Bank.TCombobox"}
    if width:
        kw["width"] = width
    c = ttk.Combobox(parent, **kw)
    c.current(0)
    c.pack(fill="x", ipady=4)
    return c


def action_btn(parent, text, cmd, primary=True):
    bg = BLUE if primary else BG_INPUT
    fg = WHITE if primary else TEXT_MED
    bd = BLUE if primary else BORDER
    b = tk.Button(parent, text=text, font=FONT_HEAD,
                  bg=bg, fg=fg, relief="flat", cursor="hand2",
                  activebackground=BLUE_LIGHT, activeforeground=WHITE,
                  highlightthickness=1, highlightbackground=bd,
                  pady=7, command=cmd)
    b.pack(fill="x", pady=(0, 6))
    return b


def danger_btn(parent, text, cmd):
    b = tk.Button(parent, text=text, font=FONT_HEAD,
                  bg=BG_INPUT, fg=RED, relief="flat", cursor="hand2",
                  activebackground=RED_BG, activeforeground=RED,
                  highlightthickness=1, highlightbackground=RED,
                  pady=7, command=cmd)
    b.pack(fill="x", pady=(0, 6))
    return b


class Sidebar(tk.Frame):

    def __init__(self, parent):
        super().__init__(parent, bg=BG_SIDEBAR, width=240)
        self.pack(side="left", fill="y")
        self.pack_propagate(False)
        self._build()

    def _build(self):
        logo_frame = tk.Frame(self, bg=BG_HEADER)
        logo_frame.pack(fill="x")
        tk.Label(logo_frame, text="LOAN", font=FONT_LOGO,
                 bg=BG_HEADER, fg=WHITE).pack(side="left", padx=(20, 0), pady=18)
        tk.Label(logo_frame, text="VAULT", font=FONT_LOGO,
                 bg=BG_HEADER, fg="#60a5fa").pack(side="left", pady=18)
        tk.Frame(self, bg="#2d3f6b", height=1).pack(fill="x")

        tk.Label(self, text="SISTEMA DE PRESTAMOS", font=("Arial", 8),
                 bg=BG_SIDEBAR, fg="#64748b").pack(anchor="w", padx=20, pady=(18, 6))

        sections = [
            ("Nueva Solicitud",     "FORMULARIO"),
            ("Cola de Solicitudes", "COLA FIFO"),
            ("Evaluador de Pasos",  "PILA LIFO"),
            ("Perfil de Clientes",  "CLIENTES"),
            ("Array de Rechazos",   "AUDITORIA"),
            ("Historial",           "REGISTRO"),
        ]
        for name, tag in sections:
            row = tk.Frame(self, bg=BG_SIDEBAR)
            row.pack(fill="x")
            tk.Frame(row, bg="#2d3f6b", width=3).pack(side="left", fill="y")
            inner = tk.Frame(row, bg=BG_SIDEBAR)
            inner.pack(side="left", fill="x", expand=True, padx=14, pady=6)
            tk.Label(inner, text=name, font=("Arial", 10),
                     bg=BG_SIDEBAR, fg="#cbd5e1").pack(anchor="w")
            tk.Label(inner, text=tag, font=("Arial", 7, "bold"),
                     bg=BG_SIDEBAR, fg="#475569").pack(anchor="w")

        tk.Frame(self, bg="#2d3f6b", height=1).pack(fill="x", pady=(12, 0))
        tk.Label(self, text="Universidad Cooperativa\nde Colombia",
                 font=("Arial", 8), bg=BG_SIDEBAR, fg="#475569",
                 justify="left").pack(anchor="w", padx=20, pady=12)

        self.lbl_clock = tk.Label(self, text="00:00:00",
                                  font=("Courier", 20, "bold"),
                                  bg=BG_SIDEBAR, fg=WHITE)
        self.lbl_clock.pack(side="bottom", pady=20)
        tk.Label(self, text="HORA DEL SISTEMA", font=("Arial", 7),
                 bg=BG_SIDEBAR, fg="#475569").pack(side="bottom")

    def tick(self):
        self.lbl_clock.configure(text=datetime.now().strftime("%H:%M:%S"))


class TopBar(tk.Frame):

    def __init__(self, parent):
        super().__init__(parent, bg=WHITE, height=52)
        self.pack(fill="x")
        self.pack_propagate(False)
        tk.Frame(self, bg=BORDER, height=1).pack(fill="x", side="bottom")
        inner = tk.Frame(self, bg=WHITE)
        inner.pack(fill="both", expand=True, padx=20)

        tk.Label(inner, text="Sistema de Gestion de Prestamos Bancarios",
                 font=("Georgia", 12, "bold"), bg=WHITE,
                 fg=NAVY).pack(side="left", pady=12)

        right = tk.Frame(inner, bg=WHITE)
        right.pack(side="right", pady=10)

        for label, var_name, color in [
            ("Solicitudes en cola:", "lbl_queue", BLUE),
            ("Rechazos:", "lbl_rejected", RED),
        ]:
            tk.Label(right, text=label, font=FONT_SMALL,
                     bg=WHITE, fg=TEXT_LIGHT).pack(side="left", padx=(0, 4))
            lbl = tk.Label(right, text="0", font=("Arial", 10, "bold"),
                           bg=WHITE, fg=color)
            lbl.pack(side="left", padx=(0, 18))
            setattr(self, var_name, lbl)

    def update_stats(self, queue_size, rejected_count):
        self.lbl_queue.configure(text=str(queue_size))
        self.lbl_rejected.configure(text=str(rejected_count))


class FormPanel(tk.Frame):

    def __init__(self, parent, on_submit, on_next, on_all, on_reset):
        super().__init__(parent, bg=BG_ROOT)
        self.pack(fill="x", pady=(0, 10))
        self.on_submit = on_submit
        self.on_next   = on_next
        self.on_all    = on_all
        self.on_reset  = on_reset
        self._build()

    def _build(self):
        c = card(self, pady=(0, 0))
        card_header(c, "Nueva Solicitud de Prestamo",
                    "Complete los campos y envie la solicitud")
        body = tk.Frame(c, bg=BG_CARD, padx=18, pady=14)
        body.pack(fill="both", expand=True)

        left_col = tk.Frame(body, bg=BG_CARD)
        left_col.pack(side="left", fill="both", expand=True, padx=(0, 10))
        right_col = tk.Frame(body, bg=BG_CARD)
        right_col.pack(side="left", fill="both", expand=True)

        field_label(left_col, "SOLICITANTE")
        self.combo_client = styled_combo(left_col, CLIENT_OPTIONS)

        field_label(left_col, "TIPO DE PRESTAMO")
        self.combo_type = styled_combo(left_col, LOAN_TYPES)

        field_label(right_col, "MONTO SOLICITADO (USD)")
        self.entry_amount = styled_entry(right_col)

        field_label(right_col, "INGRESO MENSUAL (USD)")
        self.entry_income = styled_entry(right_col)

        sep(body)
        btn_row = tk.Frame(body, bg=BG_CARD)
        btn_row.pack(fill="x", pady=(12, 0))

        for text, cmd, primary in [
            ("Enviar Solicitud",  self.on_submit, True),
            ("Evaluar Siguiente", self.on_next,   False),
            ("Evaluar Todo",      self.on_all,    False),
        ]:
            b = tk.Button(btn_row, text=text, font=FONT_HEAD,
                          bg=BLUE if primary else BG_INPUT,
                          fg=WHITE if primary else TEXT_MED,
                          relief="flat", cursor="hand2",
                          activebackground=BLUE_LIGHT, activeforeground=WHITE,
                          highlightthickness=1,
                          highlightbackground=BLUE if primary else BORDER,
                          pady=6, padx=12, command=cmd)
            b.pack(side="left", padx=(0, 8))

        tk.Button(btn_row, text="Reiniciar Sistema", font=FONT_HEAD,
                  bg=BG_INPUT, fg=RED, relief="flat", cursor="hand2",
                  activebackground=RED_BG, activeforeground=RED,
                  highlightthickness=1, highlightbackground=RED,
                  pady=6, padx=12, command=self.on_reset).pack(side="right")

    def get_input(self):
        raw_a = self.entry_amount.get().strip()
        raw_i = self.entry_income.get().strip()
        if not raw_a or not raw_i:
            messagebox.showerror("Campos incompletos", "Complete todos los campos")
            return None
        try:
            amount = float(raw_a)
            income = float(raw_i)
        except ValueError:
            messagebox.showerror("Error", "Ingrese valores numericos validos")
            return None
        if amount <= 0 or income <= 0:
            messagebox.showerror("Error", "Los valores deben ser mayores a 0")
            return None
        client_raw = self.combo_client.get()
        client_id  = client_raw.split(" ")[0]
        applicant  = " ".join(client_raw.split(" — ")[1:])
        return {"client_id": client_id, "applicant": applicant,
                "loan_type": self.combo_type.get(),
                "amount": amount, "income": income}

    def clear(self):
        self.entry_amount.delete(0, "end")
        self.entry_income.delete(0, "end")


class QueuePanel(tk.Frame):

    def __init__(self, parent):
        super().__init__(parent, bg=BG_ROOT)
        self.pack(side="left", fill="both", expand=True, padx=(0, 10))
        c = card(self, pady=(0, 0))
        self._badge = card_header(c, "Cola de Solicitudes",
                                  "Estructura FIFO — Primera en entrar, primera en salir",
                                  "0 pendientes")
        headers = tk.Frame(c, bg=BG_ROW_ALT)
        headers.pack(fill="x")
        for text, w in [("#", 3), ("ID", 9), ("Solicitante", 16),
                        ("Tipo", 13), ("Monto", 10)]:
            tk.Label(headers, text=text, font=("Arial", 8, "bold"),
                     bg=BG_ROW_ALT, fg=TEXT_LIGHT,
                     width=w, anchor="w").pack(side="left", padx=6, pady=5)
        sep(c)
        self.list_frame = tk.Frame(c, bg=BG_CARD)
        self.list_frame.pack(fill="both", expand=True)

    def refresh(self, queue):
        for w in self.list_frame.winfo_children():
            w.destroy()
        if self._badge:
            self._badge.configure(text=f"{queue['size']} pendientes")
        if queue["size"] == 0:
            tk.Label(self.list_frame, text="No hay solicitudes en cola",
                     font=FONT_SMALL, bg=BG_CARD,
                     fg=TEXT_LIGHT).pack(pady=20)
            return
        type_colors = {"HIPOTECARIO": "#1d4ed8", "PERSONAL": AMBER,
                       "VEHICULO": GREEN, "EDUCATIVO": "#7c3aed"}
        for i, item in enumerate(queue["items"]):
            bg = BG_ROW if i % 2 == 0 else BG_ROW_ALT
            row = tk.Frame(self.list_frame, bg=bg)
            row.pack(fill="x")
            sep(row, BORDER)
            color = type_colors.get(item["loan_type"], BLUE)
            for text, w, fg in [
                (f"#{i+1}",              3,  TEXT_LIGHT),
                (item["id"],             9,  NAVY),
                (item["applicant"][:15], 16, TEXT),
                (item["loan_type"],      13, color),
                (f"${item['amount']:,.0f}", 10, GREEN),
            ]:
                tk.Label(row, text=text, font=FONT_SMALL, bg=bg,
                         fg=fg, width=w, anchor="w").pack(side="left", padx=6, pady=5)


class ProcessorPanel(tk.Frame):

    STEPS = {
        "IDENTITY": ("01", "Verificacion de Identidad",
                     "Confirmar que el cliente existe en el sistema"),
        "CREDIT":   ("02", "Historial Crediticio",
                     "Revisar score y prestamos activos del cliente"),
        "CAPACITY": ("03", "Capacidad de Pago",
                     "Calcular ratio deuda vs ingreso mensual"),
        "APPROVAL": ("04", "Aprobacion y Contrato",
                     "Generar contrato y registrar el prestamo"),
    }

    def __init__(self, parent):
        super().__init__(parent, bg=BG_ROOT)
        self.pack(side="left", fill="both", expand=True)
        self._app = parent.winfo_toplevel()
        c = card(self, pady=(0, 0))
        self._badge = card_header(c, "Evaluador de Solicitud",
                                  "Estructura PILA (LIFO) — Con rollback automatico",
                                  "EN ESPERA")
        body = tk.Frame(c, bg=BG_CARD, padx=16, pady=14)
        body.pack(fill="both", expand=True)
        self._step_widgets = {}
        self._build_steps(body)
        sep(body)
        self.lbl_result = tk.Label(body, text="", font=FONT_HEAD,
                                   bg=BG_CARD, fg=TEXT, anchor="w")
        self.lbl_result.pack(fill="x", pady=(10, 0))
        self.rollback_frame = tk.Frame(body, bg=BG_CARD)
        self.rollback_frame.pack(fill="x")

    def _build_steps(self, body):
        grid = tk.Frame(body, bg=BG_CARD)
        grid.pack(fill="x", pady=(0, 10))
        for col, (key, (num, title, desc)) in enumerate(self.STEPS.items()):
            cell = tk.Frame(grid, bg=BG_INPUT, highlightthickness=1,
                            highlightbackground=BORDER)
            cell.grid(row=0, column=col, padx=4, sticky="nsew")
            grid.columnconfigure(col, weight=1)

            num_lbl = tk.Label(cell, text=num, font=("Georgia", 18, "bold"),
                               bg=BG_INPUT, fg=BORDER_DK)
            num_lbl.pack(anchor="w", padx=12, pady=(10, 0))

            title_lbl = tk.Label(cell, text=title, font=("Arial", 9, "bold"),
                                 bg=BG_INPUT, fg=TEXT_MED, anchor="w", wraplength=140)
            title_lbl.pack(anchor="w", padx=12, pady=(2, 0))

            desc_lbl = tk.Label(cell, text=desc, font=("Arial", 8),
                                bg=BG_INPUT, fg=TEXT_LIGHT, anchor="w", wraplength=140)
            desc_lbl.pack(anchor="w", padx=12, pady=(2, 0))

            status_lbl = tk.Label(cell, text="EN ESPERA", font=("Arial", 8, "bold"),
                                  bg=BG_INPUT, fg=TEXT_LIGHT)
            status_lbl.pack(anchor="e", padx=12, pady=(6, 10))

            self._step_widgets[key] = {
                "cell": cell, "num": num_lbl, "title": title_lbl,
                "desc": desc_lbl, "status": status_lbl
            }

    def animate(self, result):
        self.reset()
        if self._badge:
            self._badge.configure(text=f"SOL-{result.get('request_id','???')}")
        steps = result.get("steps", [])
        for i, step in enumerate(steps):
            self._app.after(i * 550, lambda s=step: self._apply_step(s))
        self._app.after(len(steps) * 550 + 350, lambda: self._show_result(result))

    def _apply_step(self, step):
        w = self._step_widgets.get(step["name"])
        if not w:
            return
        if step["result"] == "OK":
            w["cell"].configure(bg=GREEN_BG, highlightbackground=GREEN)
            w["num"].configure(bg=GREEN_BG, fg=GREEN)
            w["title"].configure(bg=GREEN_BG, fg=GREEN)
            w["desc"].configure(bg=GREEN_BG)
            w["status"].configure(text="APROBADO", bg=GREEN_BG, fg=GREEN)
        else:
            w["cell"].configure(bg=RED_BG, highlightbackground=RED)
            w["num"].configure(bg=RED_BG, fg=RED)
            w["title"].configure(bg=RED_BG, fg=RED)
            w["desc"].configure(text=step.get("error", "Error"), bg=RED_BG, fg=RED)
            w["status"].configure(text="FALLIDO", bg=RED_BG, fg=RED)

    def _show_result(self, result):
        for w in self.rollback_frame.winfo_children():
            w.destroy()
        if result["success"]:
            quota = result.get("monthly_quota", 0)
            rate  = result.get("rate", 0)
            self.lbl_result.configure(
                text=f"Prestamo APROBADO — Cuota mensual: ${quota:,.2f}  |  Tasa anual: {rate:.0%}",
                fg=GREEN, bg=GREEN_BG)
            self.lbl_result.configure(highlightthickness=1,
                                      highlightbackground=GREEN)
        else:
            self.lbl_result.configure(
                text=f"Solicitud RECHAZADA — {result.get('error', '')}",
                fg=RED, bg=RED_BG, highlightthickness=1, highlightbackground=RED)
            rollbacks = result.get("rollback_steps", [])
            if rollbacks:
                tk.Label(self.rollback_frame,
                         text="Rollback de Pila — Pasos anulados en orden inverso:",
                         font=("Arial", 8, "bold"), bg=BG_CARD,
                         fg=AMBER).pack(anchor="w", pady=(8, 4))
                for i, rs in enumerate(rollbacks):
                    self._app.after(i * 300, lambda r=rs: self._draw_rollback(r))

    def _draw_rollback(self, rs):
        row = tk.Frame(self.rollback_frame, bg=AMBER_BG,
                       highlightthickness=1, highlightbackground=AMBER)
        row.pack(fill="x", pady=2)
        tk.Label(row, text=f"  {rs['name']}  —  {rs['description']}",
                 font=FONT_SMALL, bg=AMBER_BG, fg=AMBER,
                 anchor="w").pack(fill="x", padx=8, pady=4)

    def reset(self):
        for key, (_, title, desc) in self.STEPS.items():
            w = self._step_widgets[key]
            w["cell"].configure(bg=BG_INPUT, highlightbackground=BORDER)
            w["num"].configure(bg=BG_INPUT, fg=BORDER_DK)
            w["title"].configure(text=title, bg=BG_INPUT, fg=TEXT_MED)
            w["desc"].configure(text=desc, bg=BG_INPUT, fg=TEXT_LIGHT)
            w["status"].configure(text="EN ESPERA", bg=BG_INPUT, fg=TEXT_LIGHT)
        self.lbl_result.configure(text="", bg=BG_CARD,
                                  highlightthickness=0)
        for w in self.rollback_frame.winfo_children():
            w.destroy()
        if self._badge:
            self._badge.configure(text="EN ESPERA")


class ClientsPanel(tk.Frame):

    def __init__(self, parent):
        super().__init__(parent, bg=BG_ROOT)
        self.pack(side="left", fill="both", expand=True, padx=(0, 10))
        c = card(self, pady=(0, 0))
        card_header(c, "Perfil de Clientes", "Score crediticio y prestamos activos")
        headers = tk.Frame(c, bg=BG_ROW_ALT)
        headers.pack(fill="x")
        for text, w in [("Cliente", 20), ("Score", 7), ("Activos", 7)]:
            tk.Label(headers, text=text, font=("Arial", 8, "bold"),
                     bg=BG_ROW_ALT, fg=TEXT_LIGHT,
                     width=w, anchor="w").pack(side="left", padx=8, pady=5)
        sep(c)
        self.body = tk.Frame(c, bg=BG_CARD)
        self.body.pack(fill="both", expand=True)

    def refresh(self, clients):
        for w in self.body.winfo_children():
            w.destroy()
        for i, (cid, c) in enumerate(clients.items()):
            score = c["credit_score"]
            s_color = GREEN if score >= 700 else AMBER if score >= 600 else RED
            s_bg    = GREEN_BG if score >= 700 else AMBER_BG if score >= 600 else RED_BG
            bg = BG_ROW if i % 2 == 0 else BG_ROW_ALT
            row = tk.Frame(self.body, bg=bg)
            row.pack(fill="x")
            sep(row, BORDER)
            tk.Label(row, text=c["name"], font=FONT_SMALL, bg=bg,
                     fg=TEXT, width=20, anchor="w").pack(side="left", padx=8, pady=6)
            score_lbl = tk.Label(row, text=str(score), font=("Arial", 9, "bold"),
                                 bg=s_bg, fg=s_color, width=6, relief="flat",
                                 highlightthickness=1, highlightbackground=s_color)
            score_lbl.pack(side="left", padx=4)
            tk.Label(row, text=str(c["active_loans"]), font=FONT_SMALL,
                     bg=bg, fg=TEXT_MED, width=6).pack(side="left", padx=8)


class RejectionPanel(tk.Frame):

    def __init__(self, parent):
        super().__init__(parent, bg=BG_ROOT)
        self.pack(side="left", fill="both", expand=True, padx=(0, 10))
        c = card(self, pady=(0, 0))
        self._badge = card_header(c, "Array de Rechazos",
                                  "Tamano fijo [10] — Buffer circular", "0/10")
        cells_row = tk.Frame(c, bg=BG_CARD, padx=12, pady=10)
        cells_row.pack(fill="x")
        self._cells = []
        for i in range(10):
            cell = tk.Label(cells_row, text=f"{i}\n---",
                            font=("Courier", 7), bg=BG_INPUT, fg=TEXT_LIGHT,
                            width=6, height=3, relief="flat",
                            highlightthickness=1, highlightbackground=BORDER)
            cell.grid(row=0, column=i, padx=2)
            self._cells.append(cell)
        sep(c)
        self.text = tk.Text(c, font=FONT_MONO_S, bg=BG_CARD, fg=RED,
                            relief="flat", state="disabled",
                            height=7, wrap="word",
                            padx=12, pady=8)
        self.text.pack(fill="both", expand=True)

    def refresh(self, rejections):
        if self._badge:
            self._badge.configure(text=f"{rejections['count']}/{rejections['capacity']}")
        raw = rejections["raw"]
        for i, cell in enumerate(self._cells):
            entry = raw[i]
            if entry:
                cell.configure(text=f"[{i}]\n{entry['request_id']}",
                               fg=RED, highlightbackground=RED, bg=RED_BG)
            else:
                cell.configure(text=f"[{i}]\n---",
                               fg=TEXT_LIGHT, highlightbackground=BORDER, bg=BG_INPUT)
        self.text.configure(state="normal")
        self.text.delete("1.0", "end")
        if rejections["count"] == 0:
            self.text.insert("end", "Sin rechazos registrados.")
        else:
            for item in rejections["items"]:
                self.text.insert("end",
                    f"[{item['index']}] {item['request_id']} — {item['applicant']}\n"
                    f"    Motivo: {item['reason']}\n"
                    f"    {item['loan_type']} | ${item['amount']:,.0f} | {item['timestamp']}\n\n")
        self.text.configure(state="disabled")


class HistoryPanel(tk.Frame):

    def __init__(self, parent):
        super().__init__(parent, bg=BG_ROOT)
        self.pack(side="left", fill="both", expand=True)
        c = card(self, pady=(0, 0))
        card_header(c, "Historial de Evaluaciones", "Ultimas solicitudes procesadas")
        self.text = tk.Text(c, font=FONT_SMALL, bg=BG_CARD, fg=TEXT,
                            relief="flat", state="disabled", wrap="word",
                            height=10, padx=12, pady=8)
        self.text.pack(fill="both", expand=True)
        self.text.tag_configure("ok",    foreground=GREEN, font=("Arial", 9, "bold"))
        self.text.tag_configure("fail",  foreground=RED,   font=("Arial", 9, "bold"))
        self.text.tag_configure("id",    foreground=BLUE,  font=("Courier", 9, "bold"))
        self.text.tag_configure("dim",   foreground=TEXT_LIGHT)

    def refresh(self, history):
        self.text.configure(state="normal")
        self.text.delete("1.0", "end")
        if not history:
            self.text.insert("end", "Sin evaluaciones registradas aun.")
            self.text.configure(state="disabled")
            return
        status_lbl = {"APPROVED": "APROBADO", "REJECTED": "RECHAZADO"}
        for h in reversed(history):
            req    = h["request"]
            status = req["status"]
            tag    = "ok" if status == "APPROVED" else "fail"
            self.text.insert("end", f"[{status_lbl.get(status, status)}]  ", tag)
            self.text.insert("end", f"#{req['id']}  ", "id")
            self.text.insert("end",
                f"{req['applicant']}  |  {req['loan_type']}  "
                f"|  ${req['amount']:,.0f}  |  {h['processed_at']}\n", "dim")
        self.text.configure(state="disabled")


class LoanVaultApp(tk.Tk):

    def __init__(self):
        super().__init__()
        self.engine = LoanEngine()
        self.title("LoanVault — Sistema de Gestion de Prestamos Bancarios")
        self.configure(bg=BG_ROOT)
        self.geometry("1300x860")
        self.minsize(1100, 740)
        self._build_ui()
        self._refresh_all()
        self._tick_clock()

    def _build_ui(self):
        self.sidebar = Sidebar(self)

        main = tk.Frame(self, bg=BG_ROOT)
        main.pack(side="left", fill="both", expand=True)

        self.topbar = TopBar(main)

        scroll_area = tk.Frame(main, bg=BG_ROOT)
        scroll_area.pack(fill="both", expand=True, padx=16, pady=12)

        self.form_panel = FormPanel(scroll_area,
                                    self._submit, self._process_next,
                                    self._process_all, self._reset)

        mid_row = tk.Frame(scroll_area, bg=BG_ROOT)
        mid_row.pack(fill="both", expand=True, pady=(0, 10))
        self.queue_panel     = QueuePanel(mid_row)
        self.processor_panel = ProcessorPanel(mid_row)

        bot_row = tk.Frame(scroll_area, bg=BG_ROOT)
        bot_row.pack(fill="both", expand=True)
        self.clients_panel   = ClientsPanel(bot_row)
        self.rejection_panel = RejectionPanel(bot_row)
        self.history_panel   = HistoryPanel(bot_row)

    def _submit(self):
        data = self.form_panel.get_input()
        if data is None:
            return
        self.engine.submit_request(data["applicant"], data["client_id"],
                                    data["loan_type"], data["amount"], data["income"])
        self.form_panel.clear()
        self._refresh_all()

    def _process_next(self):
        result = self.engine.process_next()
        if "error" in result:
            messagebox.showinfo("Informacion", result["error"])
            return
        self.processor_panel.animate(result)
        self._refresh_all()

    def _process_all(self):
        results = self.engine.process_all()
        if not results:
            messagebox.showinfo("Informacion", "La cola esta vacia")
            return
        self.processor_panel.animate(results[-1])
        self._refresh_all()

    def _reset(self):
        self.engine.reset()
        self.processor_panel.reset()
        self._refresh_all()

    def _refresh_all(self):
        state = self.engine.get_state()
        self.queue_panel.refresh(state["queue"])
        self.clients_panel.refresh(state["clients"])
        self.rejection_panel.refresh(state["rejections"])
        self.history_panel.refresh(state["history"])
        self.topbar.update_stats(state["queue"]["size"],
                                 state["rejections"]["count"])

    def _tick_clock(self):
        self.sidebar.tick()
        self.after(1000, self._tick_clock)


if __name__ == "__main__":
    app = LoanVaultApp()
    app.mainloop()
