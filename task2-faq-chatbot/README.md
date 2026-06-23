# Task 2 — Chatbot for FAQs

A rule-based FAQ chatbot that uses classical NLP (NLTK preprocessing +
TF-IDF + cosine similarity from scikit-learn) to match a user's free-text
question to the closest known FAQ.

## What it does

- Stores a small FAQ knowledge base (`faq_data.py`) — questions, answers,
  and a few paraphrased variants of each question
- Preprocesses text with **NLTK**: lowercasing, tokenization, stopword
  removal, and lemmatization
- Matches the user's question to the best FAQ using **TF-IDF vectorization
  + cosine similarity** (scikit-learn) — the same technique used in many
  production FAQ/intent-matching systems
- Returns the best matching answer, with a confidence score
- Falls back to an "I'm not sure, try rephrasing" message when nothing
  matches well enough (uses a configurable similarity threshold)
- **Optional:** includes a simple desktop chat UI (Tkinter)

## Files

| File                  | Purpose                                                    |
|------------------------|-------------------------------------------------------------|
| `faq_data.py`         | The FAQ knowledge base (questions + variants + answers)    |
| `chatbot_engine.py`   | Core NLP logic: preprocessing + TF-IDF + cosine similarity |
| `chatbot_cli.py`      | Command-line chat loop                                      |
| `chatbot_gui.py`      | Simple chat-style GUI (Tkinter) — recommended demo          |
| `requirements.txt`    | Python dependencies                                          |

## Setup

```bash
pip install -r requirements.txt
python -c "import nltk; nltk.download('punkt'); nltk.download('punkt_tab'); nltk.download('stopwords'); nltk.download('wordnet')"
```

(The NLTK download step only needs to run once.)

## Run

GUI version (recommended):
```bash
python chatbot_gui.py
```

CLI version:
```bash
python chatbot_cli.py
```

Quick engine test (prints sample matches without any UI):
```bash
python chatbot_engine.py
```

## How it works

1. **Preprocessing** (`preprocess()` in `chatbot_engine.py`): the input
   text is lowercased, tokenized with `nltk.word_tokenize`, stripped of
   punctuation and stopwords, and each remaining word is lemmatized
   (e.g. "shipping" → "ship") so different word forms match correctly.
2. **Vectorization**: every FAQ's canonical question *and* its paraphrased
   variants are preprocessed and fit into a single TF-IDF vectorizer. This
   gives the matcher more vocabulary to work with than a single sentence
   per FAQ would.
3. **Matching**: the user's preprocessed question is vectorized with the
   same fitted vectorizer, then compared against every known phrasing
   using cosine similarity. The highest-scoring match's parent FAQ answer
   is returned.
4. **Confidence threshold**: if the best score is below `0.25` (tunable),
   the bot admits it isn't sure rather than guessing — important for a
   trustworthy support bot.

## Known limitation (worth knowing for the interview)

TF-IDF cosine similarity is a *bag-of-words* method — it only sees shared
words, not meaning. Two genuinely different questions that happen to share
a keyword (e.g. "order" appears in both "cancel my order" and "track my
order") can sometimes outscore the intended match. This is a real,
well-known limitation of this approach, and is exactly why the brief lists
it as a starting technique rather than the final word — a natural next
step (mentioned below) is to swap in sentence embeddings for more
meaning-aware matching.

## Possible improvements (good talking points for an interview)

- Use sentence embeddings (e.g. `sentence-transformers`) instead of
  TF-IDF for more semantically aware matching
- Add a "did you mean...?" suggestion when confidence is borderline
  instead of a flat fallback
- Persist the FAQ knowledge base in a database/CSV instead of a Python
  file, so non-developers can update it
- Log unmatched questions to discover gaps in the FAQ coverage
