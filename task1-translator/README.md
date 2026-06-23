# Task 1 — Language Translation Tool

A desktop translation tool with both a GUI and a CLI, built using
`deep-translator` (a free Python wrapper around the Google Translate API
— no API key required).

## What it does

- Lets the user type text and choose a source language (or auto-detect)
  and a target language
- Sends the text to the Google Translate API and receives the translated
  text
- Displays the translation clearly on screen
- **Optional features included:** a copy-to-clipboard button, and
  text-to-speech (via `gTTS`) for the translated result

## Files

| File                 | Purpose                                          |
|----------------------|---------------------------------------------------|
| `translator_gui.py`  | Desktop GUI version (Tkinter) — recommended demo |
| `translator.py`      | Command-line version                             |
| `requirements.txt`   | Python dependencies                              |

## Setup

```bash
pip install -r requirements.txt
```

## Run

GUI version (recommended):
```bash
python translator_gui.py
```

CLI version:
```bash
python translator.py
```

## How it works

1. The user enters text and picks source/target languages from dropdowns
   (GUI) or a numbered menu (CLI).
2. `deep_translator.GoogleTranslator` sends the text to Google Translate
   and returns the translated string.
3. The result is displayed in the output box. The network call runs on a
   background thread in the GUI so the interface never freezes while
   waiting on the API.
4. Optionally, the user can copy the result or have it read aloud.

## Notes for reviewers

- This uses the free `deep-translator` library rather than a paid,
  key-gated API, so the project runs out of the box with no setup beyond
  `pip install`. Swapping in the official Google Cloud Translation API or
  Microsoft Translator Text API would only require changing the
  `translate_text()` / `_do_translate()` function — the rest of the UI is
  API-agnostic.
- Error handling covers network failures and unsupported language codes.
