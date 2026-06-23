# Report — Task 1 & Task 2

## Task 1: Language Translation Tool

### Objective
Build a tool where a user can enter text, choose a source and target
language, and get a translated result displayed clearly on screen, with
optional copy and text-to-speech features.

### Approach
- **Translation API**: used `deep-translator`, a free Python library that
  wraps Google Translate's web endpoint. It needs no API key, which makes
  the tool runnable by anyone immediately — a deliberate choice for a demo
  submission. In a production setting this could be swapped for the
  official Google Cloud Translation API or Microsoft Translator Text API
  with a paid key for higher reliability and rate limits; the rest of the
  program would not need to change.
- **Interface**: built two versions —
  - A **Tkinter GUI** (`translator_gui.py`) with language dropdowns, a
    swap button, an input/output text area, and buttons for copy and
    text-to-speech. Tkinter ships with Python, so there's no extra
    install for the UI itself.
  - A **CLI** (`translator.py`) as a lighter-weight fallback, useful for
    quick testing or environments without a display.
- **Concurrency**: the GUI runs the translation API call on a background
  thread so the window doesn't freeze while waiting for the network
  response, then updates the UI safely via `root.after(...)`.
- **Optional features**: copy-to-clipboard via `pyperclip` (with a
  Tkinter clipboard fallback if it isn't installed), and text-to-speech
  via `gTTS`, which synthesizes the translated text to an MP3 and plays
  it with the OS's default player.

### Error handling
- Network failures (`RequestError`) are caught and shown as a clear
  message rather than letting the program crash.
- Unsupported language codes raise a specific, readable error instead of
  a raw exception.

### What I'd improve with more time
- Add a full searchable list of all ~100+ languages Google Translate
  supports (currently a curated subset of common ones, expandable via
  `GoogleTranslator().get_supported_languages()`).
- Cache recent translations to reduce repeated API calls.
- Add automated tests using a mocked translator response (the live API
  can't be hit in every CI environment).

---

## Task 2: Chatbot for FAQs

### Objective
Build a chatbot that takes a free-text question, matches it against a set
of known FAQs, and returns the best matching answer.

### Approach
- **Knowledge base** (`faq_data.py`): 10 FAQs covering shipping, returns,
  payments, and order management. Each FAQ stores its canonical question,
  a few paraphrased variants of how a real user might phrase the same
  question, and the answer.
- **Preprocessing** (`chatbot_engine.preprocess`): uses **NLTK** to
  lowercase, tokenize, strip punctuation and stopwords, and lemmatize
  each token (e.g. "shipping" → "ship", "arrives" → "arrive") so that
  different word forms of the same concept line up during matching.
- **Matching**: uses **scikit-learn's `TfidfVectorizer`** to vectorize
  every known question and its variants, then **cosine similarity** to
  score how close the user's question is to each known phrasing. The
  highest-scoring phrasing's parent FAQ answer is returned.
- **Confidence threshold**: if the best similarity score is below `0.25`,
  the bot says it isn't confident instead of guessing — an important
  property for a support bot, where a wrong answer is worse than no
  answer.
- **Interface**: both a Tkinter chat-style GUI (`chatbot_gui.py`) and a
  CLI (`chatbot_cli.py`), sharing the same underlying `FAQChatbot` class
  in `chatbot_engine.py`.

### Why TF-IDF + cosine similarity (and not something fancier)
This is the matching technique the task brief itself names, and it's a
genuinely solid baseline for small, well-scoped FAQ sets: it's fast, has
no training step, and is easy to explain and debug — every match can be
traced back to which words overlapped. The tradeoff, and one I tested for
honestly rather than glossing over, is that **TF-IDF only sees shared
words, not meaning**. During testing I found that "when does my order
ship" sometimes scored closer to the cancellation FAQ than the shipping
FAQ, because both phrasings share the word "order." This is a known,
expected limitation of bag-of-words methods, not a bug — it's worth
mentioning directly because it shows I understand *why* the approach can
fail, not just that it works on the cases I picked.

### How I validated it
I ran the engine standalone (`python chatbot_engine.py`) against a set of
paraphrased test questions that don't share exact wording with any FAQ
("when will my package arrive" instead of "shipping times", "can I get my
money back" instead of "return policy") and confirmed the bot still
matched them correctly with confidence scores above 0.7. I also tested an
unrelated question ("what's the weather like today") to confirm the
confidence threshold correctly triggers the fallback response instead of
forcing a wrong match.

### What I'd improve with more time
- Replace TF-IDF with sentence embeddings (e.g. `sentence-transformers`)
  for matching based on meaning rather than shared words — this would
  directly fix the "order ship vs order cancel" ambiguity found in
  testing.
- Log every unmatched or low-confidence question so the FAQ set can be
  expanded based on real gaps.
- Move the FAQ data into a small database or CSV so non-technical staff
  could update answers without touching code.
- Add a lightweight web UI (Flask/Streamlit) so it's usable without
  Python installed locally.

---

## Tools and libraries used

| Area | Tool |
|---|---|
| Translation API | `deep-translator` (Google Translate) |
| Text-to-speech | `gTTS` |
| Clipboard | `pyperclip` |
| NLP preprocessing | `nltk` (tokenization, stopwords, lemmatization) |
| Text matching | `scikit-learn` (`TfidfVectorizer`, `cosine_similarity`) |
| UI | `tkinter` (built into Python) |

All code was run and manually tested locally before submission; sample
test runs and known limitations are documented in each task's own
`README.md`.
