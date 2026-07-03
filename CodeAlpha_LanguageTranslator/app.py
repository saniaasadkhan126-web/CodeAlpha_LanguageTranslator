"""
CodeAlpha AI Internship — Task 1: Language Translation Tool
Author  : ArtByySAK
Project : CodeAlpha_LanguageTranslator
GitHub  : https://github.com/YourUsername/CodeAlpha_LanguageTranslator
"""

import urllib.request
import urllib.parse
import json
import html
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import threading


# ─────────────────────────────────────────────
# TRANSLATION ENGINE  (uses MyMemory free API — no key needed)
# ─────────────────────────────────────────────
LANGUAGES = {
    "Auto Detect":  "auto",
    "English":      "en",
    "Spanish":      "es",
    "French":       "fr",
    "German":       "de",
    "Italian":      "it",
    "Portuguese":   "pt",
    "Arabic":       "ar",
    "Chinese (Simplified)": "zh",
    "Japanese":     "ja",
    "Korean":       "ko",
    "Russian":      "ru",
    "Hindi":        "hi",
    "Urdu":         "ur",
    "Turkish":      "tr",
    "Dutch":        "nl",
    "Polish":       "pl",
    "Swedish":      "sv",
    "Greek":        "el",
    "Czech":        "cs",
}


def translate_text(text: str, source_lang: str, target_lang: str) -> dict:
    """
    Translate text using MyMemory free API.
    Returns dict with 'translated', 'detected_lang', 'status'
    """
    if not text.strip():
        return {"status": "error", "message": "Please enter text to translate."}

    try:
        lang_pair = f"{source_lang}|{target_lang}" if source_lang != "auto" else f"en|{target_lang}"
        encoded   = urllib.parse.quote(text[:500])          # MyMemory limit: 500 chars/req
        url       = f"https://api.mymemory.translated.net/get?q={encoded}&langpair={lang_pair}"

        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = json.loads(resp.read().decode())

        if data.get("responseStatus") == 200:
            translated = html.unescape(data["responseData"]["translatedText"])
            detected   = data.get("responseData", {}).get("detectedLanguage", source_lang)
            return {
                "status":     "ok",
                "translated": translated,
                "detected":   detected,
                "matches":    data.get("matches", []),
            }
        else:
            return {"status": "error", "message": data.get("responseDetails", "Translation failed.")}

    except Exception as exc:
        return {"status": "error", "message": f"Network error: {exc}"}


# ─────────────────────────────────────────────
# GUI
# ─────────────────────────────────────────────
class TranslatorApp:
    # colour palette
    BG        = "#F9F6FF"
    PANEL     = "#FFFFFF"
    ACCENT    = "#6C63FF"
    ACCENT2   = "#FF6584"
    TEXT      = "#2D2B55"
    MUTED     = "#9A97B5"
    SUCCESS   = "#43C59E"
    BORDER    = "#E2DFFF"

    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Language Translation Tool — CodeAlpha AI Internship")
        self.root.geometry("900x680")
        self.root.configure(bg=self.BG)
        self.root.resizable(True, True)

        self._build_ui()

    # ── UI Construction ──────────────────────
    def _build_ui(self):
        # Header
        hdr = tk.Frame(self.root, bg=self.ACCENT, pady=14)
        hdr.pack(fill="x")
        tk.Label(hdr, text="🌐  Language Translation Tool",
                 bg=self.ACCENT, fg="white",
                 font=("Helvetica", 20, "bold")).pack()
        tk.Label(hdr, text="CodeAlpha AI Internship  •  Task 1",
                 bg=self.ACCENT, fg="#C8C5FF",
                 font=("Helvetica", 10)).pack()

        # Lang selector row
        sel = tk.Frame(self.root, bg=self.BG, pady=12, padx=20)
        sel.pack(fill="x")

        lang_list = list(LANGUAGES.keys())

        # Source
        tk.Label(sel, text="From:", bg=self.BG, fg=self.TEXT,
                 font=("Helvetica", 11, "bold")).grid(row=0, column=0, padx=(0,6))
        self.src_var = tk.StringVar(value="Auto Detect")
        self.src_cb  = ttk.Combobox(sel, textvariable=self.src_var,
                                    values=lang_list, width=22, state="readonly")
        self.src_cb.grid(row=0, column=1, padx=(0,14))

        # Swap button
        swap_btn = tk.Button(sel, text="⇄", bg=self.ACCENT, fg="white",
                             font=("Helvetica", 14, "bold"),
                             relief="flat", padx=10, pady=2,
                             cursor="hand2", command=self._swap_languages)
        swap_btn.grid(row=0, column=2, padx=10)

        # Target
        tk.Label(sel, text="To:", bg=self.BG, fg=self.TEXT,
                 font=("Helvetica", 11, "bold")).grid(row=0, column=3, padx=(0,6))
        self.tgt_var = tk.StringVar(value="French")
        self.tgt_cb  = ttk.Combobox(sel, textvariable=self.tgt_var,
                                    values=lang_list, width=22, state="readonly")
        self.tgt_cb.grid(row=0, column=4, padx=(0,14))

        # Char counter label
        self.char_lbl = tk.Label(sel, text="0 / 500",
                                 bg=self.BG, fg=self.MUTED, font=("Helvetica", 10))
        self.char_lbl.grid(row=0, column=5, padx=10)

        # Text areas
        ta = tk.Frame(self.root, bg=self.BG, padx=20)
        ta.pack(fill="both", expand=True)
        ta.columnconfigure(0, weight=1)
        ta.columnconfigure(1, weight=1)

        # --- Source panel ---
        src_frame = tk.LabelFrame(ta, text=" 📝  Source Text ",
                                  bg=self.PANEL, fg=self.ACCENT,
                                  font=("Helvetica", 10, "bold"),
                                  relief="solid", bd=1, padx=8, pady=8)
        src_frame.grid(row=0, column=0, sticky="nsew", padx=(0,8), pady=6)
        src_frame.rowconfigure(0, weight=1)
        src_frame.columnconfigure(0, weight=1)

        self.src_text = scrolledtext.ScrolledText(
            src_frame, wrap="word", font=("Helvetica", 12),
            bg=self.PANEL, fg=self.TEXT, relief="flat",
            insertbackground=self.ACCENT, height=14)
        self.src_text.grid(row=0, column=0, sticky="nsew")
        self.src_text.bind("<KeyRelease>", self._update_char_count)
        self.src_text.bind("<Control-Return>", lambda e: self._do_translate())

        src_btns = tk.Frame(src_frame, bg=self.PANEL)
        src_btns.grid(row=1, column=0, sticky="ew", pady=(6,0))
        tk.Button(src_btns, text="✕ Clear", command=self._clear_source,
                  bg="#FFE8EE", fg=self.ACCENT2, relief="flat",
                  font=("Helvetica", 9), padx=8, cursor="hand2").pack(side="left")
        tk.Label(src_btns, text="Ctrl+Enter to translate",
                 bg=self.PANEL, fg=self.MUTED, font=("Helvetica", 9)).pack(side="right")

        # --- Target panel ---
        tgt_frame = tk.LabelFrame(ta, text=" 🌐  Translation ",
                                  bg=self.PANEL, fg=self.SUCCESS,
                                  font=("Helvetica", 10, "bold"),
                                  relief="solid", bd=1, padx=8, pady=8)
        tgt_frame.grid(row=0, column=1, sticky="nsew", padx=(8,0), pady=6)
        tgt_frame.rowconfigure(0, weight=1)
        tgt_frame.columnconfigure(0, weight=1)

        self.tgt_text = scrolledtext.ScrolledText(
            tgt_frame, wrap="word", font=("Helvetica", 12),
            bg="#F0FFF8", fg=self.TEXT, relief="flat",
            state="disabled", height=14)
        self.tgt_text.grid(row=0, column=0, sticky="nsew")

        tgt_btns = tk.Frame(tgt_frame, bg=self.PANEL)
        tgt_btns.grid(row=1, column=0, sticky="ew", pady=(6,0))
        tk.Button(tgt_btns, text="📋 Copy", command=self._copy_result,
                  bg="#E8FFF4", fg=self.SUCCESS, relief="flat",
                  font=("Helvetica", 9), padx=8, cursor="hand2").pack(side="left")
        self.detected_lbl = tk.Label(tgt_btns, text="",
                                     bg=self.PANEL, fg=self.MUTED,
                                     font=("Helvetica", 9, "italic"))
        self.detected_lbl.pack(side="right")

        # Translate button + status
        bot = tk.Frame(self.root, bg=self.BG, pady=10, padx=20)
        bot.pack(fill="x")

        self.translate_btn = tk.Button(
            bot, text="🌐  TRANSLATE",
            command=self._do_translate,
            bg=self.ACCENT, fg="white",
            font=("Helvetica", 13, "bold"),
            relief="flat", padx=30, pady=8,
            cursor="hand2", activebackground="#5A52E0")
        self.translate_btn.pack(side="left")

        self.status_var = tk.StringVar(value="Ready — enter text and press Translate")
        tk.Label(bot, textvariable=self.status_var,
                 bg=self.BG, fg=self.MUTED,
                 font=("Helvetica", 10)).pack(side="left", padx=16)

        # Footer
        ft = tk.Frame(self.root, bg=self.BORDER, pady=4)
        ft.pack(fill="x", side="bottom")
        tk.Label(ft, text="CodeAlpha AI Internship  •  Language Translation Tool  •  Powered by MyMemory API",
                 bg=self.BORDER, fg=self.MUTED, font=("Helvetica", 8)).pack()

    # ── Actions ──────────────────────────────
    def _update_char_count(self, event=None):
        n = len(self.src_text.get("1.0", "end-1c"))
        color = "#E05050" if n > 500 else self.MUTED
        self.char_lbl.config(text=f"{n} / 500", fg=color)

    def _swap_languages(self):
        src, tgt = self.src_var.get(), self.tgt_var.get()
        if src == "Auto Detect":
            return
        self.src_var.set(tgt)
        self.tgt_var.set(src)
        # also swap texts
        src_txt = self.src_text.get("1.0", "end-1c")
        tgt_txt = self.tgt_text.get("1.0", "end-1c")
        self.src_text.delete("1.0", "end")
        self.src_text.insert("1.0", tgt_txt)
        self._set_result(src_txt)

    def _clear_source(self):
        self.src_text.delete("1.0", "end")
        self._set_result("")
        self.detected_lbl.config(text="")
        self.status_var.set("Ready — enter text and press Translate")
        self._update_char_count()

    def _set_result(self, text: str):
        self.tgt_text.config(state="normal")
        self.tgt_text.delete("1.0", "end")
        self.tgt_text.insert("1.0", text)
        self.tgt_text.config(state="disabled")

    def _copy_result(self):
        result = self.tgt_text.get("1.0", "end-1c")
        if result:
            self.root.clipboard_clear()
            self.root.clipboard_append(result)
            self.status_var.set("✅ Copied to clipboard!")

    def _do_translate(self, event=None):
        text = self.src_text.get("1.0", "end-1c").strip()
        if not text:
            messagebox.showwarning("No text", "Please enter text to translate.")
            return

        src_name = self.src_var.get()
        tgt_name = self.tgt_var.get()
        src_code = LANGUAGES.get(src_name, "auto")
        tgt_code = LANGUAGES.get(tgt_name, "en")

        if src_code == tgt_code:
            messagebox.showinfo("Same language", "Source and target languages are the same.")
            return

        self.translate_btn.config(state="disabled", text="⏳ Translating...")
        self.status_var.set("Translating…")

        def worker():
            result = translate_text(text, src_code, tgt_code)
            self.root.after(0, lambda: self._on_result(result, tgt_name))

        threading.Thread(target=worker, daemon=True).start()

    def _on_result(self, result: dict, tgt_name: str):
        self.translate_btn.config(state="normal", text="🌐  TRANSLATE")
        if result["status"] == "ok":
            self._set_result(result["translated"])
            det = result.get("detected", "")
            if det:
                self.detected_lbl.config(text=f"Detected: {det}")
            self.status_var.set(f"✅ Translated to {tgt_name} successfully!")
        else:
            self.status_var.set(f"❌ Error: {result.get('message','Unknown error')}")
            messagebox.showerror("Translation Error", result.get("message", "Unknown error"))


# ─────────────────────────────────────────────
# ENTRY POINT
# ─────────────────────────────────────────────
if __name__ == "__main__":
    root = tk.Tk()
    app  = TranslatorApp(root)
    root.mainloop()
