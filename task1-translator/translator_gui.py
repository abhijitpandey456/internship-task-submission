"""
Language Translation Tool — GUI version
-----------------------------------------
A desktop GUI built with Tkinter (built into Python, no install needed)
that satisfies the full task brief:

  - User interface where user can enter text and select source & target languages
  - Uses a translation API (Google Translate, via deep-translator)
  - Sends text to the API and gets the translated response
  - Displays the translated text clearly on the screen
  - Optional: copy button and text-to-speech for better usability

Run:
    python translator_gui.py
"""

import tkinter as tk
from tkinter import ttk, messagebox
import threading

from deep_translator import GoogleTranslator
from deep_translator.exceptions import RequestError, LanguageNotSupportedException

try:
    import pyperclip
    CLIPBOARD_AVAILABLE = True
except ImportError:
    CLIPBOARD_AVAILABLE = False

try:
    from gtts import gTTS
    import tempfile
    import os
    import platform
    import subprocess
    TTS_AVAILABLE = True
except ImportError:
    TTS_AVAILABLE = False


LANGUAGES = {
    "Detect language": "auto",
    "English": "en",
    "Hindi": "hi",
    "Bengali": "bn",
    "Spanish": "es",
    "French": "fr",
    "German": "de",
    "Japanese": "ja",
    "Korean": "ko",
    "Chinese (Simplified)": "zh-CN",
    "Arabic": "ar",
    "Tamil": "ta",
    "Telugu": "te",
    "Marathi": "mr",
    "Russian": "ru",
    "Portuguese": "pt",
    "Italian": "it",
}

# Target language list excludes "Detect language" — you can't translate TO auto-detect.
TARGET_LANGUAGES = {k: v for k, v in LANGUAGES.items() if k != "Detect language"}


class TranslatorApp:
    def __init__(self, root):
        self.root = root
        root.title("Language Translation Tool")
        root.geometry("640x520")
        root.minsize(560, 480)
        root.configure(bg="#faf8f4")

        self._build_ui()

    def _build_ui(self):
        pad = {"padx": 14, "pady": 6}

        title = tk.Label(
            self.root, text="Language Translator",
            font=("Georgia", 20, "bold"), bg="#faf8f4", fg="#1a1d29"
        )
        title.pack(anchor="w", **pad)

        subtitle = tk.Label(
            self.root,
            text="Powered by Google Translate (via deep-translator)",
            font=("Courier New", 10), bg="#faf8f4", fg="#6b6558"
        )
        subtitle.pack(anchor="w", padx=14)

        # Language selectors
        lang_frame = tk.Frame(self.root, bg="#faf8f4")
        lang_frame.pack(fill="x", **pad)

        tk.Label(lang_frame, text="From:", bg="#faf8f4", font=("Arial", 10)).grid(row=0, column=0, sticky="w")
        self.source_var = tk.StringVar(value="Detect language")
        source_menu = ttk.Combobox(
            lang_frame, textvariable=self.source_var,
            values=list(LANGUAGES.keys()), state="readonly", width=22
        )
        source_menu.grid(row=0, column=1, padx=8)

        swap_btn = tk.Button(lang_frame, text="⇄", command=self.swap_languages, width=3)
        swap_btn.grid(row=0, column=2, padx=8)

        tk.Label(lang_frame, text="To:", bg="#faf8f4", font=("Arial", 10)).grid(row=0, column=3, sticky="w")
        self.target_var = tk.StringVar(value="Hindi")
        target_menu = ttk.Combobox(
            lang_frame, textvariable=self.target_var,
            values=list(TARGET_LANGUAGES.keys()), state="readonly", width=22
        )
        target_menu.grid(row=0, column=4, padx=8)

        # Input box
        tk.Label(self.root, text="Enter text:", bg="#faf8f4", font=("Arial", 10)).pack(anchor="w", padx=14)
        self.input_box = tk.Text(self.root, height=6, font=("Georgia", 12), wrap="word")
        self.input_box.pack(fill="x", padx=14, pady=(0, 8))

        # Translate button
        self.translate_btn = tk.Button(
            self.root, text="Translate →", command=self.start_translate,
            bg="#1a1d29", fg="white", font=("Arial", 11, "bold"),
            activebackground="#b5482a", relief="flat", padx=20, pady=8
        )
        self.translate_btn.pack(anchor="e", padx=14)

        # Output box
        tk.Label(self.root, text="Translation:", bg="#faf8f4", font=("Arial", 10)).pack(anchor="w", padx=14, pady=(10, 0))
        self.output_box = tk.Text(self.root, height=6, font=("Georgia", 12), wrap="word", bg="#eef4f3")
        self.output_box.pack(fill="x", padx=14, pady=(0, 8))
        self.output_box.configure(state="disabled")

        # Action buttons (optional features)
        action_frame = tk.Frame(self.root, bg="#faf8f4")
        action_frame.pack(fill="x", padx=14, pady=(0, 10))

        self.copy_btn = tk.Button(action_frame, text="📋 Copy", command=self.copy_output)
        self.copy_btn.pack(side="left", padx=(0, 8))

        self.speak_btn = tk.Button(action_frame, text="🔊 Speak", command=self.speak_output)
        self.speak_btn.pack(side="left")

        self.status_label = tk.Label(self.root, text="Ready", bg="#faf8f4", fg="#6b6558", font=("Courier New", 9))
        self.status_label.pack(anchor="w", padx=14, pady=(0, 10))

    def swap_languages(self):
        if self.source_var.get() == "Detect language":
            messagebox.showinfo("Can't swap", "Pick a specific source language first.")
            return
        s, t = self.source_var.get(), self.target_var.get()
        self.source_var.set(t)
        self.target_var.set(s)

    def set_status(self, text, error=False):
        self.status_label.configure(text=text, fg="#b5482a" if error else "#6b6558")

    def start_translate(self):
        text = self.input_box.get("1.0", "end").strip()
        if not text:
            messagebox.showwarning("Empty input", "Please type something to translate.")
            return

        self.translate_btn.configure(state="disabled", text="Translating...")
        self.set_status("Contacting translation service...")

        # Run the network call in a background thread so the UI doesn't freeze
        thread = threading.Thread(target=self._do_translate, args=(text,))
        thread.start()

    def _do_translate(self, text):
        source_code = LANGUAGES[self.source_var.get()]
        target_code = TARGET_LANGUAGES[self.target_var.get()]

        try:
            translator = GoogleTranslator(source=source_code, target=target_code)
            result = translator.translate(text)
            self.root.after(0, self._on_success, result)
        except LanguageNotSupportedException as e:
            self.root.after(0, self._on_error, f"Language not supported: {e}")
        except RequestError:
            self.root.after(0, self._on_error, "Network error — check your internet connection.")
        except Exception as e:
            self.root.after(0, self._on_error, f"Unexpected error: {e}")

    def _on_success(self, result):
        self.output_box.configure(state="normal")
        self.output_box.delete("1.0", "end")
        self.output_box.insert("1.0", result)
        self.output_box.configure(state="disabled")
        self.set_status("Done")
        self.translate_btn.configure(state="normal", text="Translate →")

    def _on_error(self, message):
        self.set_status(message, error=True)
        self.translate_btn.configure(state="normal", text="Translate →")
        messagebox.showerror("Translation failed", message)

    def copy_output(self):
        text = self.output_box.get("1.0", "end").strip()
        if not text:
            return
        if CLIPBOARD_AVAILABLE:
            pyperclip.copy(text)
            self.set_status("Copied to clipboard!")
        else:
            self.root.clipboard_clear()
            self.root.clipboard_append(text)
            self.set_status("Copied to clipboard!")

    def speak_output(self):
        text = self.output_box.get("1.0", "end").strip()
        if not text:
            return
        if not TTS_AVAILABLE:
            messagebox.showinfo("Unavailable", "Install gTTS to enable text-to-speech:\npip install gTTS")
            return

        target_code = TARGET_LANGUAGES[self.target_var.get()]
        self.set_status("Generating speech...")

        def _speak():
            try:
                tts = gTTS(text=text, lang=target_code.split("-")[0])
                with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as f:
                    tts.save(f.name)
                    self._play_audio(f.name)
                self.root.after(0, lambda: self.set_status("Done"))
            except Exception as e:
                self.root.after(0, lambda: self.set_status(f"Speech error: {e}", error=True))

        threading.Thread(target=_speak).start()

    def _play_audio(self, path):
        system = platform.system()
        try:
            if system == "Windows":
                os.startfile(path)
            elif system == "Darwin":
                subprocess.run(["afplay", path])
            else:
                subprocess.run(["xdg-open", path])
        except Exception:
            pass  # playback is best-effort; file is still saved


if __name__ == "__main__":
    root = tk.Tk()
    app = TranslatorApp(root)
    root.mainloop()
