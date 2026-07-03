# 🌐 Language Translation Tool — CodeAlpha AI Internship Task 1

> A desktop GUI application that translates text between 20+ languages using the MyMemory free API.

## 📸 Features
- ✅ Translate between **20+ languages** (English, French, Arabic, Urdu, Hindi, Japanese, etc.)
- ✅ **Auto-detect** source language
- ✅ **Swap languages** with one click
- ✅ **Copy to clipboard** button
- ✅ **Character counter** (500 char limit per request)
- ✅ **Threaded API calls** — UI never freezes
- ✅ **No API key required** — uses MyMemory free tier

## 🚀 How to Run

```bash
# 1. Install dependencies
pip install requests

# 2. Run the app
python app.py
```

## 🛠 Tech Stack
| Component | Technology |
|-----------|-----------|
| GUI | Python `tkinter` / `ttk` |
| Translation API | MyMemory (free, no key needed) |
| HTTP | `urllib` (standard library) |
| Threading | `threading` (non-blocking UI) |

## 📋 Supported Languages
English, Spanish, French, German, Italian, Portuguese, Arabic, Chinese, Japanese, Korean,
Russian, Hindi, Urdu, Turkish, Dutch, Polish, Swedish, Greek, Czech

## 🗂 Project Structure
```
CodeAlpha_LanguageTranslator/
├── app.py          ← Main application
└── README.md       ← This file
```

## 📌 How It Works
1. User types text in the Source panel
2. Selects source & target languages from dropdowns
3. Clicks **TRANSLATE** (or presses Ctrl+Enter)
4. App calls MyMemory API in a background thread
5. Translated text appears in the result panel

---
**CodeAlpha AI Internship | Task 1 | ArtByySAK**
