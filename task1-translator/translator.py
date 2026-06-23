"""
Language Translation Tool
--------------------------
A simple, robust command-line translator built with deep-translator
(a free wrapper around Google Translate — no API key required).

Features (per task brief):
  - User interface to enter text and select source & target languages
  - Uses a translation API (Google Translate, via deep-translator)
  - Sends text to the API and gets the translated response
  - Displays the translated text clearly on the screen
  - Optional: copy-to-clipboard and text-to-speech for the result

Run:
    python translator.py
"""

import sys
from deep_translator import GoogleTranslator
from deep_translator.exceptions import LanguageNotSupportedException, RequestError

try:
    import pyperclip  # optional, for the "copy" feature
    CLIPBOARD_AVAILABLE = True
except ImportError:
    CLIPBOARD_AVAILABLE = False

try:
    from gtts import gTTS
    import os
    import tempfile
    TTS_AVAILABLE = True
except ImportError:
    TTS_AVAILABLE = False


# A small curated set of common languages with their Google Translate codes.
# (deep-translator also exposes the full list via GoogleTranslator().get_supported_languages())
LANGUAGES = {
    "1": ("auto", "Detect automatically"),
    "2": ("en", "English"),
    "3": ("hi", "Hindi"),
    "4": ("bn", "Bengali"),
    "5": ("es", "Spanish"),
    "6": ("fr", "French"),
    "7": ("de", "German"),
    "8": ("ja", "Japanese"),
    "9": ("zh-CN", "Chinese (Simplified)"),
    "10": ("ar", "Arabic"),
    "11": ("ta", "Tamil"),
    "12": ("ru", "Russian"),
}


def print_language_menu(prompt_label):
    print(f"\n{prompt_label}")
    for key, (code, name) in LANGUAGES.items():
        print(f"  {key}. {name} ({code})")
    print("  Or type any other valid language code directly (e.g. 'ko' for Korean).")


def choose_language(prompt_label, allow_auto=True):
    print_language_menu(prompt_label)
    choice = input("Enter choice number or language code: ").strip()
    if choice in LANGUAGES:
        code = LANGUAGES[choice][0]
        if code == "auto" and not allow_auto:
            print("Auto-detect isn't valid here. Defaulting to English.")
            return "en"
        return code
    # user typed a raw language code instead of a menu number
    return choice.lower()


def translate_text(text, source_lang, target_lang):
    """Calls the Google Translate API via deep-translator and returns the result."""
    try:
        translator = GoogleTranslator(source=source_lang, target=target_lang)
        result = translator.translate(text)
        return result, None
    except LanguageNotSupportedException as e:
        return None, f"Language not supported: {e}"
    except RequestError:
        return None, "Could not reach the translation service. Check your internet connection."
    except Exception as e:
        return None, f"Unexpected error: {e}"


def speak_text(text, lang_code):
    """Optional: converts text to speech and plays it (uses gTTS)."""
    if not TTS_AVAILABLE:
        print("(Text-to-speech unavailable — install gTTS with `pip install gTTS`.)")
        return
    try:
        tts = gTTS(text=text, lang=lang_code.split("-")[0])
        with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as f:
            tts.save(f.name)
            print(f"Audio saved to: {f.name}")
            print("(Play this file manually, or integrate with an audio player like `playsound`.)")
    except Exception as e:
        print(f"Could not generate speech: {e}")


def copy_to_clipboard(text):
    """Optional: copies translated text to the system clipboard."""
    if not CLIPBOARD_AVAILABLE:
        print("(Clipboard copy unavailable — install pyperclip with `pip install pyperclip`.)")
        return
    try:
        pyperclip.copy(text)
        print("Copied to clipboard!")
    except Exception as e:
        print(f"Could not copy to clipboard: {e}")


def main():
    print("=" * 55)
    print(" LANGUAGE TRANSLATION TOOL")
    print(" (Powered by Google Translate via deep-translator)")
    print("=" * 55)

    while True:
        text = input("\nEnter text to translate (or 'quit' to exit): ").strip()
        if text.lower() in ("quit", "exit"):
            print("Goodbye!")
            sys.exit(0)
        if not text:
            print("Please enter some text.")
            continue

        source_lang = choose_language("SOURCE LANGUAGE", allow_auto=True)
        target_lang = choose_language("TARGET LANGUAGE", allow_auto=False)

        print("\nTranslating...")
        translated, error = translate_text(text, source_lang, target_lang)

        if error:
            print(f"\n[ERROR] {error}")
            continue

        print("\n" + "-" * 55)
        print("ORIGINAL   :", text)
        print("TRANSLATED :", translated)
        print("-" * 55)

        # Optional extras
        action = input(
            "\nWould you like to (c)opy, (s)peak the result, or (n)ext translation? "
        ).strip().lower()
        if action == "c":
            copy_to_clipboard(translated)
        elif action == "s":
            speak_text(translated, target_lang)


if __name__ == "__main__":
    main()
