# Internship Task Submission

This repository contains my solutions to Task 1 (Language Translation Tool)
and Task 2 (Chatbot for FAQs) from the assigned task list.

## Structure

```
.
├── task1-translator/
│   ├── translator_gui.py     # GUI version (Tkinter) — recommended
│   ├── translator.py         # CLI version
│   ├── requirements.txt
│   └── README.md
├── task2-faq-chatbot/
│   ├── chatbot_gui.py        # GUI version (Tkinter) — recommended
│   ├── chatbot_cli.py        # CLI version
│   ├── chatbot_engine.py     # Core NLP matching logic
│   ├── faq_data.py           # FAQ knowledge base
│   ├── requirements.txt
│   └── README.md
└── REPORT.md                 # Approach, tools used, and design decisions
```

Each task folder is self-contained with its own `README.md` and
`requirements.txt`, so they can be run and reviewed independently.

## Quick start

```bash
# Task 1
cd task1-translator
pip install -r requirements.txt
python translator_gui.py

# Task 2
cd task2-faq-chatbot
pip install -r requirements.txt
python -c "import nltk; nltk.download('punkt'); nltk.download('punkt_tab'); nltk.download('stopwords'); nltk.download('wordnet')"
python chatbot_gui.py
```

See `REPORT.md` for a written explanation of the approach taken for each
task, and each task's individual `README.md` for setup/usage detail and
known limitations.
