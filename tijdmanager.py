import calendar
import json
import tkinter as tk
import tkinter.font as tkfont
from datetime import date, datetime, timedelta
from pathlib import Path
from tkinter import messagebox, ttk
from uuid import uuid4


APP_DIR = Path(__file__).resolve().parent
DATA_FILE = APP_DIR / "tijdmanager_data.json"
LOGO_FILE = APP_DIR / "assets" / "logo.png"

COLORS = {
    "cyan": "#09B5D8",
    "lime": "#DDE300",
    "ink": "#263238",
    "muted": "#66757F",
    "paper": "#F6FBFC",
    "card": "#FFFFFF",
    "line": "#D7E8EC",
    "soft_cyan": "#DDF6FB",
    "soft_lime": "#F6F9C8",
    "study": "#09B5D8",
    "free": "#DDE300",
    "care": "#FFCF70",
    "routine": "#B8E986",
    "danger": "#D9534F",
}

LANGUAGE_NAMES = {
    "en": "English",
    "nl": "Nederlands",
    "et": "Eesti",
    "fr": "Français",
}

KINDS = ["routine", "study", "free", "care"]
FOCUS_MODES = ["soft", "deep", "review"]

TEXT = {
    "en": {
        "subtitle": "Clear study time, free time, and daily rhythm",
        "language": "Language",
        "ready": "Ready.",
        "saved": "Saved.",
        "deleted": "Deleted.",
        "add": "Add",
        "delete": "Delete selected",
        "clear": "Clear",
        "complete": "Complete",
        "add_one": "+1 step",
        "prev": "Previous",
        "next": "Next",
        "nav_today": "Today",
        "nav_routine": "Routine",
        "nav_study": "Study",
        "nav_targets": "Targets",
        "nav_calendar": "Calendar",
        "nav_graph": "Graph",
        "page_today": "Today",
        "page_routine": "Daily routine",
        "page_study": "Studying time",
        "page_targets": "Daily targets",
        "page_calendar": "Calendar",
        "page_graph": "Visual graph",
        "today_focus": "Today focus",
        "today_plan": "Today plan",
        "study_today": "Study today",
        "routine_count": "Routine items",
        "open_targets": "Open targets",
        "suggestion": "Gentle suggestion",
        "suggestion_text": "Try one 25-minute soft-start study block, then protect 10 minutes of free time.",
        "done_day": "Good boundary: your study target looks complete. Keep free time free.",
        "routine_form": "Add routine item",
        "routine_list": "Routine list",
        "time": "Time",
        "activity": "Activity",
        "type": "Type",
        "kind_routine": "Routine",
        "kind_study": "Study",
        "kind_free": "Free time",
        "kind_care": "Self-care",
        "study_form": "Log study session",
        "study_list": "Study log",
        "subject": "Subject",
        "minutes": "Minutes",
        "focus_mode": "Focus mode",
        "mode_soft": "Soft start",
        "mode_deep": "Deep focus",
        "mode_review": "Review",
        "date": "Date",
        "target_form": "Add daily target",
        "target_list": "Target list",
        "target": "Target",
        "goal_steps": "Goal steps",
        "done_steps": "Done",
        "progress": "Progress",
        "calendar_detail": "Selected day",
        "graph_study": "Study minutes in the last 7 days",
        "graph_targets": "Target completion today",
        "missing_text": "Please fill in the required text field.",
        "bad_time": "Use time format HH:MM, for example 09:30.",
        "bad_date": "Use date format YYYY-MM-DD.",
        "bad_number": "Use a positive whole number.",
        "no_selection": "Select an item first.",
        "no_items": "Nothing planned yet.",
        "calendar_note": "Study: {minutes} min | Targets: {targets}",
    },
    "nl": {
        "subtitle": "Duidelijke studietijd, vrije tijd en dagritme",
        "language": "Taal",
        "ready": "Klaar.",
        "saved": "Opgeslagen.",
        "deleted": "Verwijderd.",
        "add": "Toevoegen",
        "delete": "Selectie verwijderen",
        "clear": "Wissen",
        "complete": "Voltooien",
        "add_one": "+1 stap",
        "prev": "Vorige",
        "next": "Volgende",
        "nav_today": "Vandaag",
        "nav_routine": "Routine",
        "nav_study": "Studie",
        "nav_targets": "Doelen",
        "nav_calendar": "Kalender",
        "nav_graph": "Grafiek",
        "page_today": "Vandaag",
        "page_routine": "Dagelijkse routine",
        "page_study": "Studietijd",
        "page_targets": "Dagelijkse doelen",
        "page_calendar": "Kalender",
        "page_graph": "Visuele grafiek",
        "today_focus": "Focus vandaag",
        "today_plan": "Plan vandaag",
        "study_today": "Studie vandaag",
        "routine_count": "Routine-items",
        "open_targets": "Open doelen",
        "suggestion": "Rustige suggestie",
        "suggestion_text": "Probeer 25 minuten rustig starten met studie en bescherm daarna 10 minuten vrije tijd.",
        "done_day": "Goede grens: je studiedoel lijkt klaar. Houd vrije tijd vrij.",
        "routine_form": "Routine-item toevoegen",
        "routine_list": "Routinelijst",
        "time": "Tijd",
        "activity": "Activiteit",
        "type": "Type",
        "kind_routine": "Routine",
        "kind_study": "Studie",
        "kind_free": "Vrije tijd",
        "kind_care": "Zelfzorg",
        "study_form": "Studiesessie loggen",
        "study_list": "Studielog",
        "subject": "Vak",
        "minutes": "Minuten",
        "focus_mode": "Focusmodus",
        "mode_soft": "Rustige start",
        "mode_deep": "Diepe focus",
        "mode_review": "Herhalen",
        "date": "Datum",
        "target_form": "Dagdoel toevoegen",
        "target_list": "Doelenlijst",
        "target": "Doel",
        "goal_steps": "Doelstappen",
        "done_steps": "Gedaan",
        "progress": "Voortgang",
        "calendar_detail": "Geselecteerde dag",
        "graph_study": "Studieminuten in de laatste 7 dagen",
        "graph_targets": "Doelvoortgang vandaag",
        "missing_text": "Vul het verplichte tekstveld in.",
        "bad_time": "Gebruik tijdformaat UU:MM, bijvoorbeeld 09:30.",
        "bad_date": "Gebruik datumformaat JJJJ-MM-DD.",
        "bad_number": "Gebruik een positief heel getal.",
        "no_selection": "Selecteer eerst een item.",
        "no_items": "Nog niets gepland.",
        "calendar_note": "Studie: {minutes} min | Doelen: {targets}",
    },
    "et": {
        "subtitle": "Selge õppeaeg, vaba aeg ja päevane rütm",
        "language": "Keel",
        "ready": "Valmis.",
        "saved": "Salvestatud.",
        "deleted": "Kustutatud.",
        "add": "Lisa",
        "delete": "Kustuta valitu",
        "clear": "Tühjenda",
        "complete": "Lõpeta",
        "add_one": "+1 samm",
        "prev": "Eelmine",
        "next": "Järgmine",
        "nav_today": "Täna",
        "nav_routine": "Rutiin",
        "nav_study": "Õpe",
        "nav_targets": "Eesmärgid",
        "nav_calendar": "Kalender",
        "nav_graph": "Graafik",
        "page_today": "Täna",
        "page_routine": "Päevane rutiin",
        "page_study": "Õppimise aeg",
        "page_targets": "Päeva eesmärgid",
        "page_calendar": "Kalender",
        "page_graph": "Visuaalne graafik",
        "today_focus": "Tänane fookus",
        "today_plan": "Tänane plaan",
        "study_today": "Õpe täna",
        "routine_count": "Rutiini osad",
        "open_targets": "Avatud eesmärgid",
        "suggestion": "Rahulik soovitus",
        "suggestion_text": "Proovi 25 minutit pehmet alustust õppimiseks ja siis hoia 10 minutit vaba aega.",
        "done_day": "Hea piir: õppimise eesmärk paistab tehtud. Lase vabal ajal olla vaba.",
        "routine_form": "Lisa rutiini osa",
        "routine_list": "Rutiini nimekiri",
        "time": "Aeg",
        "activity": "Tegevus",
        "type": "Tüüp",
        "kind_routine": "Rutiin",
        "kind_study": "Õpe",
        "kind_free": "Vaba aeg",
        "kind_care": "Enesehoid",
        "study_form": "Lisa õppimise sessioon",
        "study_list": "Õppe logi",
        "subject": "Aine",
        "minutes": "Minutid",
        "focus_mode": "Fookuse viis",
        "mode_soft": "Pehme algus",
        "mode_deep": "Sügav fookus",
        "mode_review": "Kordamine",
        "date": "Kuupäev",
        "target_form": "Lisa päeva eesmärk",
        "target_list": "Eesmärkide nimekiri",
        "target": "Eesmärk",
        "goal_steps": "Sammude arv",
        "done_steps": "Tehtud",
        "progress": "Edenemine",
        "calendar_detail": "Valitud päev",
        "graph_study": "Õppeminutid viimase 7 päeva jooksul",
        "graph_targets": "Tänane eesmärkide edenemine",
        "missing_text": "Täida vajalik tekstiväli.",
        "bad_time": "Kasuta aja vormingut TT:MM, näiteks 09:30.",
        "bad_date": "Kasuta kuupäeva vormingut AAAA-KK-PP.",
        "bad_number": "Kasuta positiivset täisarvu.",
        "no_selection": "Vali kõigepealt üks kirje.",
        "no_items": "Midagi pole veel plaanis.",
        "calendar_note": "Õpe: {minutes} min | Eesmärgid: {targets}",
    },
    "fr": {
        "subtitle": "Temps d'étude, temps libre et rythme quotidien clairs",
        "language": "Langue",
        "ready": "Prêt.",
        "saved": "Enregistré.",
        "deleted": "Supprimé.",
        "add": "Ajouter",
        "delete": "Supprimer la sélection",
        "clear": "Effacer",
        "complete": "Terminer",
        "add_one": "+1 étape",
        "prev": "Précédent",
        "next": "Suivant",
        "nav_today": "Aujourd'hui",
        "nav_routine": "Routine",
        "nav_study": "Étude",
        "nav_targets": "Objectifs",
        "nav_calendar": "Calendrier",
        "nav_graph": "Graphique",
        "page_today": "Aujourd'hui",
        "page_routine": "Routine quotidienne",
        "page_study": "Temps d'étude",
        "page_targets": "Objectifs quotidiens",
        "page_calendar": "Calendrier",
        "page_graph": "Graphique visuel",
        "today_focus": "Focus du jour",
        "today_plan": "Plan du jour",
        "study_today": "Étude aujourd'hui",
        "routine_count": "Éléments de routine",
        "open_targets": "Objectifs ouverts",
        "suggestion": "Suggestion douce",
        "suggestion_text": "Essayez 25 minutes d'étude en démarrage doux, puis protégez 10 minutes de temps libre.",
        "done_day": "Bonne limite : votre objectif d'étude semble terminé. Gardez le temps libre libre.",
        "routine_form": "Ajouter un élément de routine",
        "routine_list": "Liste de routine",
        "time": "Heure",
        "activity": "Activité",
        "type": "Type",
        "kind_routine": "Routine",
        "kind_study": "Étude",
        "kind_free": "Temps libre",
        "kind_care": "Soin de soi",
        "study_form": "Enregistrer une session",
        "study_list": "Journal d'étude",
        "subject": "Sujet",
        "minutes": "Minutes",
        "focus_mode": "Mode focus",
        "mode_soft": "Démarrage doux",
        "mode_deep": "Focus profond",
        "mode_review": "Révision",
        "date": "Date",
        "target_form": "Ajouter un objectif",
        "target_list": "Liste d'objectifs",
        "target": "Objectif",
        "goal_steps": "Étapes visées",
        "done_steps": "Fait",
        "progress": "Progression",
        "calendar_detail": "Jour sélectionné",
        "graph_study": "Minutes d'étude sur les 7 derniers jours",
        "graph_targets": "Objectifs terminés aujourd'hui",
        "missing_text": "Remplissez le champ de texte requis.",
        "bad_time": "Utilisez le format HH:MM, par exemple 09:30.",
        "bad_date": "Utilisez le format AAAA-MM-JJ.",
        "bad_number": "Utilisez un nombre entier positif.",
        "no_selection": "Sélectionnez d'abord un élément.",
        "no_items": "Rien de prévu pour le moment.",
        "calendar_note": "Étude : {minutes} min | Objectifs : {targets}",
    },
}


def today_iso():
    return date.today().isoformat()


def parse_date(text):
    try:
        return date.fromisoformat(text.strip())
    except ValueError as exc:
        raise ValueError("bad_date") from exc


def parse_time(text):
    try:
        value = datetime.strptime(text.strip(), "%H:%M").time()
    except ValueError as exc:
        raise ValueError("bad_time") from exc
    return value.hour * 60 + value.minute


def positive_int(text):
    try:
        number = int(text.strip())
    except ValueError as exc:
        raise ValueError("bad_number") from exc
    if number <= 0:
        raise ValueError("bad_number")
    return number


class TijdManager(tk.Tk):
    def __init__(self):
        super().__init__()
        self.data = self.load_data()
        self.current_page = "today"
        today = date.today()
        self.calendar_year = today.year
        self.calendar_month = today.month
        self.selected_calendar_date = today
        self.logo_image = None
        self.logo_small = None

        self.configure(bg=COLORS["paper"])
        self.title("TIJDMANAGER")
        self.geometry("1180x760")
        self.minsize(1020, 660)

        self.title_family = self.pick_font(["Mokoto", "Mokoto Glitch", "Mokoto Demo", "Arial Black", "Impact"])
        self.body_family = self.pick_font(["Lola", "Lora", "Segoe UI", "Arial"])
        self.title_font = (self.title_family, 25, "bold")
        self.heading_font = (self.body_family, 18, "bold")
        self.card_font = (self.body_family, 12, "bold")
        self.body_font = (self.body_family, 10)
        self.small_font = (self.body_family, 9)

        self.configure_tree_style()
        self.build_shell()
        self.show_page("today")

    def pick_font(self, candidates):
        available = {name.lower(): name for name in tkfont.families(self)}
        for candidate in candidates:
            if candidate.lower() in available:
                return available[candidate.lower()]
        return candidates[-1]

    def configure_tree_style(self):
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("Treeview", font=self.body_font, rowheight=30, background=COLORS["card"], fieldbackground=COLORS["card"])
        style.configure("Treeview.Heading", font=self.card_font, background=COLORS["soft_cyan"], foreground=COLORS["ink"])
        style.map("Treeview", background=[("selected", COLORS["cyan"])], foreground=[("selected", "white")])

    def t(self, key, **values):
        lang = self.data.get("language", "en")
        template = TEXT.get(lang, TEXT["en"]).get(key, TEXT["en"].get(key, key))
        return template.format(**values) if values else template

    def load_data(self):
        default = {"language": "en", "routine": [], "study": [], "targets": []}
        if not DATA_FILE.exists():
            return default
        try:
            loaded = json.loads(DATA_FILE.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            return default
        for key, value in default.items():
            loaded.setdefault(key, value)
        if loaded.get("language") not in LANGUAGE_NAMES:
            loaded["language"] = "en"
        return loaded

    def save_data(self):
        DATA_FILE.write_text(json.dumps(self.data, indent=2, ensure_ascii=False), encoding="utf-8")

    def build_shell(self):
        self.shell = tk.Frame(self, bg=COLORS["paper"])
        self.shell.pack(fill="both", expand=True)

        self.sidebar = tk.Frame(self.shell, bg=COLORS["cyan"], width=270)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        self.main = tk.Frame(self.shell, bg=COLORS["paper"])
        self.main.pack(side="left", fill="both", expand=True)

        self.build_sidebar()

    def build_sidebar(self):
        top = tk.Frame(self.sidebar, bg=COLORS["cyan"])
        top.pack(fill="x", padx=18, pady=(18, 10))

        if LOGO_FILE.exists():
            try:
                self.logo_image = tk.PhotoImage(file=str(LOGO_FILE))
                self.logo_small = self.logo_image.subsample(3, 3)
                self.iconphoto(True, self.logo_image)
                tk.Label(top, image=self.logo_small, bg=COLORS["cyan"]).pack(anchor="w")
            except tk.TclError:
                tk.Label(top, text="TIJDMANAGER", font=self.title_font, bg=COLORS["cyan"], fg="white").pack(anchor="w")

        tk.Label(top, text="TIJDMANAGER", font=self.title_font, bg=COLORS["cyan"], fg="white").pack(anchor="w", pady=(10, 0))
        tk.Label(top, text=self.t("subtitle"), font=self.small_font, bg=COLORS["cyan"], fg="white", wraplength=220, justify="left").pack(anchor="w", pady=(2, 12))

        tk.Label(top, text=self.t("language"), font=self.card_font, bg=COLORS["cyan"], fg=COLORS["ink"]).pack(anchor="w")
        self.language_var = tk.StringVar(value=LANGUAGE_NAMES[self.data["language"]])
        language_box = ttk.Combobox(top, textvariable=self.language_var, values=list(LANGUAGE_NAMES.values()), state="readonly", width=20)
        language_box.pack(anchor="w", pady=(4, 6))
        language_box.bind("<<ComboboxSelected>>", self.change_language)

        self.nav_buttons = {}
        nav = tk.Frame(self.sidebar, bg=COLORS["cyan"])
        nav.pack(fill="x", padx=18, pady=(12, 0))
        pages = ["today", "routine", "study", "targets", "calendar", "graph"]
        for page in pages:
            button = tk.Button(
                nav,
                text=self.t(f"nav_{page}"),
                font=self.card_font,
                anchor="w",
                relief="flat",
                bd=0,
                padx=14,
                pady=10,
                command=lambda page_name=page: self.show_page(page_name),
            )
            button.pack(fill="x", pady=4)
            self.nav_buttons[page] = button

        self.update_nav_buttons()

    def update_nav_buttons(self):
        for page, button in self.nav_buttons.items():
            selected = page == self.current_page
            button.configure(
                bg=COLORS["lime"] if selected else COLORS["cyan"],
                fg=COLORS["ink"] if selected else "white",
                activebackground=COLORS["lime"],
                activeforeground=COLORS["ink"],
            )

    def change_language(self, _event=None):
        selected = self.language_var.get()
        for code, name in LANGUAGE_NAMES.items():
            if name == selected:
                self.data["language"] = code
                break
        self.save_data()
        self.shell.destroy()
        self.build_shell()
        self.show_page(self.current_page)

    def show_page(self, page):
        self.current_page = page
        self.update_nav_buttons()
        for child in self.main.winfo_children():
            child.destroy()

        header = tk.Frame(self.main, bg=COLORS["paper"])
        header.pack(fill="x", padx=24, pady=(22, 12))
        tk.Label(header, text=self.t(f"page_{page}"), font=self.heading_font, bg=COLORS["paper"], fg=COLORS["ink"]).pack(anchor="w")

        self.content = tk.Frame(self.main, bg=COLORS["paper"])
        self.content.pack(fill="both", expand=True, padx=24, pady=(0, 14))

        status_wrap = tk.Frame(self.main, bg=COLORS["paper"])
        status_wrap.pack(fill="x", padx=24, pady=(0, 16))
        self.status_var = tk.StringVar(value=self.t("ready"))
        tk.Label(status_wrap, textvariable=self.status_var, bg=COLORS["paper"], fg=COLORS["muted"], font=self.small_font).pack(anchor="w")

        getattr(self, f"page_{page}")()

    def status(self, key):
        self.status_var.set(self.t(key))

    def card(self, parent, title_key):
        frame = tk.Frame(parent, bg=COLORS["card"], highlightbackground=COLORS["line"], highlightthickness=1, padx=16, pady=14)
        tk.Label(frame, text=self.t(title_key), font=self.card_font, bg=COLORS["card"], fg=COLORS["ink"]).pack(anchor="w", pady=(0, 10))
        body = tk.Frame(frame, bg=COLORS["card"])
        body.pack(fill="both", expand=True)
        return frame, body

    def entry_row(self, parent, label_key, row, default=""):
        tk.Label(parent, text=self.t(label_key), font=self.small_font, bg=COLORS["card"], fg=COLORS["muted"]).grid(row=row, column=0, sticky="w", pady=5, padx=(0, 8))
        var = tk.StringVar(value=default)
        entry = tk.Entry(parent, textvariable=var, font=self.body_font, bg="white", fg=COLORS["ink"], relief="solid", bd=1)
        entry.grid(row=row, column=1, sticky="ew", pady=5)
        return var

    def combo_row(self, parent, label_key, row, values, default):
        tk.Label(parent, text=self.t(label_key), font=self.small_font, bg=COLORS["card"], fg=COLORS["muted"]).grid(row=row, column=0, sticky="w", pady=5, padx=(0, 8))
        var = tk.StringVar(value=default)
        combo = ttk.Combobox(parent, textvariable=var, values=values, state="readonly")
        combo.grid(row=row, column=1, sticky="ew", pady=5)
        return var

    def action_button(self, parent, text_key, command, color=None):
        button = tk.Button(
            parent,
            text=self.t(text_key),
            command=command,
            bg=color or COLORS["lime"],
            fg=COLORS["ink"],
            activebackground=COLORS["soft_lime"],
            activeforeground=COLORS["ink"],
            relief="flat",
            padx=12,
            pady=8,
            font=self.card_font,
        )
        return button

    def kind_label(self, key):
        return self.t(f"kind_{key}")

    def mode_label(self, key):
        return self.t(f"mode_{key}")

    def label_to_key(self, label, prefix, keys):
        for key in keys:
            if label == self.t(f"{prefix}_{key}"):
                return key
        return keys[0]

    def today_study_minutes(self):
        return self.study_minutes_on(date.today())

    def study_minutes_on(self, day):
        iso = day.isoformat()
        return sum(int(item.get("minutes", 0)) for item in self.data["study"] if item.get("date") == iso)

    def targets_on(self, day):
        iso = day.isoformat()
        return [item for item in self.data["targets"] if item.get("date") == iso]

    def open_target_count(self, day):
        return sum(1 for item in self.targets_on(day) if int(item.get("done", 0)) < int(item.get("goal", 1)))

    def target_progress(self, day):
        targets = self.targets_on(day)
        total_goal = sum(max(int(item.get("goal", 1)), 1) for item in targets)
        total_done = sum(min(int(item.get("done", 0)), max(int(item.get("goal", 1)), 1)) for item in targets)
        if total_goal == 0:
            return 0
        return total_done / total_goal

    def sorted_routine(self):
        return sorted(self.data["routine"], key=lambda item: (item.get("time", "99:99"), item.get("activity", "")))

    def page_today(self):
        top = tk.Frame(self.content, bg=COLORS["paper"])
        top.pack(fill="x")
        for column in range(3):
            top.columnconfigure(column, weight=1)

        study = self.today_study_minutes()
        routine_count = len(self.data["routine"])
        open_targets = self.open_target_count(date.today())
        self.stat_card(top, "study_today", f"{study} min", COLORS["cyan"], 0)
        self.stat_card(top, "routine_count", str(routine_count), COLORS["lime"], 1)
        self.stat_card(top, "open_targets", str(open_targets), COLORS["care"], 2)

        lower = tk.Frame(self.content, bg=COLORS["paper"])
        lower.pack(fill="both", expand=True, pady=(14, 0))
        lower.columnconfigure(0, weight=2)
        lower.columnconfigure(1, weight=1)
        lower.rowconfigure(0, weight=1)

        plan_card, plan = self.card(lower, "today_plan")
        plan_card.grid(row=0, column=0, sticky="nsew", padx=(0, 12))
        tree = ttk.Treeview(plan, columns=("time", "activity", "type"), show="headings", height=14)
        tree.heading("time", text=self.t("time"))
        tree.heading("activity", text=self.t("activity"))
        tree.heading("type", text=self.t("type"))
        tree.column("time", width=80, anchor="center")
        tree.column("activity", width=330)
        tree.column("type", width=130, anchor="center")
        tree.pack(fill="both", expand=True)
        for item in self.sorted_routine():
            tree.insert("", "end", values=(item.get("time", ""), item.get("activity", ""), self.kind_label(item.get("kind", "routine"))))
        if not self.data["routine"]:
            tree.insert("", "end", values=("", self.t("no_items"), ""))

        focus_card, focus = self.card(lower, "suggestion")
        focus_card.grid(row=0, column=1, sticky="nsew")
        message = self.t("done_day") if open_targets == 0 and self.targets_on(date.today()) else self.t("suggestion_text")
        tk.Label(focus, text=message, bg=COLORS["card"], fg=COLORS["ink"], font=(self.body_family, 13), wraplength=270, justify="left").pack(anchor="w")
        progress = self.target_progress(date.today())
        self.draw_progress_bar(focus, progress, 260, 28)

    def stat_card(self, parent, title_key, value, color, column):
        frame = tk.Frame(parent, bg=COLORS["card"], highlightbackground=COLORS["line"], highlightthickness=1, padx=16, pady=14)
        frame.grid(row=0, column=column, sticky="ew", padx=(0 if column == 0 else 8, 0 if column == 2 else 8))
        tk.Label(frame, text=self.t(title_key), bg=COLORS["card"], fg=COLORS["muted"], font=self.small_font).pack(anchor="w")
        tk.Label(frame, text=value, bg=COLORS["card"], fg=color, font=(self.body_family, 24, "bold")).pack(anchor="w", pady=(4, 0))

    def page_routine(self):
        layout = self.two_column_layout()
        form_card, form = self.card(layout["left"], "routine_form")
        form_card.pack(fill="x")
        form.columnconfigure(1, weight=1)
        time_var = self.entry_row(form, "time", 0, "09:00")
        activity_var = self.entry_row(form, "activity", 1)
        kind_var = self.combo_row(form, "type", 2, [self.kind_label(key) for key in KINDS], self.kind_label("routine"))

        def add_item():
            try:
                parse_time(time_var.get())
                activity = activity_var.get().strip()
                if not activity:
                    raise ValueError("missing_text")
                kind = self.label_to_key(kind_var.get(), "kind", KINDS)
            except ValueError as exc:
                self.show_error(str(exc))
                return
            self.data["routine"].append({"id": str(uuid4()), "time": time_var.get().strip(), "activity": activity, "kind": kind})
            self.save_data()
            self.status("saved")
            self.show_page("routine")

        self.action_button(form, "add", add_item).grid(row=3, column=0, columnspan=2, sticky="ew", pady=(10, 0))

        list_card, body = self.card(layout["right"], "routine_list")
        list_card.pack(fill="both", expand=True)
        tree = self.routine_tree(body)
        self.action_button(body, "delete", lambda: self.delete_selected(tree, "routine", "routine"), COLORS["soft_lime"]).pack(fill="x", pady=(8, 0))

    def routine_tree(self, parent):
        tree = ttk.Treeview(parent, columns=("time", "activity", "type"), show="headings", height=16)
        tree.heading("time", text=self.t("time"))
        tree.heading("activity", text=self.t("activity"))
        tree.heading("type", text=self.t("type"))
        tree.column("time", width=90, anchor="center")
        tree.column("activity", width=340)
        tree.column("type", width=130, anchor="center")
        tree.pack(fill="both", expand=True)
        for item in self.sorted_routine():
            tree.insert("", "end", iid=item["id"], values=(item.get("time", ""), item.get("activity", ""), self.kind_label(item.get("kind", "routine"))))
        return tree

    def page_study(self):
        layout = self.two_column_layout()
        form_card, form = self.card(layout["left"], "study_form")
        form_card.pack(fill="x")
        form.columnconfigure(1, weight=1)
        date_var = self.entry_row(form, "date", 0, today_iso())
        subject_var = self.entry_row(form, "subject", 1)
        minutes_var = self.entry_row(form, "minutes", 2, "25")
        mode_var = self.combo_row(form, "focus_mode", 3, [self.mode_label(key) for key in FOCUS_MODES], self.mode_label("soft"))

        def add_study():
            try:
                day = parse_date(date_var.get())
                subject = subject_var.get().strip()
                if not subject:
                    raise ValueError("missing_text")
                minutes = positive_int(minutes_var.get())
                mode = self.label_to_key(mode_var.get(), "mode", FOCUS_MODES)
            except ValueError as exc:
                self.show_error(str(exc))
                return
            self.data["study"].append({"id": str(uuid4()), "date": day.isoformat(), "subject": subject, "minutes": minutes, "mode": mode})
            self.save_data()
            self.status("saved")
            self.show_page("study")

        self.action_button(form, "add", add_study).grid(row=4, column=0, columnspan=2, sticky="ew", pady=(10, 0))

        list_card, body = self.card(layout["right"], "study_list")
        list_card.pack(fill="both", expand=True)
        tree = ttk.Treeview(body, columns=("date", "subject", "minutes", "mode"), show="headings", height=16)
        for column, label in [("date", "date"), ("subject", "subject"), ("minutes", "minutes"), ("mode", "focus_mode")]:
            tree.heading(column, text=self.t(label))
        tree.column("date", width=110, anchor="center")
        tree.column("subject", width=260)
        tree.column("minutes", width=90, anchor="center")
        tree.column("mode", width=130, anchor="center")
        tree.pack(fill="both", expand=True)
        for item in sorted(self.data["study"], key=lambda x: (x.get("date", ""), x.get("subject", "")), reverse=True):
            tree.insert("", "end", iid=item["id"], values=(item.get("date", ""), item.get("subject", ""), item.get("minutes", 0), self.mode_label(item.get("mode", "soft"))))
        self.action_button(body, "delete", lambda: self.delete_selected(tree, "study", "study"), COLORS["soft_lime"]).pack(fill="x", pady=(8, 0))

    def page_targets(self):
        layout = self.two_column_layout()
        form_card, form = self.card(layout["left"], "target_form")
        form_card.pack(fill="x")
        form.columnconfigure(1, weight=1)
        date_var = self.entry_row(form, "date", 0, today_iso())
        title_var = self.entry_row(form, "target", 1)
        goal_var = self.entry_row(form, "goal_steps", 2, "3")

        def add_target():
            try:
                day = parse_date(date_var.get())
                title = title_var.get().strip()
                if not title:
                    raise ValueError("missing_text")
                goal = positive_int(goal_var.get())
            except ValueError as exc:
                self.show_error(str(exc))
                return
            self.data["targets"].append({"id": str(uuid4()), "date": day.isoformat(), "title": title, "goal": goal, "done": 0})
            self.save_data()
            self.status("saved")
            self.show_page("targets")

        self.action_button(form, "add", add_target).grid(row=3, column=0, columnspan=2, sticky="ew", pady=(10, 0))

        list_card, body = self.card(layout["right"], "target_list")
        list_card.pack(fill="both", expand=True)
        tree = ttk.Treeview(body, columns=("date", "target", "done", "goal", "progress"), show="headings", height=15)
        for column, label in [("date", "date"), ("target", "target"), ("done", "done_steps"), ("goal", "goal_steps"), ("progress", "progress")]:
            tree.heading(column, text=self.t(label))
        tree.column("date", width=110, anchor="center")
        tree.column("target", width=260)
        tree.column("done", width=80, anchor="center")
        tree.column("goal", width=80, anchor="center")
        tree.column("progress", width=100, anchor="center")
        tree.pack(fill="both", expand=True)
        for item in sorted(self.data["targets"], key=lambda x: (x.get("date", ""), x.get("title", "")), reverse=True):
            goal = max(int(item.get("goal", 1)), 1)
            done = min(int(item.get("done", 0)), goal)
            percent = round(done / goal * 100)
            tree.insert("", "end", iid=item["id"], values=(item.get("date", ""), item.get("title", ""), done, goal, f"{percent}%"))

        buttons = tk.Frame(body, bg=COLORS["card"])
        buttons.pack(fill="x", pady=(8, 0))
        self.action_button(buttons, "add_one", lambda: self.bump_target(tree, 1)).pack(side="left", fill="x", expand=True, padx=(0, 6))
        self.action_button(buttons, "complete", lambda: self.complete_target(tree)).pack(side="left", fill="x", expand=True, padx=6)
        self.action_button(buttons, "delete", lambda: self.delete_selected(tree, "targets", "targets"), COLORS["soft_lime"]).pack(side="left", fill="x", expand=True, padx=(6, 0))

    def page_calendar(self):
        top = tk.Frame(self.content, bg=COLORS["paper"])
        top.pack(fill="x", pady=(0, 10))
        self.action_button(top, "prev", self.previous_month, COLORS["soft_lime"]).pack(side="left")
        tk.Label(top, text=f"{calendar.month_name[self.calendar_month]} {self.calendar_year}", bg=COLORS["paper"], fg=COLORS["ink"], font=self.heading_font).pack(side="left", padx=18)
        self.action_button(top, "next", self.next_month, COLORS["soft_lime"]).pack(side="left")

        layout = tk.Frame(self.content, bg=COLORS["paper"])
        layout.pack(fill="both", expand=True)
        layout.columnconfigure(0, weight=2)
        layout.columnconfigure(1, weight=1)
        layout.rowconfigure(0, weight=1)

        calendar_card, body = self.card(layout, "page_calendar")
        calendar_card.grid(row=0, column=0, sticky="nsew", padx=(0, 12))
        self.draw_calendar(body)

        detail_card, detail = self.card(layout, "calendar_detail")
        detail_card.grid(row=0, column=1, sticky="nsew")
        self.calendar_detail(detail)

    def draw_calendar(self, parent):
        for column, weekday in enumerate(calendar.day_abbr):
            tk.Label(parent, text=weekday, bg=COLORS["card"], fg=COLORS["muted"], font=self.small_font).grid(row=0, column=column, sticky="ew", padx=2, pady=2)
            parent.columnconfigure(column, weight=1)
        cal = calendar.Calendar(firstweekday=0)
        weeks = cal.monthdatescalendar(self.calendar_year, self.calendar_month)
        for row, week in enumerate(weeks, start=1):
            parent.rowconfigure(row, weight=1)
            for column, day in enumerate(week):
                minutes = self.study_minutes_on(day)
                target_count = len(self.targets_on(day))
                is_current = day.month == self.calendar_month
                is_today = day == date.today()
                bg = COLORS["soft_lime"] if minutes or target_count else "white"
                if not is_current:
                    bg = "#EEF4F5"
                if is_today:
                    bg = COLORS["soft_cyan"]
                text = str(day.day)
                if minutes:
                    text += f"\n{minutes}m"
                if target_count:
                    text += f"\n{target_count}◎"
                button = tk.Button(parent, text=text, bg=bg, fg=COLORS["ink"], relief="solid", bd=1, font=self.small_font, command=lambda selected=day: self.select_calendar_date(selected))
                button.grid(row=row, column=column, sticky="nsew", padx=2, pady=2)

    def calendar_detail(self, parent):
        day = self.selected_calendar_date
        minutes = self.study_minutes_on(day)
        targets = self.targets_on(day)
        tk.Label(parent, text=day.isoformat(), bg=COLORS["card"], fg=COLORS["cyan"], font=(self.body_family, 16, "bold")).pack(anchor="w")
        tk.Label(parent, text=self.t("calendar_note", minutes=minutes, targets=len(targets)), bg=COLORS["card"], fg=COLORS["ink"], font=self.body_font).pack(anchor="w", pady=(6, 14))
        for target in targets:
            goal = max(int(target.get("goal", 1)), 1)
            done = min(int(target.get("done", 0)), goal)
            tk.Label(parent, text=f"• {target.get('title', '')}: {done}/{goal}", bg=COLORS["card"], fg=COLORS["ink"], font=self.body_font, wraplength=260, justify="left").pack(anchor="w", pady=2)
        if not targets and minutes == 0:
            tk.Label(parent, text=self.t("no_items"), bg=COLORS["card"], fg=COLORS["muted"], font=self.body_font).pack(anchor="w")

    def page_graph(self):
        graph_card, body = self.card(self.content, "graph_study")
        graph_card.pack(fill="both", expand=True)
        canvas = tk.Canvas(body, height=360, bg="white", highlightthickness=0)
        canvas.pack(fill="both", expand=True)
        self.draw_study_graph(canvas)

        target_card, target_body = self.card(self.content, "graph_targets")
        target_card.pack(fill="x", pady=(12, 0))
        self.draw_progress_bar(target_body, self.target_progress(date.today()), 760, 34)

    def draw_study_graph(self, canvas):
        days = [date.today() - timedelta(days=offset) for offset in range(6, -1, -1)]
        values = [self.study_minutes_on(day) for day in days]
        maximum = max(max(values), 60)
        width = 820
        height = 300
        left = 50
        bottom = 300
        bar_gap = 18
        bar_width = (width - left - 40 - bar_gap * 6) / 7
        canvas.create_line(left, 24, left, bottom, fill=COLORS["line"], width=2)
        canvas.create_line(left, bottom, width, bottom, fill=COLORS["line"], width=2)
        for index, (day, value) in enumerate(zip(days, values)):
            x1 = left + 18 + index * (bar_width + bar_gap)
            x2 = x1 + bar_width
            bar_height = (value / maximum) * 230
            y1 = bottom - bar_height
            canvas.create_rectangle(x1, y1, x2, bottom, fill=COLORS["cyan"], outline="")
            canvas.create_text((x1 + x2) / 2, y1 - 12, text=f"{value}m", fill=COLORS["ink"], font=self.small_font)
            canvas.create_text((x1 + x2) / 2, bottom + 18, text=day.strftime("%a"), fill=COLORS["muted"], font=self.small_font)
        canvas.create_text(left, 14, text=f"{maximum}m", fill=COLORS["muted"], font=self.small_font, anchor="w")

    def draw_progress_bar(self, parent, progress, width, height):
        progress = max(0, min(progress, 1))
        canvas = tk.Canvas(parent, width=width, height=height + 34, bg=COLORS["card"], highlightthickness=0)
        canvas.pack(anchor="w", pady=(18, 0))
        canvas.create_rectangle(0, 8, width, 8 + height, fill=COLORS["soft_cyan"], outline=COLORS["line"])
        canvas.create_rectangle(0, 8, width * progress, 8 + height, fill=COLORS["lime"], outline="")
        canvas.create_text(0, height + 26, text=f"{round(progress * 100)}%", anchor="w", fill=COLORS["ink"], font=self.card_font)

    def two_column_layout(self):
        layout = tk.Frame(self.content, bg=COLORS["paper"])
        layout.pack(fill="both", expand=True)
        layout.columnconfigure(0, weight=0)
        layout.columnconfigure(1, weight=1)
        layout.rowconfigure(0, weight=1)
        left = tk.Frame(layout, bg=COLORS["paper"], width=340)
        left.grid(row=0, column=0, sticky="ns", padx=(0, 12))
        left.grid_propagate(False)
        right = tk.Frame(layout, bg=COLORS["paper"])
        right.grid(row=0, column=1, sticky="nsew")
        return {"left": left, "right": right}

    def delete_selected(self, tree, collection, page):
        selection = tree.selection()
        if not selection:
            self.show_error("no_selection")
            return
        selected_id = selection[0]
        self.data[collection] = [item for item in self.data[collection] if item.get("id") != selected_id]
        self.save_data()
        self.status("deleted")
        self.show_page(page)

    def bump_target(self, tree, amount):
        target = self.selected_target(tree)
        if not target:
            return
        target["done"] = min(int(target.get("goal", 1)), int(target.get("done", 0)) + amount)
        self.save_data()
        self.status("saved")
        self.show_page("targets")

    def complete_target(self, tree):
        target = self.selected_target(tree)
        if not target:
            return
        target["done"] = int(target.get("goal", 1))
        self.save_data()
        self.status("saved")
        self.show_page("targets")

    def selected_target(self, tree):
        selection = tree.selection()
        if not selection:
            self.show_error("no_selection")
            return None
        selected_id = selection[0]
        for target in self.data["targets"]:
            if target.get("id") == selected_id:
                return target
        return None

    def previous_month(self):
        if self.calendar_month == 1:
            self.calendar_month = 12
            self.calendar_year -= 1
        else:
            self.calendar_month -= 1
        self.show_page("calendar")

    def next_month(self):
        if self.calendar_month == 12:
            self.calendar_month = 1
            self.calendar_year += 1
        else:
            self.calendar_month += 1
        self.show_page("calendar")

    def select_calendar_date(self, selected):
        self.selected_calendar_date = selected
        self.calendar_year = selected.year
        self.calendar_month = selected.month
        self.show_page("calendar")

    def show_error(self, key):
        messagebox.showerror("TIJDMANAGER", self.t(key))


def main():
    app = TijdManager()
    app.mainloop()


if __name__ == "__main__":
    main()
